"""When everything happens, and what it sounds like. Writes timing.js (for film.html),
the captions and mix.wav.

    python studio/about/sound.py OUT_FOLDER

Every sound but the voice is made here. Needs numpy, scipy and ffmpeg.
"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

HERE, OUT = Path(__file__).parent, Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
SR, FPS, END = 48000, 24, 64.0
# The read, cut into breaths: name, take, from, to (seconds in the take), when it is said, caption.
VOICE = [
    ('hey', 'open', 0, 1.5, .5, "Hey y'all, I'm Naveen."), ('design', 'open', 2.1, 3.12, 2.55, 'I love design.'),
    ('one', 'open', 3.6, 6.3, 4.15, 'This is why I can never pick\njust one version of anything.'),
    ('hmm', 'open', 6.48, 7.08, 9.4, 'Hmm.'), ('this', 'open', 7.32, 8.6, 10.65, "Let's go with this one."),
    ('there', 'open', 9.3, 9.8, 13.42, 'There.'), ('hello', 'open', 10.56, 11.1, 14.35, 'Hello again.'),
    ('hotel1', 'hotel', .3, 2.62, 15.55, 'I started out in a hotel, cleaning rooms.'),
    ('hotel2', 'hotel', 2.7, 4.01, 18.9, 'Nobody notices a clean room.'), ('hotel2b', 'hotel', 4.02, 5.16, 20.9, 'They just feel looked after.'),
    ('hotel2c', 'hotel', 5.54, 7.28, 22.5, "You don't see that the cleaning has been done."),
    ('hotel3', 'hotel', 7.36, 9.4, 24.75, "I still think that's the best description of design."),
    ('story1', 'hotel', 9.88, 13.5, 27.3, 'And I love stories. A good one gets in\nbefore you decide to listen.'),
    ('cog1', 'mind', .2, 1.8, 32.4, 'And I love cognitive science.'), ('cog2', 'mind', 2.08, 4.3, 34.5, 'What your mind holds on to,\nand what it lets go.'),
    ('meth1', 'methods', .26, 3.55, 38.5, 'And I love methods.\nBasically, the science of learning.'),
    ('meth2', 'methods', 3.7, 4.3, 42.5, 'No, no, wait.'), ('meth3', 'methods', 5.26, 6.22, 44.4, 'The science of knowing.'),
    ('diff', 'methods', 6.84, 8.96, 46.9, 'You can learn a thing,\nand still not know it.'),
    ('q0', 'mind', 11.92, 12.84, 50.6, 'As I always believe,'), ('q1', 'mind', 12.86, 14.46, 52.6, "if you don't know what the verse means,"),
    ('q2', 'mind', 14.7, 16.06, 55.6, 'what will you do with the verse?')]
# He splits in two, then four, then sixteen.
CUTS = [4.45, 5.15, 6.0]
# The drawn scenes keep their own clock. Each pair ties a moment on it to when the voice gets there,
# so a new read only moves the right hand side.
BEATS = [(12.5, 12.5), (13.0, 13.5), (13.75, 14.3), (15.0, 15.3), (16.0, 17.0), (17.55, 18.2), (18.5, 18.8), (20.2, 20.4), (21.4, 21.7), (23.2, 24.4),
         (24.9, 26.0), (26.9, 27.1), (28.6, 28.8), (31.6, 31.7), (32.05, 32.3), (34.2, 34.9), (35.4, 36.1), (38.5, 38.3), (40.3, 40.7), (42.9, 42.4), (43.2, 43.1),
         (43.65, 43.6), (44.7, 44.7), (45.85, 45.7), (47.3, 46.7), (50.6, 50.0), (54.3, 52.1), (54.6, 52.5), (55.5, 53.1), (57.3, 55.5), (58.1, 56.15),
         (59.6, 57.6), (63.2, 61.0), (66.0, 64.0)]
said = lambda t: float(np.interp(t, *zip(*BEATS))) if t >= 12.5 else t
N = int(END * SR); rng = np.random.default_rng(3)

def load(n):
    raw = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(HERE / f'voice/{n}.m4a'), '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).copy(); return a / np.sqrt(np.mean(a[np.abs(a) > .02] ** 2)) * .16
takes = {n: load(n) for n in ('open', 'hotel', 'mind', 'methods')}
voice = np.zeros(N); at, spans = {}, []
for n, src, a0, a1, t, words in VOICE:
    a = takes[src][int(a0 * SR):int(a1 * SR)].copy(); k = SR // 80; a[:k] *= np.linspace(0, 1, k); a[-k:] *= np.linspace(1, 0, k)
    i = int(t * SR); voice[i:i + len(a)] += a; at[n] = [t, round(t + len(a) / SR, 3)]; spans.append((*at[n], words))
if len(sys.argv) > 2:  # just the first 14 seconds of voice, for the painted Naveens to lip-sync to
    wavfile.write(OUT / 'opening.wav', SR, (voice[:14 * SR] / max(1, np.abs(voice).max() / .95) * 32767).astype(np.int16)); sys.exit()

# Mouth: how open, and how wide, for every frame.
f = SR // FPS; env = np.array([np.sqrt(np.mean(voice[i * f:(i + 1) * f] ** 2)) for i in range(N // f)])
wide = []
for i in range(N // f):
    s = np.abs(np.fft.rfft(voice[i * f:(i + 1) * f])); q = np.fft.rfftfreq(f, 1 / SR); wide.append((s * q).sum() / (s.sum() + 1e-6))
openness = np.clip(env / .2, 0, 1) ** .7; openness[env < .012] = 0
wide = np.clip((np.array(wide) - 900) / 2600, 0, 1)
(OUT / 'timing.js').write_text('window.T=' + json.dumps(dict(end=END, cuts=CUTS, beats=BEATS, at=at, open=np.round(openness, 3).tolist(), wide=np.round(wide, 3).tolist())))
clock = lambda s: f'{int(s // 60):02d}:{s % 60:06.3f}'
(OUT / 'captions.vtt').write_text('WEBVTT\n\n' + '\n'.join(f'{clock(a)} --> {clock(b + .25)}\n{w}\n' for a, b, w in spans))

L = np.zeros(N); Rr = np.zeros(N)
def put(a, t, g=1., pan=0., live=False):
    if not live: t = said(t)
    pan = float(np.clip(pan, -1, 1))
    i = int(t * SR); a = a[:max(0, N - i)]; L[i:i + len(a)] += a * g * np.sqrt((1 - pan) / 2) * 1.4; Rr[i:i + len(a)] += a * g * np.sqrt((1 + pan) / 2) * 1.4
def band(a, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), a)
def key(m, d=2.2, soft=1.):
    t = np.arange(int(d * SR)) / SR; f0 = 440 * 2 ** ((m - 69) / 12)
    return sum(np.sin(2 * np.pi * f0 * k * t * (1 + 3e-4 * k * k)) * w * np.exp(-t * (1.7 + k * 1.5)) for k, w in ((1, 1), (2, .38 * soft), (3, .16 * soft), (4, .07 * soft))) * np.minimum(1, t / .006) * np.minimum(1, (d - t) / .05)
def noise(d, lo, hi, shape): t = np.linspace(0, 1, int(d * SR)); return band(rng.normal(size=len(t)), lo, hi) * shape(t)
def whoosh(d=.7, lo=300, hi=2600): return noise(d, lo, hi, lambda t: np.sin(np.pi * t ** .7) ** 2)
def click(p=1.): t = np.arange(int(.09 * SR)) / SR; return np.sin(2 * np.pi * 1500 * p * t) * np.exp(-t * 95) + noise(.09, 1800, 7000, lambda u: np.exp(-u * 26)) * .6
def thud(): t = np.arange(int(.35 * SR)) / SR; return np.sin(2 * np.pi * (58 + 50 * np.exp(-t * 28)) * t) * np.exp(-t * 11)
def string(f0, d=5., bright=.4):
    p = int(SR / f0); b = rng.uniform(-1, 1, p); b = band(np.tile(b, 3), 60, 3500)[p:2 * p]; n = int(d * SR); o = np.empty(n); o[:p] = b
    for i in range(p, n, p):
        k = min(p, n - i); prev = o[i - p:i]; o[i:i + k] = (prev * (.5 + bright / 2) + np.roll(prev, 1) * (.5 - bright / 2))[:k] * .9965
    return o * np.minimum(1, (d - np.arange(n) / SR) / .4)

# He begins, and the picture starts to split.
for i, m in enumerate((62, 69)): put(key(m, 3), .15 + i * .3, .07, -.2 + .4 * i)
for i, t in enumerate(CUTS):
    put(click(1 + i * .2), t, .3); put(thud(), t, .5)
    for j, m in enumerate(((62, 66), (69, 74), (78, 81, 86))[i]): put(key(m, 2.4), t + j * .05, .11, (j - .5) * .7)
put(whoosh(2.6, 120, 1500), 6.2, .6); put(thud(), 6.75, .5)
for i in range(26): put(key(int(rng.choice([74, 76, 78, 81, 83, 86, 88, 90])), 1.4), 6.1 + i * .13 + rng.uniform(0, .05), .035, rng.uniform(-.9, .9))
put(noise(6.6, 70, 260, lambda t: np.sin(np.pi * t) ** .5), 6.1, .10)
for t in (9.95, 10.25, 10.55): put(click(.8), t, .12, rng.uniform(-.6, .6))
put(whoosh(1.3, 200, 3000), 11.75, .65, live=True); put(thud(), 13.0, .5, live=True)

# A light tune for the middle: D, Bm, G, A.
beat, t, n = 60 / 100, 13.2, 0
CH = [(50, 66, 69, 74), (47, 62, 66, 74), (43, 62, 67, 71), (45, 61, 64, 73)]
while t < 46.3:
    c = CH[(n // 8) % 4]; k = n % 8
    if k in (0, 5): put(key(c[0], 1.8, .6), t, .13, live=True)
    m = [None, 1, 2, None, 3, 2, 1, None][k]
    if m: put(key(c[m], 1.5), t, .062, (m - 2) * .45, True)
    if k == 0: put(key(c[3] + 12, 2), t, .03, .4, True)
    t += beat / 2; n += 1

put(whoosh(.5), 15.0, .3); put(whoosh(.9, 250, 1700), 16.1, .75, -.2); put(thud(), 17.15, .28); put(thud(), 17.75, .22)
put(click(.7), 20.9, .4, .5); put(whoosh(.6), 23.2, .35); put(whoosh(.5), 26.9, .35)
for i in range(5): put(key(81 + (0, 2, 5, 7, 9)[i], .7), 28.8 + i * .42, .05, -.6 + i * .3)
put(whoosh(1.1, 150, 1200), 31.8, .35)
for i, t in enumerate((35.7, 36.2, 36.7)): put(key(74 - i * 3, 1.2), t, .07, -.5 + i * .5)
put(noise(.5, 1500, 6500, lambda t: np.sin(np.pi * t) * (.6 + .4 * np.sin(t * 60))), 43.22, .4, .2)
for i in range(6): put(noise(.13, 1800, 6000, lambda t: np.sin(np.pi * t)), 44.75 + i * .19, .2, .2)
put(whoosh(.8, 90, 900), 47.25, .9); put(thud(), 47.4, .8)
for i in range(16):
    u = np.arange(int(.12 * SR)) / SR; put(np.sin(2 * np.pi * (rng.uniform(260, 520) * u + 1900 * u * u)) * np.sin(np.pi * u / .12), 47.9 + i * .2 + rng.uniform(0, .1), .06, rng.uniform(-.6, .6))
# A tanpura for the verse.
f0 = 146.83
for r in range(5):
    for j, m in enumerate((.75, 1, 1, .5)): put(string(f0 * m, 5.5, .55), 50.7 + r * 3.1 + j * .72, .17 if r < 4 else .2, (-.3, .3, -.1, .1)[j])
put(thud(), 54.5, .5)
for i, m in enumerate((62, 69, 74, 78)): put(key(m, 4.5), 59.9 + i * .1, .085, -.4 + i * .25)

duck = np.convolve(np.repeat((env > .012).astype(float), f), np.ones(SR // 4) / (SR // 4), 'same'); duck = 1 - .6 * np.pad(duck, (0, N - len(duck)))
fade = np.minimum(1, (END - np.arange(N) / SR) / 1.6)
s = np.stack([(L * duck + voice) * fade, (Rr * duck + voice) * fade], 1); s /= max(1, np.abs(s).max() / .95)
wavfile.write(OUT / 'mix.wav', SR, (s * 32767).astype(np.int16)); print('mix', s.shape, 'peak', np.abs(s).max())
