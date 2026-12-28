#!/usr/bin/env bash
# render.sh turnaround|acting OUT.mp4 : builds the .sif, renders it with Synfig, adds the cards' grain.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"; name="$1"; out="$2"; tmp="$(mktemp -d)"; trap 'rm -rf "$tmp"' EXIT
python3 "$here/$name.py" "$tmp/s.sif"
last=$(grep -o 'end-time="[0-9]*' "$tmp/s.sif" | head -1 | grep -o '[0-9]*$')
jobs=${JOBS:-$(nproc)}; step=$(( last / jobs + 1 ))
# ranges, not single frames: reading the rig costs more than drawing it
seq 0 "$step" "$last" | xargs -P "$jobs" -I{} sh -c 'e=$(( $2 + $3 - 1 )); [ $e -gt $4 ] && e=$4; synfig "$1/s.sif" --begin-time "$2f" --end-time "${e}f" -t png -o "$1/p$2.png" >/dev/null 2>&1' _ "$tmp" {} "$step" "$last"
# Synfig names files prefix.0001.png by frame
for f in "$tmp"/p*.*.png; do n="${f%.png}"; mv "$f" "$tmp/f$((10#${n##*.})).png"; done
[ "$(ls "$tmp"/f*.png | wc -l)" -eq $((last + 1)) ] || { echo "missing frames" >&2; exit 1; }
python3 - "$tmp/grain.png" <<'P'
import sys, numpy as np
from PIL import Image, ImageFilter
n = np.random.default_rng(1).normal(128, 46, (1080, 1920)).clip(0, 255).astype('uint8')
Image.fromarray(n).filter(ImageFilter.GaussianBlur(.6)).convert('RGB').save(sys.argv[1])
P
ffmpeg -loglevel error -y -framerate 24 -i "$tmp/f%d.png" -loop 1 -framerate 24 -i "$tmp/grain.png" -filter_complex \
  "[0]format=gbrp[a];[1]format=gbrp[b];[a][b]blend=all_mode=softlight:all_opacity=0.2:shortest=1,scale=out_color_matrix=bt709,format=yuv420p[v]" \
  -map "[v]" -c:v libx264 -crf 16 -preset fast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -movflags +faststart "$out"
