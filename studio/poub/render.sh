#!/usr/bin/env bash
# render.sh FILM OUTDIR LANG... : draws FILM.py once on every core, then for each language makes FILM_sound.py and
# captions and joins them at -14 LUFS as OUTDIR/FILM-LANG.mp4 and .vtt.
# Needs POUB_STUDIO=/path/to/shared_studio. FRAMES=dir keeps finished parts; delete a part to redo it.
set -euo pipefail
cd "$(dirname "$0")"; film="$1"; out="$2"; shift 2; tmp="${FRAMES:-$(mktemp -d)}"; mkdir -p "$tmp"
[ -n "${FRAMES:-}" ] || trap 'rm -rf "$tmp"' EXIT
last=$(python3 -B -c "import $film as f; print(round(f.END * 24) - 1)")
seq 0 48 "$last" | xargs -P "$(nproc)" -I{} python3 -B -c '
import sys, os, subprocess
sys.path.insert(0, ".")
film, tmp, a, last = __import__(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
part = f"{tmp}/p{a:05d}.mkv"
if not os.path.exists(part):
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgra", "-s", "1440x1080", "-r", "24", "-i", "-", "-pix_fmt", "bgr0", "-c:v", "ffv1", part + ".tmp.mkv"], stdin=subprocess.PIPE)
    for f in range(a, min(a + 48, last + 1)):
        s = film.frame(f / 24); s.flush(); p.stdin.write(s.get_data())
    p.stdin.close()
    assert p.wait() == 0
    os.rename(part + ".tmp.mkv", part)
' "$film" "$tmp" {} "$last"
for f in "$tmp"/p?????.mkv; do echo "file '$(realpath "$f")'"; done > "$tmp/list.txt"
[ -s "$tmp/picture.mp4" ] || ffmpeg -loglevel error -y -f concat -safe 0 -i "$tmp/list.txt" -vf "scale=1280:960:flags=lanczos:out_color_matrix=bt709,format=yuv420p" \
  -c:v libx264 -crf "${CRF:-25}" -preset slow -colorspace bt709 -color_primaries bt709 -color_trc bt709 "$tmp/picture.mp4"
for lang in "$@"; do
  python3 -B "${film}_sound.py" "$tmp/$lang.wav" "$lang"
  python3 -B "$film.py" vtt "$lang" "$out/$film-$lang.vtt"
  lufs=$(ffmpeg -i "$tmp/$lang.wav" -af ebur128 -f null - 2>&1 | grep -oE 'I: +-?[0-9.]+' | tail -1 | grep -oE '\-?[0-9.]+$')
  ffmpeg -loglevel error -y -i "$tmp/picture.mp4" -i "$tmp/$lang.wav" -c:v copy -c:a aac -b:a 160k -shortest -movflags +faststart \
    -af "volume=$(python3 -c "print(-14 - ($lufs))")dB,alimiter=limit=0.84:level=false" "$out/$film-$lang.mp4"
done
