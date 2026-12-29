"""When everything happens, and what it sounds like.

    python studio/about/sound.py WORK

Reads film.json and voice/words.json. Slows the read to Naveen's own pace, sets every pause to the length
film.json asks for, and works out from the words when each picture, mouth, caption and sound is due.
Writes timing.js, timing.json, captions.vtt and mix.wav. Every sound is a recording in sfx/ (see sfx/SOURCES.md).
"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
from pedalboard import time_stretch
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

HERE, OUT = Path(__file__).parent, Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
FILM, READ = json.loads((HERE / 'film.json').read_text()), json.loads((HERE / 'voice/words.json').read_text())
SR, FPS, LINES = 48000, 24, FILM['lines']
def audio(p, *filters, channels=1):
    f = ['-af', ','.join(filters)] if filters else []
    a = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(p), *f, '-ac', str(channels), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    return a.reshape(-1, channels) if channels > 1 else a.copy()

# ── The voice ──────────────────────────────────────────────
spoken = sum(READ[l['id']]['end'] - READ[l['id']]['start'] for l in LINES); pace = sum(len(READ[l['id']]['words']) for l in LINES) / spoken
tempo = float(np.clip(FILM['pace'] / pace, FILM['slowest'], 1)); take = audio(HERE / 'voice/naveen.m4a')
if tempo < .995: take = time_stretch(take[None], SR, tempo, high_quality=True, preserve_formants=True)[0]
k = 1 / tempo; print(f'pace {pace:.2f} words a second, slowed to {pace / k:.2f}')
take += .3 * sosfilt(butter(1, 2800, 'high', fs=SR, output='sos'), take)  # a little brighter, so the words sit on top
take *= .16 / np.sqrt(np.mean(take[np.abs(take) > .02] ** 2))
def breaths(a, b, starts):
    """The little silences between words of a line, with the extra time each one gets. Never inside a word: the t of hotel is a silence too."""
    h = SR // 100; e = np.array([np.sqrt((take[i:i + 2 * h] ** 2).mean()) for i in range(int(a * SR), int(b * SR) - 2 * h, h)]); q = [*(e < .16 * .09), False]; s = None
    for i, x in enumerate(q):
        if x and s is None: s = i
        if not x and s is not None:
            if i - s >= 9 and any(s - 3 <= (w - a) * 100 <= i + 4 for w in starts): yield a + (s + i) / 200 + .01, min(FILM['breath'], (i - s) / 100)
            s = None
at, now, prev, parts, f = {}, FILM['start'], 0., [], SR // 80
for i, l in enumerate(LINES):
    r = READ[l['id']]; a, b = r['start'] * k, r['end'] * k; after = READ[LINES[i + 1]['id']]['start'] * k if i + 1 < len(LINES) else len(take) / SR
    # Keep the breath around a line, up to half of the silence it came with.
    lead, tail = min((a - prev) / 2, .12), min((after - b) / 2, .25); more = list(breaths(a, b, [x * k for _, x, _ in r['words'][1:]])); t = lambda x: now + x - a + sum(m for y, m in more if y < x)
    for x, y, shift in zip([a - lead, *[y for y, _ in more]], [*[y for y, _ in more], b + tail], np.cumsum([0, *[m for _, m in more]])):
        s = take[int(x * SR):int(y * SR)].copy(); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f); parts.append((now + x - a + shift, s))
    at[l['id']] = dict(start=now, end=t(b), words=[(w, t(x * k), t(y * k)) for w, x, y in r['words']]); now = t(b) + l['pause']; prev = b
def when(s):
    """'one/just+.2': two tenths after he says just, in the line called one. 'one>' is when the line ends."""
    n, w, end, more = re.fullmatch(r"(\w+)(?:/([a-z']+))?(>?)([+-][\d.]+)?", s).groups(); x = at[n]
    a, b = next((a, b) for v, a, b in x['words'] if v == w) if w else (x['start'], x['end'])
    return round((b if end else a) + float(more or 0), 3)
END = round(when(LINES[-1]['id'] + '>') + FILM['end'], 2); N = int(END * SR)
voice = np.zeros(N)
for t, s in parts: i = int(t * SR); s = s[:N - i]; voice[i:i + len(s)] += s
ROOM, BEATS = ([[c, when(w)] for c, w in FILM[n]] for n in ('room', 'beats')); ROOM = [[0, 0], *ROOM]; ROOM.append([ROOM[-1][0] + 1, ROOM[-1][1] + 1])
for n, b in (('room', ROOM), ('beats', BEATS)):
    for (a, x), (c, y) in zip(b, b[1:]):
        if y - x < .04: sys.exit(f'{n}: {c} comes before {a} is over ({x} to {y})')
        if (c - a) / (y - x) > 3 and c - a > .4: print(f'  {n}: {a} to {c} runs {(c - a) / (y - x):.1f} times as fast as drawn')
on = lambda table: lambda c: float(np.interp(c, *zip(*table)))
R, S = on(ROOM), on(BEATS); CUTS = [4.45, 5.15, 6.0]; LAND = R(13.1)

# Mouths of the clips: pairs of (film, clip), word by word.
def mouth(c):
    m = [(when(w), t) for w, t in zip(FILM['clips']['words'], c['at'])]; m = [p for p in m if p[1] > c['from'] + .05]; early = min(m[0][0], m[0][1] - c['from']); m = [(m[0][0] - early, m[0][1] - early), *m]
    for w in ('hmm', 'this'):
        if w in c: m += [(when(w), c[w][0]), (when(w + '>'), c[w][1])]
    return m + [(m[-1][0] + 30, m[-1][1] + 30)]
mouths = {n: dict(map=mouth(c), rest=c['rest'], start=c['from']) for g, c in FILM['clips'].items() if isinstance(c, dict) for n in g.split()}
t0 = round(R(4.2) * FPS) / FPS
json_ = dict(end=END, title=[when(x) for x in FILM['title']], cuts=CUTS, room=ROOM, beats=BEATS, at={n: [round(x['start'], 3), round(x['end'], 3)] for n, x in at.items()}, start=t0, land=LAND)
(OUT / 'timing.json').write_text(json.dumps(dict(json_, mouths=mouths, words={n: x['words'] for n, x in at.items()})))

# His drawn mouth: how open, and how wide, for every frame.
f = SR // FPS; env = np.array([np.sqrt(np.mean(voice[i * f:(i + 1) * f] ** 2)) for i in range(N // f)]); wide = []
for i in range(N // f): s = np.abs(np.fft.rfft(voice[i * f:(i + 1) * f])); q = np.fft.rfftfreq(f, 1 / SR); wide.append((s * q).sum() / (s.sum() + 1e-6))
openness = np.clip(env / .2, 0, 1) ** .7; openness[env < .012] = 0; wide = np.clip((np.array(wide) - 900) / 2600, 0, 1)
(OUT / 'timing.js').write_text('window.T=' + json.dumps(dict(json_, open=np.round(openness, 3).tolist(), wide=np.round(wide, 3).tolist())))
clock = lambda s: f'{int(s // 60):02d}:{s % 60:06.3f}'
(OUT / 'captions.vtt').write_text('WEBVTT\n\n' + '\n'.join(f"{clock(at[l['id']]['start'])} --> {clock(at[l['id']]['end'] + min(.3, max(.05, l['pause'] - .1)))}\n{l['show']}\n" for l in LINES))

# ── The sounds ─────────────────────────────────────────────
SFX = {}
def sfx(n):
    if n not in SFX:
        a = audio(HERE / f'sfx/{n}.m4a', channels=2); h = SR // 20; m = a.mean(1); SFX[n] = a / max(np.sqrt((m[i:i + h] ** 2).mean()) for i in range(0, max(1, len(m) - h), h // 2))
    return SFX[n]
def faster(a, r): n = int(len(a) / r); x = np.linspace(0, len(a) - 1, n); return np.stack([np.interp(x, np.arange(len(a)), a[:, c]) for c in (0, 1)], 1)
fx, music = np.zeros((N, 2)), np.zeros((N, 2))
def put(n, t, level, pan=0., rate=1., length=None, fade=.05, to=None):
    """A recording at a film time. level is against the voice, which is 1."""
    a = sfx(n); a = faster(a, rate) if rate != 1 else a.copy()
    if length: a = a[:int(length * SR)]
    k = min(len(a), int(fade * SR)); a[-k:] *= np.linspace(1, 0, k)[:, None]; i = max(0, int(t * SR)); a = a[:max(0, N - i)]
    (fx if to is None else to)[i:i + len(a)] += a * .16 * level * np.array([np.sqrt((1 - pan) / 2), np.sqrt((1 + pan) / 2)]) * 1.414
def bed(n, a, b, level, rise, fall, to=None):
    """A recording that runs under a stretch of the film, going round again if it has to."""
    s = sfx(n); x = SR // 2; need = int((b - a) * SR); o = s.copy()
    while len(o) < need: o[-x:] *= np.linspace(1, 0, x)[:, None]; n2 = s.copy(); n2[:x] *= np.linspace(0, 1, x)[:, None]; o = np.concatenate([o[:-x], o[-x:] + n2[:x], n2[x:]])
    o = o[:need] * np.minimum(1, np.minimum(np.arange(need) / (rise * SR), (need - np.arange(need)) / (fall * SR)))[:, None]; i = int(a * SR); o = o[:N - i]; (fx if to is None else to)[i:i + len(o)] += o * .16 * level

# A slide projector runs while he turns into slides, and changes slide at every split.
bed('kalimba-intro', .1, 8.2, .3, .3, 1.5, music)
put('paper', when(FILM['title'][0]) + .02, .4, rate=1.2, length=.9); put('page3', when(FILM['title'][3]), .4)
bed('projector', R(4.3), LAND + .2, .22, 1.2, .6)
for n, c, p in zip(('slide', 'slide2', 'slide3'), CUTS, (.4, -.3, 0)): put(n, R(c) - .05, .75, p)
for i in range(7): put(('slide', 'slide2', 'slide3')[i % 3], R(6.35) + i * .21, .3 - i * .03, (-.8, .7, -.4, .9, -.9, .5, 0)[i], .92 + i * .04)
put('pull', R(6.0) - .2, .5)
for c, p in ((9.95, -.5), (10.25, .5), (10.55, .1)): put('light', R(c), .45, p)
put('fly', R(11.6) - .15, .6); put('flip', LAND - .05, .4)
# The drawn part.
bed('kalimba', S(13) + .4, S(44.2), .38, 1.5, 3, music)
def drop(c): put('swing', S(c) - .05, .2); put('paper', S(c) + .02, .32, rate=1.3, length=.8)  # a new card
put('swish1', S(13.75), .2, .3)
drop(15.1); put('sheet', S(16.05), .6); put('tuck', S(17.1), .35)
put('wings', S(20.0), .28, .3, length=.8); put('lamp', S(20.95) - .35, .3, .5)
put('paper', S(23.2), .5, .4); drop(26.9)
for i in range(5): t = S(28.6 + i * .52); put('wings' if i == 0 else ('page1', 'page2', 'page3', 'page1')[i - 1], t, .26, -.6 + i * .25, 1 + i * .06, .7)
put('pull', S(32.05) - .1, .35, rate=1.2)
put('swish1', S(25.3), .15, -.3, .8); put('swing', S(26), .2)
for i in range(1, 6): put(('swish1', 'swish2', 'swish3')[i % 3], S(35.55 + i * .17), .13, (-.4, .5, -.2, .3, -.6)[i - 1], .85)
drop(38.5)
for i in range(4): put('knock', S(38.8 + i * .22), .3, (0, .4, 0, -.4)[i], 1 + i * .12)
put('stroke', S(43.2) - .02, .6, .3, max(.6, min(1.4, .8 / (S(43.65) - S(43.2)))), S(43.65) - S(43.2) + .1)
put('write', S(44.7), .55, .3, 1, S(45.85) - S(44.7) + .05)
put('swing', S(47.3) - .05, .3); put('splash', S(47.3) + .22, .5); bed('bubbles', S(47.3) + .5, S(52) + .2, .35, .3, .8); put('bubbles2', S(48.7), .25, -.4)
put('knock', S(48.2) + .06, .4, .2, 1.2)
# The frame, the checklist, the eye.
drop(52); put('pull', S(53.9) - .1, .25, rate=1.3); put('swish2', S(56), .3); put('knock', S(57.3) + .1, .3, .2, .8); put('fly', S(57.3), .25, rate=1.2)
put('paper', S(57.8), .35, .5)
for i in range(4): put('stroke', S(58.1 + i * .27), .25, .4, 1.5, .16)
put('page3', S(59.4), .5, .6, 1.2); put('swish3', S(59.4) + .1, .3, .6)
put('light', S(61.5), .35, .3); put('swing', S(64.7), .3, .2); put('fly', S(65.6) - .1, .35); bed('kalimba-intro', S(61.4), S(70.6), .3, 1, 1.5, music)
put('swing', S(70.6), .22, rate=.8); bed('tanpura', S(70.6) + .1, END, .4, 1.2, 3, music); put('swing', S(74.3) - .1, .16, rate=.7)
put('bell', S(79.6), .3)

# Everything steps back while he talks.
talk = np.convolve((env > .012).astype(float), np.ones(9) / 9, 'same'); talk = np.interp(np.arange(N) / f - .5, np.arange(len(talk)), talk)[:, None]
fade = np.minimum(1, (END - np.arange(N) / SR) / 1.6)[:, None]
mix = (music * (1 - .55 * talk) + fx * (1 - .45 * talk) + voice[:, None]) * fade; mix = .9 * np.tanh(mix / .9)  # rounds off the sharpest clicks
wavfile.write(OUT / 'mix.wav', SR, (mix * 32767).astype(np.int16)); wavfile.write(OUT / 'voice.wav', SR, (np.clip(voice, -1, 1) * 32767).astype(np.int16)); print(f'film {END} s, talking {100 * (env > .012).mean():.0f}% of it')
