"""The sound of a risocut film: python3 sound.py WORK FILM LANG, after render.mjs has drawn it.

The narrator is the same recording, said at the same moment and treated the same way as it has always been. The music is the music each film has
always had (poub/music). The effects are the recordings in about/sfx, at the moments the film itself lists. Writes the finished shot, WORK/FILM-LANG.mp4,
and its captions, for studio/stitch.
"""
import json
import re
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

from times import LINES, VOICE, first, times

work, film, lang = Path(sys.argv[1]), sys.argv[2], sys.argv[3]
HERE, SR, OUT = Path(__file__).resolve().parent, 48000, work / f'{film}-{lang}'
clock = times(film, lang); END, N = clock['end'], round(clock['end'] * SR)
at = lambda n, more=0.: clock['lines'][n][0] + more
past = lambda n, more=0.: clock['lines'][n][1] + more
ramp = lambda a, b, n: np.linspace(a, b, n)[:, None]
voice, fx, music = (np.zeros((N, 2)) for _ in range(3))

# Each film's pieces of music: which one, from, to, how loud, from what second of it, and how long it takes to come and go.
# Films eight to sixteen borrow the series' own pieces, picked by mood.
BORROWED = {
    'elephant_game': 'dunning_kruger_open', 'elephant_main': 'spotlight_main', 'holes_main': 'feathers_main', 'holes_end': 'bamboo_end',
    'reel_open': 'feathers_open', 'reel_main': 'zeigarnik_main', 'reel_end': 'zeigarnik_end', 'lost_main': 'dunning_kruger_main', 'lost_end': 'dunning_kruger_end',
    'tents_main': 'song_main', 'tents_end': 'spotlight_end', 'scooters_main': 'spotlight_main', 'scooters_end': 'feathers_end',
    'stamps_main': 'dunning_kruger_main', 'stamps_end': 'bamboo_main', 'web_main': 'zeigarnik_main', 'web_end': 'bamboo_end', 'roti_main': 'song_main', 'roti_end': 'feathers_end',
}
SCORE = {
    'braincurd': lambda: [('braincurd', 0, END, .11, 0, .02, .02)],
    'lost': lambda: [('lost_main', 0, past('same', .9), .044, 0, .6, .6), ('lost_main', at('title', -.1), past('ask', .5), .044, 34, .8, 1.5), ('lost_end', at('breath', -.3), END, .056, 0, 1.4, 1.2)],
    'tents': lambda: [('tents_main', 0, past('tents', .9), .044, 0, .6, .6), ('tents_main', at('title', -.1), past('unfold', .5), .044, 34, .8, 1.5), ('tents_end', at('friend', -.3), END, .056, 0, 1.4, 1.2)],
    'scooters': lambda: [('scooters_main', 0, past('changed', .9), .044, 0, .6, .6), ('scooters_main', at('title', -.1), past('choose', .5), .044, 34, .8, 1.5), ('scooters_end', at('kind', -.3), END, .056, 0, 1.4, 1.2)],
    'stamps': lambda: [('stamps_main', 0, past('gift', .9), .044, 0, .6, .6), ('stamps_main', at('title', -.1), past('ask', .5), .044, 34, .8, 1.5), ('stamps_end', at('use', -.3), END, .056, 0, 1.4, 1.2)],
    'web': lambda: [('web_main', 0, past('hole', .9), .044, 0, .6, .6), ('web_main', at('title', -.1), past('enough', .5), .044, 34, .8, 1.5), ('web_end', at('stop', -.3), END, .056, 0, 1.4, 1.2)],
    'roti': lambda: [('roti_main', 0, past('measure', .9), .044, 0, .6, .6), ('roti_main', at('title', -.1), past('year', .5), .044, 34, .8, 1.5), ('roti_end', at('tear', -.3), END, .056, 0, 1.4, 1.2)],
    'song': lambda: [('song_main', at('title', -.1), past('three', .9), .044, 0, .6, 1.2), ('song_main', at('curse', -.3), past('ask', .4), .044, 40, 1.4, 1.5)],
    'reel': lambda: [('reel_open', 0, past('queue', .5), .048, 0, .4, .6), ('reel_main', at('asks', -.2), past('fine', .9), .04, 0, .8, .6), ('reel_main', at('title', -.1), past('sack', .4), .042, 12, .6, 1.5), ('reel_end', at('last', -.3), END, .056, 0, 1.4, 1.2)],
    'holes': lambda: [('holes_main', 0, past('fewer', .9), .044, 2, .8, .6), ('holes_main', at('old', -.2), past('gone', .2), .034, 40, .8, .1), ('holes_main', at('map', -.2), past('ask', .5), .044, 46, 1, 1), ('holes_end', at('chest', -.3), END, .056, 0, 1.2, 1.2)],
    'elephant': lambda: [('elephant_game', 0, past('only', 15.6), .075, 0, .4, .08), ('elephant_main', at('title', -.1), past('up', .8), .044, 0, 1, 1), ('elephant_game', at('curtain', -.2), END, .06, 18, .6, 1.2)],
    'feathers': lambda: [('feathers_open', 0, past('quiet', .8), .046, 0, .6, 1.2), ('feathers_main', at('small', -.3), past('why', .1), .042, 0, 1, .05), ('feathers_main', at('study', -.2), past('no', .8), .042, 14, 1, 1.5), ('feathers_end', at('back', -.3), END, .056, 0, 1.6, 1.2)],
    'sunk_cost': lambda: [('sunk_cost', 0, END, None, 0, .02, .5)],
    'spotlight': lambda: [('spotlight_open', 0, past('foot', .72), .050, 0, .3, .25), ('spotlight_main', at('above', -.6), at('glare', .3), .046, 0, 1, .6), ('spotlight_main', at('shirt', -.2), at('yours', .2), .044, 22, 1.2, 1.5), ('spotlight_end', at('yours', .4), END, .060, 0, 1.4, 1)],
    'dunning_kruger': lambda: [('dunning_kruger_open', 0, past('marble', -1.05), .048, 0, .2, .08), ('dunning_kruger_main', at('title', -.4), at('good'), .044, 0, .6, 2), ('dunning_kruger_end', at('lends', .3), past('sees', -.8), .036, 0, 1, .15), ('dunning_kruger_end', at('sinking', .3), END, .056, 8, 1.6, 1)],
    'zeigarnik': lambda: [('zeigarnik_open', 0, past('friends', .05), .046, 0, 1.2, .1), ('zeigarnik_main', at('title', -.1), at('isnt', -1.15), .044, 0, .4, .5), ('zeigarnik_main', at('plan', -.2), at('forget'), .036, 30, 1, 2), ('zeigarnik_end', at('forget', .2), END, .056, 0, 2.5, 2)],
    'bamboo': lambda: [('bamboo_open', 0, past('year4', -1.4), .046, 0, .8, .4), ('bamboo_main', at('up', .15), at('silent', .2), .050, 0, .4, 1.6), ('bamboo_end', at('stem', -.3), at('patience', .2), .046, 0, 1.6, 2), ('bamboo_end', at('leaf', .3), END, .058, 24, 2, 1.4)],
}


def load(path, *af):
    d = subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(path), *(('-af', ','.join(af)) if af else ()), '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(d, np.float32).reshape(-1, 2).astype(float)


def put(bus, x, t):
    if t < 0: x, t = x[int(-t * SR):], 0
    i = int(t * SR); x = x[:max(0, N - i)]; bus[i:i + len(x)] += x


# ── The narrator ───────────────────────────────────────────
takes, (lead, tail, soft) = {}, (.10, .14, .05) if film == 'sunk_cost' else (.08, .10, .04)
for t, k, a, b in clock['voice']:
    if k not in takes: takes[k] = load(VOICE / f'voice/{k}.m4a', 'highpass=f=70', 'equalizer=f=250:t=q:w=1:g=-1.5', 'equalizer=f=3600:t=q:w=1.2:g=1.5', 'acompressor=threshold=-22dB:ratio=2.5:attack=8:release=140:makeup=1')
    y = takes[k][max(0, int((a - lead) * SR)):int((b + tail) * SR)].copy(); n = int(soft * SR)
    y[:n] *= ramp(0, 1, n); y[-n:] *= ramp(1, 0, n); put(voice, y, t - lead)
if takes: voice /= np.sqrt((voice[np.abs(voice[:, 0]) > .01] ** 2).mean())

# ── The effects, each as loud as its loudest twentieth of a second says ──
kept = {}
for n, t, level, *more in json.loads((OUT / 'sounds.json').read_text()):
    pan, rate, length = [*more, *[None] * 3][:3]
    if n not in kept:
        a = load(HERE.parent / f'about/sfx/{n}.m4a'); h, m = SR // 20, a.mean(1)
        kept[n] = a / max(np.sqrt((m[i:i + h] ** 2).mean()) for i in range(0, max(1, len(m) - h), h // 2))
    a = kept[n]
    if rate and rate != 1: x = np.linspace(0, len(a) - 1, int(len(a) / rate)); a = np.stack([np.interp(x, np.arange(len(a)), a[:, c]) for c in (0, 1)], 1)
    a = (a[:int(length * SR)] if length else a).copy(); k = min(len(a), SR // 12); a[-k:] *= ramp(1, 0, k)
    put(fx, a * .11 * level * np.sqrt([1 - (pan or 0), 1 + (pan or 0)]), t)

# ── The music ──────────────────────────────────────────────
for n, a, b, level, start, up, down in SCORE[film]():
    x = load(HERE / 'braincurd.m4a' if n == 'braincurd' else VOICE / f'music/{BORROWED.get(n, n)}.m4a')
    if level: x *= level / np.sqrt((x ** 2).mean())
    if n in BORROWED:  # a piece that is too short comes round again, one pass melting into the next
        m, once = 3 * SR, x
        while len(x) < (start + b - a) * SR: x = np.r_[x[:-m], x[-m:] * np.sqrt(ramp(1, 0, m)) + once[:m] * np.sqrt(ramp(0, 1, m)), once[m:]]
    x = x[int(start * SR):int((start + b - a) * SR)].copy(); f, g = (min(len(x) // 2, int(v * SR)) for v in (up, down))
    x[:f] *= np.sqrt(ramp(0, 1, f)); x[len(x) - g:] *= ramp(1, 0, g) ** 1.5; put(music, x, a)

# ── The mix: everything steps back while the narrator speaks ──
ir = np.random.default_rng(8).standard_normal((int(1.5 * SR), 2)) * np.exp(-np.arange(int(1.5 * SR)) / SR * 4)[:, None]
size = 2 ** int(np.ceil(np.log2(N + len(ir)))); wet = (music if film != 'sunk_cost' else 0) + .5 * fx
echo = np.fft.irfft(np.fft.rfft(wet, size, axis=0) * np.fft.rfft(ir, size, axis=0), size, axis=0)[:N]
music += echo / np.abs(echo).max() * np.abs(music).max() * .2
hop = SR // 100; loud = np.array([np.abs(voice[i:i + hop]).max() for i in range(0, N, hop)]) > .25
duck, v = np.empty(len(loud)), 0.
for i in range(len(loud)):  # looks 80 ms ahead, holds, lets go slowly
    on = loud[max(0, i - 22):i + 8].any(); v += (on - v) * (.22 if on else .035); duck[i] = v
duck = np.interp(np.arange(N), np.arange(len(loud)) * hop, duck)[:, None]
back = fx * (1 - .5 * duck) + music * (1 - .62 * duck)
out = np.tanh((voice * .13 + back) * np.interp(np.arange(N) / SR, [0, .05, END - (1.2 if takes else .1), END], [0, 1, 1, 0])[:, None] * 1.15) * .85
db = lambda x: 10 * np.log10((x ** 2).mean() + 1e-12)
over = [(db(voice[int(t * SR):int((t + b - a) * SR)] * .13) - db(back[int(t * SR):int((t + b - a) * SR)]), t) for t, _, a, b in clock['voice']]
if over: print(f'{film} {lang}: the narrator stands {min(over)[0]:.0f} to {max(over)[0]:.0f} dB above the rest, closest at {min(over)[1]:.0f}s')
with wave.open(str(OUT / 'sound.wav'), 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', str(OUT / 'picture.mp4'), '-i', str(OUT / 'sound.wav'), '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', str(work / f'{film}-{lang}.mp4')], check=True)

# ── The captions: every word that is said, two short ones in place of one long one ──
stamp = lambda s: f'{int(s // 60):02d}:{s % 60:06.3f}'
cues = []
if film == 'sunk_cost': cues = [(a, b, en if lang == 'en' else hi) for a, b, en, hi in first.SUBS]
else:
    for id_, _, en, hi in LINES.get(film, []):
        parts = [en if lang == 'en' else hi]; t, e = clock['lines'][id_]
        while max(map(len, parts)) > 84:
            p = max(parts, key=len); cut = min((m.end() for m in re.finditer(r'[.,?:।…] ', p)), key=lambda c: abs(c - len(p) / 2), default=None) or p.rfind(' ', 0, len(p) // 2 + 8) + 1
            i = parts.index(p); parts[i:i + 1] = [p[:cut].strip(), p[cut:].strip()]
        n, d = sum(map(len, parts)), e - t
        for p in parts: x = d * len(p) / n; cues.append((t, t + x + (.35 if p is parts[-1] else 0), p)); t += x
if cues: (work / f'{film}-{lang}.vtt').write_text('WEBVTT\n\n' + '\n'.join(f'{stamp(a)} --> {stamp(b)}\n{w}\n' for a, b, w in cues))
