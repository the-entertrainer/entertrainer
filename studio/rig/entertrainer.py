"""The Entertrainer: the character, as 3D points on a live Synfig rig."""
import math as m
import random

from synrig import Rig, add, aadd, cos, limb, mul, sin, wrap

INK, HAIR_LIGHT = '#17181B', '#454853'
SKIN, SHADE, LIP = '#8E5A3F', '#653B29', '#8F4B43'
TEE, TEE_SHADE, TEE_RIB = '#272930', '#15161A', '#3B3E49'
GREY, GREY_SHADE = '#9A9DA6', '#747781'
GOLD, LENS, CREAM, IRIS = '#DDA63A', '#4A4F86', '#FBF1DC', '#24140E'
SHOE, STEEL = '#2B2320', '#D5D8DE'
PITCH = 0.09  # the camera looks down on him a touch
HEAD_SIZE = .76


def build(bg='#C8B8FF', **kw):
    R = Rig(bg=bg, **kw)
    turn = R.dial('turn', 'angle')
    head_turn = R.dial('head_turn', 'angle')
    nod = R.dial('head_nod')
    tilt = R.dial('head_tilt')
    bob = R.dial('bob')
    blink = R.dial('blink', rest=.2)
    look = R.dial('look')
    brow = R.dial('brow')
    mouth = R.dial('mouth')
    smile = R.dial('smile')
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

    # ── floor shadow ────────────────────────────────────────────
    R.fill('shadow', [(1.6 * m.cos(a) + .25, -.70 + .2 * m.sin(a)) for a in [i * m.pi / 6 for i in range(12)]], INK, -50, alpha=.16)

    # ── grey slacks, black shoes ────────────────────────────────
    for s in (-1, 1):
        th, sh = leg[s]
        nm = 'A' if s < 0 else 'B'
        hip = (s * .42, 1.95, 0.0)
        knee = (s * .47, add(hip[1], cos(th, -1.15)), sin(th, 1.15))
        ank = (s * .53, add(knee[1], cos(sh, -1.02)), add(knee[2], sin(sh, 1.02)))
        H, K, A = (place(*(lambda q: (q[0], p[1], q[2]))(free((p[0], 0.0, p[2]))), False) for p in (hip, knee, ank))
        order = mul(H[2], .1)
        pts = xy([H, K, A])
        W = [1.0, .84, .72]
        R.line(f'leg {nm} shade', [(add(p[0], .05), p[1]) for p in pts], GREY_SHADE, add(order, -.31), .86, W)
        R.line(f'leg {nm}', [(add(p[0], -.025), p[1]) for p in pts], GREY, add(order, -.305), .77, W)

        def foot(dx, dy, dz):
            q = free((add(ank[0], dx), 0.0, add(ank[2], dz)))
            return place(q[0], add(ank[1], dy - .13), q[2], False)
        # over the trouser leg when he faces us, under it when he faces away
        shoe = add(add(order, -.308), cos(BODY, .02))
        R.line(f'sole {nm}', xy([foot(0, -.19, -.14), foot(s * .05, -.19, .56)]), INK, add(shoe, -.0005), .36, smooth=False)
        R.line(f'shoe {nm}', xy([foot(0, -.11, -.12), foot(s * .02, -.12, .2), foot(s * .05, -.16, .54)]), SHOE, shoe, .36, [1.0, 1.0, .84])

    # ── torso: broad and solid ──────────────────────────────────
    HIPS = [(.92, .60, .02, 2.16), (.92, .60, .02, 2.02), (.89, .53, 0, 1.75), (.80, .43, 0, 1.5)]
    R.fill('hips', silhouette(HIPS, BODY), GREY, -.02, corners=(0, 3, 4, 7))
    R.fill('hips shade', shade(HIPS, BODY, [.60, .60, .66, .86]), GREY_SHADE, -.019, corners=(0, 3, 4, 7))
    # ── a plain fitted black tee: broad chest, narrower waist ───
    TORSO = [(.44, .40, -.05, 4.58), (.76, .46, -.05, 4.42), (1.09, .54, -.03, 4.20), (1.22, .65, .02, 3.85), (1.14, .70, .06, 3.35),
             (.94, .63, .05, 2.85), (.88, .60, .03, 2.4), (.93, .62, .02, 1.94)]
    J = lambda y: interp(TORSO, y)

    def patch(name, pts, color, depth, t=BODY, lift=.985, **k):
        R.fill(name, xy([skin_pt(t, f, J(y)[:3] + (y,), lift=lift) for f, y in pts]), color, depth, **k)

    R.fill('tee', silhouette(TORSO, BODY), TEE, 0, corners=(7, 8))
    R.fill('tee shade', shade(TORSO, BODY, [.9, .8, .74, .68, .64, .62, .60, .60]), TEE_SHADE, .001, corners=(7, 8))
    patch('neckline', [(-62, 4.54), (-40, 4.42), (-18, 4.33), (0, 4.31), (18, 4.33), (40, 4.42), (62, 4.54)], SHADE, .0132, corners=(0, 6))
    R.line('collar', xy([skin_pt(BODY, f, J(y)[:3] + (y,), lift=.99) for f, y in ((-88, 4.56), (-62, 4.51), (-40, 4.41), (-18, 4.32), (0, 4.30), (18, 4.32), (40, 4.41), (62, 4.51), (88, 4.56))]), TEE_RIB, .014, .075)
    R.line('collar back', xy([skin_pt(BACK, f, J(y)[:3] + (y,), lift=1.0) for f, y in ((-88, 4.52), (-60, 4.42), (-28, 4.37), (0, 4.36), (28, 4.37), (60, 4.42), (88, 4.52))]), TEE_RIB, face(BACK, .018), .08)
    for s in (-1, 1):  # the fold under the chest, and one at the waist
        R.line('chest fold', xy([skin_pt(BODY, s * f, J(y), lift=.97) for f, y in ((9, 3.42), (26, 3.33), (44, 3.40), (56, 3.56))]), TEE_SHADE if s < 0 else TEE, face(aadd(BODY, s * 30), .02), .05, [.1, 1, 1, .1])
        R.line('waist fold', xy([skin_pt(BODY, s * f, J(y), lift=.97) for f, y in ((62, 2.62), (44, 2.50), (30, 2.47))]), TEE_SHADE if s < 0 else TEE, face(aadd(BODY, s * 45), .02), .045, [.8, 1, .1])
        R.line('shoulder blade', xy([skin_pt(BACK, s * f, J(y), lift=.97) for f, y in ((40, 3.95), (30, 3.65), (34, 3.38))]), TEE_SHADE if s < 0 else TEE_RIB, face(aadd(BACK, s * 32), .02), .045, [.1, 1, .1])

    # ── neck ────────────────────────────────────────────────────
    NK = [(.47, .45, .05, 5.0), (.46, .44, .03, 4.72), (.50, .42, -.02, 4.50), (.40, .34, .02, 4.36)]
    R.fill('neck', silhouette(NK, BODY), SHADE, .0135)

    # ── arms ────────────────────────────────────────────────────
    for s in (-1, 1):
        r1, s1, r2, s2 = arm[s]
        nm = 'A' if s < 0 else 'B'
        L1, L2 = 1.05, .92

        def step(o, r, w, L):
            return (add(o[0], sin(r, mul(L, s))), add(o[1], cos(w, cos(r, mul(L, -1.0)))), add(o[2], sin(w, cos(r, L))))
        S = (s * 1.06, 3.86, 0.0)
        E_ = step(S, r1, s1, L1)
        along = lambda L: step(E_, r2, s2, L)

        def put(p):
            q = free((p[0], 0.0, p[2]))
            return place(q[0], p[1], q[2], False)
        s_, e_, w_, palm = put(S), put(E_), put(along(L2)), along(L2 + .27)
        h_ = put(palm)
        du = add(mul(e_[2], .5), .08)
        d = add(add(mul(e_[2], .3), mul(w_[2], .7)), .06)
        out = mul(add(h_[2], e_[2], -1.0), .03)  # a hand held out to us comes in front of its sleeve
        a_, b_ = TEE, TEE_SHADE
        up = xy([s_, put(step(S, r1, s1, L1 * .5)), e_])
        R.line(f'upper arm {nm} shade', [(add(x, .045), y) for x, y in up], b_, du, .64, [.92, 1.0, .80])
        R.line(f'upper arm {nm}', [(add(x, -.03), y) for x, y in up], a_, add(du, .002), .56, [.92, 1.0, .80])
        fore = xy([put(along(.30)), put(along(L2 * .5)), w_])
        R.line(f'forearm {nm} shade', [(add(x, .035), y) for x, y in fore], SHADE, d, .46, [.95, 1.0, .66])
        R.line(f'forearm {nm}', [(add(x, -.025), y) for x, y in fore], SKIN, add(d, .002), .40, [.95, 1.0, .64])
        # sleeve pushed up, just past the elbow
        sl = xy([e_, put(along(.24))])
        R.line(f'sleeve {nm} shade', [(add(x, .04), y) for x, y in xy([put(along(.10)), put(along(.24))])], TEE_SHADE, add(d, .003), .52, [1.0, .94], smooth=False, round_ends=False)
        R.line(f'sleeve {nm}', [(add(x, -.028), y) for x, y in sl], TEE, add(d, .0035), .455, [1.0, .94], smooth=False, round_ends=False)
        R.line(f'sleeve edge {nm}', xy([put(along(.20)), put(along(.27))]), TEE_RIB, add(d, .004), .51, smooth=False, round_ends=False)
        # watch on his left wrist, beads on his right
        band = xy([put(along(L2 - .10)), put(along(L2 - .01))])
        if s > 0:
            R.line('watch strap', band, STEEL, add(d, .0045), .33, smooth=False, round_ends=False)
            f0 = along(L2 - .055)
            wq = put((add(f0[0], .12), f0[1], add(f0[2], .06)))
            R.dot('watch', wq[:2], .125, STEEL, add(add(wq[2], w_[2], -1.0), add(d, -.05)))
            R.dot('watch face', wq[:2], .085, INK, add(add(wq[2], w_[2], -1.0), add(d, -.049)))
        else:
            R.line('beads', band, INK, add(d, .0045), .31, smooth=False, round_ends=False)
        # hand: a palm, four fingers and a thumb
        hd = add(add(d, .003), out)
        R.line(f'palm {nm}', xy([put(along(L2 + .06)), h_]), SKIN, hd, .30, [.84, 1.0])
        for i, (sp, long_) in enumerate(((-16, .20), (-5, .23), (6, .21), (17, .17))):
            side = (i - 1.5) * .062
            root = (add(palm[0], cos(r2, side * s)), add(palm[1], cos(s2, sin(r2, side))), add(palm[2], sin(s2, sin(r2, -side))))
            tipp = step(root, aadd(r2, sp * .7), s2, long_)
            R.line(f'finger {nm}{i}', xy([put(root), put(tipp)]), SKIN, add(hd, .0001 * i), .108, [1.0, .82], smooth=False)
        t0, t1 = along(L2 + .10), along(L2 + .32)
        R.line(f'thumb {nm}', xy([put(t0), put((t1[0], t1[1], add(t1[2], .19)))]), SKIN, add(hd, -.0002), .125)

    # ── head ────────────────────────────────────────────────────
    R.scale = (HEAD_SIZE, NECK_Y, .10)
    SK = [(.30, .30, 0, 6.80), (.76, .77, 0, 6.62), (.95, .96, 0, 6.2), (.97, .99, .02, 5.7), (.95, .95, .04, 5.25), (.84, .82, .10, 4.92), (.58, .55, .20, 4.66), (.22, .20, .30, 4.56)]
    K_ = lambda y: interp(SK, y)
    H0 = .10
    fh = lambda p: free(p, HEAD, True)
    R.fill('face', silhouette(SK, HEAD, True), SKIN, H0)
    R.fill('face shade', shade(SK, HEAD, [.97, .92, .86, .83, .82, .80, .7, .5], True), SHADE, H0 + .001)

    def on(f, y, t=HEAD, lift=1.0):
        return skin_pt(t, f, K_(y)[:3] + (y,), True, lift)

    # beard: full and rounded, built from volumes so it holds in profile
    CHIN = (0, 4.77, .64)
    FD = add(H0 + .0205, mul(fh(CHIN)[2], .4))
    beard = [(-84, 5.86), (-94, 5.4), (-92, 5.04), (-70, 4.78), (-30, 4.62), (0, 4.60), (30, 4.62), (70, 4.78), (92, 5.04), (94, 5.4), (84, 5.86), (73, 5.82), (67, 5.44), (52, 5.17), (36, 5.12),
             (27, 5.24), (13, 5.34), (0, 5.30), (-13, 5.34), (-27, 5.24), (-36, 5.12), (-52, 5.17), (-67, 5.44), (-73, 5.82)]
    R.fill('beard', xy([on(f, y, lift=1.05) for f, y in beard]), INK, H0 + .02, smooth=.85)
    for s in (-1, 1):
        for x, y, z, r in ((.24, 4.75, .60, .30), (.47, 4.82, .44, .27), (.68, 4.96, .24, .20)):
            p = fh((s * x, y, z))
            R.dot('beard mass', p[:2], r, INK, add(H0 + .0202, mul(p[2], .4)))
        ms = [fh(q_) for q_ in ((s * .02, 5.27, 1.11), (s * .24, 5.23, 1.05), (s * .47, 5.02, .92))]
        R.line('moustache', [ms[0][:2], ms[1][:2], (ms[2][0], add(ms[2][1], smile, .06))], INK, add(mul(ms[1][2], .4), .0), .18, [.9, 1.15, .7])
    R.dot('chin', fh(CHIN)[:2], .33, INK, FD)
    lip = [(-21, 5.06), (-10, 5.09), (0, 5.075), (10, 5.09), (21, 5.06)]
    lipL = [(13, 4.975), (0, 4.94), (-13, 4.975)]
    up = []
    for f, y in lip:
        p = on(f, y, lift=1.08)
        up.append((p[0], add(p[1], mul(smile, abs(f) / 20 * .09))))
    dn = []
    for f, y in lipL:
        p = on(f, y, lift=1.08)
        dn.append((p[0], add(add(p[1], mouth, -.17), smile, .02)))
    ld = add(FD, .10)
    R.fill('lips', up + dn, LIP, ld)
    R.fill('mouth', [(x, add(y, -.03)) for x, y in up[1:4]] + [(x, add(y, .058)) for x, y in dn], INK, add(ld, .001))

    # ears: his hair is tucked behind them
    for s in (-1, 1):
        for col, k, dd in ((SKIN if s < 0 else SHADE, 1.0, 0), (SHADE if s < 0 else '#4F2D1F', .55, .001)):
            ear = [(s * (1.01 + .09 * m.cos(a)), 5.56 + .25 * k * m.sin(a) - .05 * (m.sin(a) < 0) * m.cos(a), -.10 - .15 * k * m.cos(a)) for a in [i * m.pi / 4 for i in range(8)]]
            z = fh((s * .98, 5.5, 0))[2]
            R.fill('ear', xy([fh(p) for p in ear]), col, add(H0 + .03 + dd, mul(z, 1.25)))

    # nose: broad, with a rounded tip
    tip = fh((0, 5.40, 1.27))
    nd = add(mul(tip[2], .38), .015)  # under the near lens, over the far one
    for col, dx, k in ((SHADE, .04, 0), (SKIN, -.03, .004)):
        g = 1.0 if k == 0 else .87
        sh = lambda ps: [(add(p[0], dx), p[1]) for p in (fh(q_) for q_ in ps)]
        for s in (-1, 1):
            R.dot('nostril', sh([(s * .185, 5.40, .99)])[0], .122 * g, col, add(nd, k))
        R.line('nose', sh([(0, 5.86, .94), (0, 5.64, 1.06), (0, 5.45, 1.13)]), col, add(nd, k + .001), .31 * g, [.55, .78, 1.15])

    # eyes, brows and his squared gold aviators
    curve = lambda x: 1.05 - .42 * abs(x) ** 1.8
    open_ = add(1.0, blink, -.97)
    for s in (-1, 1):
        ex, ey = s * .41, 5.70
        dep = mul(fh((ex, ey, .98))[2], .5)

        def eye(dx, dy, x0=0.0):
            p = fh((ex + dx, ey, curve(ex + dx)) if num_(x0) else (add(x0, ex + dx), ey, curve(ex)))
            return p[0], add(p[1], mul(open_, dy))
        white = [(-.17, -.01), (-.08, .065), (.03, .075), (.12, .05), (.18, 0), (.10, -.055), (0, -.068), (-.10, -.05)]
        R.fill('eye white', [eye(s * x, y) for x, y in white], CREAM, add(dep, .028))
        g_ = mul(look, .075)
        R.fill('iris', [eye(.078 * m.cos(a), max(-.062, min(.066, .085 * m.sin(a))), g_) for a in [i * m.pi / 5 for i in range(10)]], IRIS, add(dep, .0285))
        R.line('eyelid', [eye(s * x, y) for x, y in ((-.19, -.015), (-.08, .078), (.04, .088), (.20, .0))], INK, add(dep, .029), .05, [.6, 1.1, 1.1, .6])
        ring = [(-.25, .17), (.0, .20), (.27, .19), (.335, .05), (.27, -.17), (.08, -.265), (-.14, -.21), (-.26, -.02)]
        rq = xy([fh((ex + s * x, ey + y, curve(ex + s * x) + .03)) for x, y in ring])
        R.fill('lens', rq, LENS, add(dep, .031), smooth=.8, alpha=.42)
        topq = xy([fh((ex + s * x, ey + y, curve(ex + s * x) + .03)) for x, y in ((-.25, .17), (0, .20), (.27, .19), (.335, .05), (.0, .03), (-.26, -.0))])
        R.fill('lens tint', topq, LENS, add(dep, .0315), smooth=.8, alpha=.38)
        R.line('rim', rq, GOLD, add(dep, .034), .046, loop=True, smooth=.8)
        lift_ = mul(brow, .13) if s > 0 else mul(brow, -.02)
        b = [(s * .13, 6.00, 1.0), (s * .40, 6.08, .97), (s * .73, 5.98, .80)]
        R.line('brow', [(p[0], add(p[1], lift_)) for p in (fh(q_) for q_ in b)], INK, add(dep, .030), .155, [.95, 1.05, .5])
        side = [(s * .745, 5.80, .80), (s * .95, 5.78, .42), (s * 1.04, 5.72, -.05)]
        R.line('temple', xy([fh(p) for p in side]), GOLD, add(H0 + .024, mul(fh((s * .9, 5.7, .35))[2], .9)), .042)
    bd = add(mul(fh((0, 5.7, 1.0))[2], .5), .034)
    R.line('bridge', xy([fh(p) for p in ((-.16, 5.70, 1.07), (0, 5.74, 1.12), (.16, 5.70, 1.07))]), GOLD, bd, .042)
    R.line('brow bar', xy([fh(p) for p in ((-.19, 5.87, 1.06), (0, 5.885, 1.10), (.19, 5.87, 1.06))]), GOLD, bd, .042)

    # ── hair: swept back from a clear forehead, curling at the nape ──
    pol = lambda az, r, y: (r * m.sin(m.radians(az)), y, r * m.cos(m.radians(az)))
    cap = [(-88, 5.9), (-84, 5.4), (-78, 5.0), (-45, 4.86), (0, 4.82), (45, 4.86), (78, 5.0), (84, 5.4), (88, 5.9), (112, 6.2), (118, 6.55), (90, 6.76), (0, 6.80), (-90, 6.76), (-118, 6.55), (-112, 6.2)]
    R.fill('hair cap', xy([on(f, y, HBACK, 1.05) for f, y in cap]), INK, H0 + .012)
    for az, rad, y, r in ((0, .30, 6.74, .34), (90, .50, 6.70, .36), (-90, .50, 6.70, .36), (180, .45, 6.72, .42), (140, .70, 6.35, .44), (-140, .70, 6.35, .44), (180, .74, 6.3, .46),
                          (150, .74, 5.75, .42), (-150, .74, 5.75, .42), (180, .72, 5.35, .42)):
        p = fh(pol(az, rad, y))
        R.dot('hair mass', p[:2], r, INK, add(p[2], .10))
    rng = random.Random(7)

    def lock(path, width, taper, lift, light=(1, 4), shine=True):
        ps = [fh(p) for p in path]
        n = len(ps)
        d_ = add(mul(add(ps[n // 2 - 1][2], ps[n // 2][2]), .5), lift)
        R.line('lock', xy(ps), INK, d_, width, taper)
        if shine:
            hs = [fh((x * 1.02, y + width * .28, z)) for x, y, z in path[light[0]:light[1]]]
            R.line('lock light', xy(hs), HAIR_LIGHT, add(d_, .06), .045, [.2] + [1] * (len(hs) - 2) + [.2])

    # over the top, front to back, each one waving a little
    for i, x0 in enumerate((-.80, -.58, -.34, -.10, .14, .38, .60, .80)):
        w = rng.uniform(.03, .07) * (1 if i % 2 else -1)
        h = rng.uniform(-.03, .05)
        e = x0 * x0
        zf = .92 * m.sqrt(max(.05, 1 - e * 1.02))
        over = [(x0, 6.60 - .42 * e, zf), (x0 * 1.06 + w, 6.90 - .52 * e + h, zf * .72), (x0 * 1.06 - w, 7.02 - .54 * e + h, zf * .15),
                (x0 * 1.08 + w, 6.92 - .46 * e, -.45), (x0 * 1.06 - w, 6.55 - .2 * e, -.86), (x0 + w, 6.05, -1.02)]
        lock(over[:3] + [(x0 * 1.07, 7.0 - .53 * e, -.15)], .37, [.62, 1.0, 1.1, 1.0], .12, light=(0, 3), shine=i not in (0, 7))
        lock(over[2:], .37, [1.0, 1.1, 1.0, .8], .30, light=(1, 4), shine=i % 2 == 0)
    # down the sides, over the ear and out at the collar
    for s in (-1, 1):
        lock([(s * .85, 6.22, .50), (s * .99, 6.28, .20), (s * 1.03, 6.12, -.18), (s * .99, 5.74, -.48), (s * .92, 5.32, -.62), (s * .93, 5.04, -.66), (s * 1.06, 4.93, -.66)],
             .36, [.45, .95, 1.1, 1.0, .85, .6, .15], .16, light=(1, 4))
        lock([(s * .92, 6.40, .20), (s * 1.04, 6.36, -.20), (s * .98, 5.95, -.62), (s * .84, 5.45, -.84), (s * .80, 5.02, -.84), (s * .94, 4.84, -.88)],
             .42, [.7, 1.0, 1.1, 1.0, .75, .15], .12, light=(1, 4))
    # loose curls at the back and nape
    for y, rad, r, n, a0 in ((6.35, .98, .24, 7, 112), (5.92, 1.05, .25, 7, 116), (5.48, 1.02, .25, 7, 118), (5.08, .92, .23, 6, 122)):
        for i in range(n):
            az = a0 + (360 - 2 * a0) * i / (n - 1) + rng.uniform(-6, 6)
            rr = r * rng.uniform(.82, 1.16)
            c0 = fh(pol(az, rad + rng.uniform(-.06, .13), y + rng.uniform(-.09, .09)))
            d_ = add(c0[2], .14)
            R.dot('curl', c0[:2], rr, INK, d_)
            a0_ = rng.uniform(-.2, 1.5)
            R.line('curl light', [(add(c0[0], rr * .62 * m.cos(a0_ + k)), add(c0[1], rr * .62 * m.sin(a0_ + k))) for k in (0, .8, 1.6, 2.4)], HAIR_LIGHT, add(d_, .05), .045, [.3, 1, 1, .3])
    R.scale = None
    return R
