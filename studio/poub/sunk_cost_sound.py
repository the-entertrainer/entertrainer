"""The soundtrack for sunk_cost.py, timed to its cuts. python3 sunk_cost_sound.py OUT.wav LANG
x. Recorded effects: set SFX to a folder with the files named in `fx` calls."""
import os
import subprocess
import sys
import wave

import numpy as np

from sunk_cost import END, VOICE

LANG = sys.argv[2]
PHRASES = VOICE[LANG]
SR, HERE, SFX = 48000, os.path.dirname(os.path.abspath(__file__)), os.environ['SFX']
N = int(END * SR)
rng = np.random.default_rng(8)
T = np.arange(N) / SR
room, fxs, music, voice = (np.zeros((N, 2)) for _ in range(4))
age = lambda sec: np.arange(int(sec * SR)) / SR
line = lambda *p: np.interp(T, *zip(*p))


def load(path, *af):
    d = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, *(('-af', ','.join(af)) if af else ()), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(d, np.float32).reshape(-1, 2).astype(float)


def put(x, t, gain=1.0, pan=0.0, bus=fxs):
    if x.ndim == 1:
        x = np.stack([x, x], 1)
    i = int(t * SR)
    x = x[:max(0, N - i)] * gain * np.sqrt([1 - pan, 1 + pan])
    bus[i:i + len(x)] += x


_sfx = {}


def fx(name, t, gain, a=0.0, b=None, pan=0.0, fade=(.01, .15), rate=1.0, bus=fxs):
    """A recorded sound, levelled so that gain is its peak."""
    x = _sfx.setdefault(name, load(f'{SFX}/{name}'))
    x = x[int(a * SR):int(b * SR) if b else None].copy()
    if rate != 1:
        k = np.arange(0, len(x) - 1, rate); x = np.stack([np.interp(k, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
    n = len(x); f, g = (min(n // 2, int(v * SR)) for v in fade)
    x[:f] *= np.linspace(0, 1, f)[:, None]; x[n - g:] *= np.linspace(1, 0, g)[:, None]
    put(x / (np.abs(x).max() + 1e-9), t, gain, pan, bus)


def bed(name, env, gain):
    x = load(f'{SFX}/{name}'); x /= np.sqrt((x ** 2).mean()) + 1e-9
    o = SR * 2; ramp = np.sqrt(np.linspace(0, 1, o))[:, None]
    out = np.zeros((N + len(x), 2)); i = 0
    while i < N:  # loops with a crossfade
        y = x.copy(); y[:o] *= ramp; y[-o:] *= ramp[::-1]; out[i:i + len(y)] += y; i += len(y) - o
    room[:] += out[:N] * env[:, None] * gain


def band(sec, lo, hi):
    n = int(sec * SR); F = np.fft.rfft(rng.standard_normal(n)); q = np.fft.rfftfreq(n, 1 / SR)
    F *= np.exp(-np.maximum(0, lo - q) / (lo * .25)) * np.exp(-np.maximum(0, q - hi) / (hi * .25))
    x = np.fft.irfft(F, n); return x / np.abs(x).max()


def pluck(hz, sec=2.0, bright=.42):
    """A plucked string, sarod-like."""
    t = age(sec)
    return sum(np.sin(2 * np.pi * hz * k * t * (1 + .0002 * k * k)) * np.exp(-t * (1.7 + 1.7 * k)) * bright ** (k - 1) for k in range(1, 9)) * np.minimum(1, t / .003)


def reed(hz, sec, swell=1.2, out=1.4):
    t = age(sec)
    x = sum(np.sin(2 * np.pi * hz * d * k * t + k) / k ** 1.35 for k in range(1, 9) for d in (1, 1.003))
    return x * np.minimum(1, t / swell) * np.minimum(1, (sec - t) / out) / 5


def thump(hz, sec=.5, drop=1.4, decay=9):
    t = age(sec); return np.sin(2 * np.pi * hz * (t + drop * (1 - np.exp(-t * 30)) / 30)) * np.exp(-t * decay)


# ---- narration
takes = {}
for t, k, a, b in PHRASES:
    x = takes.setdefault(k, load(f'{HERE}/voice/sunk_cost_{LANG}_{k}.m4a', 'highpass=f=70', 'equalizer=f=250:t=q:w=1:g=-1.5', 'equalizer=f=3600:t=q:w=1.2:g=1.5', 'acompressor=threshold=-22dB:ratio=2.5:attack=8:release=140:makeup=1'))
    y = x[int((a - .10) * SR):int((b + .14) * SR)].copy()
    n = int(.05 * SR); y[:n] *= np.linspace(0, 1, n)[:, None]; y[-n:] *= np.linspace(1, 0, n)[:, None]
    put(y, t - .10, 1, 0, voice)
voice /= np.sqrt((voice[np.abs(voice[:, 0]) > .01] ** 2).mean())

# ---- places
rain = line((0, .7), (9.2, .75), (12.6, 1), (30.0, 1), (30.6, .38), (38.6, .38), (39.4, .9), (41.2, .7), (42.4, 0), (48.6, 0), (48.9, .16), (53.6, .16), (54.2, .55), (71.9, .5), (72, .6), (75.1, .5), (75.4, .15), (76.6, .6), (78.45, .6), (78.5, 0), (82.28, 0), (82.3, .65), (93.45, .6), (93.5, 0), (118.88, 0), (118.92, .6), (122.3, .6), (124.6, .55), (131.58, .6), (131.62, 0), (135.68, 0), (135.72, .7), (139.95, .6), (140, 0), (END, 0))
bed('rain-umbrella-bed.m4a', rain, .034); bed('rain-stream-dripping-bed.m4a', rain, .014)
bed('birds-outdoor-bed.m4a', line((0, 0), (42.6, 0), (43.6, .5), (46.8, .5), (47.0, 0), (72.0, 0), (72.6, .25), (75.1, .3), (75.4, .9), (76.5, .7), (76.6, 0), (131.6, 0), (131.8, .8), (135.6, .8), (135.7, 0), (140, 0), (140.3, .8), (END, 1)), .013)
bed('crowd-chatter.m4a', line((0, 0), (93.5, 0), (93.8, 1), (95.6, .35), (97.4, .6), (103.3, .5), (104.2, .25), (109, .25), (109.2, 0), (END, 0)), .013)
air = line((0, 0), (42.2, 0), (43.4, 1), (46.8, 1), (47.1, 0), (143.0, 0), (143.6, .8), (145.4, .8), (145.7, .2), (147, 0), (END, 0)) * (1 + .35 * np.sin(2 * np.pi * .31 * T))
for ch in (0, 1):  # wind past his ears
    room[:, ch] += band(END, 180, 850) * air * .055
for t, g in ((.2, .20), (12.3, .22), (23.0, .24), (82.4, .12), (122.0, .13)):
    fx('low-impact-thunder-short.m4a', t, g, pan=rng.uniform(-.4, .4), fade=(.4, 1.5))

# ---- the meter and its paper
def tick(t, g=1.0, pan=-.3):
    fx('click-mechanical.m4a', t, .16 * g, 0, .4, pan)
for t in (2.4, 4.8): tick(t, .8)
fx('paper-turn-slow.m4a' if os.path.exists(f'{SFX}/paper-turn-slow.m4a') else 'paper-turn.m4a', 5.5, .16, .2, 2.4, -.05, (.1, .3)); tick(5.05, 1.3, 0); tick(7.5, 1.3, 0)
fx('paper-turn.m4a', 8.1, .24, .1, 1.3, -.1)
for t, k in ((9.2, 1), (10.5, 1.2), (11.6, 1.45)):
    tick(t, 1.6); put(thump(70 * k, .4), t, .20); fx('paper-turns-several.m4a', t, .13 * k, 1.0 * k, 1.0 * k + .7, -.2)
for t in (13.7, 14.8, 15.9, 19.1, 21.1, 25.0, 87.95, 136.0, 138.2): tick(t, 1 if t < 87 else 1.3)
fx('paper-turn.m4a', 87.35, .20, .1, 1.1, -.2)

# ---- beats of the story
for k in range(15):
    put(band(.05, 300, 1300) * np.exp(-age(.05) * 80), 12.8 + k * .2856, .07 * np.hanning(17)[k + 1], -.7 + k * .1)
for k in range(8):
    a = age(.22); put(np.sin(2 * np.pi * (150 + 90 * np.sin(np.pi * a / .22)) * a) * np.hanning(len(a)), 17.0 + k * .52, .035, -.6 + k * .15)
near = np.exp(-((T - 26.0) / .85) ** 2) + .22 * np.exp(-((T - 26.0) / 1.9) ** 2)
rumble = sum(np.sin(2 * np.pi * np.cumsum(43 * k * np.where(T < 26, 1.06, .94)) / SR + k) / k for k in range(1, 9)) * (1 + .4 * np.sin(2 * np.pi * 21 * T))
side = np.clip((T - 26) / 1.4, -.9, .9)
fxs += (rumble * .09 * near)[:, None] * np.sqrt(np.stack([1 - side, 1 + side], 1) / 2)
fx('car-pass-by.m4a', 24.4, .55, fade=(.3, .5))
fx('water-ocean-wave-whoosh.m4a', 25.75, .55, 5.2, 8.0, fade=(.12, 1.4), rate=1.7)
put(band(1.1, 500, 6000) * np.minimum(1, age(1.1) / .02) * np.exp(-age(1.1) * 4.5), 26.1, .30)
for t in (27.4, 27.9, 28.45, 29.3, 30.4, 31.7, 33.6, 34.7):
    a = age(.12); put(np.sin(2 * np.pi * (760 * a + 3300 * a * a)) * np.exp(-a * 32), t, .055, rng.uniform(-.2, .3))
fx('paper-tear.mp3', 35.45, .22, rate=.7)

def wings(t0, t1, g, step=2 * np.pi / 19, pan=0.0):
    t = t0
    while t < t1:
        x = band(.24, 90, 680) * np.hanning(int(.24 * SR)) + .25 * band(.24, 900, 3200) * np.hanning(int(.24 * SR)) ** 2
        put(x, t, g * (1 - .6 * (t - t0) / max(.1, t1 - t0)), pan); t += step
wings(38.62, 39.45, .34, .2); wings(39.5, 47, .26); wings(143.2, 145.6, .10); wings(145.6, 146.7, .20); wings(55.9, 57.6, .24, pan=.5); wings(72.1, 72.9, .12, pan=.5); wings(80.5, 81.4, .16); wings(124.7, 125.8, .22, pan=.4); wings(130.0, 131.5, .26, pan=.4)
fx('paper-tear.mp3', 39.38, .62); fx('paper-tear.mp3', 39.5, .4, rate=.8, pan=-.2); put(thump(90, .6, 1.5, 7), 39.45, .38)
fx('paper-turns-several.m4a', 39.6, .16, 2, 4.2, -.1, (.05, 1))
fx('rewind-time-reverse.mp3', 46.75, .13, 0, 2.2, fade=(.05, .15)); put(thump(60, .8, 1, 6), 48.9, .34)
put(thump(75, .5), 51.92, .22); fx('whoosh-paper.m4a', 51.7, .12, .3, 1.6)
for t in (58.7, 62.35, 64.05, 66.2, 67.4, 68.6): put(thump(82, .5, .8, 8), t, .20, {62.35: -.5, 64.05: .5}.get(t, 0))
fx('paper-turns-several.m4a', 70.3, .26, 1, 3.6, 0, (.2, 1.0)); fx('whoosh-paper.m4a', 70.6, .18, .2, 2.2, fade=(.3, .8))
for t, h in ((79.1, 1150), (79.83, 1560)):  # the two coins
    a = age(1.2); put(sum(np.sin(2 * np.pi * h * m * a) * np.exp(-a * (5 + 3 * m)) / m for m in (1, 2.76, 5.4)), t, .06 if h > 1200 else .04, .4 if h > 1200 else -.4)
put(thump(48, .9, 1.6, 5), 80.5, .28, -.2); put(band(.5, 200, 900) * np.exp(-age(.5) * 9), 80.5, .12, -.2)
fx('trailer-hit-chains-wood.m4a', 83.6, .13, .3, 1.4, fade=(.2, .3)); fx('paper-turns-several.m4a', 83.1, .16, 4, 5.4); put(thump(52, .7, 1, 6), 84.3, .34)
fx('paper-turn.m4a', 90.5, .22, .1, 1.0); put(thump(120, .3, 1, 14), 91.35, .30); fx('click-mechanical.m4a', 91.33, .22, 0, .4)
fx('whoosh-paper.m4a', 93.9, .16, .2, 2.4, fade=(.3, .8), rate=.7)

def clink(t, g, pan):
    a = age(.25); h = 2300 + 350 * rng.random(); put(sum(np.sin(2 * np.pi * h * m * a) * np.exp(-a * (22 + 9 * m)) / m for m in (1, 1.52, 2.7)), t, g, pan)
for i in range(15): clink(98.25 + i * .055, .045, -.35)
for i in range(8): clink(100.25 + i * .055, .045, .35)
for k in range(9): clink(100.98 + k * .15, .018 + .002 * k, 0)
clink(102.45, .07, 0); clink(102.6, .04, 0)
for n in range(5):
    fx('paper-turns-several.m4a', 104.25 + n * .98, .13, .8 * n, .8 * n + .6, -.2); fx('whoosh-paper.m4a', 104.75 + n * .98, .06, .3, 1.0)
for t in (134.15,):
    put(band(.9, 1500, 7000) * np.exp(-age(.9) * 4), t + .3, .09, -.4)
eng = sum(np.sin(2 * np.pi * np.cumsum(38 * k * line((0, 1.25), (131.6, 1.25), (134.5, .85), (END, .8))) / SR + k) / k for k in range(1, 8)) * line((0, 0), (131.6, .3), (133.5, 1), (134.6, .7), (135.6, .55), (135.75, 0), (END, 0))
fxs += eng[:, None] * [.045, .025]
fx('whoosh-paper.m4a', 140.4, .22, .2, 3.4, fade=(.4, 1.2), rate=.8); fx('paper-turns-several.m4a', 140.6, .16, 1, 4.5, .2, (.5, 1.6))
for k in range(7):  # the small ones
    a = age(.13); h = 1500 + 300 * (k % 2); put(np.sin(2 * np.pi * (h * a + 1700 * a * a)) * np.hanning(len(a)), 145.9 + k * .27 + .05 * (k % 3), .035, .2 + .2 * (k % 2)); 
for t in (72.3, 72.8, 75.4, 75.8):
    a = age(.12); put(np.sin(2 * np.pi * (1600 * a + 1700 * a * a)) * np.hanning(len(a)), t, .022, .6)

# ---- music: strings and a harmonium in Megh, the raag of rain, opening into major when he is free
M = {'n': 116.5, 'S': 130.8, 'R': 146.8, 'M': 174.6, 'P': 196.0, 'N': 233.1, 's': 261.6, 'r': 293.7, 'm': 349.2, 'p': 392.0, 'G': 329.6, 'D': 220.0, 'd': 440.0, 'x': 523.3}
def notes(t0, step, seq, g=.10, low=.5, pan=.12):
    for i, n in enumerate(seq):
        if n != '.':
            put(pluck(M[n]), t0 + i * step, g, pan * (-1) ** i, music); put(pluck(M[n] / 2), t0 + i * step, g * low, 0, music)
notes(.4, .75, 'S.RM.RS'); notes(5.0, .75, 'P.MR.')
notes(9.2, .325, 'SMRPNPsNrs', .085)
notes(12.6, .55, 'P.MRS.nS', .08); notes(17.0, .52, 'S.n.S.R.', .10, .8); notes(21.2, .7, 'M..R', .08)
for h in (261.6, 329.6, 392.0): put(reed(h, 2.0, 1.3, .3), 24.25, .06, 0, music)
put(pluck(M['n'] / 2, 3), 28.3, .16, 0, music); put(pluck(M['S'] / 2, 3.5), 32.6, .16, 0, music); put(pluck(M['P'], 3), 36.9, .10, .1, music)
for h, t0, g in ((130.8, 39.5, .10), (196.0, 39.8, .09), (261.6, 40.5, .09), (329.6, 41.6, .09), (392.0, 42.4, .08), (523.3, 43.6, .05)):
    put(reed(h, 47.0 - t0, 1.2, .12), t0, g, rng.uniform(-.3, .3), music)
notes(39.5, .245, 'SGPsGPsrGspxsGpsGpx.s', .11, .4)
for h, n in ((130.8, .05), (196.0, .035)): put(reed(h, 7.3, 2.5), 51.9, n, 0, music)
notes(52.0, .62, 'S.R.M...P.M.R...', .075); notes(62.2, .62, 'S.S.P.P.M..M..R', .07)
for h in (65.4, 98.0): put(reed(h, 13, 3), 58.0, .05, 0, music)
for h in (261.6, 329.6, 392.0): put(reed(h, 5.0, 1.4, .3), 71.7, .030, .4, music)
notes(72.0, .5, 's.p.G.p.xs', .06)
notes(77.0, .8, 'n.', .10, 1); notes(82.4, .62, 'S.n.S.R.S.n', .075); put(reed(65.4, 11, 2), 82.4, .06, 0, music); notes(89.5, .62, 'S.RnS.', .08)
notes(93.6, .326, 'sGpGpGrMdMdMsGpGpGNrprprsGpGpG', .062, .3); notes(103.4, .326, 'sGpGpGrMdMdMsGpGpGs', .058, .3)
put(pluck(M['S'], 3), 109.15, .11, 0, music); put(pluck(M['P'], 2.5), 110.8, .07, .1, music)
for t, n in ((112.95, 'S'), (116.15, 'n'), (118.95, 'R')): put(pluck(M[n], 3.2), t, .13, 0, music); put(reed(M[n] / 2, 3.0, .8, .8), t, .06, 0, music)
notes(120.3, .8, 'M.', .07)
put(reed(130.8, 8.5, 3), 123.5, .035, 0, music); notes(126.0, .8, 'S.P', .06)
notes(131.65, .42, 'sGp.sGpx', .07, .3); notes(135.8, .9, 'S.n.', .10, .9)
for h, t0, g in ((130.8, 140.2, .07), (196.0, 140.8, .06), (261.6, 142.0, .07), (329.6, 143.2, .08), (392.0, 144.4, .06), (523.3, 145.6, .035)):
    put(reed(h, END - t0, 1.8, 2.2), t0, g, rng.uniform(-.3, .3), music)
notes(143.2, .40, 'SGPsG.psrG.xps', .085, .4); put(pluck(M['s'], 3.5), 148.9, .11, 0, music); put(pluck(M['x'], 3.5), 149.0, .06, .1, music)

# ---- mix: everything steps back when the narrator speaks
ir = rng.standard_normal((int(1.5 * SR), 2)) * np.exp(-age(1.5) * 4.0)[:, None]
size = 2 ** int(np.ceil(np.log2(N + len(ir))))
echo = np.fft.irfft(np.fft.rfft(music + .5 * fxs, size, axis=0) * np.fft.rfft(ir, size, axis=0), size, axis=0)[:N]
music += echo / np.abs(echo).max() * np.abs(music).max() * .22
hop = SR // 100
lvl = np.array([np.abs(voice[i:i + hop]).max() for i in range(0, N, hop)]) > .25
duck, v = np.empty(len(lvl)), 0.0
for i in range(len(lvl)):  # looks 80 ms ahead, holds, lets go slowly
    on = lvl[max(0, i - 22):i + 8].any(); v += ((1.0 if on else 0.0) - v) * (.22 if on else .035); duck[i] = v
duck = np.interp(np.arange(N), np.arange(len(lvl)) * hop, duck)[:, None]
out = voice * .13 + room * (1 - .45 * duck) + fxs * (1 - .50 * duck) + music * (1 - .62 * duck)
out *= line((0, 0), (.05, 1), (END - 1.2, 1), (END, 0))[:, None]
out = np.tanh(out * 1.15) * .85
if len(sys.argv) > 3:  # how far the narrator stands above everything else, per phrase
    back = room * (1 - .45 * duck) + fxs * (1 - .50 * duck) + music * (1 - .62 * duck)
    db = lambda x: 10 * np.log10((x ** 2).mean() + 1e-12)
    print(*[f'{t}:{db(voice[int(t * SR):int((t + b - a) * SR)] * .13) - db(back[int(t * SR):int((t + b - a) * SR)]):.0f}' for t, _, a, b in PHRASES])
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype('<i2').tobytes())
