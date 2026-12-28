"""Tukka and the wedding guests: marker-line cartoons, drawn facing right."""
import math as m
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'rig'))
from synrig import INK, Dial, Node, aadd, add, cos, mag, mul, num, recip, sin, soft  # noqa: E402,F401

L = .042  # marker weight
WHITE = '#FFFDF6'


def amul(a, k):
    """angle * number (either may be live)"""
    if num(a) and num(k):
        return a * k
    if num(a) and a == 0:
        return 0.0
    if getattr(a, 'typ', 'angle') == 'real':  # a plain number steering an angle
        a, k = k, a
    return Node('scale', 'angle', link=a, scalar=k)


def limb(o, a, length):
    """End of a bone: 0 hangs down, 90 points forward, 180 up."""
    return (add(o[0], sin(a, length)), add(o[1], cos(a, mul(length, -1.0))))


def egg(cx, cy, rx, ry, n=10):
    return [(cx + rx * m.cos(2 * m.pi * i / n), cy + ry * m.sin(2 * m.pi * i / n)) for i in range(n)]


def eye(R, cx, cy, rx, ry, look, lid, depth, skin, lash=False):
    R.fill('eye', egg(cx, cy, rx, ry), WHITE, depth, ink=L * .9, swell=.25)
    R.dot('pupil', (add(cx, mul(look[0], rx * .52)), add(cy, mul(look[1], ry * .56))), .078, INK, depth + .001)
    xs = [-.93, -.5, 0, .5, .93]
    top = [(cx + x * rx * 1.06, cy + ry * 1.06 * m.sqrt(1 - x * x)) for x in xs]
    low = [(x, add(y, mul(lid, -2 * (y - cy)))) for x, y in top]
    R.fill('lid', [(x, y + .03) for x, y in top] + low[::-1], skin, depth + .002, smooth=.8, alpha=1.0)
    R.line('lid edge', low, INK, depth + .003, L)
    if lash:
        R.line('lash', [(cx + rx * .8, cy + ry * .7), (cx + rx * 1.3, cy + ry * 1.05)], INK, depth + .003, L)


def head(R, skin, look, lid, smile, opened, hair, brow=0.0, worry=0.0, nose=.17, lash=False, spinach=False, glasses=False, beard=None, bindi=False):
    """Origin at the neck. The worksheet recipe: nose, touching eyes, mouth, ear, then hair."""
    R.line('neck', [(-.02, -.12), (-.02, .25)], skin, -.02, .30, ink=L, smooth=False)
    skull = [(-.12, .10), (.32, .06), (.60, .34), (.60, .80), (.57, 1.25), (.36, 1.68), (-.10, 1.82), (-.54, 1.62), (-.71, 1.18), (-.62, .66), (-.42, .30)]
    R.fill('skull', skull, skin, 0, ink=L * 1.25)
    if beard:
        R.fill('beard', [(-.60, .72), (-.40, .60), (-.12, .52), (.10, .60), (.40, .66), (.64, .56), (.66, .30), (.46, -.12), (.10, -.34), (-.30, -.14), (-.58, .28)], beard, .004, ink=L, swell=.2)
    R.fill('ear', egg(-.47, .84, .155, .20), skin, .01, ink=L)
    R.line('ear curl', [(-.42, .92), (-.52, .90), (-.50, .78)], INK, .011, L * .8)
    eye(R, .13, 1.16, .205, .30, look, lid, .02, skin)
    eye(R, .50, 1.18, .175, .28, look, lid, .024, skin, lash)
    if glasses:
        for cx, rx in ((.13, .27), (.50, .24)):
            R.line('glasses', egg(cx, 1.16, rx, .31), INK, .03, .05, loop=True)
        R.line('glasses arm', [(-.13, 1.18), (-.44, 1.02)], INK, .03, .05)
    R.line('nose ink', [(.46, .82), (.72, .80)], INK, .032, nose * 2 + L * 2, [.8, 1.0])
    R.line('nose', [(.38, .83), (.72, .80)], skin, .033, nose * 2, [.85, 1.0])
    for cx, w in ((.10, .20), (.52, .17)):
        with R.group('brow', .034, (cx, add(1.56, mul(brow, .20))), amul(worry, 24.0 if cx < .3 else -20.0) if not num(worry) else worry * (24 if cx < .3 else -20)):
            R.line('brow', [(-w, -.03), (0, .03), (w, -.03)], INK, 0, .085, [.6, 1, .5])
    # mouth: one line when shut, a bean of teeth and tongue when open
    c0, c1 = (.00, add(.40, mul(smile, .13))), (.55, add(.43, mul(smile, .11)))
    t = (.30, add(.40, mul(smile, -.07)))
    b = (.30, add(t[1], mul(opened, -.36)))
    q0, q1 = (.09, add(add(.39, mul(smile, .02)), mul(opened, -.24))), (.49, add(add(.41, mul(smile, .02)), mul(opened, -.22)))
    R.fill('mouth', [c0, t, c1, q1, b, q0], '#4A1519', .036, corners=(0, 2), ink=L)
    R.fill('tongue', [(.17, add(b[1], .03)), (.30, add(b[1], mul(opened, .15))), (.42, add(b[1], .04)), (.30, add(b[1], .02))], '#E2625A', .037, alpha=1.0)
    R.fill('teeth', [c0, t, c1, (.48, add(c1[1], mul(opened, -.11))), (.30, add(t[1], mul(opened, -.10))), (.08, add(c0[1], mul(opened, -.11)))], WHITE, .038, corners=(0, 2))
    if spinach:
        R.fill('spinach', [(.24, add(t[1], -.01)), (.34, add(t[1], .0)), (.36, add(t[1], -.09)), (.27, add(t[1], -.10))], '#3E8E3A', .039)
    R.line('mouth corner', [(-.05, add(c0[1], .05)), (.0, c0[1]), (.02, add(c0[1], -.05))], INK, .037, L * .8)
    if bindi:
        R.dot('bindi', (.34, 1.52), .045, '#C6283B', .035)
    hair(R)


def curls(color, pts, cap=True):
    def f(R):
        for i, (x, y, r) in enumerate(pts):
            R.dot('curl', (x, y), r, color, .012 + .0002 * i, ink=L * .7)
        if cap:
            R.fill('hair cap', [(-.70, 1.05), (-.50, 1.18), (-.30, 1.55), (.10, 1.64), (.34, 1.70), (.18, 1.88), (-.30, 1.92), (-.74, 1.5)], color, .016)
    return f


def hand(R, skin, w, a, depth, grip=False):
    with R.group('hand', depth, w, a):
        fingers = ((-.09, -.13), (.0, -.16), (.09, -.13)) if grip else ((-.13, -.24), (-.02, -.28), (.09, -.25))
        for x, y in fingers:
            R.line('finger', [(x * .6, -.05), (x, y)], skin, 0, .095, ink=L * .75)
        R.line('thumb', [(.05, .0), (.19, -.09)], skin, .004, .095, ink=L * .75)
        R.dot('palm', (0, -.03), .115, skin, .003)


def tukka(R):
    """All dials start with t_. Returns the wrist and head points for props and tracking."""
    D = lambda n, rest=0.0, typ='real': R.dial('t_' + n, typ, rest)
    x, y, flip = D('x'), D('y'), D('flip', 1.0)
    sq = D('squash', 1.0)
    lean, tilt = D('lean', 3.0, 'angle'), D('tilt', 0.0, 'angle')
    A = [D('arm_near', 10.0, 'angle'), D('fore_near', 25.0, 'angle')]
    B = [D('arm_far', 25.0, 'angle'), D('fore_far', 85.0, 'angle')]
    legs = [(D('thigh_near', 3.0, 'angle'), D('shin_near', 0.0, 'angle')), (D('thigh_far', -3.0, 'angle'), D('shin_far', -4.0, 'angle'))]
    look = (D('look_x', .3), D('look_y', 0.0))
    lid, brow, worry = D('lid', .12), D('brow'), D('worry')
    smile, opened = D('smile', .6), D('mouth')
    curl, sweat, stain = D('curl', 0.0, 'angle'), D('sweat'), D('stain')
    plate, spoon = D('plate', 1.0), D('spoon', 1.0)
    SK, SHIRT, TR, SHOE = '#C58553', WHITE, '#2E6F73', '#F0672B'

    hip = (0.0, 1.50)
    body = lambda px, py: (add(add(hip[0], cos(lean, px)), sin(lean, py)), add(add(hip[1], sin(lean, -px)), cos(lean, py)))
    wide = add(2.0, sq, -1.0)
    with R.group('Tukka', 0, (x, y), scale=(mul(flip, wide), sq)):
        for i, (th, sh) in enumerate(legs):
            d = .0 if i == 0 else -.06
            h = (-.14 if i == 0 else .16, 1.50)
            k = limb(h, th, .72)
            a = limb(k, sh, .70)
            with R.group('shoe', d - .001, a, amul(sh, .55)):
                R.line('sole', [(-.10, -.10), (.44, -.10)], INK, 0, .19)
                R.line('shoe', [(-.06, .0), (.18, -.01), (.40, -.05)], SHOE, .002, .23, [.9, 1.0, .95], ink=L)
                R.line('lace', [(.10, .10), (.20, .07)], WHITE, .004, .05)
            R.line('leg', [h, k, a], TR, d, .37, [1.05, .9, .85], ink=L, round_ends=True)
        # far arm carries the plate
        sB = body(.34, 1.10)
        eB = limb(sB, B[0], .62)
        wB = limb(eB, B[1], .58)
        R.line('far fore', [eB, wB], SK, -.09, .17, ink=L)
        R.line('far sleeve', [sB, limb(sB, B[0], .34), eB], '#E9E4D6', -.085, .30, [1, 1, .95], ink=L)
        hand(R, SK, wB, B[1], -.08, True)
        with R.group('plate', -.07, (add(wB[0], .16), add(wB[1], .02)), amount=plate):
            R.fill('dish', [(-.44, .10), (.44, .10), (.24, -.08), (-.24, -.08)], '#DCE3EA', 0, corners=(0, 1), ink=L)
            for gx, gy in ((-.17, .17), (.03, .18), (.21, .16), (-.05, .30), (.12, .31)):
                R.dot('gulab jamun', (gx, gy), .105, '#8E3B1F', .002 + gy * .01, ink=L * .7)
                R.line('shine', [(gx - .04, gy + .05), (gx, gy + .06)], '#E9A06B', .012, .025)
        # shirt
        R.line('trouser top', [(-.16, 1.52), (.18, 1.52)], TR, .008, .40, ink=L)
        shirt = [(-.20, 1.33), (-.46, 1.14), (-.45, .55), (-.40, -.10), (.0, -.15), (.42, -.10), (.44, .55), (.44, 1.12), (.20, 1.33)]
        R.fill('shirt', [body(*p) for p in shirt], SHIRT, .02, smooth=.75, corners=(3, 5), ink=L * 1.2)
        R.line('placket', [body(.17, 1.22), body(.21, .6), body(.17, -.10)], INK, .021, L * .7)
        for by in (.90, .55, .20):
            R.dot('button', body(.255, by), .03, INK, .021)
        R.fill('collar', [body(-.16, 1.36), body(.13, 1.12), body(.30, 1.36)], SHIRT, .034, smooth=False, ink=L * .8)
        with R.group('stain', .030, body(-.06, .72), scale=(stain, stain)):
            R.fill('gravy', [(.0, .19), (.12, .13), (.20, .02), (.12, -.10), (.05, -.13), (.01, -.30), (-.05, -.13), (-.16, -.09), (-.19, .05), (-.10, .14)], '#8A3A12', 0, ink=L * .5)
            R.line('gloss', [(-.09, .07), (.0, .11)], '#E08A4A', .001, .04)
        # head
        nk = body(.02, 1.36)
        with R.group('head', .04, nk, aadd(tilt, amul(lean, -.35))):
            def hair(R):
                curls('#1F1B24', [(-.62, 1.10, .16), (-.72, 1.34, .19), (-.62, 1.62, .21), (-.36, 1.84, .22), (-.04, 1.92, .22), (.26, 1.82, .18), (.42, 1.66, .13)])(R)
                with R.group('antenna curl', .018, (-.05, 2.02), curl):
                    R.line('curl spring', [(0, 0), (.03, .20), (.17, .33), (.27, .22), (.17, .15), (.12, .24)], '#1F1B24', 0, .085, [1.3, 1.1, 1, .9, .8, .6])
            head(R, SK, look, lid, smile, opened, hair, brow, worry)
            for i, (sx, sy) in enumerate(((-.95, 1.55), (-1.02, 1.05), (.98, 1.60))):
                with R.group('sweat', .05, (add(sx, mul(sweat, -.12 if sx < 0 else .12)), sy), (30 if sx < 0 else -30), amount=sweat):
                    R.fill('drop', [(0, .17), (.08, -.02), (0, -.10), (-.08, -.02)], '#9ED8F0', 0, corners=(0,), ink=L * .7)
        # near arm and spoon
        sA = body(-.33, 1.08)
        eA = limb(sA, A[0], .62)
        wA = limb(eA, A[1], .58)
        with R.group('spoon', .078, wA, aadd(A[1], 62.0), amount=spoon):
            R.line('handle', [(0, .12), (0, -.42)], '#C9CED8', 0, .055, ink=L * .6)
            R.fill('bowl', egg(0, -.52, .10, .14), '#C9CED8', .001, ink=L * .7)
            R.fill('gravy', egg(0, -.52, .065, .10), '#8A3A12', .002)
        R.line('near fore', [eA, wA], SK, .080, .18, ink=L)
        R.line('near sleeve', [sA, limb(sA, A[0], .34), eA], SHIRT, .084, .32, [1, 1, .95], ink=L)
        hand(R, SK, wA, A[1], .088, False)
    return D


def guest(R, i, kind, act):
    """act: 0 party face, 1 hiding their own small disaster."""
    look = lambda x0, y0, x1, y1: (add(x0, mul(act, x1 - x0)), add(y0, mul(act, y1 - y0)))
    mix = lambda a, b: aadd(a, amul(Node('add', 'angle', lhs=b - a, rhs=0.0, scalar=1.0), act))
    ease = lambda a, b: add(a, mul(act, b - a))

    def arm(o, a0, a1, f0, f1, sleeve, skin, depth, grip=False, w=.27, reach=0.0):
        a, f = mix(a0, a1), mix(f0, f1)
        e = limb(o, a, ease(.62, .62 + reach))
        h = limb(e, f, ease(.58, .58 + reach))
        R.line('fore', [e, h], skin, depth, .17, ink=L)
        R.line('sleeve', [o, limb(o, a, ease(.32, .32 + reach / 2)), e], sleeve, depth + .004, w, ink=L)
        hand(R, skin, h, f, depth + .008, grip)

    def shoes(c0, c1, a=(-.17, .15), y=(.0, .0)):
        for sx, c, yy in zip(a, (c0, c1), y):
            R.line('shoe', [(sx - .05, .07), (add(sx, .32), .05)] if num(sx) else [(add(sx, -.05), add(.07, yy)), (add(sx, .32), add(.05, yy))], c, -.01, .20, ink=L)

    if kind == 'sari':  # a torn hem
        sk, c = '#9A5F3C', '#E4572E'
        shoes('#E8B23A', '#E8B23A')
        R.fill('skirt', [(-.40, 1.75), (.40, 1.75), (.62, .9), (.74, .12), (.42, .10), (.30, .52), (.20, .20), (.10, .44), (.02, .10), (-.70, .12), (-.58, .9)], c, 0, smooth=.35, corners=(0, 1, 3, 4, 5, 6, 7, 8, 9), ink=L * 1.2)
        R.line('border', [(-.68, .24), (.0, .22)], '#F7C948', .002, .10)
        R.line('thread', [(.30, .50), (.36, .36), (.28, .26), (.36, .14)], '#F7C948', .003, .03)
        R.fill('blouse', [(-.36, 1.7), (-.42, 2.5), (-.18, 2.74), (.22, 2.74), (.42, 2.5), (.36, 1.7)], '#8E2A5B', .002, corners=(0, 5), ink=L * 1.2)
        R.fill('pallu', [(-.10, 2.78), (-.42, 2.55), (-.30, 1.72), (.44, 1.50), (.42, 1.95), (.10, 2.3)], c, .004, ink=L)
        arm((-.34, 2.55), 12, 38, 40, 14, '#8E2A5B', sk, .05)
        with R.group('head', .03, (.02, 2.82), mix(0, -14)):
            head(R, sk, look(.6, .2, .3, -1.0), ease(.15, .10), ease(.7, -.8), ease(.6, .25), lambda R: (curls('#1F1B24', [(-.66, .95, .20), (-.74, 1.30, .24), (-.60, 1.62, .26), (-.28, 1.84, .24), (.08, 1.86, .20), (.34, 1.74, .15), (-.92, 1.0, .30)])(R), [R.dot('jasmine', (-1.02 + .11 * k, 1.26 - .02 * k * k), .07, WHITE, .02, ink=L * .5) for k in range(5)]), brow=act, worry=act, lash=True, bindi=True)
    elif kind == 'suit':  # a very bad haircut
        sk, c = '#E3A877', '#3F5F9E'
        shoes('#3A2320', '#3A2320')
        for lx in (-.16, .18):
            R.line('leg', [(lx, 1.6), (lx, .16)], '#2C3E6B', 0, .38, ink=L)
        R.fill('jacket', [(-.24, 2.80), (-.52, 2.58), (-.50, 1.9), (-.50, 1.25), (.50, 1.25), (.50, 1.9), (.50, 2.58), (.26, 2.80)], c, .004, smooth=.7, corners=(3, 4), ink=L * 1.2)
        R.fill('front', [(-.02, 2.80), (.18, 1.95), (.32, 2.80)], WHITE, .006, smooth=False, ink=L * .8)
        R.line('tie', [(.15, 2.68), (.18, 2.15)], '#E4572E', .007, .12, [.6, 1.2])
        arm((-.40, 2.58), 14, 196, 52, 172, c, sk, .06, reach=.34)
        with R.group('head', .03, (.02, 2.82), mix(0, -6)):
            def bad(R):
                curls('#5A3A22', [(-.66, 1.18, .15), (-.70, 1.42, .15)], False)(R)
                R.fill('side', [(-.72, 1.0), (-.50, 1.15), (-.46, 1.5), (-.52, 1.70), (-.76, 1.45)], '#5A3A22', .014, ink=L)
                for k, (hx, hh) in enumerate(((-.34, .16), (-.22, .40), (-.12, .12), (.12, .30), (.20, .10), (.34, .34))):
                    R.line('chop', [(hx, 1.72 - abs(hx) * .15), (hx + .03, 1.74 + hh)], '#5A3A22', .013, .12, [1.2, .6], ink=L * .6)
                R.line('plaster', [(-.16, 1.62), (.02, 1.66)], '#F3D2B0', .02, .10, ink=L * .5, round_ends=True)
            head(R, sk, look(.6, .1, -.4, 1.0), ease(.12, .05), ease(.7, -.9), ease(.35, .30), bad, brow=act, worry=act)
    elif kind == 'uncle':  # paper stuck to the shoe
        sk, c = '#A9683C', '#F2B632'
        shoes('#7A3B22', '#7A3B22', (-.17, add(.15, mul(act, .28))), (0.0, mul(act, .22)))
        R.line('paper', [(add(.10, mul(act, .28)), add(.03, mul(act, .14))), (-.35, .06), (-.62, .02), (-.95, .07), (-1.35, .02)], WHITE, -.02, .20, smooth=.9, round_ends=False, ink=L * .8)
        for lx, kx in ((-.16, 0), (.18, .28)):
            R.line('leg', [(lx, 1.2), (add(lx, mul(act, kx * .9)), add(.18, mul(act, .20 if kx else 0)))], WHITE, 0, .34, ink=L)
        R.fill('kurta', [(-.24, 2.80), (-.54, 2.56), (-.62, 1.8), (-.60, .78), (.60, .78), (.64, 1.8), (.52, 2.56), (.26, 2.80)], c, .004, smooth=.7, corners=(3, 4), ink=L * 1.2)
        R.line('kurta line', [(.16, 2.76), (.18, 1.9)], INK, .006, L * .8)
        arm((-.42, 2.56), 10, -48, 30, -20, c, sk, .06)
        with R.group('head', .03, (.02, 2.82), mix(0, 10)):
            def turban(R):
                R.fill('turban', [(-.78, 1.20), (-.30, 1.46), (.20, 1.54), (.68, 1.44), (.74, 1.76), (.40, 2.14), (-.14, 2.28), (-.68, 2.06), (-.90, 1.62)], '#D7345B', .045, ink=L * 1.2)
                for a, b, c_ in (((-.80, 1.50), (-.1, 1.80), (.70, 1.56)), ((-.76, 1.80), (-.1, 2.02), (.62, 1.80))):
                    R.line('wrap', [a, b, c_], INK, .046, L * .8)
            head(R, sk, look(.6, .2, -.8, -.9), ease(.12, .05), ease(.8, -.6), ease(.6, .35), turban, brow=act, beard='#E9E4DA', worry=act)
    elif kind == 'auntie':  # spinach in the teeth
        sk, c = '#C98A5E', '#2F8F6B'
        shoes('#C6283B', '#C6283B')
        R.fill('dress', [(-.24, 2.78), (-.50, 2.52), (-.52, 1.8), (-.86, .16), (.86, .16), (.52, 1.8), (.48, 2.52), (.24, 2.78)], c, 0, smooth=.6, corners=(3, 4), ink=L * 1.2)
        R.line('border', [(-.82, .30), (0, .24), (.82, .30)], '#F7C948', .002, .12)
        for k in range(5):
            R.dot('bead', (-.16 + .1 * k, 2.60 - .06 * (2 - abs(k - 2))), .055, '#F7C948', .004, ink=L * .5)
        arm((-.40, 2.52), 14, 92, 60, 168, c, sk, .06)
        with R.group('head', .03, (.02, 2.80)):
            head(R, sk, look(.6, .1, .7, -.8), ease(.10, .30), ease(.9, .3), ease(.8, .55), curls('#6B3A2A', [(-.70, .70, .26), (-.86, 1.05, .30), (-.80, 1.48, .30), (-.48, 1.84, .30), (-.04, 1.98, .28), (.34, 1.84, .22)]), spinach=True, glasses=True, lash=True)
    elif kind == 'boss':  # odd shoes
        sk, c = '#D99A6C', '#5B4A8A'
        shoes('#D7345B', '#35A36B', (-.20, .15))
        for lx in (-.18, .18):
            R.line('leg', [(lx, 1.5), (lx, .16)], '#3C3160', 0, .40, ink=L)
        R.fill('coat', [(-.26, 2.78), (-.60, 2.5), (-.76, 1.8), (-.60, 1.15), (.62, 1.15), (.84, 1.8), (.60, 2.5), (.28, 2.78)], c, .004, smooth=.9, corners=(3, 4), ink=L * 1.2)
        R.fill('shirt', [(.0, 2.80), (.10, 1.7), (.36, 1.9), (.34, 2.80)], WHITE, .006, smooth=.3, ink=L * .7)
        R.fill('bow', [(.02, 2.74), (.18, 2.66), (.34, 2.74), (.34, 2.52), (.18, 2.60), (.02, 2.52)], '#D7345B', .008, smooth=False, ink=L * .7)
        arm((-.46, 2.5), 12, 40, 40, 100, c, sk, .06)
        with R.group('head', .03, (.02, 2.80), mix(0, -12)):
            def bald(R):
                R.line('tuft', [(-.62, 1.10), (-.70, 1.34)], '#3A3038', .013, .20, ink=L * .6)
                R.line('strand', [(-.50, 1.70), (-.1, 1.98), (.36, 1.74)], INK, .013, L)
            head(R, sk, look(.6, .2, .2, -1.0), ease(.12, .10), ease(.7, -.9), ease(.4, .0), bald, brow=act, worry=act)
    elif kind == 'kid':  # the ice cream is on the floor
        sk, c = '#B87445', '#48A9C5'
        with R.group('kid', 0, scale=(.72, .72)):
            shoes('#F0672B', '#F0672B')
            for lx in (-.14, .16):
                R.line('leg', [(lx, 1.1), (lx, .16)], sk, 0, .24, ink=L)
            R.line('shorts', [(-.14, 1.12), (.16, 1.12)], '#2E3E6B', .003, .46, ink=L)
            R.fill('tee', [(-.22, 2.30), (-.42, 2.1), (-.42, 1.2), (.42, 1.2), (.42, 2.1), (.24, 2.30)], c, .004, smooth=.6, corners=(2, 3), ink=L * 1.2)
            R.line('stripe', [(-.42, 1.7), (.42, 1.7)], WHITE, .005, .14, round_ends=False)
            arm((-.34, 2.10), 60, 55, 110, 80, c, sk, .06, True)
            with R.group('head', .03, (.02, 2.32), mix(0, 12)):
                head(R, sk, look(.6, .3, .5, -1.0), ease(.05, .15), ease(.9, -1.0), ease(.7, .45), curls('#1F1B24', [(-.60, 1.30, .16), (-.58, 1.6, .2), (-.3, 1.84, .2), (.04, 1.88, .2), (.32, 1.74, .16)]), worry=act)
        with R.group('ice cream', .08, (.95, .10), 170):
            R.fill('cone', [(-.14, .0), (.14, .0), (0, -.42)], '#E0A458', 0, smooth=False, ink=L)
            R.fill('scoop', [(-.34, .02), (-.12, .16), (.12, .16), (.36, .02), (.1, -.05), (-.1, -.05)], '#F49AC1', .002, ink=L)
