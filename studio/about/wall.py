"""Lays out the moving pictures for the opening, one file per frame.

    python studio/about/wall.py CLIPS OUT/art

CLIPS holds what sogni.mjs made: hero.mp4 (from 0 s) and a clip of each style (from 4 s).
Writes hero/, clay/, woodcut/ and comic/ large, and sheet/: every screen of a frame side by side.
The last fourteen screens are filters worked out here from the painted ones, so they move too.
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import cv2
import numpy as np

IN, OUT = Path(sys.argv[1]), Path(sys.argv[2])
FPS, FROM, TO = 24, 4, 13.3
W, H = 320, 240
CLIPS = ['clay', 'woodcut', 'comic', 'kerala', 'anime']
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (5, 3, 1)], np.float32)
INK, CREAM, ORANGE, BLUE, YELLOW, LILAC = map(rgb, ('#17181B', '#F4EEDF', '#FF4A1C', '#2257F5', '#FFCF33', '#C8B8FF'))
yy, xx = np.mgrid[:H, :W].astype(np.float32)
grey = lambda a: cv2.cvtColor(a, cv2.COLOR_BGR2GRAY).astype(np.float32) / 255
def paint(k, a, b): return a * k[..., None] + b * (1 - k[..., None])          # k of a over b
def cells(g, n, turn=0.):                                                       # round dots, bigger where it is dark
    u, v = xx * np.cos(turn) + yy * np.sin(turn), yy * np.cos(turn) - xx * np.sin(turn)
    d = np.hypot(u % n - n / 2, v % n - n / 2); return np.clip((np.sqrt(1 - cv2.blur(g, (n, n))) * n * .72 - d) + .5, 0, 1)
def edge(g): b = cv2.GaussianBlur(g, (0, 0), 1); return np.clip(np.hypot(cv2.Sobel(b, 5, 1, 0), cv2.Sobel(b, 5, 0, 1)) * 1.5 - .12, 0, 1)

def filters(h, a, k, wood, clay, comic):
    """h is the painted one, a the anime one, k the frame number."""
    g, q = grey(h), grey(a); boil = k // 3; r = np.random.default_rng(boil % 4); gw, gc, gk = grey(wood), grey(clay), grey(comic)
    lo = np.clip((g - .1) * 1.5, 0, 1)
    out = {
        'dots': paint(cells(lo, 7, .6), INK, YELLOW),
        'blueprint': paint(np.clip(edge(gw) + ((xx % 32 < 1) | (yy % 32 < 1)) * .22, 0, 1), CREAM, rgb('#173FBF')),
        'riso': np.minimum(paint(cells(np.roll(lo, 3, 1), 5, .3), ORANGE, CREAM), paint((g < .3).astype(np.float32), BLUE, rgb('#FFFFFF'))),
        'thermal': cv2.applyColorMap((cv2.GaussianBlur(gc, (0, 0), 2) * 255).astype(np.uint8), cv2.COLORMAP_INFERNO).astype(np.float32),
        'ink': paint(np.clip((g < .22 + r.normal(0, .02, g.shape)) + edge(g), 0, 1).astype(np.float32), INK, CREAM),
        'engraving': paint(np.clip((np.sin((yy + np.sin(xx / 24) * 6) * 1.6) * .5 + .5 > lo * 1.1) * 1., 0, 1), INK, rgb('#D9C9A3')),
        'pop': np.select([(q < .25)[..., None], (q < .5)[..., None]], [INK, ORANGE], LILAC),
    }
    e = edge(gk); n = np.clip(e * 1.3, 0, 1)
    out['neon'] = np.clip(paint(n, rgb('#FF6BD6'), rgb('#0B0820')) + cv2.GaussianBlur(n, (0, 0), 5)[..., None] * rgb('#7A2BFF') * 1.6, 0, 255)
    m = cv2.resize(cv2.resize(h, (40, 30), interpolation=cv2.INTER_AREA), (W, H), interpolation=cv2.INTER_NEAREST).astype(np.float32)
    out['mosaic'] = np.where(((xx % 8 < 1) | (yy % 8 < 1))[..., None], CREAM * .8, m)
    b, c, d = cv2.split(clay.astype(np.float32)); s = 3 + (boil % 5 == 0) * 4
    out['tv'] = cv2.merge([np.roll(b, -s, 1), c, np.roll(d, s, 1)]) * (.72 + .28 * np.sin(yy * 2.1 - k * .5))[..., None]
    t = cv2.resize(a, (64, 48), interpolation=cv2.INTER_AREA); out['pixel'] = cv2.resize(t // 40 * 40 + 24, (W, H), interpolation=cv2.INTER_NEAREST).astype(np.float32)
    out['silent'] = np.repeat((g * 235 * (.94 + .06 * r.random()) * np.clip(1.25 - np.hypot(xx / W - .5, yy / H - .5) * 1.1, 0, 1) + (np.abs(xx - r.integers(20, 300)) < 1) * 60 + r.normal(0, 7, g.shape))[..., None], 3, 2)
    out['duo'] = paint(np.clip(gc * 1.5, 0, 1), YELLOW, rgb('#5B2A86'))
    p = np.full((H, W, 3), CREAM, np.float32); R = np.random.default_rng(5)
    for x, y, z in zip(R.integers(0, W, 5200), R.integers(0, H, 5200), R.uniform(.8, 1.2, 5200)): cv2.circle(p, (int(x), int(y)), 3, (np.clip(h[y, x] * z, 0, 255)).tolist(), -1, cv2.LINE_AA)
    out['points'] = p
    return out

ORDER = ['gouache', *CLIPS, 'dots', 'blueprint', 'riso', 'thermal', 'neon', 'mosaic', 'ink', 'pop', 'engraving', 'tv', 'points', 'pixel', 'silent', 'duo']
def read(name, start, count):
    v = cv2.VideoCapture(str(IN / f'{name}.mp4')); f = []
    v.set(cv2.CAP_PROP_POS_FRAMES, start)
    while len(f) < count:
        ok, a = v.read()
        if not ok: break
        f.append(a)
    return f + [f[-1]] * (count - len(f))
def crop43(a): h, w = a.shape[:2]; k = min(w, round(h * 4 / 3)); j = round(k * 3 / 4); return a[(h - j) // 2:(h + j) // 2, (w - k) // 2:(w + k) // 2]
def write(p, a, q=92): cv2.imwrite(str(p), np.clip(a, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, q])
def big(name):
    (OUT / name).mkdir(parents=True, exist_ok=True); n = round((TO - (0 if name == 'hero' else FROM)) * FPS)
    for i, a in enumerate(read(name, 0, n)): write(OUT / name / f'{i + 1:04d}.jpg', cv2.resize(crop43(a), (1280, 960) if name == 'hero' else (960, 720), interpolation=cv2.INTER_LANCZOS4), 95)
def sheet(job):
    i0, n = job; hero = read('hero', FROM * FPS + i0, n); clips = {c: read(c, i0, n) for c in CLIPS}
    small = lambda a: cv2.resize(crop43(a), (W, H), interpolation=cv2.INTER_AREA)
    for i in range(n):
        s = {'gouache': small(hero[i]), **{c: small(clips[c][i]) for c in CLIPS}}; s.update(filters(s['gouache'], s['anime'], i0 + i, s['woodcut'], s['clay'], s['comic']))
        a = np.zeros((4 * H, 5 * W, 3), np.float32)
        for k, o in enumerate(ORDER): y, x = k // 5 * H, k % 5 * W; a[y:y + H, x:x + W] = s[o]
        write(OUT / 'sheet' / f'{i0 + i + 1:04d}.jpg', a)

if __name__ == '__main__':
    (OUT / 'sheet').mkdir(parents=True, exist_ok=True); n = round((TO - FROM) * FPS); step = 28
    with ProcessPoolExecutor(4) as pool:
        list(pool.map(big, ['hero', 'clay', 'woodcut', 'comic'])); list(pool.map(sheet, [(i, min(step, n - i)) for i in range(0, n, step)]))
    print(n, 'frames')
