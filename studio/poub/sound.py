"""The sound kit for the explainers after the first one: recorded effects, plucked strings, a harmonium, and the mix.
Set SFX to a folder with the effects a film names. A film's own sound is FILM_sound.py."""
import os
import subprocess
import sys
import wave

import numpy as np

SR, HERE = 48000, os.path.dirname(os.path.abspath(__file__))
SFX = os.environ['SFX']
NOTE = dict(zip('S r R g G m M P d D n N'.split(), (2 ** (k / 12) for k in range(12))))
age = lambda sec: np.arange(round(sec * SR)) / SR


def load(path, *af):
    d = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', path, *(('-af', ','.join(af)) if af else ()), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(d, np.float32).reshape(-1, 2).astype(float)


def pluck(hz, sec=2.0, bright=.42):
    t = age(sec)
    return sum(np.sin(2 * np.pi * hz * k * t * (1 + .0002 * k * k)) * np.exp(-t * (1.7 + 1.7 * k)) * bright ** (k - 1) for k in range(1, 9)) * np.minimum(1, t / .003)


def reed(hz, sec, swell=1.2, out=1.4):
    t = age(sec)
    x = sum(np.sin(2 * np.pi * hz * d * k * t + k) / k ** 1.35 for k in range(1, 9) for d in (1, 1.003))
    return x * np.minimum(1, t / swell) * np.minimum(1, (sec - t) / out) / 5


def thump(hz, sec=.5, drop=1.4, decay=9):
    t = age(sec); return np.sin(2 * np.pi * hz * (t + drop * (1 - np.exp(-t * 30)) / 30)) * np.exp(-t * decay)


def bell(hz, sec=1.2, decay=5):
    t = age(sec); return sum(np.sin(2 * np.pi * hz * m * t) * np.exp(-t * (decay + 3 * m)) / m for m in (1, 2.76, 5.4))


def wood(hz, sec=.18):
    """A knock on wood."""
    t = age(sec); return (np.sin(2 * np.pi * hz * t) + .5 * np.sin(2 * np.pi * hz * 2.4 * t)) * np.exp(-t * 42)


def drop(hz=900, sec=.09):
    """One drop of water."""
    t = age(sec); return np.sin(2 * np.pi * (hz * t + hz * 4 * t * t)) * np.exp(-t * 45)


def chirp(lo, up, sec=.12):
    t = age(sec); return np.sin(2 * np.pi * (lo * t + up * t * t)) * np.hanning(len(t))


class Mix:
    def __init__(self, film, lang, tonic=130.8, seed=8):
        self.film, self.lang, self.end, self.tonic = film, lang, film.end, tonic
        self.n = int(self.end * SR)
        self.rng = np.random.default_rng(seed)
        self.T = np.arange(self.n) / SR
        self.room, self.fxs, self.music, self.voice = (np.zeros((self.n, 2)) for _ in range(4))
        self._sfx = {}

    def line(self, *p):
        return np.interp(self.T, *zip(*sorted(p)))

    def band(self, sec, lo, hi):
        n = round(sec * SR); F = np.fft.rfft(self.rng.standard_normal(n)); q = np.fft.rfftfreq(n, 1 / SR)
        F *= np.exp(-np.maximum(0, lo - q) / (lo * .25)) * np.exp(-np.maximum(0, q - hi) / (hi * .25))
        x = np.fft.irfft(F, n); return x / np.abs(x).max()

    def put(self, x, t, gain=1.0, pan=0.0, bus=None):
        bus = self.fxs if bus is None else bus
        if x.ndim == 1:
            x = np.stack([x, x], 1)
        if t < 0:
            x, t = x[int(-t * SR):], 0
        i = int(t * SR)
        x = x[:max(0, self.n - i)] * gain * np.sqrt([1 - pan, 1 + pan])
        bus[i:i + len(x)] += x

    def fx(self, name, t, gain, a=0.0, b=None, pan=0.0, fade=(.01, .15), rate=1.0):
        """A recorded sound, levelled so that gain is its peak."""
        if name not in self._sfx:
            self._sfx[name] = load(f'{SFX}/{name}')
        x = self._sfx[name][int(a * SR):int(b * SR) if b else None].copy()
        if rate != 1:
            k = np.arange(0, len(x) - 1, rate); x = np.stack([np.interp(k, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
        n = len(x); f, g = (min(n // 2, int(v * SR)) for v in fade)
        x[:f] *= np.linspace(0, 1, f)[:, None]; x[n - g:] *= np.linspace(1, 0, g)[:, None]
        self.put(x / (np.abs(x).max() + 1e-9), t, gain, pan)

    def bed(self, name, env, gain):
        x = load(f'{SFX}/{name}'); x /= np.sqrt((x ** 2).mean()) + 1e-9
        o = SR * 2; ramp = np.sqrt(np.linspace(0, 1, o))[:, None]
        out = np.zeros((self.n + len(x), 2)); i = 0
        while i < self.n:  # loops with a crossfade
            y = x.copy(); y[:o] *= ramp; y[-o:] *= ramp[::-1]; out[i:i + len(y)] += y; i += len(y) - o
        self.room += out[:self.n] * env[:, None] * gain

    def hz(self, n):
        """S r R g G m M P d D n N; a comma lowers a note by an octave and an apostrophe raises it."""
        return self.tonic * NOTE[n[0]] * 2.0 ** (n.count("'") - n.count(','))

    def tune(self, t, step, notes, g=.08, low=.5, pan=.12, until=1e9):
        """Plucked notes, one a step; a dot rests."""
        for i, n in enumerate(notes.split()):
            if n != '.' and t + i * step < until:
                self.put(pluck(self.hz(n)), t + i * step, g, pan * (-1) ** i, self.music)
                self.put(pluck(self.hz(n) / 2), t + i * step, g * low, 0, self.music)

    def hold(self, a, b, notes, g=.05, swell=1.4, out=1.2):
        for n in notes.split():
            self.put(reed(self.hz(n), max(.6, b - a), min(swell, (b - a) / 3), min(out, (b - a) / 3)), a, g / (1 + .25 * n.count("'")), self.rng.uniform(-.3, .3), self.music)

    def score(self, name, t, until, gain=.05, a=0.0, fade=(.8, 2.0), low=0.0):
        """A piece from music/, from its second `a`, between two moments of the film. gain is its average level."""
        p = f'{HERE}/music/{self.film.name}_{name}.m4a'
        x = load(p, *(['highpass=f=%g' % low] if low else []))
        x /= np.sqrt((x ** 2).mean()) + 1e-9
        x = x[int(a * SR):int((a + until - t) * SR)].copy()
        n = len(x); f, g = (min(n // 2, int(v * SR)) for v in fade)
        x[:f] *= np.sqrt(np.linspace(0, 1, f))[:, None]; x[n - g:] *= np.linspace(1, 0, g)[:, None] ** 1.5
        self.put(x, t, gain, 0, self.music)

    # small things that more than one film needs

    def swish(self, t, sec=.3, lo=300, hi=2400, gain=.05, pan=0.0):
        self.put(self.band(sec, lo, hi) * np.hanning(round(sec * SR)), t, gain, pan)

    def click(self, t, gain=.12, pan=0.0):
        self.fx('click-mechanical.m4a', t, gain, .0, .16, pan, fade=(.001, .06))

    def steps(self, a, b, every=.34, gain=.03, pan=(0, 0), hz=150):
        for i, t in enumerate(np.arange(a, b, every)):
            self.put(thump(hz * self.rng.uniform(.9, 1.1), .09, .6, 60) + .5 * self.band(.09, 600, 2600) * np.exp(-age(.09) * 60), t, gain, pan[0] + (pan[1] - pan[0]) * (t - a) / max(.1, b - a))

    def flutter(self, a, b, gain=.03, rate=22, pan=0.0, lo=500, hi=3200):
        """Paper wings."""
        n = round((b - a) * SR); t = np.arange(n) / SR
        self.put(self.band(b - a, lo, hi) * np.abs(np.sin(np.pi * rate * t * (1 + .05 * np.sin(t * 5)))) ** 4 * np.minimum(1, np.minimum(t / .08, (b - a - t) / .12)), a, gain, pan)

    def coo(self, t, gain=.04, pan=0.0, hz=300):
        x = np.concatenate([np.sin(2 * np.pi * np.cumsum(hz * k * (1 + .05 * np.sin(2 * np.pi * 26 * age(d)))) / SR) * np.hanning(round(d * SR)) for k, d in ((1, .16), (1.12, .34), (.98, .22))])
        self.put(x, t, gain, pan)

    def finish(self, path, report=False):
        rng, n = self.rng, self.n
        take = load(f'{HERE}/voice/{self.film.name}_{self.lang}.m4a', 'highpass=f=70', 'equalizer=f=250:t=q:w=1:g=-1.5', 'equalizer=f=3600:t=q:w=1.2:g=1.5', 'acompressor=threshold=-22dB:ratio=2.5:attack=8:release=140:makeup=1')
        said = self.film.voice(self.lang)
        for t, a, b in said:
            y = take[max(0, int((a - .08) * SR)):int((b + .10) * SR)].copy()
            k = int(.04 * SR); y[:k] *= np.linspace(0, 1, k)[:, None]; y[-k:] *= np.linspace(1, 0, k)[:, None]
            self.put(y, t - .08, 1, 0, self.voice)
        voice = self.voice / np.sqrt((self.voice[np.abs(self.voice[:, 0]) > .01] ** 2).mean())
        ir = rng.standard_normal((int(1.5 * SR), 2)) * np.exp(-age(1.5) * 4.0)[:, None]
        size = 2 ** int(np.ceil(np.log2(n + len(ir))))
        echo = np.fft.irfft(np.fft.rfft(self.music + .5 * self.fxs, size, axis=0) * np.fft.rfft(ir, size, axis=0), size, axis=0)[:n]
        music = self.music + echo / np.abs(echo).max() * np.abs(self.music).max() * .22
        hop = SR // 100
        lvl = np.array([np.abs(voice[i:i + hop]).max() for i in range(0, n, hop)]) > .25
        duck, v = np.empty(len(lvl)), 0.0
        for i in range(len(lvl)):  # everything steps back when the narrator speaks: looks 80 ms ahead, holds, lets go slowly
            on = lvl[max(0, i - 22):i + 8].any(); v += ((1.0 if on else 0.0) - v) * (.22 if on else .035); duck[i] = v
        duck = np.interp(np.arange(n), np.arange(len(lvl)) * hop, duck)[:, None]
        back = self.room * (1 - .45 * duck) + self.fxs * (1 - .50 * duck) + music * (1 - .62 * duck)
        out = voice * .13 + back
        out *= self.line((0, 0), (.05, 1), (self.end - 1.2, 1), (self.end, 0))[:, None]
        out = np.tanh(out * 1.15) * .85
        if report:  # how far the narrator stands above everything else, line by line
            db = lambda x: 10 * np.log10((x ** 2).mean() + 1e-12)
            print(*[f'{t:.0f}:{db(voice[int(t * SR):int((t + b - a) * SR)] * .13) - db(back[int(t * SR):int((t + b - a) * SR)]):.0f}' for t, a, b in said])
        with wave.open(path, 'wb') as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype('<i2').tobytes())
