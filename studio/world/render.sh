#!/usr/bin/env bash
# render.sh OUT.mp4 : builds the scene, renders it with Synfig, makes the sound, joins them at -14 LUFS.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"; out="$1"; tmp="${FRAMES:-$(mktemp -d)}"; mkdir -p "$tmp"
[ -n "${FRAMES:-}" ] || trap 'rm -rf "$tmp"' EXIT  # set FRAMES=dir to keep finished frames and resume
python3 -B "$here/spotlight.py" "$tmp/s.sif"; python3 -B "$here/sound.py" "$tmp/s.wav" & snd=$!
last=$(grep -o 'end-time="[0-9]*' "$tmp/s.sif" | head -1 | grep -o '[0-9]*$')
jobs=${JOBS:-$(nproc)}; step=16
seq 0 "$step" "$last" | xargs -P "$jobs" -I{} sh -c 'd="$1/c$2"; [ -e "$d/done" ] && exit; mkdir -p "$d"; e=$(( $2 + $3 - 1 )); [ $e -gt $4 ] && e=$4
  synfig "$1/s.sif" --begin-time "$2f" --end-time "${e}f" -t png -o "$d/p.png" >/dev/null 2>&1 && touch "$d/done"' _ "$tmp" {} "$step" "$last"
for f in "$tmp"/c*/p.*.png; do n="${f%.png}"; ln -f "$f" "$tmp/f$((10#${n##*.})).png"; done
[ "$(ls "$tmp"/f*.png | wc -l)" -eq $((last + 1)) ] || { echo "missing frames" >&2; exit 1; }
wait $snd
lufs=$(ffmpeg -i "$tmp/s.wav" -af ebur128 -f null - 2>&1 | grep -oE 'I: +-?[0-9.]+' | tail -1 | grep -oE '\-?[0-9.]+$')
gain=$(python3 -c "print(-14 - ($lufs))")
ffmpeg -loglevel error -y -framerate 24 -i "$tmp/f%d.png" -i "$tmp/s.wav" -vf "scale=out_color_matrix=bt709,format=yuv420p" -af "volume=${gain}dB,alimiter=limit=0.84:level=false" \
  -c:v libx264 -crf 16 -preset fast -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart "$out"
