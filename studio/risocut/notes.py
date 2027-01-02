"""notes.py: makes the two instruments the films play tunes on, as about/sfx/note.m4a (a music box) and whistle.m4a. Both sound a C (523 Hz).

A film plays them by speed: ['note', when, how loud, pan, 2 ** (steps / 12)]. Needs ffmpeg and numpy.
"""
import subprocess
from pathlib import Path

import numpy as np

SR, OUT = 48000, Path(__file__).resolve().parent.parent / 'about/sfx'


def save(name, x):
    x = np.stack([x, np.roll(x, 9)], 1) / np.abs(x).max() * .7
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-i', '-', '-c:a', 'aac', '-b:a', '160k', str(OUT / f'{name}.m4a')], input=x.astype('<f4').tobytes(), check=True)


t = np.arange(int(2.2 * SR)) / SR
C = 523.25
box = sum(a * np.sin(2 * np.pi * C * f * t) * np.exp(-t * d) for f, a, d in ((1, 1, 2.6), (2.001, .34, 4.2), (3.01, .12, 7), (5.42, .16, 16), (8.1, .06, 30)))
save('note', box * np.minimum(1, t / .002) * np.minimum(1, (2.2 - t) / .2))

t = np.arange(int(.9 * SR)) / SR
bend = 1 - .035 * np.exp(-t / .03) + .006 * np.sin(2 * np.pi * 5.6 * t) * np.clip((t - .15) / .2, 0, 1)
tone = np.sin(2 * np.pi * np.cumsum(C * 2 * bend) / SR)
air = np.random.default_rng(3).standard_normal(len(t)); F = np.fft.rfft(air); f = np.fft.rfftfreq(len(t), 1 / SR)
air = np.fft.irfft(F * np.exp(-((f - 2 * C) / 260) ** 2), len(t)); air /= np.abs(air).max()
save('whistle', (tone + .22 * air) * np.clip(t / .035, 0, 1) * np.clip((.9 - t) / .18, 0, 1))
