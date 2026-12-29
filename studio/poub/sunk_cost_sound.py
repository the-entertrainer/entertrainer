"""The soundtrack for sunk_cost.py, made from scratch and timed to its keys. python3 sunk_cost_sound.py OUT.wav"""
import sys
import wave

import numpy as np

from sunk_cost import CUTS, END, T_FLY, T_LOOK, T_SNAP, T_TITLE, T_TRUCK

SR = 48000
N = int(END * SR)
mix, dry = np.zeros((N, 2)), np.zeros((N, 2))
rng = np.random.default_rng(8)
T = np.arange(N) / SR


def put(x, t, gain=1.0, pan=0.0, bus=mix):
    i = int(t * SR)
    x = x[:max(0, N - i)] * gain
    bus[i:i + len(x), 0] += x * np.sqrt((1 - pan) / 2)
    bus[i:i + len(x), 1] += x * np.sqrt((1 + pan) / 2)


def band(sec, lo, hi):
    n = int(sec * SR)
    F = np.fft.rfft(rng.standard_normal(n))
    q = np.fft.rfftfreq(n, 1 / SR)
    F *= np.exp(-np.maximum(0, lo - q) / (lo * .25)) * np.exp(-np.maximum(0, q - hi) / (hi * .25))
    x = np.fft.irfft(F, n)
    return x / np.abs(x).max()


line = lambda *p: np.interp(T, *zip(*p))
age = lambda sec: np.arange(int(sec * SR)) / SR


def pluck(hz, sec=1.6, bright=.45):
    t = age(sec)
    return sum(np.sin(2 * np.pi * hz * k * t * (1 + .0002 * k * k)) * np.exp(-t * (2.2 + 1.9 * k)) * bright ** (k - 1) for k in range(1, 9)) * np.minimum(1, t / .003)


def thump(hz, sec=.35, drop=1.4, decay=11):
    t = age(sec)
    return np.sin(2 * np.pi * hz * (t + drop * (1 - np.exp(-t * 30)) / 30)) * np.exp(-t * decay)


def reed(hz, sec, swell=1.2):
    """A harmonium: two reeds, slightly apart."""
    t = age(sec)
    x = sum(np.sin(2 * np.pi * hz * d * k * t + k) / k ** 1.25 for k in range(1, 10) for d in (1, 1.0035))
    return x * np.minimum(1, t / swell) * np.minimum(1, (sec - t) / 1.2) / 5


# rain, in two layers, with single drops on the tin roof; it hushes for the thought and ends above the cloud
wet = line((0, .9), (T_LOOK, 1), (T_LOOK + .9, .22), (T_FLY, .22), (T_SNAP, .9), (24.9, .8), (26.0, 0), (END, 0))
for ch in range(2):
    mix[:, ch] += (band(END, 900, 7500) * .085 + band(END, 180, 700) * .06) * wet
for t in rng.uniform(0, 25.5, 210):
    put(band(.03, 1600, 6000) * np.exp(-age(.03) * 190), t, .10 * wet[int(t * SR)] * rng.uniform(.4, 1), rng.uniform(-.8, .8))
for t, g in ((3.7, .5), (10.4, .6), (17.9, .45)):  # far thunder
    put(band(2.8, 35, 110) * np.minimum(1, age(2.8) / .25) * np.exp(-age(2.8) * 1.3), t, g, rng.uniform(-.4, .4))

# the meter: a tick, a whirr, one more receipt. It speeds up with the time-lapse
t = .02
while t < T_FLY + .3:
    quick = CUTS[0] < t < CUTS[1]
    g = .35 if t > T_LOOK else .8
    put(band(.05, 1500, 5200) * np.exp(-age(.05) * 90) + thump(420, .05, .4, 60), t, .34 * g, -.35)
    m = .20 if quick else .42
    put(band(m, 2400, 6500) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 38 * age(m)))) * np.hanning(int(m * SR)), t + .06, .11 * g, -.35)
    t = (np.floor(t * (2.2 if quick else 1) + 1.001)) / (2.2 if quick else 1)

# a slow, slightly foolish tune in raag Megh, the raag of rain
MEGH = {'n': 116.5, 'S': 130.8, 'R': 146.8, 'M': 174.6, 'P': 196.0, 'N': 233.1, 's': 261.6, 'r': 293.7}
for t, n in ((1.0, 'S'), (1.7, 'R'), (2.4, 'M'), (3.8, 'R'), (4.5, 'S'), (11.0, 'n'), (11.6, 'S'), (12.2, 'n'), (12.8, 'S'), (13.4, 'R')):
    put(pluck(MEGH[n]), t, .42, .15); put(pluck(MEGH[n] / 2), t, .22, -.1)
for k in range(19):  # the minutes run
    n = 'SMRPMNPs'[k % 8]
    put(pluck(MEGH[n], .8, .35), 5.7 + k * .245, .20 + .006 * k, -.2 + .4 * (k % 2))
for k in range(16):  # Chintu's quick feet, and his whistling
    put(band(.05, 300, 1300) * np.exp(-age(.05) * 80), 5.9 + k * .2856, .16 * np.hanning(18)[k + 1], -.7 + k * .09)
for t, f0, f1 in ((6.5, 1050, 1170), (6.95, 1170, 1400), (7.5, 1400, 1310), (8.0, 1050, 1050), (8.5, 1170, 1570), (9.05, 1400, 1170)):
    a = age(.36); f = np.interp(a, (0, .12, .36), (f0, f1, f1)) * (1 + .006 * np.sin(2 * np.pi * 6 * a))
    put(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.hanning(len(a)), t, .085, -.5 + (t - 6.5) * .4)
for k in range(7):  # the snail
    a = age(.22); put(np.sin(2 * np.pi * (150 + 90 * np.sin(np.pi * a / .22)) * a) * np.hanning(len(a)), 10.8 + k * .52, .10, -.6 + k * .2)

# headlights: hope, then the wrong vehicle
put(reed(261.6, 1.9, 1.4) + reed(329.6, 1.9, 1.5), 14.6, .30)
near = np.exp(-((T - T_TRUCK) / .85) ** 2) + .25 * np.exp(-((T - T_TRUCK) / 1.9) ** 2)
fall = np.where(T < T_TRUCK, 1.06, .94)
rumble = sum(np.sin(2 * np.pi * np.cumsum(43 * k * fall) / SR + k) / k for k in range(1, 9)) * (1 + .4 * np.sin(2 * np.pi * 21 * T))
side = np.clip((T - T_TRUCK) / 1.4, -.9, .9)
eng = (rumble * .16 + band(END, 90, 900) * .5) * near
mix[:, 0] += eng * np.sqrt((1 - side) / 2); mix[:, 1] += eng * np.sqrt((1 + side) / 2)
a = age(.55); put(sum(np.sin(2 * np.pi * f * a) for f in (311, 392)) * np.minimum(1, a / .02) * np.minimum(1, (.55 - a) / .05), 15.45, .10, -.6)
put(band(1.3, 350, 5200) * np.minimum(1, age(1.3) / .03) * np.exp(-age(1.3) * 3.6), T_TRUCK + .12, 1.0)
for t in (17.7, 18.1, 18.35, 18.8, 19.7, 20.35, 21.2):  # he drips
    a = age(.12); put(np.sin(2 * np.pi * (760 * a + 3300 * a * a)) * np.exp(-a * 32), t, .20, rng.uniform(-.2, .3))

# the thought: one low note, then wings
put(pluck(MEGH['S'] / 2, 3.2, .5), 20.35, .50); put(pluck(MEGH['P'], 2.4, .4), 21.6, .36, .1)
for k in range(5):
    put(band(.2, 110, 900) * np.hanning(int(.2 * SR)), T_FLY + .02 + k * .15, .55 + .08 * k)
for t in (T_FLY + .3, T_FLY + .45, T_FLY + .58):  # paper pulled tight
    put(band(.13, 1800, 7000) * np.hanning(int(.13 * SR)) * (rng.random(int(.13 * SR)) > .5), t, .35, -.2)
put(band(.34, 700, 8500) * np.exp(-age(.34) * 9), T_SNAP, 1.1, -.1)
put(thump(95, .5, 1.5, 8), T_SNAP, 1.0)
t, k = T_SNAP + .2, 0
while t < END - .5:
    put(band(.26, 90, 620) * np.hanning(int(.26 * SR)), t, .42 if t < 27 else .20)
    t += 2 * np.pi / 19
for t in rng.uniform(T_SNAP + .3, T_SNAP + 1.4, 22):
    put(band(.05, 900, 5000) * np.exp(-age(.05) * 80), t, .10, rng.uniform(-.6, .3))
for hz, t0, g in ((130.8, 23.5, .6), (196.0, 23.9, .5), (261.6, 24.6, .5), (329.6, 25.6, .55), (392.0, 26.3, .45), (523.3, 27.2, .28)):
    put(reed(hz, END - t0, 1.5), t0, g, rng.uniform(-.3, .3))
for k, hz in enumerate((261.6, 329.6, 392.0, 440.0, 523.3, 659.3, 784.0)):
    put(pluck(hz, 2.2, .4), 25.7 + k * .245, .42, -.4 + k * .13)
for t, hz in ((T_TITLE + .35, 523.3), (28.4, 392.0), (29.0, 440.0), (29.6, 523.3)):
    put(pluck(hz, 2.4, .4), t, .42)

ir = rng.standard_normal((int(1.3 * SR), 2)) * np.exp(-age(1.3) * 4.6)[:, None]
size = 2 ** int(np.ceil(np.log2(N + len(ir))))
echo = np.fft.irfft(np.fft.rfft(mix, size, axis=0) * np.fft.rfft(ir, size, axis=0), size, axis=0)[:N]
mix += echo / np.abs(echo).max() * np.abs(mix).max() * .20
mix *= line((0, 0), (.02, 1), (END - .8, 1), (END, 0))[:, None]
mix = np.tanh(mix / np.abs(mix).max() * 2.0) * .85
with wave.open(sys.argv[1], 'wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((mix * 32767).astype('<i2').tobytes())
