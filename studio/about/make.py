"""Makes the whole film from film.json, start to finish, then checks it.

    python studio/about/make.py WORK                                  sound, mouths, pictures, film, checks
    python studio/about/make.py WORK --me ME.wav --words ME.txt       the same, with a new read first
    python studio/about/make.py WORK --check                          only the checks

Only the steps whose files have changed since last time are run again.
"""
import argparse, hashlib, json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).parent; ROOT = HERE.parent.parent; WEB = ROOT / 'public/videos/elevate'
q = argparse.ArgumentParser(); q.add_argument('work', type=Path); q.add_argument('--me', type=Path); q.add_argument('--words', type=Path); q.add_argument('--takes', default='4'); q.add_argument('--check', action='store_true'); o = q.parse_args()
W = o.work.resolve(); W.mkdir(parents=True, exist_ok=True)

def step(name, needs, cmd):
    """Runs cmd unless it already ran on exactly these files."""
    seen = hashlib.sha256(b''.join(p.read_bytes() for p in sorted(needs))).hexdigest(); mark = W / f'{name}.done'
    if mark.exists() and mark.read_text() == seen: return print(f'{name}: nothing changed')
    print(f'{name}: working'); subprocess.run([str(c) for c in cmd], check=True, cwd=ROOT); mark.write_text(seen)

if not o.check:
    if o.me: subprocess.run([sys.executable, HERE / 'voice.py', W, '--me', o.me, '--words', o.words, '--takes', o.takes], check=True)
    step('sound', [HERE / 'film.json', HERE / 'sound.py', *(HERE / 'voice').iterdir(), *(HERE / 'sfx').glob('*.m4a')], [sys.executable, HERE / 'sound.py', W])
    t = json.loads((W / 'timing.json').read_text()); (W / 'mouths.json').write_text(json.dumps([t['mouths'], t['start'], t['land']]))
    step('mouths', [W / 'mouths.json', HERE / 'wall.py', *(HERE / 'clips').iterdir()], [sys.executable, HERE / 'wall.py', W])
    step('film', [W / 'timing.js', W / 'mix.wav', W / 'captions.vtt', W / 'mouths.json', HERE / 'wall.py', HERE / 'film.html', HERE / 'render.mjs'], ['node', HERE / 'render.mjs', W])
    p = ROOT / 'content/elevate-videos.ts'; s = p.read_text(); i = s.index("slug: 'naveen'"); n = round(t['end'])
    p.write_text(s[:i] + re.sub(r"duration: '[\d:]+'", f"duration: '{n // 60}:{n % 60:02d}'", s[i:], count=1))

# ── Checks, on the finished file ───────────────────────────
import cv2, numpy as np
from concurrent.futures import ThreadPoolExecutor
sys.argv = sys.argv[:1]; sys.path.insert(0, str(HERE)); import voice
film, t, bad = WEB / 'naveen.mp4', json.loads((W / 'timing.json').read_text()), []
def pictures():
    """Any frame that jumps when the ones around it do not."""
    c = cv2.VideoCapture(str(film)); p, d, still = None, [], 0
    while (r := c.read())[0]: g = cv2.resize(r[1], (160, 120), interpolation=cv2.INTER_AREA).astype(int); d.append(0 if p is None else abs(g - p).mean()); p = g
    j = [f'{i / 24:.2f}s' for i in range(3, len(d) - 3) if d[i] > 6 and d[i] > 4 * np.median([*d[i - 3:i], *d[i + 1:i + 4]]) + 2]
    return not j and abs(len(d) / 24 - t['end']) < .1, f'{len(d)} frames, jumps: {", ".join(j) or "none"}'
def loud():
    r = subprocess.run(['ffmpeg', '-nostats', '-i', str(film), '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr; i, p = float(re.findall(r'I:\s+(-[\d.]+) LUFS', r)[-1]), float(re.findall(r'Peak:\s+(-?[\d.]+)', r)[-1])
    return -15.5 < i < -13 and p < -.5, f'{i} LUFS, peak {p} dBFS'
def words():
    """Listens to the finished film: every word there, and every word where the film thinks it is."""
    from faster_whisper import WhisperModel
    wrong = voice.hear(film, WhisperModel('small.en', compute_type='int8')); heard = voice.align(W / 'voice.wav'); want = [w for l in voice.FILM['lines'] for w in t['words'][l['id']]]
    off = [abs(a[0] - w[1]) for a, w in zip(heard, want)]; k = int(np.argmax(off)); return wrong <= 3 and np.median(off) < .05 and max(off) < .3, f'{wrong} of {len(want)} not heard right, each within {np.median(off) * 1000:.0f} ms of its picture, the furthest {max(off) * 1000:.0f} ms ({want[k][0]})'
def pace():
    n = len(voice.SCRIPT); a = [t['at'][l['id']] for l in voice.FILM['lines']]; talk = sum(y - x for x, y in a); return n / talk < 3.6, f'{60 * n / (a[-1][1] - a[0][0]):.0f} words a minute with the pauses, {60 * n / talk:.0f} within a line'
def captions():
    v = re.findall(r'([\d:.]+) --> ([\d:.]+)', (WEB / 'naveen-en.vtt').read_text()); s = [[int(x[:2]) * 60 + float(x[3:]) for x in p] for p in v]; return len(s) == len(voice.FILM['lines']) and all(a < b for a, b in s) and all(a[1] <= b[0] for a, b in zip(s, s[1:])), f'{len(s)} lines, in order, none over another'
with ThreadPoolExecutor() as pool:
    for f, r in [(f, pool.submit(f)) for f in (pictures, loud, words, pace, captions)]: ok, say = r.result(); print(('ok  ' if ok else 'LOOK') + f' {f.__name__}: {say}'); bad += [] if ok else [f.__name__]
sys.exit(1 if bad else 0)
