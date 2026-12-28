"""The Entertrainer: the character, as 3D points on a live Synfig rig."""
import math as m
import random

from synrig import Rig, add, aadd, cos, limb, mul, sin, wrap

INK = '#15151A'
SKIN, SHADE, STUBBLE, LIP = '#A0673F', '#7F4B2E', '#6E4431', '#8E4A3C'
HAIR, HAIR_LIGHT, BEARD = '#2B2D38', '#5B6072', '#22232B'
TEE, TEE_SHADE, TEE_RIB = '#363944', '#262830', '#4A4E5C'
GREY, GREY_SHADE = '#A3A7B2', '#80848F'
CREAM, IRIS, SHOE, STEEL = '#FFFDF6', '#4A2A18', '#4A3026', '#C9CED8'
PAPER, BLUE = '#EFE8D6', '#9CC7DE'
LINE = .036  # ink weight on the body
PITCH = 0.09  # the camera looks down on him a touch
HEAD_SIZE = .90


def build(bg=PAPER, **kw):
    R = Rig(bg=bg, **kw)
    turn = R.dial('turn', 'angle')
    head_turn = R.dial('head_turn', 'angle')
    nod = R.dial('head_nod')
    tilt = R.dial('head_tilt')
    bob = R.dial('bob')
    blink = R.dial('blink', rest=.34)
    look = R.dial('look')
    brow = R.dial('brow')
    mouth = R.dial('mouth')
    smile = R.dial('smile')
    arm = {}
    for s, n in ((-1, 'arm_a'), (1, 'arm_b')):
        arm[s] = [R.dial(f'{n}_{p}', 'angle', r) for p, r in (('raise', 17), ('swing', 0), ('fore_raise', 5), ('fore_swing', 16))]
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
        if t in (BACK, HBACK):
            zc = -zc  # rows lean toward the front, whichever side we paint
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

    face = lambda t, d: add(cos(t, d * 1.25), -d * .25)

    num_ = lambda v: isinstance(v, (int, float))

    def interp(rows, y):
        rows = sorted(rows, key=lambda r: r[3])
        y = max(rows[0][3], min(rows[-1][3], y))
        for r0, r1 in zip(rows, rows[1:]):
            if r0[3] <= y <= r1[3]:
                k = (y - r0[3]) / (r1[3] - r0[3])
                return tuple(r0[i] + (r1[i] - r0[i]) * k for i in range(4))

    # ── backdrop: a rough blue panel on cream paper ─────────────
    rng = random.Random(3)
    edge = []
    for x0, ys in ((-3.3, [-1.3 + .37 * i for i in range(26)]), (3.9, [8.0 - .37 * i for i in range(26)])):
        edge += [(x0 + rng.uniform(-.10, .10), y) for y in ys]
    R.fill('panel', edge, BLUE, -90, smooth=.4)
    for _ in range(9):
        y = rng.uniform(-1, 7)
        x = rng.choice((-3.3, 3.9)) + rng.uniform(-.2, .2)
        R.line('panel brush', [(x, y), (x + rng.uniform(-.05, .05), y + rng.uniform(.5, 1.3))], rng.choice((PAPER, BLUE)), -89, .07, [.3, 1])
    FLOOR = -1.13
    R.fill('shadow', [(1.55 * m.cos(a) + .22, FLOOR + .03 + .17 * m.sin(a)) for a in [i * m.pi / 6 for i in range(12)]], INK, -50, alpha=.20)

    # ── slacks and shoes ────────────────────────────────────────
    for s in (-1, 1):
        th, sh = leg[s]
        nm = 'A' if s < 0 else 'B'
        hip = (s * .40, 1.95, 0.0)
        knee = (s * .47, add(hip[1], cos(th, -1.30)), sin(th, 1.30))
        ank = (s * .56, add(knee[1], cos(sh, -1.32)), add(knee[2], sin(sh, 1.32)))
        H, K, A = (place(*(lambda q: (q[0], p[1], q[2]))(free((p[0], 0.0, p[2]))), False) for p in (hip, knee, ank))
        order = mul(H[2], .1)
        pts = xy([H, K, A])
        W = [1.0, .76, .74]
        R.line(f'leg {nm} shade', pts, GREY_SHADE, add(order, -.31), .82, W, round_ends=False, ink=LINE, smooth=.8)
        R.line(f'leg {nm}', [(add(p[0], -.055), p[1]) for p in pts], GREY, add(order, -.305), .70, W, round_ends=False, smooth=.8)
        R.line(f'knee fold {nm}', [(add(K[0], .20), add(K[1], .10)), (add(K[0], .02), add(K[1], .0)), (add(K[0], -.06), add(K[1], .04))], INK, add(order, -.304), .035, [1, .8, .1])
        R.line(f'hem fold {nm}', [(add(A[0], -.22), add(A[1], .20)), (add(A[0], -.02), add(A[1], .13)), (add(A[0], .12), add(A[1], .17))], INK, add(order, -.304), .032, [1, .8, .1])

        def foot(dx, dy, dz):
            q = free((add(ank[0], dx), 0.0, add(ank[2], dz)))
            return place(q[0], add(ank[1], dy), q[2], False)
        shoe = add(add(order, -.318), cos(BODY, .006))
        R.line(f'sole {nm}', xy([foot(0, -.27, -.18), foot(s * .10, -.29, .66)]), INK, add(shoe, -.0015), .40, smooth=False)
        R.line(f'shoe {nm}', xy([foot(0, -.10, -.14), foot(s * .04, -.14, .22), foot(s * .10, -.21, .66)]), SHOE, shoe, .37, [1.0, 1.0, .92], ink=LINE)
        R.line(f'shoe light {nm}', xy([foot(s * .05, -.09, .44), foot(s * .09, -.13, .70)]), '#8A6250', add(shoe, .0004), .055, [.3, 1])

    # ── body: broad shoulders, narrow waist ─────────────────────
    HIPS = [(.80, .52, .02, 2.16), (.80, .50, .02, 2.0), (.77, .44, 0, 1.75), (.66, .36, 0, 1.52)]
    R.fill('hips ink', silhouette([(a + .035, b + .035, c, y) for a, b, c, y in HIPS], BODY), INK, -.42, corners=(0, 7))
    R.fill('hips', silhouette(HIPS, BODY), GREY, -.02, corners=(0, 3, 4, 7))
    R.fill('hips shade', shade(HIPS, BODY, [.72, .72, .78, .9]), GREY_SHADE, -.019, corners=(0, 3, 4, 7))
    R.line('fly', xy([skin_pt(BODY, f, interp(HIPS, y), lift=.97) for f, y in ((3, 2.0), (4, 1.72), (0, 1.50))]), INK, face(BODY, .012), .03, [1, 1, .4])

    TORSO = [(.36, .34, -.05, 4.60), (.70, .42, -.05, 4.44), (1.08, .52, -.03, 4.22), (1.26, .64, .02, 3.86), (1.18, .69, .07, 3.35),
             (.95, .60, .05, 2.82), (.84, .55, .03, 2.38), (.90, .59, .02, 1.94)]
    J = lambda y: interp(TORSO, y)
    R.fill('tee', silhouette(TORSO, BODY), TEE, 0, corners=(7, 8), ink=.058)
    R.fill('tee shade', shade(TORSO, BODY, [.9, .86, .82, .78, .74, .70, .68, .68]), TEE_SHADE, .0002, corners=(7, 8))
    R.fill('neckline', xy([skin_pt(BODY, f, J(y)[:3] + (y,), lift=.985) for f, y in ((-62, 4.56), (-40, 4.42), (-18, 4.30), (0, 4.27), (18, 4.30), (40, 4.42), (62, 4.56))]), SHADE, .0122, corners=(0, 6))
    # the collar is a ring in four pieces, so the far side can hide behind the neck
    for s in (-1, 1):
        fr = [skin_pt(BODY, s * f, J(y)[:3] + (y,), lift=.99) for f, y in ((0, 4.24), (18, 4.27), (40, 4.37), (62, 4.47), (90, 4.52))]
        R.line('collar', xy(fr), TEE_RIB, face(aadd(BODY, s * 40), .016), .07, ink=.022, round_ends=False)
        bk = [skin_pt(BACK, s * f, J(y)[:3] + (y,)) for f, y in ((0, 4.38), (28, 4.39), (60, 4.44), (90, 4.52))]
        R.line('collar back', xy(bk), TEE_RIB, face(aadd(BACK, s * 40), .018), .07, ink=.022, round_ends=False)
    for s in (-1, 1):
        R.line('chest line', xy([skin_pt(BODY, s * f, J(y), lift=.97) for f, y in ((8, 3.40), (28, 3.27), (48, 3.36), (62, 3.58))]), INK, face(aadd(BODY, s * 34), .02), .042, [.1, 1, 1, .1])
        R.line('waist line', xy([skin_pt(BODY, s * f, J(y), lift=.97) for f, y in ((72, 2.66), (50, 2.50), (30, 2.46))]), INK, face(aadd(BODY, s * 50), .02), .042, [1, .8, .1])
        R.line('hem line', xy([skin_pt(BODY, s * f, J(y), lift=.97) for f, y in ((66, 2.16), (46, 2.10))]), INK, face(aadd(BODY, s * 55), .02), .036, [1, .1])
        R.line('shoulder blade', xy([skin_pt(BACK, s * f, J(y), lift=.97) for f, y in ((44, 3.98), (32, 3.66), (36, 3.36))]), INK, face(aadd(BACK, s * 34), .02), .042, [.1, 1, .1])
        R.line('back waist', xy([skin_pt(BACK, s * f, J(y), lift=.97) for f, y in ((64, 2.6), (42, 2.46), (24, 2.44))]), INK, face(aadd(BACK, s * 42), .02), .04, [1, .8, .1])

    # ── neck ────────────────────────────────────────────────────
    NK = [(.40, .40, .06, 5.1), (.38, .38, .03, 4.76), (.42, .38, -.02, 4.50), (.36, .32, .02, 4.36)]
    R.fill('neck', silhouette(NK, BODY), SHADE, .0125, ink=.05)

    # ── arms ────────────────────────────────────────────────────
    for s in (-1, 1):
        r1, s1, r2, s2 = arm[s]
        nm = 'A' if s < 0 else 'B'
        L1, L2 = 1.12, 1.0

        def step(o, r, w, L):
            return (add(o[0], sin(r, mul(L, s))), add(o[1], cos(w, cos(r, mul(L, -1.0)))), add(o[2], sin(w, cos(r, L))))
        S = (s * 1.08, 3.88, 0.0)
        E_ = step(S, r1, s1, L1)
        along = lambda L: step(E_, r2, s2, L)

        def put(p):
            q = free((p[0], 0.0, p[2]))
            return place(q[0], p[1], q[2], False)
        s_, e_, w_, palm = put(S), put(E_), put(along(L2)), along(L2 + .30)
        h_ = put(palm)
        du = add(mul(e_[2], .5), .08)
        d = add(add(mul(e_[2], .3), mul(w_[2], .7)), .06)
        out = mul(add(h_[2], e_[2], -1.0), .03)  # a hand held out to us comes in front of its sleeve
        up = xy([s_, put(step(S, r1, s1, L1 * .5)), e_])
        fore = xy([put(along(.26)), put(along(L2 * .55)), w_])
        sl = xy([put(along(.02)), put(along(.25))])
        # one ink line round the whole sleeve, then its fills
        R.line(f'arm {nm} shade', up, TEE_SHADE, du, .60, [.98, 1.0, .82], ink=LINE)
        R.line(f'arm {nm}', [(add(x, -.05), y) for x, y in up], TEE, add(du, .002), .49, [.98, 1.0, .82])
        R.line(f'forearm {nm} shade', fore, SHADE, d, .42, [1.0, .94, .64], ink=LINE)
        R.line(f'forearm {nm}', [(add(x, -.035), y) for x, y in fore], SKIN, add(d, .002), .34, [1.0, .94, .64])
        R.line(f'sleeve {nm} shade', xy([put(along(.07)), put(along(.25))]), TEE_SHADE, add(d, .003), .50, [.98, .98], smooth=False, round_ends=False)
        R.line(f'sleeve {nm}', [(add(x, -.05), y) for x, y in sl], TEE, add(d, .0035), .40, [.98, .98], smooth=False, round_ends=False)
        R.line(f'sleeve edge {nm}', xy([put(along(.21)), put(along(.29))]), TEE_RIB, add(d, .005), .50, smooth=False, round_ends=False, ink=.028)
        R.line(f'elbow fold {nm}', [(add(e_[0], .16), add(e_[1], .06)), (add(e_[0], .0), add(e_[1], -.01)), (add(e_[0], -.1), add(e_[1], .04))], INK, add(d, .0055), .036, [1, .8, .1])
        band = xy([put(along(L2 - .13)), put(along(L2 - .03))])
        if s > 0:
            R.line('watch strap', band, STEEL, add(d, .0045), .31, smooth=False, round_ends=False, ink=.024)
            f0 = along(L2 - .08)
            wq = put((add(f0[0], .12), f0[1], add(f0[2], .06)))
            R.dot('watch', wq[:2], .12, STEEL, add(add(wq[2], w_[2], -1.0), add(d, -.05)), ink=.024)
            R.dot('watch face', wq[:2], .07, CREAM, add(add(wq[2], w_[2], -1.0), add(d, -.049)))
        else:
            for i in range(5):  # the bead bracelet from the portrait
                b0 = along(L2 - .08)
                k_ = (i - 2) * .062
                R.dot('bead', put((add(b0[0], cos(r2, k_)), add(b0[1], sin(r2, cos(s2, k_ * s))), b0[2]))[:2], .042, STEEL, add(d, .0045 + .0001 * i), ink=.016)
        # a real cartoon hand: four inked fingers and a thumb
        hd = add(add(d, .008), out)
        for i, (sp, long_) in enumerate(((-15, .27), (-5, .31), (6, .28), (18, .22))):
            side = (i - 1.5) * .083
            root = (add(palm[0], cos(r2, side * s)), add(palm[1], cos(s2, sin(r2, side))), add(palm[2], sin(s2, sin(r2, -side))))
            tipp = step(root, aadd(r2, sp * .7), s2, long_)
            R.line(f'finger {nm}{i}', xy([put(root), put(tipp)]), SKIN, add(hd, .0012 * (3 - i)), .118, [1.0, .86], smooth=False, ink=.024)
        R.line(f'palm {nm} ink', xy([put(along(L2 + .06)), h_]), INK, add(hd, -.0012), .40, [.80, 1.0])
        R.line(f'palm {nm}', xy([put(along(L2 + .02)), h_]), SKIN, add(hd, .0048), .335, [.76, 1.0])
        t0, t1 = along(L2 + .12), along(L2 + .40)
        R.line(f'thumb {nm}', xy([put(t0), put((t1[0], t1[1], add(t1[2], .25)))]), SKIN, add(hd, .0065), .135, [1.05, .85], ink=.024, behind=.002)

    # ── head ────────────────────────────────────────────────────
    R.scale = (HEAD_SIZE, NECK_Y, .22)
    SK = [(.28, .30, 0, 6.84), (.66, .76, 0, 6.66), (.83, .95, 0, 6.25), (.85, .97, .02, 5.75), (.81, .92, .05, 5.30), (.72, .82, .12, 4.92), (.52, .60, .22, 4.60), (.24, .28, .34, 4.42)]
    K_ = lambda y: interp(SK, y)
    H0 = .10
    fh = lambda p: free(p, HEAD, True)
    R.fill('face', silhouette(SK, HEAD, True), SKIN, H0, ink=.062)
    R.fill('face shade', shade(SK, HEAD, [.97, .93, .88, .86, .84, .80, .7, .5], True), SHADE, H0 + .0002)

    def on(f, y, t=HEAD, lift=1.0):
        return skin_pt(t, f, K_(y)[:3] + (y,), True, lift)

    # light stubble along the jaw, then a trimmed chin beard joined to the moustache
    CHIN = (0, 4.62, .74)
    cz = fh(CHIN)[2]
    FD = add(H0 + .03, mul(cz, .4))
    stub = [(-84, 5.75), (-94, 5.3), (-90, 4.95), (-60, 4.62), (-30, 4.48), (0, 4.45), (30, 4.48), (60, 4.62), (90, 4.95), (94, 5.3), (84, 5.75), (76, 5.7), (72, 5.25), (55, 4.95), (34, 4.86), (0, 4.8), (-34, 4.86), (-55, 4.95), (-72, 5.25), (-76, 5.7)]
    R.fill('stubble', xy([on(f, y, lift=.985) for f, y in stub]), STUBBLE, H0 + .0008, smooth=.85)
    gz = lambda f, y: on(f, y, lift=1.05)
    goat = [(-41, 5.12), (-45, 4.86), (-42, 4.62), (-24, 4.44), (0, 4.385), (24, 4.44), (42, 4.62), (45, 4.86), (41, 5.12), (31, 5.08), (27, 4.88), (11, 4.80), (7, 4.88), (0, 4.90), (-7, 4.88), (-11, 4.80), (-27, 4.88), (-31, 5.08)]
    R.fill('chin beard', xy([gz(f, y) for f, y in goat]), BEARD, FD, smooth=.8, ink=.035)
    R.dot('chin', fh((0, 4.60, .70))[:2], .20, BEARD, add(FD, -.0012), ink=.03)
    for s in (-1, 1):
        ms = [fh(q_) for q_ in ((s * .01, 5.225, 1.10), (s * .20, 5.20, 1.06), (s * .37, 5.07, .97), (s * .44, 4.94, .88))]
        R.line('moustache', [ms[0][:2], ms[1][:2], (ms[2][0], add(ms[2][1], smile, .05)), (ms[3][0], add(ms[3][1], smile, .05))], BEARD, add(add(mul(ms[1][2], .4), .012), 0.0), .17, [.85, 1.1, .9, .5], ink=.026)
    lip = [(-23, 5.03), (-11, 5.065), (0, 5.05), (11, 5.065), (23, 5.03)]
    lipL = [(15, 5.005), (0, 4.985), (-15, 5.005)]
    up = []
    for f, y in lip:
        p = on(f, y, lift=1.07)
        up.append((p[0], add(p[1], mul(smile, abs(f) / 23 * .11))))
    dn = []
    for f, y in lipL:
        p = on(f, y, lift=1.07)
        dn.append((p[0], add(add(p[1], mouth, -.19), smile, .025)))
    ld = add(FD, .012)
    R.fill('mouth', up + dn, '#5A1F1C', ld, ink=.034)
    R.fill('teeth', [(x, add(y, -.012)) for x, y in up[1:4]] + [(x, add(add(y, -.045), mouth, -.045)) for x, y in up[1:4]][::-1], CREAM, add(ld, .0008), smooth=.6, alpha=mul(mouth, .999))
    low = [on(f, y, lift=1.07) for f, y in ((-13, 4.925), (0, 4.90), (13, 4.925))]
    R.line('lower lip', [(p[0], add(p[1], mouth, -.19)) for p in low], LIP, add(ld, -.0008), .085, [.4, 1, .4])

    # ears
    for s in (-1, 1):
        z = fh((s * .9, 5.5, 0))[2]
        ed = add(H0 + .04, mul(z, 1.25))
        oval = lambda k, dx=0: xy([fh((s * (.89 + dx + .09 * m.cos(a)), 5.53 + .25 * k * m.sin(a), -.08 - .16 * k * m.cos(a) - .03 * m.sin(a))) for a in [i * m.pi / 4 for i in range(8)]])
        R.fill('ear', oval(1.0), SKIN if s < 0 else SHADE, ed, ink=.042)
        R.fill('ear hollow', oval(.52, .03), SHADE if s < 0 else '#5E3420', add(ed, .0006))

    # nose: strong and rounded, inked only from the bridge down
    tip = fh((0, 5.40, 1.30))
    nd = add(mul(tip[2], .38), .02)
    npts = lambda ps, dx: [(add(p[0], dx), p[1]) for p in (fh(q_) for q_ in ps)]
    ridge = ((0, 5.90, .92), (0, 5.62, 1.10), (0, 5.42, 1.22))
    for col, dx, dy, g, k in ((INK, .012, -.012, .034, 0), (SHADE, .02, 0, 0, .001), (SKIN, -.03, .012, -.022, .002)):
        for s in (-1, 1):
            q = npts([(s * .165, 5.385, 1.02)], dx)[0]
            R.dot('nostril', (q[0], add(q[1], dy)), .105 + g, col, add(nd, k))
        ps = ridge if col != INK else ((0, 5.66, 1.05), (0, 5.55, 1.13), (0, 5.42, 1.22))
        R.line('nose', [(x, add(y, dy)) for x, y in npts(ps, dx)], col, add(nd, k), .29 + 2 * g, [.5, .72, 1.1] if col != INK else [.55, .82, 1.1])

    # eyes: large, half-lidded, behind thin silver aviators
    curve = lambda x: 1.03 - .46 * abs(x) ** 1.7
    for s in (-1, 1):
        ex, ey = s * .335, 5.74
        dep = mul(fh((ex, ey, .98))[2], .5)
        at = lambda dx, dy: fh((ex + s * dx, ey + dy, curve(ex + s * dx)))
        topa = [(-.205, .0), (-.13, .13), (0, .175), (.13, .14), (.215, .025)]
        bot = [(.13, -.115), (0, -.15), (-.13, -.115)]
        ring = xy([at(*p) for p in topa + bot])
        R.fill('eye', ring, CREAM, add(dep, .026), ink=.03, swell=.2)
        gx = mul(look, .07)
        for nme, r_, col, dd, ox, oy in (('iris', .098, IRIS, .0268, 0, 0), ('pupil', .055, INK, .0271, 0, 0), ('glint', .024, CREAM, .0274, -.032, .035)):
            rnd = []
            for a in [i * m.pi / 5 for i in range(10)]:
                p = fh((add(gx, ex - s * .02 + ox + r_ * m.cos(a)), ey - .01, curve(ex)))
                rnd.append((p[0], add(p[1], oy + r_ * m.sin(a))))
            R.fill(nme, rnd, col, add(dep, dd))
        # the lid slides from the top of the eye to the bottom
        low_ = [((-.205), .0, 0.0), (-.13, .13, -.245), (0, .175, -.325), (.13, .14, -.255), (.215, .025, 0.0)]
        lidb = []
        for dx, y0, drop in low_:
            p = at(dx, y0)
            lidb.append((p[0], add(p[1], blink, drop)))
        R.fill('lid', xy([at(dx, dy) for dx, dy in topa]) + lidb[1:4][::-1], SHADE, add(dep, .028), smooth=.9)
        R.line('lash line', lidb, INK, add(dep, .0284), .058, [.5, 1.0, 1.15, 1.1, .7])
        lens = [(-.25, .20), (.0, .235), (.25, .215), (.33, .06), (.27, -.18), (.08, -.275), (-.14, -.225), (-.265, -.02)]
        lq = xy([fh((ex + s * x, ey + y, curve(ex + s * x) + .04)) for x, y in lens])
        R.fill('lens', lq, '#3C4152', add(dep, .031), smooth=.8, alpha=.20)
        R.line('rim', lq, STEEL, add(dep, .034), .03, loop=True, smooth=.8, ink=.017)
        side = [(s * .65, 5.86, .84), (s * .80, 5.83, .45), (s * .90, 5.75, -.05)]
        R.line('temple', xy([fh(p) for p in side]), STEEL, add(H0 + .03, mul(fh((s * .8, 5.7, .35))[2], .9)), .03, ink=.015)
        lift_ = mul(brow, .15) if s > 0 else mul(brow, -.03)
        b = [(s * .10, 6.02, 1.0), (s * .30, 6.15, .97), (s * .48, 6.16, .90), (s * .63, 6.05, .82)]
        R.line('brow', [(p[0], add(p[1], lift_)) for p in (fh(q_) for q_ in b)], BEARD, add(dep, .037), .125, [1.0, 1.15, .9, .25], ink=.012)
        f_ = [fh(q_) for q_ in ((s * .30, 5.40, .98), (s * .42, 5.27, .92), (s * .47, 5.12, .86))]
        R.line('smile line', [(p[0], add(p[1], smile, .03)) for p in f_], INK, add(dep, .012), .03, [.1, 1, .3], alpha=.75)
    bd = add(mul(fh((0, 5.7, 1.0))[2], .5), .036)
    R.line('bridge', xy([fh(p) for p in ((-.09, 5.76, 1.10), (0, 5.81, 1.15), (.09, 5.76, 1.10))]), STEEL, bd, .03, ink=.015)
    R.line('brow bar', xy([fh(p) for p in ((-.10, 5.94, 1.05), (0, 5.95, 1.09), (.10, 5.94, 1.05))]), STEEL, bd, .028, ink=.015)

    # ── hair: faded sides, the top swept up and back ────────────
    cap = [(-74, 5.95), (-70, 5.45), (-62, 5.02), (-30, 4.84), (0, 4.80), (30, 4.84), (62, 5.02), (70, 5.45), (74, 5.95), (101, 5.98), (103, 5.62), (110, 5.72), (116, 6.2), (124, 6.55), (90, 6.80), (0, 6.90), (-90, 6.80), (-124, 6.55), (-116, 6.2), (-110, 5.72), (-103, 5.62), (-101, 5.98)]
    R.fill('hair sides', xy([on(f, y, HBACK, 1.02) for f, y in cap]), HAIR, H0 + .012, smooth=.7, ink=.05)
    pol = lambda az, r, y: (r * m.sin(m.radians(az)), y, r * m.cos(m.radians(az)))
    for az, rad, y, r in ((0, .30, 6.62, .34), (90, .42, 6.60, .36), (-90, .42, 6.60, .36), (180, .42, 6.58, .42), (150, .55, 6.32, .40), (-150, .55, 6.32, .40)):
        p = fh(pol(az, rad, y))
        R.dot('hair mass', p[:2], r, HAIR, add(p[2], .10), ink=.03 if az in (0, 180) else 0)
    for f, y0, y1 in ((-58, 6.3, 5.7), (-30, 6.4, 5.5), (-4, 6.45, 5.35), (24, 6.4, 5.5), (52, 6.3, 5.7)):
        R.line('hair line back', xy([on(f, y0, HBACK, 1.0), on(f * .92, (y0 + y1) / 2, HBACK, 1.0), on(f * .8, y1, HBACK, 1.0)]), INK, add(H0 + .013, face(aadd(HBACK, f), .01)), .04, [.1, 1, .1])
    rng = random.Random(5)

    def lock(path, width, taper, lift, light=None):
        ps = [fh(p) for p in path]
        n = len(ps)
        d_ = add(mul(add(ps[(n - 1) // 2][2], ps[n // 2][2]), .5), lift)
        R.line('lock', xy(ps), HAIR, d_, width, taper, ink=.03, behind=.004)
        if light:
            hs = [fh((x - .03, y + width * .20, z)) for x, y, z in path[light[0]:light[1]]]
            R.line('lock light', xy(hs), HAIR_LIGHT, add(d_, .003), .05, [.1] + [1] * (len(hs) - 2) + [.1])

    # each clump starts at the hairline, lifts, and falls back over the crown
    for i, x0 in enumerate((.66, -.66, .46, -.48, .26, -.28, .0)):
        w = rng.uniform(-.04, .04)
        e = x0 * x0
        zf = .93 * m.sqrt(max(.05, 1 - e * 1.35))
        up = .07 * (1 - e) + (.06 if x0 > 0 else 0)
        sw = .13 * (1 - e)  # the whole sweep leans to one side
        a_ = [(x0 * 1.0, 6.56 - .40 * e, zf * .94), (x0 * 1.05 + w, 6.80 - .36 * e + up, zf * 1.02), (x0 * 1.04 + sw, 6.97 - .50 * e + up, zf * .55), (x0 * 1.0 + sw * 1.3, 6.97 - .56 * e + up, zf * -.05)]
        b_ = [a_[2], a_[3], (x0 * 1.02 + sw, 6.84 - .50 * e + up * .5, -.52), (x0 * .98 + sw * .5, 6.50 - .3 * e, -.86), (x0 * .84, 6.02, -.97)]
        lock(a_, .37 - .05 * (i % 3), [.35, 1.0, 1.05, .7], .16 + .012 * i, (0, 3) if i % 2 == 0 else None)
        lock(b_, .38, [.2, .85, 1.0, .85, .2], .20 + .012 * i, (1, 4) if i % 2 else None)
    R.scale = None
    return R

