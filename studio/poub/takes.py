"""takes.py WORK FILM LANG FILE: cuts one long reading into the lines of the script, and checks every one of them by ear of machine.

The narrator of the films after bamboo (Hindi from song on, English from feathers on) is ElevenLabs (model eleven_v4, voice Niraj), read in one go with a long pause after every line, which keeps
the lines sounding like one person telling one story. The cuts fall in the silences; Whisper says which silence is which. Writes voice/FILM_LANG.m4a
and .json, {id: [from, to]}, like voice.py. Lines that do not match are listed at the end: listen to them, or read them again.
Needs faster-whisper, soundfile and scipy.
"""
import json
import os
import re
import subprocess
import sys
import unicodedata
from difflib import SequenceMatcher

import numpy as np
import soundfile as sf
from faster_whisper import WhisperModel
from scipy.signal import resample_poly

from lines import LINES

HERE, SR = os.path.dirname(os.path.abspath(__file__)), 48000
work, film, lang, file = sys.argv[1:5]


def plain(s):
    s = unicodedata.normalize('NFD', s.lower()).replace('\u093c', '').replace('\u0901', '\u0902')
    return ''.join(c for c in s if unicodedata.category(c)[0] in 'LNM')


x = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', file, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).astype(float)
hop = SR // 100
db = 20 * np.log10(np.sqrt((x[:len(x) // hop * hop].reshape(-1, hop) ** 2).mean(1)) + 1e-6)
on = db > np.percentile(db, 95) - 34
# Runs of speech, joined over gaps too short to be a pause between lines.
edge = np.flatnonzero(np.diff(np.r_[0, on.astype(int), 0]))
runs = [list(r) for r in edge.reshape(-1, 2) if r[1] - r[0] > 4]
bits = [runs[0]]
for a, b in runs[1:]:
    if a - bits[-1][1] < 16: bits[-1][1] = b
    else: bits.append([a, b])
ear = WhisperModel('large-v3-turbo', device='cpu', compute_type='int8', cpu_threads=3)
lines = [(i, (hi if lang == 'hi' else en).strip('“”')) for i, _, en, hi in LINES[film]]


# One pass over the whole reading; each bit gets the words that fall inside it.
heard = ear.transcribe(resample_poly(x, 1, 3).astype(np.float32), language=lang, beam_size=3, word_timestamps=True, condition_on_previous_text=False)[0]
said = ['' for _ in bits]
for w in (w for s in heard for w in s.words):
    mid = (w.start + w.end) * 50
    said[min(range(len(bits)), key=lambda i: max(bits[i][0] - mid, mid - bits[i][1], 0))] += w.word
# The long pass can skip a few seconds and hear nothing there, which would leave the cuts to guesswork: hear those bits again, each on its own.
for i, (a, b) in enumerate(bits):
    if said[i].strip(): continue
    y = np.r_[np.zeros(SR * 3 // 10), x[a * hop:b * hop], np.zeros(SR // 2)]
    said[i] = ' '.join(s.text for s in ear.transcribe(resample_poly(y, 1, 3).astype(np.float32), language=lang, beam_size=3, condition_on_previous_text=False)[0])
# Hand the bits out to the lines in order, so that each line sounds most like its words, lasts about as long as they should, and ends in a long pause.
n, m = len(bits), len(lines)
pace = sum(b - a for a, b in bits) / sum(len(t) for _, t in lines)
gap = [bits[i + 1][0] - bits[i][1] for i in range(n - 1)] + [999]
like = lambda i, j, k: SequenceMatcher(None, plain(lines[k][1]), plain(' '.join(said[i:j])), autojunk=False).ratio()
fits = lambda i, j, k: like(i, j, k) * len(lines[k][1]) + min(gap[j - 1], 90) * .35 - abs(sum(b - a for a, b in bits[i:j]) / pace - len(lines[k][1])) * .5
best = {(0, 0): (0., None)}
for k in range(m):
    for j in range(k + 1, n - (m - k - 1) + 1):
        for i in range(max(k, j - 9), j):
            if (i, k) in best:
                v = best[i, k][0] + fits(i, j, k)
                if (j, k + 1) not in best or v > best[j, k + 1][0]: best[j, k + 1] = v, i
j, cuts = n, []
for k in range(m, 0, -1): i = best[j, k][1]; cuts.append((i, j)); j = i
out, spans, doubts, t = [np.zeros(int(.3 * SR))], {}, [], .3
for (id_, text), (i, j) in zip(lines, cuts[::-1]):
    a, b = bits[i][0], bits[j - 1][1]
    y = x[max(0, a * hop - SR // 25):b * hop + SR // 12].copy(); f = SR // 100
    y[:f] *= np.linspace(0, 1, f); y[-f * 4:] *= np.linspace(1, 0, f * 4)
    y *= .06 / np.sqrt((y[np.abs(y) > .01] ** 2).mean())
    score = like(i, j, [l[0] for l in lines].index(id_))
    print(f'{id_:10} {score:.2f} {len(y) / SR:5.2f}s {len(text) / len(y) * SR:4.0f} letters a second, pause {gap[j - 1] / 100:.1f}  {" ".join(said[i:j])}')
    if score < .9: doubts.append(id_)
    spans[id_] = [round(t, 3), round(t + len(y) / SR, 3)]; out += [y, np.zeros(int(.4 * SR))]; t += len(y) / SR + .4
os.makedirs(work, exist_ok=True)
sf.write(f'{work}/{film}_{lang}.wav', np.clip(np.concatenate(out), -.99, .99), SR)
json.dump(spans, open(f'{HERE}/voice/{film}_{lang}.json', 'w'))
subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', f'{work}/{film}_{lang}.wav', '-c:a', 'aac', '-b:a', '160k', f'{HERE}/voice/{film}_{lang}.m4a'], check=True)
print('to listen to:', *doubts or ['none'])
