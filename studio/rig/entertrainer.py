"""The Entertrainer: the character, as 3D points on a live Synfig rig."""
import math
import re
from pathlib import Path

from synrig import Rig, add, aadd, cos, limb, mul, sin, wrap

INK, ORANGE, FOLD, YELLOW, CREAM = '#17181B', '#FF4A1C', '#C92F0B', '#FFCF33', '#FBF1DC'
SKIN, SHADE, LIP = '#A9704B', '#7F4E34', '#7A3B30'
CURL = '#3B3E48'
PITCH = 0.09  # the camera looks down on him a touch


def mark_points(step):
    """The coiled snake from utils/brandMark.ts, as loops of points in -1..1."""
    src = (Path(__file__).resolve().parents[2] / 'utils/brandMark.ts').read_text()
    d = re.search(r"SNAKE_MARK_PATH =\s*'([^']+)'", src).group(1)
    loops = []
    for sub in re.findall(r'M[^M]+', d):
        n = [float(v) for v in re.findall(r'-?\d+\.?\d*', sub)]
        pts = [(n[0], n[1])] + [(n[i + 4], n[i + 5]) for i in range(2, len(n) - 5, 6)]
        out, run, last = [pts[0]], 0, pts[0]
        for p in pts[1:]:
            run += math.dist(p, last)
            last = p
            if run >= step:
                out.append(p)
                run = 0
        if len(out) > 3:
            loops.append([((x - 120) / 120, (120 - y) / 120) for x, y in out])
    return loops


def build(bg='#C8B8FF', **kw):
    R = Rig(bg=bg, **kw)
    turn = R.dial('turn', 'angle')
    head_turn = R.dial('head_turn', 'angle')
    nod = R.dial('head_nod')
    tilt = R.dial('head_tilt')
    bob = R.dial('bob')
    blink = R.dial('blink', rest=.2)
    brow = R.dial('brow')
    mouth = R.dial('mouth')
    smile = R.dial('smile')
    glow = R.dial('glow', rest=0.0)
    arm = {}
    for s, n in ((-1, 'arm_a'), (1, 'arm_b')):
        arm[s] = [R.dial(f'{n}_{p}', 'angle', r) for p, r in (('raise', 13), ('swing', 0), ('fore_raise', 5), ('fore_swing', 16))]
    leg = {}
    for s, n in ((-1, 'leg_a'), (1, 'leg_b')):
        leg[s] = [R.dial(f'{n}_{p}', 'angle', 0) for p in ('thigh', 'shin')]

    BODY = wrap(turn)
    BACK = wrap(aadd(turn, 180))
    both = aadd(turn, head_turn)
    HEAD = wrap(both)
    HBACK = wrap(aadd(both, 180))
    NECK_Y = 4.7

    # ── projections ─────────────────────────────────────────────
    def free(p, t=BODY, head=False):
        """A rigid point. Returns screen x, screen y, depth."""
        x, y, z = p
        X = add(cos(t, x), sin(t, z))
        Z = add(cos(t, z), sin(t, mul(x, -1.0)))
        return place(X, y, Z, head)

    def place(X, y, Z, head):
        if head:
            Y = add(y, Z, -PITCH * .5)
            Y = add(Y, mul(Z, nod), -1.0)
            X = add(X, mul(tilt, add(y, -NECK_Y)))
        else:
            Y = add(y, Z, -PITCH)
        return X, add(Y, bob), Z

    def half(t, a, b):
        """Half-width of an elliptical section seen from angle t."""
        return add((a + b) / 2, cos(aadd(t, t), (a - b) / 2))

    def skin_pt(t, phi, row, head=False, lift=1.0):
        """A point painted on a form at angle phi, held at the edge once it turns away."""
        a, b, zc, y = row
        q = limb(aadd(t, phi))
        X = add(sin(q, mul(half(t, a, b), lift)), sin(t, zc))
        Z = add(cos(q, b * lift), cos(t, zc))
        return place(X, y, Z, head)

    def xy(ps):
        return [(p[0], p[1]) for p in ps]

    def silhouette(rows, t, head=False):
        R_, L_ = [], []
        for a, b, zc, y in rows:
            w, c = half(t, a, b), sin(t, zc)
            R_.append(place(add(c, w), y, 0.0, head))
            L_.append(place(add(c, w, -1.0), y, 0.0, head))
        return xy(R_ + L_[::-1])

    def shade(rows, t, frac, head=False):
        """The side away from the light: always screen right, whatever the turn."""
        R_, L_ = [], []
        for i, (a, b, zc, y) in enumerate(rows):
            w, c = half(t, a, b), sin(t, zc)
            f = frac if num_(frac) else frac[i]
            R_.append(place(add(c, w), y, 0.0, head))
            L_.append(place(add(c, w, f), y, 0.0, head))
        return xy(R_ + L_[::-1])

    num_ = lambda v: isinstance(v, (int, float))

    def interp(rows, y):
        rows = sorted(rows, key=lambda r: r[3])
        y = max(rows[0][3], min(rows[-1][3], y))
        for r0, r1 in zip(rows, rows[1:]):
            if r0[3] <= y <= r1[3]:
                k = (y - r0[3]) / (r1[3] - r0[3])
                return tuple(r0[i] + (r1[i] - r0[i]) * k for i in range(4))

    # ── floor shadow ────────────────────────────────────────────
    import math as m
    R.fill('shadow', [(1.55 * m.cos(a) + .25, .02 + .2 * m.sin(a)) for a in [i * m.pi / 6 for i in range(12)]], INK, -50, alpha=.16)

    # ── legs ────────────────────────────────────────────────────
    for s in (-1, 1):
        th, sh = leg[s]
        nm = 'A' if s < 0 else 'B'
        hip = (s * .40, 2.15, 0.0)
        knee = (s * .47, add(hip[1], cos(th, -.92)), sin(th, .92))
        ank = (s * .54, add(knee[1], cos(sh, -.74)), add(knee[2], sin(sh, .74)))
        H, K, A = (place(*(lambda q: (q[0], p[1], q[2]))(free((p[0], 0.0, p[2]))), False) for p in (hip, knee, ank))
        order = mul(H[2], .1)
        pts = xy([H, K, A])
        off = [(add(p[0], .05), p[1]) for p in pts]
        W = [1.0, .80, .66]
        R.line(f'leg {nm} fold', off, FOLD, add(order, -.31), .78, W)
        R.line(f'leg {nm}', [(add(p[0], -.02), p[1]) for p in pts], ORANGE, add(order, -.305), .70, W)

        def foot(dx, dy, dz):
            p = (add(ank[0], dx), 0.0, add(ank[2], dz))
            q = free(p)
            return place(q[0], add(ank[1], dy - .16), q[2], False)
        # over the trouser leg when he faces us, under it when he faces away
        shoe = add(add(order, -.308), cos(BODY, .02))
        R.line(f'sole {nm}', xy([foot(0, -.20, -.12), foot(s * .05, -.20, .5)]), INK, add(shoe, -.0005), .42, smooth=False)
        R.line(f'shoe {nm}', xy([foot(0, -.09, -.12), foot(s * .02, -.10, .2), foot(s * .05, -.13, .48)]), CREAM, shoe, .42, [1.0, 1.0, .9])

    # ── torso ───────────────────────────────────────────────────
    JACKET = [(.36, .34, -.04, 4.56), (.66, .42, -.04, 4.44), (1.04, .50, -.03, 4.23), (1.17, .57, 0, 3.90), (1.02, .60, .02, 3.3),
              (.86, .56, .02, 2.8), (.88, .58, .01, 2.3), (.94, .62, 0, 1.92)]
    J = lambda y: interp(JACKET, y)
    R.fill('jacket', silhouette(JACKET, BODY), ORANGE, 0, corners=(7, 8))
    R.fill('jacket shade', shade(JACKET, BODY, [.9, .8, .72, .66, .62, .60, .60, .58]), FOLD, .001, corners=(7, 8))

    # black tee showing in the open jacket
    tee = [(-44, 4.44), (-36, 4.2), (-31, 3.85), (-26, 3.3), (-18, 2.8), (-17, 2.3), (-23, 1.96), (23, 1.96), (17, 2.3), (18, 2.8), (26, 3.3), (31, 3.85), (36, 4.2), (44, 4.44)]
    R.fill('tee', xy([skin_pt(BODY, f, J(y), lift=.985) for f, y in tee]), INK, .01, corners=(6, 7, 0, 13))
    for s in (-1, 1):
        lap = [(42, 4.46), (58, 4.44), (58, 4.02), (44, 3.90), (48, 3.72), (19, 2.84), (25, 3.3), (30, 3.85)]
        R.fill('lapel', xy([skin_pt(BODY, s * f, J(y), lift=.985) for f, y in lap]), '#A82405' if s > 0 else '#E33C12', .02, smooth=.35, corners=(2, 3, 4, 5))
        R.line('pocket', xy([skin_pt(BODY, s * f, J(2.42), lift=1.0) for f in (40, 52, 64)]), FOLD if s < 0 else '#A82405', cos(aadd(BODY, s * 52), .021), .055)
    sq = [(44, 3.52), (62, 3.55), (60, 3.68), (55, 3.63), (51, 3.73), (46, 3.65)]
    R.fill('pocket square', xy([skin_pt(BODY, f, J(y), lift=1.01) for f, y in sq]), YELLOW, .022, smooth=False)
    # the back: centre seam, vent and collar
    R.line('back seam', xy([skin_pt(BACK, 0, J(y), lift=.965) for y in (4.2, 3.85, 3.3, 2.8)]), FOLD, cos(BACK, .015), .035)
    R.line('back vent', xy([skin_pt(BACK, f, J(y), lift=.94) for f, y in ((0, 2.8), (1, 2.3), (5, 1.97))]), FOLD, cos(BACK, .015), .07)
    col = [(-116, 4.46), (-60, 4.66), (0, 4.70), (60, 4.66), (116, 4.46), (100, 4.34), (50, 4.30), (0, 4.28), (-50, 4.30), (-100, 4.34)]
    R.fill('collar', xy([skin_pt(BACK, f, J(min(y, 4.55))[:3] + (y,), lift=1.06) for f, y in col]), FOLD, .03, corners=(0, 4))

    # the glowing mark
    c = (0.0, 3.50, .60)
    disc = [(c[0] + .30 * m.cos(i * m.pi / 5), c[1] + .30 * m.sin(i * m.pi / 5), c[2]) for i in range(10)]
    fz = free(c)[2]
    halo = [(c[0] + .43 * m.cos(i * m.pi / 5), c[1] + .43 * m.sin(i * m.pi / 5), c[2]) for i in range(10)]
    R.fill('mark glow', xy([free(p) for p in halo]), YELLOW, mul(fz, .05), alpha=add(.22, glow, .4))
    R.fill('mark disc', xy([free(p) for p in disc]), YELLOW, mul(fz, .052))
    for i, lp in enumerate(mark_points(9)):
        R.fill('snake mark', xy([free((c[0] + x * .235, c[1] + y * .235, c[2])) for x, y in lp]), INK if i == 0 else YELLOW, mul(fz, .054 + .001 * i), smooth=.7)

    # ── neck ────────────────────────────────────────────────────
    NK = [(.37, .36, .06, 5.0), (.35, .34, .03, 4.7), (.40, .38, 0, 4.42), (.30, .30, .06, 4.30)]
    R.fill('neck', silhouette(NK, BODY), SHADE, .025)

    # ── arms ────────────────────────────────────────────────────
    for s in (-1, 1):
        r1, s1, r2, s2 = arm[s]
        nm = 'A' if s < 0 else 'B'
        L1, L2 = 1.0, .86

        def step(o, r, w, L):
            return (add(o[0], sin(r, s * L)), add(o[1], cos(w, cos(r, -L))), add(o[2], sin(w, cos(r, L))))
        S = (s * .98, 3.86, 0.0)
        E_ = step(S, r1, s1, L1)
        Wr = step(E_, r2, s2, L2)
        Hd = step(E_, r2, s2, L2 + .30)
        Tp = step(E_, r2, s2, L2 + .44)

        def put(p, dx=0):
            q = free((add(p[0], dx), 0.0, p[2]))
            return place(q[0], p[1], q[2], False)
        s_, e_, w_, h_, t_ = (put(p) for p in (S, E_, Wr, Hd, Tp))
        d = add(add(mul(e_[2], .3), mul(w_[2], .7)), .06)
        out = mul(add(h_[2], e_[2], -1.0), .03)  # a hand held out to us comes in front of its sleeve
        arm_pts = xy([s_, e_, w_])
        R.line(f'arm {nm} fold', [(add(x, .045), y) for x, y in arm_pts], FOLD, d, .58, [.94, .86, .76], smooth=.6)
        R.line(f'arm {nm}', [(add(x, -.03), y) for x, y in arm_pts], ORANGE, add(d, .002), .50, [.94, .86, .76], smooth=.6)
        # hand: palm, fingers, thumb
        R.line(f'cuff {nm}', xy([put(step(E_, r2, s2, L2 + .08)), put(step(E_, r2, s2, L2 + .19))]), INK, add(add(d, .0025), out, .9), .38, smooth=False, round_ends=False)
        R.line(f'hand {nm}', xy([put(step(E_, r2, s2, L2 + .2)), h_, t_]), SKIN, add(add(d, -.002), out), .36, [.8, 1.08, .92])
        th0, th1 = step(E_, r2, s2, L2 + .14), step(E_, r2, s2, L2 + .36)
        R.line(f'thumb {nm}', xy([put(th0), put((th1[0], th1[1], add(th1[2], .19)))]), SKIN, add(add(d, -.0021), out), .14)

    # ── head ────────────────────────────────────────────────────
    SK = [(.30, .30, .02, 6.78), (.74, .74, 0, 6.58), (.93, .95, 0, 6.15), (.94, .98, .02, 5.7), (.88, .93, .05, 5.3), (.72, .76, .13, 4.95), (.44, .44, .26, 4.68), (.16, .16, .36, 4.60)]
    K_ = lambda y: interp(SK, y)
    H0 = .10
    fh = lambda p: free(p, HEAD, True)
    R.fill('face', silhouette(SK, HEAD, True), SKIN, H0)
    R.fill('face shade', shade(SK, HEAD, [.97, .90, .85, .82, .80, .76, .6, .4], True), SHADE, H0 + .001)

    def on(f, y, t=HEAD, lift=1.0):
        return skin_pt(t, f, K_(y)[:3] + (y,), True, lift)

    CHIN = (0, 4.74, .74)
    FD = add(H0 + .0205, mul(fh(CHIN)[2], .4))
    # beard: one crisp shape, sideburn to sideburn
    beard = [(-86, 5.95), (-92, 5.3), (-80, 4.88), (-52, 4.67), (-20, 4.61), (0, 4.61), (20, 4.61), (52, 4.67), (80, 4.88), (92, 5.3), (86, 5.95), (72, 5.86), (66, 5.42), (50, 5.10), (34, 5.02),
             (27, 5.16), (13, 5.29), (0, 5.24), (-13, 5.29), (-27, 5.16), (-34, 5.02), (-50, 5.10), (-66, 5.42), (-72, 5.86)]
    ps = [on(f, y, lift=1.045) for f, y in beard]
    R.fill('beard', xy(ps), INK, H0 + .02, smooth=.85)
    for s in (-1, 1):  # clean notches beside the soul patch
        n = [(s * f, y) for f, y in ((9, 4.92), (24, 5.0), (21, 4.86), (11, 4.84))]
        R.fill('chin notch', xy([on(f, y, lift=1.05) for f, y in n]), SKIN, add(FD, .001))
    lip = [(-20, 5.05), (-10, 5.075), (0, 5.06), (10, 5.075), (20, 5.05)]
    lipL = [(12, 4.99), (0, 4.965), (-12, 4.99)]
    up = []
    for f, y in lip:
        p = on(f, y, lift=1.06)
        up.append((p[0], add(p[1], mul(smile, abs(f) / 20 * .10))))
    dn = []
    for f, y in lipL:
        p = on(f, y, lift=1.06)
        dn.append((p[0], add(add(p[1], mouth, -.17), smile, .02)))
    R.fill('lips', up + dn, LIP, add(FD, .0015))
    R.fill('mouth', [(mul(1.0, x), add(y, -.028)) for x, y in up[1:4]] + [(x, add(y, .035)) for x, y in dn], INK, add(FD, .002))
    # ears
    for s in (-1, 1):
        ear = [(s * (.94 + .07 * m.cos(a)), 5.50 + .21 * m.sin(a), -.06 + .14 * m.cos(a)) for a in [i * m.pi / 4 for i in range(8)]]
        q = [fh(p) for p in ear]
        R.fill('ear', xy(q), SHADE, add(H0 + .01, mul(fh((s * .94, 5.5, 0))[2], .2)))

    # nose, moustache and chin are volumes, so they hold up in profile
    tip = fh((0, 5.36, 1.27))
    nd = add(mul(tip[2], .38), .015)  # under the near lens, over the far one
    for col, dx, k in ((SHADE, .035, 0), (SKIN, -.03, .004)):
        g = 1.0 if k == 0 else .86
        sh = lambda ps: [(add(p[0], dx), p[1]) for p in (fh(q_) for q_ in ps)]
        for s in (-1, 1):
            R.dot('nostril', sh([(s * .155, 5.36, 1.0)])[0], .115 * g, col, add(nd, k))
        R.line('nose', sh([(0, 5.84, .93), (0, 5.60, 1.06), (0, 5.42, 1.13)]), col, add(nd, k + .001), .27 * g, [.55, .8, 1.15])
    for s in (-1, 1):
        ms = [fh(q_) for q_ in ((s * .02, 5.235, 1.10), (s * .22, 5.20, 1.05), (s * .43, 5.02, .93))]
        R.line('moustache', [ms[0][:2], ms[1][:2], (ms[2][0], add(ms[2][1], smile, .06))], INK, add(mul(ms[1][2], .4), .0), .17, [.9, 1.1, .5])
    R.dot('chin', fh(CHIN)[:2], .225, INK, FD)

    # brows, eyes, glasses
    for s in (-1, 1):
        ex, ey, r = s * .40, 5.70, .30
        dep = mul(fh((ex, ey, .98))[2], .5)
        curve = lambda x: 1.05 - .42 * abs(x) ** 1.8
        ring = [(ex + r * 1.08 * m.cos(a), ey + r * .93 * m.sin(a) - (.03 if m.sin(a) < 0 else 0), curve(ex + r * 1.08 * m.cos(a))) for a in [i * m.pi / 5 for i in range(10)]]
        rq = xy([fh(p) for p in ring])
        R.fill('lens', rq, YELLOW, add(dep, .03))
        up_ = mul(brow, .13) if s > 0 else mul(brow, -.02)
        # eye: a heavy lid and a pupil beneath it
        lid = [fh((ex + dx, ey + .03 + .028 * (1 - (dx / .19) ** 2), curve(ex + dx))) for dx in (-.19, 0, .19)]
        lidq = [(p[0], add(p[1], blink, -.07 * (1 if i != 1 else 1.7))) for i, p in enumerate(lid)]
        pu = [(ex + .092 * m.cos(a), .10 * m.sin(a), curve(ex)) for a in [i * m.pi / 4 for i in range(8)]]
        open_ = add(1.0, blink, -.98)
        pq = []
        for (px, dy, pz) in pu:
            p = fh((px, ey - .035, pz))
            pq.append((p[0], add(p[1], mul(open_, min(dy, .07)))))
        R.fill('pupil', pq, INK, add(dep, .032))
        R.line('eyelid', lidq, INK, add(dep, .033), .062, [.7, 1.1, .7])
        R.line('rim', rq, INK, add(dep, .034), .055, loop=True)
        b = [(s * .13, 6.02, 1.0), (s * .38, 6.13, .98), (s * .68, 6.01, .84)]
        R.line('brow', [(p[0], add(p[1], up_)) for p in (fh(q_) for q_ in b)], INK, add(dep, .036), .135, [.95, 1.05, .45])
        side = [(s * .72, 5.76, .82), (s * .92, 5.74, .42), (s * 1.0, 5.68, -.05)]
        R.line('temple', xy([fh(p) for p in side]), INK, add(H0 + .012, mul(fh((s * .9, 5.7, .35))[2], .3)), .05)
    R.line('bridge', xy([fh(p) for p in ((-.10, 5.72, 1.06), (0, 5.77, 1.10), (.10, 5.72, 1.06))]), INK, add(mul(fh((0, 5.7, 1.0))[2], .5), .034), .055)

    # hair: a cap round the back, then curls standing off it in 3D
    cap = [(-100, 5.95), (-104, 5.4), (-90, 4.95), (-45, 4.80), (0, 4.76), (45, 4.80), (90, 4.95), (104, 5.4), (100, 5.95), (110, 6.4), (100, 6.72), (0, 6.80), (-100, 6.72), (-110, 6.4)]
    R.fill('hair cap', xy([on(f, y, HBACK, 1.05) for f, y in cap]), INK, H0 + .03)
    crown = [(0, 6.72, .52, .40), (60, 6.74, .56, .42), (120, 6.74, .60, .44), (180, 6.74, .62, .46), (-120, 6.74, .60, .44), (-60, 6.74, .56, .42),
             (95, 6.25, .84, .36), (140, 6.2, .84, .44), (180, 6.2, .84, .46), (-140, 6.2, .84, .44), (-95, 6.25, .84, .36),
             (120, 5.6, .86, .36), (160, 5.55, .84, .40), (-160, 5.55, .84, .40), (-120, 5.6, .86, .36)]
    pol = lambda az, r, y: (r * m.sin(m.radians(az)), y, r * m.cos(m.radians(az)))
    for az, y, rad, r in crown:
        p = fh(pol(az, rad, y))
        R.dot('hair mass', p[:2], r, INK, add(p[2], .10))

    def lock(path, width, taper, shine=True, lift=.12):
        ps = [fh(pol(*q_)) for q_ in path]
        mid = ps[len(ps) // 2 - 1]
        d = add(mul(add(mid[2], ps[len(ps) // 2][2]), .5), lift)
        R.line('lock', xy(ps), INK, d, width, taper)
        if shine:
            # one loose stroke along the lock, so the hair reads as it turns
            hs = [fh(pol(az + 5, r + .02, y + .05)) for az, r, y in path[1:4]]
            R.line('lock light', xy(hs), CURL, add(d, .05), .055, [.3, 1, .3])

    # Loose waves falling from the crown to the jaw, every one a bit different.
    rng = __import__('random').Random(4)
    for i, az in enumerate([80, 96, 112, 132, 152, 174, -164, -142, -122, -106, -92, -80]):
        w = rng.uniform(5, 12)
        front = abs(az) < 95
        end = 5.12 + rng.uniform(-.14, .12) + (.18 if front else 0)
        k = rng.uniform(-.05, .07)
        lock([(az * .9, .50, 6.96 + k), (az + w, .96, 6.70 + k), (az - w, 1.12 + k * .5, 6.16), (az + w, 1.08, 5.62),
              (az - w * .5, 1.06, end), (az - w * 1.7, 1.20, end - .16), (az - w * 2.3, 1.33, end)],
             .52, [.8, 1.05, 1.0, .92, .74, .46, .1], shine=False)

    # Curls breaking the outline, in rows that never line up.
    def curl(az, rad, y, r, turn_):
        c0 = fh(pol(az, rad, y))
        d = add(c0[2], .14)
        R.dot('curl', c0[:2], r, INK, d)
        arc = [(add(c0[0], r * .62 * m.cos(turn_ + k)), add(c0[1], r * .62 * m.sin(turn_ + k))) for k in (0, .8, 1.6, 2.4)]
        R.line('curl light', arc, CURL, add(d, .05), .05, [.3, 1, 1, .3])
    for y, rad, r, n, a0 in ((6.98, .62, .30, 6, 98), (6.62, .98, .29, 8, 82), (6.18, 1.17, .28, 9, 74), (5.74, 1.20, .27, 9, 90), (5.34, 1.14, .25, 8, 84)):
        for i in range(n):
            az = a0 + (360 - 2 * a0) * i / (n - 1)
            curl(az + rng.uniform(-6, 6), rad + rng.uniform(-.07, .07), y + rng.uniform(-.11, .11), r * rng.uniform(.82, 1.18), rng.uniform(-.2, 1.5))
    # The front is swept up and over from a parting on his left.
    lock([(34, .74, 6.74), (8, .86, 7.02), (-24, .92, 7.06), (-50, 1.02, 6.78), (-72, 1.12, 6.36), (-88, 1.20, 5.98), (-84, 1.34, 5.78)], .54, [.6, 1.0, 1.1, 1.0, .85, .5, .08], lift=.35)
    lock([(38, .80, 6.62), (12, .93, 6.76), (-18, .97, 6.78), (-44, 1.02, 6.52), (-60, 1.10, 6.18), (-57, 1.17, 5.98)], .34, [.5, 1.0, 1.1, 1.0, .6, .1], lift=.38)
    lock([(24, .74, 6.80), (46, .86, 6.96), (66, 1.00, 6.72), (80, 1.12, 6.30), (88, 1.20, 5.92), (82, 1.34, 5.74)], .50, [.6, 1.0, 1.1, .95, .6, .08], lift=.33)
    # and one strand that never behaves
    lock([(14, .92, 6.68), (-2, 1.03, 6.52), (-20, 1.05, 6.36), (-30, 1.05, 6.20), (-24, 1.10, 6.10)], .12, [.9, 1, .9, .6, .1], shine=False, lift=.5)
    return R
