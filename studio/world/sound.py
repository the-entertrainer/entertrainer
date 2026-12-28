"""The soundtrack, made from scratch and timed to the frames in spotlight.py. python3 sound.py OUT.wav"""
import sys
import wave

import numpy as np

SR, FPS = 48000, 24
N = int(768 / FPS * SR)
mix = np.zeros((N, 2))
rng = np.random.default_rng(3)
at = lambda f: int(f / FPS * SR)


def put(x, f, gain=1.0, pan=0.0):
    i = at(f)
    x = x[:max(0, N - i)] * gain
    mix[i:i + len(x), 0] += x * np.sqrt((1 - pan) / 2)
    mix[i:i + len(x), 1] += x * np.sqrt((1 + pan) / 2)


def band(n, lo, hi):
    """Noise between two frequencies."""
    F = np.fft.rfft(rng.standard_normal(n))
    q = np.fft.rfftfreq(n, 1 / SR)
    F *= np.exp(-np.maximum(0, lo - q) / (lo * .25)) * np.exp(-np.maximum(0, q - hi) / (hi * .25))
    x = np.fft.irfft(F, n)
    return x / np.abs(x).max()


def ramp(points):
    f, v = zip(*points)
    return np.interp(np.arange(N) / SR * FPS, f, v)


def pluck(hz, sec=.9, bright=.5):
    """A plucked string."""
    t = np.arange(int(sec * SR)) / SR
    return sum(np.sin(2 * np.pi * hz * k * t * (1 + .0002 * k * k)) * np.exp(-t * (4 + 2.6 * k)) * bright ** (k - 1) for k in range(1, 9)) * np.minimum(1, t / .002)


def thump(hz=90, sec=.35, drop=1.6, decay=11):
    t = np.arange(int(sec * SR)) / SR
    return np.sin(2 * np.pi * hz * (t + drop * (1 - np.exp(-t * 30)) / 30)) * np.exp(-t * decay)


def clunk(pitch=1.0):
    """A theatre light switched on."""
    x = band(int(.25 * SR), 700 * pitch, 3600 * pitch) * np.exp(-np.arange(int(.25 * SR)) / SR * 55)
    y = thump(150 * pitch, .25, 1, 22)
    return x * .7 + y


def plip():
    t = np.arange(int(.16 * SR)) / SR
    return np.sin(2 * np.pi * (520 * t + 3600 * t * t)) * np.exp(-t * 26) * np.minimum(1, t / .003)


# the party: a room of voices that never quite make words
syllables = np.arange(0, N + SR // 5, SR // 5)
voices = sum(band(N, lo, hi) * np.clip(np.interp(np.arange(N), syllables, rng.random(len(syllables))), .15, 1) for lo, hi in ((220, 420), (420, 800), (800, 1500), (1500, 2600)))
room = ramp([(0, 1), (51, 1), (52, 0), (640, 0), (672, 1), (767, 1)])
mix += (voices * room * .10)[:, None]

# the wedding band: plucked strings over a dhol, in raag Yaman
YAMAN = [261.6, 293.7, 329.6, 370.0, 392.0, 440.0, 493.9, 523.3, 587.3, 659.3]
TUNE = [4, 5, 6, 7, 6, 5, 4, 2, 3, 4, 5, 3, 2, 1, 0, 2]


def band_plays(f0, f1, gain):
    step, k, f = 6, 0, f0
    while f < f1:
        if k % 8 in (0, 3, 6):
            put(thump(78), f, gain * .9)
        if k % 2:
            put(band(int(.07 * SR), 1800, 5200) * np.exp(-np.linspace(0, 6, int(.07 * SR))), f, gain * .16, .3)
        if k % 4 in (2,):
            put(thump(210, .16, .6, 24), f, gain * .5, .2)
        put(pluck(YAMAN[TUNE[k % 16]]), f, gain * .34, -.25)
        if k % 4 == 0:
            put(pluck(YAMAN[TUNE[k % 16]] / 2, 1.2), f, gain * .30, .15)
        k, f = k + 1, f + step


band_plays(0, 51, .55)
band_plays(661, 767, .75)

put(plip(), 52, .9)                      # the drop, and everything stops
put(clunk(), 78, 1.5)                    # the beam
put(clunk(1.3), 82, .6)
hum = np.sin(2 * np.pi * 100 * np.arange(N) / SR) + .5 * np.sin(2 * np.pi * 200 * np.arange(N) / SR) + .25 * np.sin(2 * np.pi * 300 * np.arange(N) / SR)
mix += (hum * ramp([(0, 0), (78, 0), (80, .05), (345, .05), (362, .008), (606, .012), (616, 0), (767, 0)]))[:, None]
for f in (92, 110, 127, 143):            # his heart
    put(thump(58, .3, 1, 13), f, .8)
    put(thump(52, .3, 1, 13), f + 5, .55)
SNEAK = [130.8, 155.6, 196.0, 185.0, 174.6, 185.0, 196.0, 233.1, 220.0]
for k, f in enumerate(range(164, 292, 16)):  # one note a footstep
    put(pluck(SNEAK[k % 9], .5, .35), f, .75, -.3 + .08 * k)
    put(pluck(SNEAK[k % 9] * 2, .3, .3), f + 8, .22, -.3 + .08 * k)
    put(band(int(.05 * SR), 300, 900) * np.exp(-np.linspace(0, 7, int(.05 * SR))), f, .25)
for f, g in ((291, .5), (298, .3), (324, .4), (331, .25)):  # the palm
    m = int(.28 * SR)
    put(band(m, 2500, 8000) * np.hanning(m) * (.6 + .4 * np.sin(np.arange(m) / SR * 2 * np.pi * 22)), f, g, .25)

for f, p, pan in ((384, 1.5, -.5), (392, 1.65, 0), (400, 1.8, .3), (406, 1.4, -.2), (510, 1.6, .2), (548, 1.5, 0), (552, 1.7, .4), (556, 1.3, -.5)):
    put(clunk(p), f, .55, pan)           # everyone else's
for k in range(12):
    put(clunk(1.8 + .06 * k), 553 + 1.7 * k, .22, rng.uniform(-.7, .7))
for f0, notes in ((432, (4, 3, 2, 4)), (472, (5, 4, 3, 5)), (510, (6, 5, 4, 6))):  # a small tune for each small disaster
    for k, n in enumerate(notes):
        put(pluck(YAMAN[n], .7, .35), f0 + 8 * k, .5, (-.2, 0, .2)[(f0 - 432) // 39])
        put(pluck(YAMAN[n] / 2, .5, .3), f0 + 8 * k + 4, .22)
for f in (444, 456):                     # a hand smoothing silk
    m = int(.2 * SR)
    put(band(m, 1500, 6000) * np.hanning(m), f, .16, -.2)
for f in (515, 524, 533):                # paper that will not come off
    m = int(.16 * SR)
    put(band(m, 3000, 9000) * np.hanning(m) * (rng.random(m) > .4), f, .30, .2)
for k, f in enumerate((584, 590, 594, 598, 604, 608, 614)):  # lights out, each a note higher
    put(clunk(2.0), f, .20)
    put(pluck(YAMAN[[0, 2, 4, 6, 7, 8, 9][k]], 1.8, .4), f, .55, -.4 + .13 * k)
for hz in (130.8, 196.0, 261.6, 329.6, 493.9):
    put(pluck(hz, 2.6, .4), 626, .38)
put(plip(), 728, .9)                     # the second drop. The band plays on

# a little room
ir = rng.standard_normal((int(.9 * SR), 2)) * np.exp(-np.arange(int(.9 * SR)) / SR * 7)[:, None]
size = 2 ** int(np.ceil(np.log2(N + len(ir))))
wet = np.fft.irfft(np.fft.rfft(mix, size, axis=0) * np.fft.rfft(ir, size, axis=0), size, axis=0)[:N]
gate = ramp([(0, 1), (52, 1), (56, .25), (90, .8), (767, .8)])[:, None]
mix = mix + wet / np.abs(wet).max() * np.abs(mix).max() * .16 * gate
mix *= ramp([(0, 0), (1, 1), (752, 1), (767, 0)])[:, None]
mix = np.tanh(mix / np.abs(mix).max() * 2.0) * .85
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
