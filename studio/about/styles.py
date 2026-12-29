"""One photograph, many hands. Redraws the cutout of Naveen in each style of art, three
takes of each, so a screen on the wall flickers like it is being drawn.

    python studio/about/styles.py OUT_FOLDER

Needs numpy, opencv-python-headless and scipy. No image generator is used.
"""
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import cv2
import numpy as np
from scipy.spatial import Delaunay, cKDTree

HERE = Path(__file__).parent
W, H = 640, 480
rgb = lambda h: np.array([int(h[i:i + 2], 16) for i in (5, 3, 1)], np.float32)
INK, CREAM, ORANGE, BLUE, YELLOW, LILAC = map(rgb, ('#17181B', '#F4EEDF', '#FF4A1C', '#2257F5', '#FFCF33', '#C8B8FF'))

cut = cv2.imread(str(HERE / 'naveen-cutout.png'), -1)[0:705, 60:1000].astype(np.float32)
cut = cv2.resize(cut, (W, H), interpolation=cv2.INTER_AREA)
PIC, A = cut[..., :3], cut[..., 3:] / 255
light = cv2.cvtColor(PIC.astype(np.uint8), cv2.COLOR_BGR2GRAY)
light = cv2.createCLAHE(2.2, (4, 4)).apply(light).astype(np.float32) / 255
L = np.clip((light - .06) / .62, 0, 1) ** .72                     # 0 dark, 1 light, on him
SOFT = cv2.GaussianBlur(L, (0, 0), 1.6)
# A touch brighter so he reads on a small screen, with his own skin tone kept.
LIT = np.clip(PIC * 1.14 + 4, 0, 255)
Y, X = np.mgrid[0:H, 0:W].astype(np.float32)
IN = A[..., 0] > .5

def flat(c): return np.ones((H, W, 3), np.float32) * c
def mix(a, b, m): m = m[..., None] if m.ndim == 2 else m; return a * (1 - m) + b * m
def on(ground, him): return mix(ground, him, A)
def smooth(e0, e1, x): t = np.clip((x - e0) / (e1 - e0), 0, 1); return t * t * (3 - 2 * t)
def ramp(v, cuts, cols):
    out = flat(cols[0])
    for c, k in zip(cuts, cols[1:]): out = mix(out, flat(k), smooth(c - .012, c + .012, v))
    return out
def edges(lo=40, hi=110, img=None):
    e = cv2.Canny(cv2.GaussianBlur(((L if img is None else img) * 255).astype(np.uint8), (0, 0), 1.5), lo, hi) / 255
    rim = cv2.morphologyEx(IN.astype(np.uint8), cv2.MORPH_GRADIENT, np.ones((3, 3)))
    return np.maximum(e * IN, rim).astype(np.float32)
def wobble(img, r, amount=1.6, size=26):
    n = [cv2.resize(r.normal(size=(H // size + 2, W // size + 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * amount for _ in 'xy']
    return cv2.remap(img.astype(np.float32), X + n[0], Y + n[1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

def halftone(r, ground=ORANGE, dot=INK, step=9, ang=.42):
    u, v = X * np.cos(ang) + Y * np.sin(ang), -X * np.sin(ang) + Y * np.cos(ang)
    d = np.hypot((u % step) - step / 2, (v % step) - step / 2)
    size = np.sqrt(1 - SOFT) * step * .74 * A[..., 0] + r.uniform(0, .12)
    return mix(flat(ground), flat(dot), smooth(-.7, .7, size - d))
def screenprint(r, cols=None):
    cols = cols or [rgb('#3B0B5E'), rgb('#FF2E88'), rgb('#FFD400'), rgb('#FFF6C9')]
    him = ramp(cv2.GaussianBlur(L, (0, 0), 2), [.28, .52, .78], cols)
    s = np.roll(edges(), (int(r.integers(2, 5)), int(r.integers(2, 6))), (0, 1)); s[:8] = 0
    return mix(on(flat(rgb('#00B7C7')), him), flat(cols[0]), cv2.dilate(s, np.ones((2, 2))) * .8)
def popblue(r): return screenprint(r, [INK, BLUE, ORANGE, YELLOW])
def pixels(r):
    n = 8
    pal = np.array([rgb(c) for c in ('#1A1C2C', '#5D275D', '#B13E53', '#3A2218', '#6B3A22', '#9C5B34', '#CB8A58', '#29366F', '#3B5DC9', '#566C86', '#94B0C2', '#F4F4F4')])
    small = cv2.resize(np.dstack([LIT, A[..., 0] * 255]), (W // n, H // n), interpolation=cv2.INTER_AREA)
    d = np.linalg.norm(small[..., None, :3] - pal, axis=-1).argmin(-1)
    out = pal[d]
    sky = ((np.indices((H // n, W // n)).sum(0) % 2) == 0)[..., None]
    row = np.arange(H // n)[:, None, None] / (H // n)
    bg = np.where((row + sky * .09) > .55, rgb('#FF77A8'), rgb('#7E2553'))
    out = np.where(small[..., 3:] > 120, out, bg)
    return cv2.resize(out.astype(np.float32), (W, H), interpolation=cv2.INTER_NEAREST)
def engraving(r):
    bend = cv2.GaussianBlur(L, (0, 0), 9) * 26
    wave = np.abs(((Y + bend + r.uniform(0, 1)) % 6) - 3) / 3
    line = smooth(-.12, .12, (1 - SOFT) * 1.02 - wave)
    cross = smooth(-.12, .12, (.42 - SOFT) * 2 - np.abs(((X * .7 - Y * .7) % 6) - 3) / 3)
    return mix(flat(rgb('#EFE6CF')), flat(rgb('#1E3A2F')), np.maximum(line, cross) * A[..., 0])
def points(r):
    img = np.clip(on(flat(rgb('#F2C14E')), LIT), 0, 255)
    out = np.full((H, W, 3), 236, np.uint8)
    for size, n in ((7, 6000), (4, 16000)):
        for x, y in zip(r.integers(0, W, n), r.integers(0, H, n)):
            c = img[y, x] + r.normal(0, 26, 3)
            cv2.circle(out, (int(x), int(y)), int(size * r.uniform(.6, 1)), np.clip(c, 0, 255).tolist(), -1, cv2.LINE_AA)
    return out
def lowpoly(r):
    e = cv2.GaussianBlur(edges(), (0, 0), 2) + .012 + A[..., 0] * .012
    r = np.random.default_rng(4)
    i = r.choice(W * H, 1500, replace=False, p=(e / e.sum()).ravel())
    p = np.c_[i % W, i // W].astype(float)
    p = np.r_[p, [[x, y] for x in np.linspace(0, W - 1, 9) for y in (0, H - 1)], [[x, y] for x in (0, W - 1) for y in np.linspace(0, H - 1, 7)]]
    img = on(flat(LILAC) * (.8 + .25 * (1 - Y[..., None] / H)), LIT)
    out = np.zeros((H, W, 3), np.uint8)
    for t in Delaunay(p).simplices:
        q = p[t]; cx, cy = q.mean(0).astype(int)
        cv2.fillConvexPoly(out, q.astype(np.int32), np.clip(img[max(0, cy - 2):cy + 3, max(0, cx - 2):cx + 3].mean((0, 1)), 0, 255).tolist(), cv2.LINE_AA)
    return out
def glass(r):
    r = np.random.default_rng(9)
    n = 900; p = np.c_[r.uniform(0, W, n), r.uniform(0, H, n)]
    e = cv2.GaussianBlur(edges(), (0, 0), 3) + .01
    i = r.choice(W * H, 700, replace=False, p=(e / e.sum()).ravel()); p = np.r_[p, np.c_[i % W, i // W]]
    d, k = cKDTree(p).query(np.c_[X.ravel(), Y.ravel()], 2)
    sun = np.where(((np.arctan2(Y - 190, X - 320) * 8 / np.pi).astype(int) % 2)[..., None] == 0, rgb('#F7A823'), rgb('#C8321E'))
    img = on(sun, np.clip(PIC * np.array([1.6, 1.12, 1.25]) + 6, 0, 255)).reshape(-1, 3)
    own = k[:, 0]; c = np.stack([np.bincount(own, img[:, j], len(p)) for j in range(3)], 1) / np.maximum(1, np.bincount(own, minlength=len(p)))[:, None]
    c = np.clip(c * r.uniform(.85, 1.25, (len(p), 1)), 0, 255)
    lead = smooth(1.0, 2.6, d[:, 1] - d[:, 0]).reshape(H, W)
    return mix(flat(rgb('#120E12')), c[own].reshape(H, W, 3), lead)
def blueprint(r):
    g = flat(rgb('#0F3FA8')); grid = ((X % 32 < 1) | (Y % 32 < 1)) * .22 + ((X % 160 < 1.5) | (Y % 160 < 1.5)) * .3
    e = wobble(np.maximum(edges(25, 80), edges(60, 150)), r, .5)
    g = mix(g, flat(CREAM), np.clip(grid, 0, 1)); g = mix(g, flat(rgb('#1B52C8')), A[..., 0] * .5)
    g = mix(g, flat(rgb('#FFFFFF')), np.clip(e * 1.2, 0, 1)); o = g.astype(np.uint8).copy()
    w = (255, 255, 255)
    cv2.line(o, (222, 40), (222, 440), w, 1, cv2.LINE_AA); cv2.line(o, (370, 40), (370, 440), w, 1, cv2.LINE_AA)
    cv2.arrowedLine(o, (296, 30), (224, 30), w, 1, cv2.LINE_AA, tipLength=.12); cv2.arrowedLine(o, (296, 30), (368, 30), w, 1, cv2.LINE_AA, tipLength=.12)
    cv2.circle(o, (300, 150), 128, w, 1, cv2.LINE_AA)
    return o
def pencil(r):
    g = (L * 255).astype(np.uint8); s = cv2.divide(g, 255 - cv2.GaussianBlur(255 - g, (0, 0), 7), scale=250).astype(np.float32) / 255
    n = cv2.filter2D(r.normal(size=(H, W)).astype(np.float32), -1, np.eye(17, dtype=np.float32)[::-1] / 4)
    tone = np.clip(s * .75 + SOFT * .35 + n * .16 * (1 - SOFT) + .02, 0, 1)
    paper = flat(rgb('#F3EEE2')) + r.normal(0, 3, (H, W, 1))
    e = wobble(edges(), r, .9)
    him = mix(paper, flat(rgb('#2E2D2B')), np.clip(1 - tone + e * .55, 0, 1))
    return on(mix(paper, flat(rgb('#6A6862')), np.clip(np.abs(n) - .5, 0, .35) * smooth(300, 170, np.abs(X - 330 + 14 * np.sin(Y / 9)))), him)
def stencil(r):
    m = cv2.GaussianBlur(L, (0, 0), 2.2)
    out = on(flat(rgb('#C9C2B2')), ramp(m, [.3, .5], [INK, rgb('#D92B1C'), rgb('#F1E3C4')]))
    spray = cv2.GaussianBlur((r.random((H, W)) > .985).astype(np.float32), (0, 0), .8) * 1.4
    halo = cv2.GaussianBlur(A[..., 0], (0, 0), 16) * (1 - A[..., 0])
    out = mix(out, flat(rgb('#D92B1C')), np.clip(halo * .75 + spray * halo * 2, 0, 1)).astype(np.uint8).copy()
    for x, y, l in ((222, 330, 90), (300, 402, 60), (408, 330, 120), (505, 400, 70)): cv2.line(out, (x, y), (x, y + l), (28, 43, 217), 3, cv2.LINE_AA)
    return out
def thermal(r):
    v = np.clip(SOFT * .75 + .2 + r.normal(0, .01, (H, W)), 0, 1)
    return cv2.applyColorMap((np.where(IN, v, .1 + .06 * np.sin(Y / 40)) * 255).astype(np.uint8), cv2.COLORMAP_INFERNO)
def tube(r):
    s = int(r.integers(5, 11)); img = on(flat(rgb('#0B1B3A')), LIT)
    out = np.dstack([np.roll(img[..., 0], -s, 1), img[..., 1], np.roll(img[..., 2], s, 1)])
    for _ in range(6):
        y, h = int(r.integers(0, H - 40)), int(r.integers(6, 34)); out[y:y + h] = np.roll(out[y:y + h], int(r.integers(-46, 46)), 1)
    return out * (.62 + .38 * (Y % 4 < 2))[..., None] + 8
def spiral(r):
    cx, cy = 300, 170; d = np.hypot(X - cx, Y - cy); a = np.arctan2(Y - cy, X - cx) + r.uniform(0, .5)
    arm = np.abs(((d / 7.5 - a / (2 * np.pi)) % 1) - .5) * 2
    w = np.where(IN, .14 + (1 - SOFT) * .86, .1)
    return mix(flat(YELLOW), flat(INK), smooth(-.12, .12, w - arm))
def oil(r):
    img = np.clip(on(flat(rgb('#1F4E79')) + 60 * np.sin(X[..., None] / 40 + np.sin(Y[..., None] / 30) * 2) * np.array([.3, .5, .6]), LIT), 0, 255)
    out = cv2.GaussianBlur(img, (0, 0), 6).astype(np.uint8).copy(); b = cv2.GaussianBlur(np.where(IN, L, .5 + .3 * np.sin(X / 40 + np.sin(Y / 30) * 2)).astype(np.float32), (0, 0), 4)
    gx, gy = cv2.Sobel(b, cv2.CV_32F, 1, 0), cv2.Sobel(b, cv2.CV_32F, 0, 1); an = np.arctan2(gy, gx) + np.pi / 2
    for ln, wd, n in ((15, 7, 2600), (9, 4, 6500), (5, 2, 9000)):
        xs, ys = r.integers(0, W, n), r.integers(0, H, n)
        if ln == 5: k = IN[ys, xs]; xs, ys = xs[k], ys[k]
        for x, y in zip(xs, ys):
            c = np.clip(img[y, x] * r.uniform(.84, 1.2) + r.normal(0, 7, 3), 0, 255); dx, dy = np.cos(an[y, x]) * ln, np.sin(an[y, x]) * ln
            cv2.line(out, (int(x - dx), int(y - dy)), (int(x + dx), int(y + dy)), c.tolist(), wd, cv2.LINE_AA)
    return out
def bricks(r):
    n = 16; s = cv2.resize(on(flat(YELLOW), LIT), (W // n, H // n), interpolation=cv2.INTER_AREA)
    s = np.round(s / 36) * 36; o = cv2.resize(s, (W, H), interpolation=cv2.INTER_NEAREST)
    u, v = X % n - n / 2 + .5, Y % n - n / 2 + .5; d = np.hypot(u, v)
    o = o * np.where((np.abs(u) > 7) | (np.abs(v) > 7), .78, 1)[..., None]
    return np.clip(o + (smooth(6, 4.6, d) * 16 + (np.exp(-(d - 5) ** 2) * np.where(u + v < 0, 60, -55)))[..., None], 0, 255)
def chalk(r):
    n = r.random((H, W)).astype(np.float32); n = cv2.GaussianBlur(n, (0, 0), .8); n = smooth(.36, .6, n)
    hatch = smooth(.1, .5, np.sin((X + Y) * .85 + np.sin(Y / 20)) * .5 + .5 - (1 - SOFT) * .95) * .75
    m = np.clip(cv2.dilate(wobble(edges(), r, 1), np.ones((2, 2))) + hatch * A[..., 0], 0, 1) * (.35 + .65 * n)
    dust = cv2.GaussianBlur(r.random((H, W)).astype(np.float32), (0, 0), 14); dust = (dust - dust.min()) / np.ptp(dust)
    return mix(flat(rgb('#23362D')) + dust[..., None] * 22, flat(rgb('#F5F1E4')), m)
def stitch(r):
    n = 8; s = cv2.resize(on(flat(rgb('#EFE7D6')), LIT), (W // n, H // n), interpolation=cv2.INTER_AREA)
    s = np.round(s / 30) * 30; o = cv2.resize(s, (W, H), interpolation=cv2.INTER_NEAREST)
    u, v = X % n - 3.5, Y % n - 3.5; x = np.minimum(np.abs(u - v), np.abs(u + v))
    return mix(flat(rgb('#DDD2BA')), np.clip(o * (.88 + .16 * (np.abs(u - v) < 1.4)[..., None]), 0, 255), smooth(2.6, 1.2, x))
def neon(r):
    e = cv2.dilate(edges(70, 170), np.ones((2, 2))); e = cv2.GaussianBlur(e, (0, 0), .8)
    c = np.where((X + Y * .5)[..., None] < 420, rgb('#FF3DAE'), rgb('#27E1FF'))
    brick = ((Y % 30 < 2) | ((X + (Y // 30 % 2) * 32) % 64 < 2))[..., None]
    g = np.where(brick, rgb('#120B18'), rgb('#1E1226')); k = r.uniform(.85, 1.05)
    return np.clip(g + c * (cv2.GaussianBlur(e, (0, 0), 16) * 2.1 + cv2.GaussianBlur(e, (0, 0), 5) * 1.1)[..., None] * k + (e * 235)[..., None], 0, 255)
def ascii_(r):
    o = np.zeros((H, W, 3), np.uint8); o[:] = (16, 22, 12); s = " .:-=+*#%@"; nx, ny = 8, 11
    v = cv2.resize(L * A[..., 0], (W // nx, H // ny), interpolation=cv2.INTER_AREA)
    for j in range(v.shape[0]):
        for i in range(v.shape[1]):
            c = s[min(9, int(v[j, i] * 9.5 + r.uniform(0, .6)))]
            if c != ' ': cv2.putText(o, c, (i * nx, j * ny + 9), cv2.FONT_HERSHEY_PLAIN, .72, (120, int(130 + 125 * v[j, i]), 90), 1, cv2.LINE_AA)
    return o
def wash(r):
    p = cv2.bilateralFilter(LIT.astype(np.uint8), 11, 60, 14)
    p = cv2.pyrMeanShiftFiltering(p, 12, 30).astype(np.float32)
    n = sum(cv2.resize(r.normal(size=(H // s + 2, W // s + 2)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * w for s, w in ((70, .5), (24, .3), (6, .14)))
    paper = flat(rgb('#FAF6EC')); a = np.clip(cv2.GaussianBlur(A[..., 0], (0, 0), 2) * (1 - smooth(330, 450, Y + n * 60)), 0, 1)
    pool = np.abs(cv2.GaussianBlur(a, (0, 0), 1.2) - cv2.GaussianBlur(a, (0, 0), 4)) * 1.4
    bg = smooth(.1, .32, n * .5 + .5 - np.hypot((X - 330) / 420, (Y - 210) / 300))
    out = mix(paper, flat(rgb('#8CC6D8')), bg * .55)
    return np.clip(mix(out, 255 - (255 - p) * (.86 + n[..., None] * .16), a) - pool[..., None] * 60, 0, 255)
def lino(r):
    row = np.floor(Y / 40); u = (X + (row % 2) * 40) % 80 - 40; d = np.hypot(u, (Y % 40) - 40)
    g = mix(flat(rgb('#0E6B5C')), flat(rgb('#F6E7C6')), smooth(-1, 1, 2.5 - np.abs(d - 36)) + smooth(-1, 1, 2 - np.abs(d - 22)) + smooth(-1, 1, 6 - d))
    m = cv2.GaussianBlur(L, (0, 0), 1.8) + .13 * np.sin((X * .4 + Y) * .9)
    return on(g, ramp(m, [.46], [INK, rgb('#F6E7C6')]))
def scribble(r):
    o = np.full((H, W, 3), CREAM, np.float32).copy(); d = np.clip(1 - SOFT, 0, 1) * A[..., 0] + .0
    q = d ** 1.7 + edges() * .5; q[~IN] = 0; q /= q.sum(); i = r.choice(W * H, 5200, p=q.ravel()); p = np.c_[i % W, i // W].astype(np.float32)
    left = np.ones(len(p), bool); t = cKDTree(p); k = 0; path = [k]; left[k] = False
    for _ in range(len(p) - 1):
        for m in (8, 40, 300, len(p)):
            _, c = t.query(p[k], m); c = c[left[c]]
            if len(c): break
        k = c[0]; left[k] = False; path.append(k)
    q = p[path]; cuts = np.where(np.linalg.norm(np.diff(q, axis=0), axis=1) > 34)[0] + 1
    cv2.polylines(o, [(c * 8).astype(np.int32) for c in np.split(q, cuts) if len(c) > 1], False, BLUE.tolist(), 1, cv2.LINE_AA, 3)
    return o
def dots_colour(r): return halftone(r, YELLOW, BLUE, 12, .2)

STYLES = {f.__name__.strip('_'): f for f in (halftone, screenprint, pencil, pixels, engraving, points, blueprint, glass, stencil, lowpoly, oil, neon, spiral, thermal, bricks, chalk, stitch, tube, ascii_, wash, lino, scribble, popblue, dots_colour)}

def one(name):
    out = Path(sys.argv[1])
    for take in range(3):
        img = STYLES[name](np.random.default_rng(take + 11))
        cv2.imwrite(str(out / f'{name}-{take}.jpg'), np.clip(img, 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
    return name

if __name__ == '__main__':
    cv2.setNumThreads(1); Path(sys.argv[1]).mkdir(parents=True, exist_ok=True)
    with ProcessPoolExecutor(4) as pool: print(*pool.map(one, STYLES))
