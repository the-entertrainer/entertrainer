"""When everything happens, and what it sounds like.

    python studio/about/sound.py WORK

Reads film.json, voice/words.json and sfx/bach.json. The voice is never changed, only the rests between its lines:
they are nudged until each scene opens on a beat of the piano, and its last chord falls just after his last word.
Then every picture is moved to the nearest note. Writes timing.js, timing.json, captions.vtt and mix.wav.
Every sound is a recording in sfx/ (see sfx/SOURCES.md).
"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.ndimage import gaussian_filter1d

HERE, OUT = Path(__file__).parent, Path(sys.argv[1]); OUT.mkdir(parents=True, exist_ok=True)
FILM, READ = json.loads((HERE / 'film.json').read_text()), json.loads((HERE / 'voice/words.json').read_text())
SR, FPS, LINES = 48000, 24, FILM['lines']; NOTES = np.array(json.loads((HERE / 'sfx/bach.json').read_text())['notes'])
def audio(p, *filters, channels=1):
    f = ['-af', ','.join(filters)] if filters else []
    a = np.frombuffer(subprocess.run(['ffmpeg', '-loglevel', 'error', '-i', str(p), *f, '-ac', str(channels), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    return a.reshape(-1, channels) if channels > 1 else a.copy()

# ── The voice, on the music ────────────────────────────────
take = audio(HERE / 'voice/naveen.m4a'); take *= .16 / np.sqrt(np.mean(take[np.abs(take) > .02] ** 2))
long = [READ[l['id']]['end'] - READ[l['id']]['start'] for l in LINES]
own = [READ[b['id']]['start'] - READ[a['id']]['end'] for a, b in zip(LINES, LINES[1:])]
STEP = .02; T = np.arange(0, NOTES[-1] + 1, STEP)
def beat(t):
    """How far a moment is from the beat it would like: a bar or a half bar, or failing that a quarter."""
    d = np.abs(np.asarray(t)[:, None] - NOTES[None]); near = lambda n, more: np.min(d[:, ::n], 1) / .05 + more
    return np.minimum(np.minimum(near(16, 0), near(8, .6)), np.minimum(near(4, 1.8), 12))
opens = {l['id']: beat(T - FILM['opens'][l['id']]) if l['id'] in FILM['opens'] else np.zeros(len(T)) for l in LINES}
cost = np.full(len(T), 1e9); cost[round(FILM['start'] / STEP)] = 0; trail = []
for i in range(1, len(LINES)):  # the cheapest way to say it all: rests close to the ones he took, scenes on the beat
    want = LINES[i - 1].get('pause', own[i - 1]); rests = [own[i - 1]] if own[i - 1] < .12 else np.arange(max(.12, want * .6), want + 1.1, STEP); new = np.full(len(T), 1e9); came = np.zeros(len(T), int)
    for r in rests:
        k = round((long[i - 1] + r) / STEP); c = np.full(len(T), 1e9); c[k:] = cost[:len(T) - k] + ((r - want) / .3) ** 2; better = c < new; new[better] = c[better]; came[better] = k
    cost = new + opens[LINES[i]['id']]; trail.append(came)
last = NOTES[-1] - .45 - long[-1]; cost += ((T - last) / .1) ** 2; k = int(np.argmin(cost)); starts = [k]
for came in reversed(trail): k -= came[k]; starts.append(k)
starts = [k * STEP for k in reversed(starts)]; at, parts, f = {}, [], SR // 80
for i, o in enumerate(own):
    if o < .12: starts[i + 1] = starts[i] + long[i] + o  # he runs on, so nothing is touched
for i, (l, now) in enumerate(zip(LINES, starts)):
    r = READ[l['id']]; a, b = r['start'], r['end']; lead = min(own[i - 1] / 2, .15) if i else min(a, .15); tail = min(own[i] / 2, .3) if i < len(own) else .3
    s = take[round((a - lead) * SR):round((b + tail) * SR)].copy()
    if not i or own[i - 1] >= .12: s[:f] *= np.linspace(0, 1, f)
    if i == len(own) or own[i] >= .12: s[-f:] *= np.linspace(1, 0, f)
    parts.append((now - lead, s))
    at[l['id']] = dict(start=now, end=now + b - a, words=[(w, now + x - a, now + y - a) for w, x, y in r['words']])
print('rests', ' '.join(f"{a['id']} {y - x - n:.2f} (his {o:.2f})" for a, x, y, n, o in zip(LINES, starts, starts[1:], long, own)))
def when(s):
    """'one/just+.2': two tenths after he says just, in the line called one. 'one>' is when the line ends. 'end' is the last chord."""
    n, w, end, more = re.fullmatch(r"(\w+)(?:/([a-z']+))?(>?)([+-][\d.]+)?", s).groups()
    if n == 'end': return round(NOTES[-1] + float(more or 0), 3)
    x = at[n]
    a, b = next((a, b) for v, a, b in x['words'] if v == w) if w else (x['start'], x['end'])
    return round((b if end else a) + float(more or 0), 3)
END = round(when(FILM['beats'][-1][1]), 2); N = int(END * SR)
voice = np.zeros(N)
for t, s in parts: i = max(0, round(t * SR)); s = s[:N - i]; voice[i:i + len(s)] += s
def on_notes(b):
    """Every moment moved to the nearest note, and never two on the same one."""
    out = []
    for c, w in b:
        t = when(w); n = NOTES[np.argmin(np.abs(NOTES - t))] - .02; t = n if abs(n - t) < .16 else t; out.append([c, round(float(max(t, out[-1][1] + .06 if out else 0)), 3)])
    return out
ROOM, BEATS = on_notes(FILM['room']), on_notes(FILM['beats']); ROOM = [[0, 0], *ROOM]; ROOM.append([ROOM[-1][0] + 1, ROOM[-1][1] + 1])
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
(OUT / 'captions.vtt').write_text('WEBVTT\n\n' + '\n'.join(f"{clock(at[l['id']]['start'])} --> {clock(at[l['id']]['end'] + min(.3, max(0, z - at[l['id']]['end'] - .05)))}\n{l['show']}\n" for l, z in zip(LINES, [*starts[1:], END])))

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

# The piano is one performance from the first note to the last chord. Everything else is small, and stays out of its way.
bach = audio(HERE / 'sfx/bach.m4a', channels=2)[:N]; music[:len(bach)] += bach * .16 / np.sqrt(np.mean(bach ** 2)) * .42
put('paper', when(FILM['title'][0]) + .02, .25, rate=1.2, length=.9); put('page3', when(FILM['title'][3]), .3)
bed('projector', R(4.3), LAND + .2, .1, 1.2, .8)
for n, c, p in zip(('slide', 'slide2', 'slide3'), CUTS, (.4, -.3, 0)): put(n, R(c) - .05, .45, p)
put('pull', R(6.0) - .2, .3)
for c, p in ((9.95, -.5), (10.25, .5), (10.55, .1)): put('light', R(c), .3, p)
put('fly', R(11.6) - .15, .4)
put('swing', S(15.1), .15); put('sheet', S(16.05), .4); put('tuck', S(17.1), .22)
put('wings', S(20.0), .2, .3, length=.8); put('lamp', S(20.95) - .35, .2, .5)
put('swing', S(26), .12); put('fly', S(26.9) - .1, .22, rate=1.3)
put('wings', S(28.6), .16, -.6, length=.7)
put('pull', S(32.05) - .1, .22, rate=1.2)
for i in range(1, 6): put(('swish1', 'swish2', 'swish3')[i % 3], S(35.55 + i * .17), .06, (-.4, .5, -.2, .3, -.6)[i - 1], .85)
put('swish2', S(38.7), .12, .3, .8)
put('stroke', S(43.2) - .02, .4, .3, max(.6, min(1.4, .8 / (S(43.65) - S(43.2)))), S(43.65) - S(43.2) + .1)
put('write', S(44.7), .32, .3, 1, S(45.85) - S(44.7) + .05)
bed('bubbles', S(47.5), S(52), .22, .6, .8); put('splash', S(48.05), .3)
put('swish1', S(52.1), .1); put('swish2', S(56), .15); put('knock', S(57.3) + .1, .18, .2, .8); put('fly', S(57.3), .15, rate=1.2)
put('paper', S(57.8), .22, .5); put('page3', S(59.4), .3, .6, 1.2)
put('light', S(61.5), .2, .3); put('fly', S(65.6) - .1, .2); put('pull', S(70.6) - .1, .2)
put('bell', S(79.6), .16)

# Everything steps back while he talks.
talk = gaussian_filter1d((env > .012).astype(float), 11); talk = np.interp(np.arange(N) / f - .5, np.arange(len(talk)), talk)[:, None]  # slow, so the piano never pumps
fade = np.minimum(1, (END - np.arange(N) / SR) / 1.2)[:, None]
mix = (music * (1 - .6 * talk) + fx * (1 - .6 * talk) + voice[:, None]) * fade; mix = .9 * np.tanh(mix / .9)
wavfile.write(OUT / 'mix.wav', SR, (mix * 32767).astype(np.int16)); wavfile.write(OUT / 'voice.wav', SR, (np.clip(voice, -1, 1) * 32767).astype(np.int16)); print(f'film {END} s, talking {100 * (env > .012).mean():.0f}% of it')
