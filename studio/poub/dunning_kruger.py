"""The Dunning-Kruger Effect. python3 dunning_kruger.py SECOND OUT.png"""
from cast import *

F = Film('dunning_kruger', (('THE DUNNING-KRUGER', 150, 6), ('EFFECT', 178, 9)), title_y=290)
END, at, past, shot = F.end, F.at, F.past, F.shot
PINE, OAK, SUN = (.80, .60, .36), (.52, .33, .18), (1, .80, .50)
HIM, HER = 'pintu', 'mummy'
B = 36.0  # how far the end of his ruler drops


# ------------------------------------------------------------------ things in the workshop

def bow(u, b=B):
    return b * u * u


def strip(c, x, y, w, h, b, col, lw=3):
    """A plank or a ruler that droops by b towards its right end."""
    n = 24
    for i in range(n + 1):
        c.line_to(x + w * i / n, y + bow(i / n, b))
    for i in range(n, -1, -1):
        c.line_to(x + w * i / n, y + h + bow(i / n, b))
    c.close_path(); fill(c, col, lw)


def ruler(c, x, y, w=300, b=B, h=22, col=(.98, .80, .22)):
    strip(c, x, y, w, h, b, col, 2.6)
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    for i in range(1, 30):
        u = i / 30; e = bow(u, b)
        c.move_to(x + w * u, y + 1 + e); c.line_to(x + w * u, y + (10 if i % 5 == 0 else 6) + e)
    set_ink(c, 1.5); c.stroke()


def shelf(c, b=B, wob=0.0, col=PINE):
    """Three boards, from x -150 to 150; the top board's upper face is at y -210 on the left."""
    k = b / B
    for x, lean in ((-140, .035), (118, -.05)):
        c.save(); c.translate(x + 11, 0); c.rotate((lean * k) + wob); box(c, -11, -196 + bow(.9 if x > 0 else 0, b), 22, 196 - bow(.9 if x > 0 else 0, b), mix(col, OAK, .35), 3); c.restore()
    c.save(); c.translate(0, 0); c.rotate(wob * .5)
    strip(c, -142, -66, 284, 14, -.4 * b, col); strip(c, -146, -138, 292, 14, .7 * b, col); strip(c, -150, -210, 300, 16, b, col)
    for x, y in ((-128, -201), (-116, -199), (126, -201 + bow(.92, b))):
        c.move_to(x, y); c.line_to(x + 3 * k, y - 12); set_ink(c, 4); c.stroke()
    c.restore()


def marble(c, x, y, r=10, spin=0.0):
    c.arc(x, y - r, r, 0, math.tau); fill(c, (.20, .58, .86), 2.4)
    c.save(); c.translate(x, y - r); c.rotate(spin); c.move_to(-r * .7, 0); c.curve_to(-r * .2, -r * .7, r * .2, r * .7, r * .7, 0); c.set_source_rgb(1, .92, .55); c.set_line_width(2.6); c.stroke(); c.restore()
    c.arc(x - 3, y - r - 4, 2.3, 0, math.tau); c.set_source_rgba(1, 1, 1, .9); c.fill()


def medal(c, x, y, s=1.0, swing=0.0):
    c.save(); c.translate(x, y); c.rotate(swing); c.scale(s, s)
    c.move_to(-9, 0); c.line_to(9, 0); c.line_to(6, 24); c.line_to(-6, 24); c.close_path(); fill(c, (.82, .16, .20), 2.2)
    for i in range(20):
        a, r = i * math.tau / 20, 15 if i % 2 else 12
        c.line_to(r * math.cos(a), 34 + r * math.sin(a))
    c.close_path(); fill(c, (1, .78, .20), 2.4)
    c.arc(0, 34, 6.5, 0, math.tau); c.set_source_rgb(.86, .58, .10); c.fill(); c.restore()


def crate(c, x, h=84):
    """What he stands on to reach."""
    box(c, x - 62, -h, 118, h, (.66, .46, .27), 3.2)
    for y in (-h + 25, -h + 53):
        c.move_to(x - 62, y); c.line_to(x + 56, y)
    set_ink(c, 2.6); c.stroke()
    box(c, x - 56, -h, 14, h, (.54, .36, .20), 2.6); box(c, x + 36, -h, 14, h, (.54, .36, .20), 2.6)


def hammer(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(a)
    box(c, -4, -62, 8, 70, OAK, 2.4); box(c, -22, -80, 44, 20, (.42, .46, .52), 2.8); c.restore()


def pencil(c, x, y, a=.3, s=1.0):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s); box(c, -26, -3.5, 44, 7, (.95, .45, .20), 2); c.move_to(18, -3.5); c.line_to(28, 0); c.line_to(18, 3.5); c.close_path(); fill(c, (.95, .82, .62), 2); c.restore()


def maker(c, x, T, s=1.3, face=1, won=0, y=0.0, **k):
    """Him, with a pencil behind the ear and, since lunchtime, a medal."""
    rat(c, x, y, s, face, HIM, t=T, **k)
    c.save(); c.translate(x, y); c.scale(face * s, s)
    pencil(c, -14, -150, -.45)
    if won:
        medal(c, 20, -84, .72, .08 * math.sin(T * 4))
    c.restore()


def master(c, x, T, s=1.42, face=-1, y=0.0, **k):
    """Her: spectacles, an apron, thirty years."""
    rat(c, x, y, s, face, HER, t=T, **k)
    c.save(); c.translate(x, y); c.scale(face * s, s)
    c.move_to(-6, -92); c.line_to(30, -92); c.line_to(41, -60); c.line_to(43, -18); c.line_to(-22, -18); c.line_to(-18, -60); c.close_path(); fill(c, (.20, .36, .42), 2.6)
    rounded(c, 2, -52, 26, 20, 4); fill(c, (.15, .28, .33), 2); box(c, 8, -64, 4, 18, (.95, .45, .2), 1.6); box(c, 17, -62, 4, 16, (.75, .78, .8), 1.6)
    c.restore()


def shop(c):
    """The back wall: boards, a window, tools that hang straight."""
    for i in range(24):
        c.rectangle(-1200 + 100 * i, -720, 100, 720); c.set_source_rgb(*mix((.46, .30, .20), (.36, .23, .16), hsh(i, 71))); c.fill_preserve(); c.set_source_rgba(.10, .06, .05, .7); c.set_line_width(3); c.stroke()
    box(c, -470, -520, 240, 250, (1, .88, .60), 9)
    c.move_to(-350, -520); c.line_to(-350, -270); c.move_to(-470, -395); c.line_to(-230, -395); set_ink(c, 8); c.stroke()
    box(c, 90, -540, 380, 220, (.24, .17, .13), 6)
    for i, (w, h) in enumerate(((10, 120), (34, 90), (12, 150), (44, 60), (10, 130), (26, 110))):
        x = 125 + 58 * i
        box(c, x + 14, -520, 8, h, OAK, 3); box(c, x + 18 - w / 2, -520 + h, w, 44, (.50, .55, .60), 3)
    for x in (-900, 660):
        box(c, x, -430, 300, 16, OAK, 4)
        for j in range(5):
            box(c, x + 16 + 56 * j, -430 - 40 - 60 * hsh(j, x), 40, 40 + 60 * hsh(j, x), mix((.30, .46, .44), (.70, .34, .22), hsh(j, x + 1)), 3)


def cabinet(c):
    """What she makes."""
    box(c, -120, -400, 240, 400, (.44, .24, .13), 4); box(c, -134, -420, 268, 24, (.36, .19, .10), 4)
    for x in (-108, 6):
        box(c, x, -384, 102, 250, (.52, .30, .17), 3); box(c, x + 14, -368, 74, 218, (.46, .26, .14), 2.4)
    for i in range(2):
        box(c, -108, -122 + 56 * i, 216, 48, (.52, .30, .17), 3); c.arc(0, -98 + 56 * i, 6, 0, math.tau); fill(c, GOLD, 2)


WALL = Plate(-1210, -730, 1210, 10, 1.0, shop)
CAB = Plate(-140, -430, 140, 6, 1.3, cabinet)


def workshop(sh, T, light=1.0, wall=2.3, x=0.0, col=SUN):
    c = sh.c
    c.set_source_rgb(.16, .10, .08); c.paint()
    sh.plate(WALL, wall, x, 0, tint=(.10, .06, .07, .30 + .35 * (1 - light)))
    a = sh.at(0, 0, wall)[1]
    g = cairo.LinearGradient(0, a, 0, H); g.add_color_stop_rgb(0, .30, .19, .13); g.add_color_stop_rgb(1, .20, .12, .09)
    c.set_source(g); c.rectangle(0, a, W, H); c.fill()
    for i in range(-9, 10):
        c.move_to(*sh.at(150 * i, 0, wall)); c.line_to(*sh.at(150 * i, 0, .55))
    c.set_source_rgba(.08, .04, .04, .35); c.set_line_width(2); c.stroke()
    sh.glow(-350 + x, -390, wall, 380, col, .75 * light)
    # a shaft of sun across the floor
    c.save(); c.set_operator(cairo.OPERATOR_ADD)
    p = [sh.at(-470 + x, -520, wall), sh.at(-230 + x, -520, wall), sh.at(210 + x, 0, wall * .62), sh.at(-190 + x, 0, wall * .62)]
    c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path()
    g = cairo.LinearGradient(0, p[0][1], 0, p[2][1]); g.add_color_stop_rgba(0, *col, .20 * light); g.add_color_stop_rgba(1, *col, .05 * light); c.set_source(g); c.fill(); c.restore()
    dust(sh, T, a=.35 * light)


RIM = (-4, 4, SUN, .8)


# ------------------------------------------------------------------ an expert by lunchtime

@shot(0)
def s_nail(T, d, u):
    """He hammers, hard, at a shelf that was better off before."""
    beat = (d * 2.6) % 1
    n = int(d * 2.6)
    up = ease(clamp(beat / .55)) * (1 - ease(clamp((beat - .70) / .10)))
    bang = math.exp(-((beat - .80) % 1) * 9) * (d > .3)
    sh = Shot(14, -176, 2.25 + .10 * d, 1.0, aperture=7, shake=5 * bang, t=T)
    workshop(sh, T)
    sh.live(1.06, lambda q: (q.save(), q.translate(120, 0), shelf(q, B * clamp((n + 1) / 6), .03 * bang * (-1) ** n), q.restore()), mirror=.10, rim=RIM)

    def draw(q):
        crate(q, -132)
        maker(q, -132, T, 1.42, 1, y=-84, expr='furious' if up > .3 else 'panic', lean=.08 - .12 * up, squash=.05 * bang, hand_r_target=(60 - 2 * up, -92 - 8 * up), hand_l_target=(56, -76), blink=bang > .7)
        hammer(q, -132 + 1.42 * (62 - 6 * up), -84 - 1.42 * (92 + 8 * up), 1.62 - 1.5 * up)
        for i in range(8):
            e = (beat - .80) % 1
            if e < .3:
                q.arc(-8 + 300 * (hsh(i, n) - .4) * e, -214 - 320 * hsh(i, n + 9) * e + 700 * e * e, 3, 0, math.tau); q.set_source_rgb(1, .86, .5); q.fill()
    sh.live(1.0, draw, mirror=.10, rim=RIM)
    sh.vignette(.45)
    return sh


@shot(at('expert', -.1))
def s_expert(T, d, u):
    """A medal, awarded by himself, to himself."""
    k = key(d, (.35, 0), (1.05, 1))
    on = d > 1.15
    sh = Shot(6, -140, 3.0 + .12 * d, 1.0, aperture=8)
    workshop(sh, T, x=120)

    def draw(q):
        maker(q, 0, T, 1.6, 1, won=on, expr='smug', head_tilt=-.10 * on, lean=-.06 * bounce(d - 1.15) if on else 0, squash=-.05 * bounce(d - 1.15) if on else 0, hand_r_target=(24, -72) if on else (60 - 36 * k, -110 + 26 * k), hand_l_target=(16, -58), blink=blink(T))
        if not on:
            medal(q, 1.6 * (60 - 40 * k), -1.6 * (110 - 26 * k), 1.15, .3 * math.sin(d * 8))
    sh.live(1.0, draw, mirror=.10, rim=RIM)
    if on:
        sh.glow(32, -90, 1, 120 * pop(d - 1.15), (1, .85, .4), .8 * math.exp(-(d - 1.15) * 2.5))
    sh.vignette(.45)
    return sh


@shot(at('shelf', -.1))
def s_shelf(T, d, u):
    """The shelf. Then the ruler goes on, and fits."""
    k = key(d, (1.9, 0), (3.1, 1))
    sh = Shot(key(d, (0, 40), (1.6, 6)), key(d, (0, -150), (1.6, -182)), key(d, (0, 2.6), (1.6, 2.15), (6, 2.3)), 1.0, aperture=7)
    workshop(sh, T)
    sh.live(1.04, lambda q: (q.save(), q.translate(96, 0), shelf(q, B, .008 * math.sin(T * 3)), q.restore()), mirror=.10, rim=RIM)

    def draw(q):
        crate(q, -148)
        maker(q, -148, T, 1.42, 1, y=-84, won=1, expr='smug', hand_r_target=(66, -92 - 12 * (1 - k)), hand_l_target=(56, -86 - 12 * (1 - k)), blink=blink(T), lean=.05 * k)
        q.save(); q.translate(-54, -232 - 26 * (1 - k)); q.rotate(-.13 * (1 - k)); ruler(q, 0, 0); q.restore()
    sh.live(1.0, draw, mirror=.10, rim=RIM)
    sh.vignette(.45)
    return sh


@shot(at('straight', -.1))
def s_straight(T, d, u):
    """A perfect fit."""
    sh = Shot(10, -196, 3.9 + .1 * d, 1.0, aperture=9)
    workshop(sh, T, x=-100)
    sh.live(1.0, lambda q: (shelf(q), ruler(q, -150, -232 - 8 * (1 - ease(d / .2)))), rim=RIM)
    s = (d - .35) / .7
    if 0 < s < 1:  # a gleam runs along it
        x = -150 + 300 * s
        sh.glow(x, -222 + bow(s), 1.0, 60, (1, 1, .85), .9 * math.sin(math.pi * s))
    sh.live(.86, lambda q: maker(q, 172, T, 1.3, -1, won=1, expr='smug', y=10, blink=1 if d > 1.0 else 0, head_tilt=-.08), rim=RIM, soft=1.5)
    sh.vignette(.45)
    return sh


@shot(at('advice', -.1))
def s_advice(T, d, u):
    """He explains flying to a pigeon."""
    m = .8 * max(0, math.sin(T * 17)) * (.6 + .4 * math.sin(T * 3))
    flap = math.sin(T * 9)
    sh = Shot(0, -128, 2.5 + .1 * d, 1.0, aperture=7)
    street(sh, T, night=0, dim=.05, haze=.12)

    def draw(q):
        maker(q, -98, T, 1.42, 1, won=1, expr='smug', mouth_open=m, hand_r_target=(58, -104 + 26 * flap), hand_l_target=(-34, -104 + 26 * flap), lean=.05 * flap)
        pigeon(q, 104, 0, 1.4, -1, blink=.42 if d < 1.7 else .42 + .5 * blink(T, 1.1), expr='deadpan', head_bob=1.5 * math.sin(T * 2))
    sh.live(1.0, draw, mirror=.12, rim=(-4, 4, (1, .92, .74), .7))
    road(sh, 0)
    sh.vignette(.35)
    return sh


def both(sh, T, him=None, her=None, b=B, x=0.0, wob=0.0, top=None, z=1.03):
    """The shelf between the two of them."""
    sh.plate(CAB, 1.75, 330, 0, tint=(.10, .06, .07, .22))

    def piece(q):
        q.save(); q.translate(x, 0); shelf(q, b, wob); q.restore()
        if top:
            top(q)
    sh.live(z, piece, mirror=.10, rim=RIM)
    if him is not None:
        sh.live(1.0, lambda q: maker(q, *him[0], **him[1]), mirror=.10, rim=RIM)
    if her is not None:
        sh.live(1.0, lambda q: master(q, *her[0], **her[1]), mirror=.10, rim=RIM)


@shot(at('her', -.1))
def s_her(T, d, u):
    """And carpentry, to a carpenter."""
    m = .8 * max(0, math.sin(T * 17)) * (d < 3.4)
    wide = d > 2.0
    sh = Shot(12, -150, 2.35 if not wide else key(d, (2, 1.62), (5.5, 1.72)), 1.0, aperture=6)
    workshop(sh, T)
    sh.plate(CAB, 1.55, 250 if wide else 330, 0, tint=(.10, .06, .07, .14))

    def draw(q):
        maker(q, -112, T, 1.36, 1, won=1, expr='smug', mouth_open=m, hand_r_target=(64, -92 + 14 * math.sin(T * 7)), hand_l_target=(20, -60), head_tilt=.05 * math.sin(T * 5), blink=blink(T))
        master(q, 112, T, 1.5, -1, blink=.30 + .7 * blink(T + .9, 2.1), hand_r_target=(34, -58), hand_l_target=(24, -56), breath=.5 + .5 * math.sin(T * 1.6))
    sh.live(1.0, draw, mirror=.10, rim=RIM)
    sh.vignette(.45)
    return sh


@shot(at('nothing', -.1))
def s_nothing(T, d, u):
    """She looks. It takes a while."""
    sh = Shot(key(u, (0, 74), (1, 60)), -166, 2.35, 1.0, aperture=7)
    workshop(sh, T)
    both(sh, T, ((-178, T, 1.36, 1), dict(won=1, expr='smug', blink=blink(T), hand_r_target=(40, -60), hand_l_target=(26, -56), head_tilt=-.05)),
         ((214, T, 1.5, -1), dict(head_tilt=.16 * math.sin(clamp(d / 2.4) * math.pi), look_x=.6, look_y=.5 * math.sin(d * 1.6), blink=blink(T, 1.9), hand_r_target=(34, -58), hand_l_target=(24, -56))))
    sh.vignette(.45)
    return sh


ROLL = past('marble', .55)


@shot(at('marble', -.1))
def s_marble(T, d, u):
    """She puts down one marble. Nobody breathes."""
    r = T - ROLL
    put = clamp((T - past('marble', -1.0)) / .75)
    flick = key(T, (past('marble', -1.45), 0), (past('marble', -1.0), 1), (past('marble', -.5), 1), (past('marble', .1), 0))
    run = clamp(r / 1.75) ** 2.2 if r > 0 else 0
    e = r - 1.75  # over the edge
    fall = clamp(e / .30)
    close = .2 < r < 1.75
    sh = Shot(key(r, (-.5, 70), (.2, -30), (1.7, 110), (2.4, 60)), key(r, (-.6, -190), (0, -178), (1.7, -186), (2.2, -140)), key(r, (-1, 2.1), (.3, 2.6), (1.7, 2.6), (2.4, 2.1)), 1.0, aperture=8)
    workshop(sh, T)
    ux = -118 + 268 * run
    uu = (ux + 150) / 300
    stare = clamp(uu)
    hx, hy = 214 - 1.5 * 34, 0

    def top(q):
        if e < 0:
            if put > 0:
                hold = 1 - put
                marble(q, mixn(-118, 150, hold), mixn(-210, -128, hold) - 150 * math.sin(math.pi * hold) if put < 1 else -210 + bow(uu) - 12 * hit(T, past('marble', -.05), .06), spin=run * 24 + hold * 9)
        else:
            t = e
            x = 150 + 120 * min(t, .33) + (90 * (t - .33) if t > .33 else 0) * math.exp(-max(0, t - .33) * .4)
            y = -174 + 60 * t + 1500 * t * t
            if y > 0:  # bounces
                q_ = t - .325
                y = -abs(math.sin(q_ * 9)) * 46 * math.exp(-q_ * 3.2)
            marble(q, x, y, spin=t * 9 + 24)
    his = ('smug' if r < .7 else 'deadpan' if r < 1.8 else 'shock')
    both(sh, T, ((-206, T, 1.36, 1), dict(won=1, expr=his, blink=blink(T) if r < 0 else 0, head_tilt=.10 * stare, look_x=.8, look_y=.4 * stare + (.6 if e > .3 else 0), hand_r_target=(40, -60), hand_l_target=(26, -56))),
         ((246, T, 1.5, -1), dict(hand_r_target=(34 + 26 * flick, -58 - 36 * flick), hand_l_target=(24, -56), head_tilt=.05 - .10 * flick, blink=1 if 2.7 < r < 2.85 else 0)), top=top)
    sh.vignette(.5)
    return sh


def mixn(a, b, k):
    return a + (b - a) * k


@shot(at('title', -.6))
def s_title(T, d, u):
    """The marble comes to rest against his foot."""
    k = 1 - math.exp(-d * 1.6)
    sh = Shot(0, key(u, (0, -205), (1, -260)), key(u, (0, 2.05), (1, 1.6)), 1.0, aperture=7)
    workshop(sh, T, light=.7)
    sh.live(1.35, lambda q: (q.save(), q.translate(250, 0), shelf(q), q.restore()), tint=(.10, .06, .07, .25), rim=RIM)

    def draw(q):
        maker(q, -60, T, 1.36, 1, won=1, expr='shock' if d < 2.4 else 'deadpan', head_tilt=.30, look_y=.9, hand_r_target=(38, -56), hand_l_target=(26, -54), blink=1 if 2.3 < d < 2.45 else 0)
        marble(q, 180 - 187 * k, 0, spin=-k * 18)
    sh.live(1.0, draw, mirror=.14, rim=RIM)
    sh.wash((.05, .02, .03), .30)
    sh.vignette(.6)
    return sh


# ------------------------------------------------------------------ one ruler

def blueprint(c, T):
    c.set_source_rgb(.09, .20, .27); c.paint()
    c.set_line_width(1.5); c.set_source_rgba(.60, .85, .90, .11)
    for x in range(-60, W + 60, 60):
        c.move_to(x + (T * 6) % 60, 0); c.line_to(x + (T * 6) % 60, H)
    for y in range(0, H, 60):
        c.move_to(0, y); c.line_to(W, y)
    c.stroke()


@shot(at('look', -.15))
def s_ruler(T, d, u):
    """His ruler, held up to a thread pulled tight."""
    e = T - at('bent')
    sh = Shot(0, 0, 1, 1); c = sh.c
    blueprint(c, T)
    c.save(); c.translate(W / 2 + 6 * math.sin(T), H / 2 + 20); c.scale(3.6 + .10 * d, 3.6 + .10 * d); c.rotate(-.10 * (1 - ease(d / .6)))
    c.translate(-150, -8)
    c.save(); c.translate(5, 9); c.set_source_rgba(0, .03, .05, .35); strip(c, 0, 0, 300, 22, B, (.03, .08, .11), 0); c.restore()
    ruler(c, 0, 0)
    k = key(e, (-.35, 0), (.15, 1))
    if k > 0:
        hum = 2.2 * math.exp(-max(0, e - .15) * 5) * math.sin(e * 70)
        c.move_to(-30, -.5); c.curve_to(100, hum, 200, -hum, -30 + 360 * k, -.5); c.set_source_rgb(1, .95, .86); c.set_line_width(1.8); c.stroke()
        for x in (-30, -30 + 360 * k):
            c.arc(x, -.5, 4.2, 0, math.tau); fill(c, (.90, .28, .22), 1.6)
        gap = ease((e - .15) / .5)
        if gap > 0:  # daylight between the thread and the ruler
            c.move_to(0, 0)
            for i in range(25): c.line_to(300 * i / 24, bow(i / 24))
            c.line_to(300, 0); c.close_path(); c.set_source_rgba(1, .72, .25, .50 * gap); c.fill()
    c.restore()
    sh.vignette(.45)
    return sh


def bench(c):
    box(c, -420, -78, 840, 26, (.44, .28, .17), 4)
    for x in (-380, 330):
        box(c, x, -52, 50, 52, (.34, .21, .13), 4)


@shot(at('cut', -.12))
def s_cut(T, d, u):
    """He draws along it and saws; then he brings back the very same ruler."""
    check = past('cut', -1.75) if F.off['cut'] - F.on['cut'] > 3.4 else at('cut', 1.7)
    e = T - check
    sh = Shot(16, -132, 2.45 + .03 * d, 1.0, aperture=7)
    workshop(sh, T, x=60)
    sh.live(1.05, bench, mirror=.08, rim=RIM)
    k = clamp(d / max(1.2, check - at('cut') - .2))

    def draw(q):
        y0 = -96
        if e < 0:  # the board, the ruler on it, and the saw following it
            box(q, -40, y0 - 8, 330, 26 + B, PINE, 3)
            ruler(q, -30, y0 - 30)
            x = -30 + 300 * k
            q.move_to(-30, y0 - 7)
            for i in range(1, 25): q.line_to(-30 + 300 * k * i / 24, y0 - 7 + bow(k * i / 24))
            set_ink(q, 4); q.stroke()
            maker(q, -128 + 46 * k, T, 1.34, 1, won=1, y=0, expr='smug', hand_r_target=(76, -84), hand_l_target=(66, -92), lean=.12 + .05 * math.sin(T * 16), blink=blink(T))
            sx = x + 9 * math.sin(T * 32)
            q.save(); q.translate(sx, y0 - 8 + bow(k)); q.rotate(-.9)
            q.move_to(-10, 0); q.line_to(118, -12); q.line_to(118, -36); q.line_to(-6, -16); q.close_path(); fill(q, (.76, .80, .84), 2.6); rounded(q, 108, -44, 34, 36, 8); fill(q, RED, 2.8); q.restore()
            for i in range(10):
                f = (T * 2.2 + hsh(i)) % 1
                q.arc(x + 50 * (hsh(i, 2) - .5), y0 + 14 + 70 * f, 2.2, 0, math.tau); q.set_source_rgba(.95, .80, .5, 1 - f); q.fill()
        else:
            strip(q, -30, y0 - 8, 300, 26, B, PINE)
            h = 1 - ease(e / .7)
            ruler(q, -30, y0 - 30 - 70 * h)
            maker(q, -118, T, 1.34, 1, won=1, expr='smug', hand_r_target=(78, -88 - 50 * h), hand_l_target=(68, -92 - 50 * h), lean=.10, blink=blink(T))
    sh.live(1.0, draw, rim=RIM)
    sh.vignette(.45)
    return sh


@shot(at('matched', -.1))
def s_matched(T, d, u):
    sh = Shot(0, 0, 1, 1); c = sh.c
    blueprint(c, T)
    k = 1 - ease(d / .35)
    c.save(); c.translate(W / 2, H / 2 + 30); c.scale(3.7, 3.7); c.translate(-150, -20 + 1.2 * hit(d, .37, .05) * 3)
    strip(c, 0, 14, 300, 26, B, PINE); ruler(c, 0, -8 - 46 * k)
    c.restore()
    if d > .35:
        a = math.exp(-(d - .35) * 4)
        for i in range(9):
            x = W / 2 - 520 + 130 * i; y = H / 2 + 25 + 3.7 * bow(i / 8)
            c.move_to(x, y - 90 - 60 * (1 - a)); c.line_to(x, y - 130 - 90 * (1 - a)); c.set_source_rgba(1, .9, .6, a); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    sh.vignette(.45)
    return sh


@shot(at('trap', -.12))
def s_trap(T, d, u):
    """Making on the left, checking on the right. The same ruler runs through both."""
    join = key(d, (2.6, 0), (3.9, 1))
    out = Shot(0, 0, 1, 1); c = out.c
    c.set_source_rgb(.05, .04, .05); c.paint()

    def side(right):
        sh = Shot(4, -150, 2.2, 1.0, aperture=7)
        workshop(sh, T, light=1 if not right else .8, x=-160 if right else 160, col=SUN if not right else (.72, .86, 1))
        saw = math.sin(T * 14)

        def draw(q):
            maker(q, -56 if not right else 56, T + right, 1.34, 1 if not right else -1, won=1, expr='smug' if right else 'deadpan', hand_r_target=(62 + (6 * saw if not right else 0), -104), hand_l_target=(54, -100), head_tilt=.10 if not right else .02 + .08 * math.sin(T * 2.2), blink=blink(T + 2 * right))
            if not right:
                pencil(q, 40 + 8 * saw, -146, 1.1, 1.0)
        sh.live(1.0, draw, rim=RIM)
        sh.vignette(.5)
        return sh
    gap = 26 * (1 - join)
    for i, s in enumerate((side(False), side(True))):
        in_ = ease((d - .9 * i) / .45)
        x0 = 0 if i == 0 else W / 2 + gap / 2
        c.save(); c.translate(0, (1 - in_) * H * (1 if i else -1)); c.rectangle(x0, 0, W / 2 - gap / 2, H); c.clip(); c.set_source_surface(s.s, -W / 4 if i == 0 else W / 4, 0); c.paint(); c.restore()
    # the ruler, one piece, right across the cut
    r = key(d, (1.5, 0), (2.4, 1))
    c.save(); c.translate(W / 2, H * .72 + (1 - r) * 500); c.scale(4.3, 4.3); c.translate(-150, -14)
    c.save(); c.translate(3, 7); strip(c, 0, 0, 300, 22, B, (.03, .02, .02), 0); c.restore()
    ruler(c, 0, 0); c.restore()
    return out


@shot(at('lying', -.12))
def s_lying(T, d, u):
    """An honest face, and a ruler held like something precious."""
    sh = Shot(4, -150, 3.0 + .06 * d, 1.0, aperture=8)
    workshop(sh, T, light=.8, x=60)
    empty = T > past('lying', -2.6)
    reach = ease((T - past('lying', -2.6)) / .8)

    def draw(q):
        maker(q, 0, T, 1.55, 1, won=1, expr='deadpan', head_tilt=.03 * math.sin(T * 1.4), look_x=.4 - .8 * reach, look_y=.3 * reach, blink=blink(T, 2.2), hand_r_target=(44, -70), hand_l_target=(28, -62))
        q.save(); q.translate(50, -58); q.rotate(-1.2); q.scale(.52, .52); ruler(q, -90, -10); q.restore()
        q.arc(1.55 * 44, -1.55 * 70, 7, 0, math.tau); fill(q, (.94, .72, .68), 2.2)
    sh.live(1.0, draw, mirror=.10, rim=RIM)
    sh.vignette(.5)
    return sh


# ------------------------------------------------------------------ a hundred steps

N, SX, SY = 100, 30.0, 15.0


def step(i):
    """The top of step i, 1 to 100."""
    return (i - 50) * SX, -i * SY


def stairs(c):
    for i in range(1, N + 1):
        x, y = step(i)
        c.rectangle(x - SX / 2, y, SX + 3, -y + 900); c.set_source_rgb(*mix((.15, .30, .36), (.33, .50, .50), i / N)); c.fill()
        c.rectangle(x - SX / 2, y, SX, 4); c.set_source_rgb(*mix((.42, .62, .62), (.80, .90, .78), i / N)); c.fill()
        if i % 10 == 0:
            c.rectangle(x - SX / 2, y, SX, 9); c.set_source_rgb(1, .80, .40); c.fill()


STAIRS = Plate(-1560, -1540, 1560, 900, .75, stairs)


def flag(c, x, y, T, s=1.0, a=1.0, col=(.93, .28, .22)):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, 0); c.line_to(0, -118); c.set_line_cap(cairo.LINE_CAP_ROUND); set_ink(c, 7); c.stroke()
    c.move_to(2, -116)
    for i in range(9): c.line_to(2 + 9 * i, -116 + 5 * math.sin(T * 6 - i * .8) * i / 8)
    for i in range(8, -1, -1): c.line_to(2 + 9 * i, -70 + 5 * math.sin(T * 6 - i * .8) * i / 8)
    c.close_path(); fill(c, col, 3, a); c.restore()


def climb(sh, T, warm=0.0, steps=True):
    c = sh.c
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, *mix((.96, .70, .42), (.98, .82, .56), warm)); g.add_color_stop_rgb(1, *mix((.62, .32, .34), (.90, .58, .42), warm))
    c.set_source(g); c.paint()
    if steps:
        sh.plate(STAIRS, 1.0, 0, 0)


def on_step(q, i, f):
    q.save(); q.translate(*step(i)); f(q); q.restore()


@shot(at('tests', -.15))
def s_tests(T, d, u):
    """An exam. He finishes first."""
    done = d > 2.3
    sh = Shot(key(u, (0, -60), (1, 40)), -128, key(u, (0, 2.0), (1, 1.8)), 1.0, aperture=5)
    c = sh.c
    c.set_source_rgb(.17, .30, .32); c.paint()
    a = sh.at(0, 0, 2.3)[1]
    c.rectangle(0, a, W, H); c.set_source_rgb(.36, .27, .20); c.fill()
    sh.live(2.25, lambda q: (box(q, -420, -430, 840, 240, (.10, .22, .20), 9), [box(q, x, -450, 130, 260, (1, .90, .66), 6) for x in (-760, 620)]), rim=None)
    sh.glow(-700, -330, 2.2, 420, SUN, .5)

    def desk(q, x, who, i):
        me = i == 4
        w = math.sin(T * (13 + i) + i)
        if who == 'p':
            pigeon(q, x, 0, 1.12, 1, lean=.10, blink=blink(T + i), head_bob=3 * w)
        else:
            fn = (lambda **k: maker(q, x, T, 1.14, 1, won=1, **k)) if me else (lambda **k: rat(q, x, 0, 1.14, 1, who, t=T + i, **k))
            if me and done:
                fn(expr='smug', hand_r_target=(20, -140), hand_l_target=(-8, -134), lean=-.16, blink=.9)
            else:
                fn(expr='smug' if me else 'panic' if i % 2 else 'deadpan', head_tilt=.18, hand_r_target=(58 + 5 * w, -66), hand_l_target=(50, -62), blink=blink(T + i))
        box(q, x + 26, -66, 118, 11, PINE, 3); box(q, x + 38, -55, 10, 55, OAK, 2.6); box(q, x + 124, -55, 10, 55, OAK, 2.6)
        q.save(); q.translate(x + 60, -72); q.transform(cairo.Matrix(1, 0, -.6, .35, 0, 0)); box(q, 0, -16, 54, 40, (.98, .97, .92), 2); q.restore()
    for z, row in ((1.55, ((-330, 'ramesh', 0), (-90, 'p', 1), (150, 'vikram', 2), (390, 'papa', 3))), (1.0, ((-250, 'mummy', 5), (0, HIM, 4), (250, 'p', 6)))):
        sh.live(z, lambda q, row=row: [desk(q, *r) for r in row], tint=(.08, .14, .16, .30) if z > 1.2 else None, mirror=.08, rim=(-4, 4, SUN, .7))
    dust(sh, T, a=.3)
    sh.vignette(.45)
    return sh


HERE_, THERE = step(12), step(62)


@shot(at('twelve', -.12))
def s_twelve(T, d, u):
    """A staircase of a hundred. Pull back, and he is on the twelfth."""
    k = ease((d - .4) / 2.6)
    sh = Shot(mixn(HERE_[0] + 40, -420, k), mixn(HERE_[1] - 90, -470, k), mixn(2.5, .72, k ** .7), 1.0, aperture=0)
    climb(sh, T)

    def draw(q):
        for i, w in ((3, 'ramesh'), (7, 'vikram')):
            on_step(q, i, lambda g, w=w: rat(g, 0, 0, .62, 1, w, t=T + i))
        on_step(q, 12, lambda g: maker(g, 0, T, .95, 1, won=1, expr='smug', blink=blink(T), hand_r_target=(40, -60), hand_l_target=(26, -56), lean=-.05))
    sh.live(1.0, draw, rim=(-3, 4, (1, .90, .66), .8))
    sh.vignette(.4)
    return sh


@shot(at('sixtytwo', -.1))
def s_sixtytwo(T, d, u):
    """He throws his flag. It lands fifty steps up."""
    f = clamp((d - .25) / .75)
    land = d - 1.0
    sh = Shot(key(d, (0, -960), (.3, -940), (.66, -390), (1.0, 0), (4, -90)), key(d, (0, -300), (.3, -340), (.66, -780), (1.0, -900), (4, -640)), key(d, (0, 1.1), (1.0, 1.05), (2.2, .74)), 1.0, aperture=0, shake=9 * math.exp(-land * 9) * (land > 0), t=T)
    climb(sh, T)

    def draw(q):
        on_step(q, 12, lambda g: maker(g, 0, T, .95, 1, won=1, expr='smug', hand_r_target=(60, -120) if d < .5 else (40, -60), hand_l_target=(26, -56), lean=.10 if .2 < d < .5 else -.06))
        x, y = mixn(HERE_[0] + 40, THERE[0], f), mixn(HERE_[1] - 110, THERE[1], f) - 380 * math.sin(math.pi * f) * (1 - .3 * f)
        q.save(); q.translate(x, y); q.rotate(.9 * (1 - f) * math.sin(f * 9) + (.16 * math.exp(-land * 5) * math.cos(land * 26) if land > 0 else 0)); flag(q, 0, 0, T, 1.5 if f < 1 else 1.7); q.restore()
        if land > .1:  # the gap
            n = int(50 * ease((land - .1) / .8))
            for i in range(13, 13 + n):
                a, b = step(i); q.rectangle(a - SX / 2, b, SX, 11); q.set_source_rgb(1, .86, .42); q.fill()
    sh.live(1.0, draw, rim=(-3, 4, (1, .90, .66), .8))
    sh.vignette(.4)
    return sh


@shot(at('best', -.12))
def s_best(T, d, u):
    """At the top she looks down, and puts her own flag lower than she stands."""
    p = key(d, (1.0, 0), (1.8, 1))
    you, mark = step(88), step(75)
    sh = Shot(key(u, (0, you[0] - 60), (1, you[0] - 180)), key(u, (0, you[1] - 60), (1, you[1] + 40)), key(u, (0, 1.55), (1, 1.05)), 1.0, aperture=0)
    climb(sh, T, .5)

    def draw(q):
        on_step(q, 88, lambda g: master(g, 0, T, 1.15, -1, head_tilt=.12, look_y=.5, blink=blink(T), hand_r_target=(58 - 20 * p, -80), hand_l_target=(24, -56)))
        q.save(); q.translate(mixn(you[0] - 60, mark[0], p), mixn(you[1] - 90, mark[1], p) - 150 * math.sin(math.pi * p)); q.rotate(.10 * hit(d, 1.9, .1)); flag(q, 0, 0, T, 1.35, col=(.20, .56, .62)); q.restore()
        e = d - 2.4  # everyone, up here with her, in her mind
        for j, i in enumerate((79, 82, 85, 92, 95)):
            a = ease((e - .16 * j) / .4) * (.42 + .10 * math.sin(T * 4 + j))
            if a > 0:
                x, y = step(i)
                q.push_group(); rat(q, x, y, .82, -1 if i > 88 else 1, ('ramesh', 'vikram', 'papa', 'bully', 'pintu')[j], t=T + j, expr='smug'); q.pop_group_to_source(); q.paint_with_alpha(a)
    sh.live(1.0, draw, rim=(-3, 4, (1, .92, .70), .8))
    sh.vignette(.35)
    return sh


@shot(at('taught', -.12))
def s_taught(T, d, u):
    """She teaches him. As he learns, his flag comes down the stairs to meet him."""
    t0 = at('taught', 2.6)
    if T < t0:
        sh = Shot(4, -146, 2.35 + .04 * d, 1.0, aperture=7)
        workshop(sh, T, light=1)
        sh.live(1.05, bench, mirror=.08, rim=RIM)
        pl = math.sin(T * 5)

        def draw(q):
            maker(q, -96, T, 1.36, 1, won=0, expr='deadpan', head_tilt=.18, hand_r_target=(66 + 9 * pl, -84), hand_l_target=(56 + 9 * pl, -86), lean=.10 + .05 * pl, blink=blink(T))
            master(q, 122, T, 1.5, -1, head_tilt=.12, hand_r_target=(66, -92), hand_l_target=(24, -56), blink=blink(T + 1), mouth_open=.25 * max(0, math.sin(T * 9)))
            strip(q, -70, -100, 200, 20, 0, PINE)
            box(q, -6 + 12 * pl, -118, 60, 18, OAK, 2.8); box(q, 12 + 12 * pl, -134, 12, 18, (.75, .78, .82), 2.4)
            for i in range(5):
                f = (T * 1.4 + i / 5) % 1
                q.arc(50 + 70 * f + 10 * i, -118 - 60 * math.sin(math.pi * f), 6 * (1 - f) + 2, .4, 5.2); q.set_source_rgb(.97, .84, .58); q.set_line_width(3.4); q.stroke()
        sh.live(1.0, draw, rim=RIM)
        sh.vignette(.45)
        return sh
    e = T - t0
    k = ease((e - .2) / 2.3)
    n = 62 - 37 * k
    now = 12 + 9 * ease((e - .4) / 2.6)
    hop = abs(math.sin(k * 37 * math.pi / 4)) * (0 < k < 1)
    sh = Shot(key(k, (0, -260), (1, -760)), key(k, (0, -520), (1, -330)), key(k, (0, .82), (1, 1.35)), 1.0, aperture=0)
    climb(sh, T, .7)

    def draw(q):
        i = int(now); f = now - i
        x, y = step(i); x2, y2 = step(i + 1)
        q.save(); q.translate(mixn(x, x2, ease(f)), mixn(y, y2, ease(f)) - 14 * math.sin(math.pi * f)); maker(q, 0, T, .95, 1, won=0, expr='deadpan', blink=blink(T), look_y=-.4, hand_r_target=(44, -70), hand_l_target=(28, -60)); q.restore()
        q.save(); q.translate((n - 50) * SX, -math.floor(n) * SY - 30 * hop); q.rotate(-.18 * hop); flag(q, 0, 0, T, 1.55); q.restore()
    sh.live(1.0, draw, rim=(-3, 4, (1, .92, .70), .8))
    sh.vignette(.35)
    return sh


@shot(at('mountain', -.12))
def s_mountain(T, d, u):
    """The famous drawing, in chalk. She wipes it off."""
    w0 = past('mountain', -1.5)
    wipe = key(T, (w0, 0), (w0 + 1.2, 1))
    draw_ = ease(d / 1.7)
    sh = Shot(key(u, (0, -40), (1, 20)), -215, 1.9 + .04 * d, 1.0, aperture=6)
    c = sh.c
    c.set_source_rgb(.30, .22, .17); c.paint()
    c.rectangle(0, sh.at(0, 0, 1.5)[1], W, H); c.set_source_rgb(.20, .13, .10); c.fill()

    def board(q):
        box(q, -330, -430, 640, 340, (.42, .27, .16), 6); q.rectangle(-314, -414, 608, 308); q.set_source_rgb(.10, .23, .20); q.fill()
        q.save()
        q.rectangle(-314, -414, 608, 308); q.clip()
        n = 90
        pts = []
        for i in range(int(n * draw_) + 1):
            v = i / n
            y = 1.0 * math.exp(-((v - .14) / .075) ** 2) + .74 / (1 + math.exp(-(v - .78) * 11))
            pts.append((-280 + 540 * v, -140 - 225 * y))
        q.move_to(-290, -396); q.line_to(-290, -128); q.line_to(280, -128); q.set_source_rgba(.93, .95, .90, .75); q.set_line_width(5); q.stroke()
        for p in pts: q.line_to(*p)
        q.set_source_rgba(1, .90, .55, .95); q.set_line_width(9); q.set_line_cap(cairo.LINE_CAP_ROUND); q.set_line_join(cairo.LINE_JOIN_ROUND); q.stroke()
        if draw_ > .3:  # someone on the summit
            q.save(); q.translate(-204, -368); q.scale(.34, .34); maker(q, 0, T, 1, 1, won=1, expr='smug'); q.restore()
        if wipe > 0:  # smears, following the cloth
            x = 300 - 640 * wipe
            q.rectangle(x, -414, 700, 308); q.set_source_rgb(.10, .23, .20); q.fill()
            for i in range(7):
                q.move_to(max(x, -300), -396 + 44 * i); q.curve_to(max(x, -300) + 100, -380 + 44 * i, 150, -410 + 44 * i, 290, -392 + 44 * i); q.set_source_rgba(.93, .95, .90, .07); q.set_line_width(26); q.stroke()
        q.restore()
    sh.live(1.3, board, rim=(-3, 4, SUN, .5))
    hx = 300 - 640 * wipe
    if T > w0 - .5:
        x = mixn(420, hx + 120, ease((T - w0 + .5) / .5)) * 1.0 / 1.3 * 1.05
        sh.live(1.0, lambda q: (master(q, x + 30, T, 1.6, -1, walk_phase=T * 9, hand_r_target=(60, -128 + 14 * math.sin(T * 22)), hand_l_target=(24, -56)),
                                rounded(q, x - 86, -230 + 22 * math.sin(T * 22), 44, 34, 8), fill(q, (.92, .88, .80), 2.6)), rim=(-3, 4, SUN, .6))
    sh.vignette(.45)
    return sh


@shot(at('argue', -.12))
def s_argue(T, d, u):
    """Two scientists and one tape measure."""
    pull = math.sin(T * 5.5)
    sh = Shot(0, -132, 2.2 + .05 * d, 1.0, aperture=7)
    c = sh.c
    climb(sh, T, .1, steps=False)
    sh.live(1.5, lambda q: flag(q, 0, 40, T, 3.0), soft=3)
    x = 9 * pull

    def draw(q):
        c = q
        box(c, -900, 0, 1800, 300, (.20, .34, .38), 4)
        c.save(); c.translate(0, -88); c.move_to(-100 + x, 0); c.curve_to(-40, 6 * math.sin(T * 30), 40, -6 * math.sin(T * 30), 100 + x, 0); set_ink(c, 15); c.stroke_preserve(); c.set_source_rgb(1, .84, .28); c.set_line_width(10); c.stroke()
        for i in range(-8, 9):
            c.move_to(x + 10.5 * i, -5); c.line_to(x + 10.5 * i, 1)
        set_ink(c, 1.6); c.stroke(); c.restore()
        rat(c, -168 + x, 0, 1.36, 1, 'vikram', t=T, lean=-.16 + .06 * pull, expr='furious', mouth_open=.7 * max(0, math.sin(T * 15)) * (pull > 0), hand_r_target=(56, -66), hand_l_target=(50, -62))
        rat(c, 168 + x, 0, 1.36, -1, 'papa', t=T, lean=-.16 - .06 * pull, expr='furious', mouth_open=.7 * max(0, math.sin(T * 14)) * (pull < 0), hand_r_target=(56, -66), hand_l_target=(50, -62))
    sh.live(1.0, draw, rim=(-3, 4, (1, .90, .66), .7))
    sh.vignette(.4)
    return sh


@shot(at('inside', -.12))
def s_inside(T, d, u):
    """Through his eyes: the ruler is straight. It must be the world that is bent."""
    t1 = past('inside', -2.3)
    sh = Shot(0, -170, 1.75 + .03 * d, 1.0, aperture=4)
    workshop(sh, T, light=.9)
    sh.plate(CAB, 1.6, 250, 0, tint=(.10, .06, .07, .10))
    k = ease((T - t1) / 1.1)

    def draw(q):
        q.save(); q.translate(-120, 0); shelf(q, B * 1.0); q.restore()
        master(q, 190, T, 1.45, -1, blink=blink(T), hand_r_target=(34, -58), hand_l_target=(24, -56))
    sh.live(1.05, draw, mirror=.10, rim=RIM)
    sh.vignette(.5)
    sh.s.flush()
    if k > 0:
        a = np.ndarray((H, W, 4), np.uint8, sh.s.get_data())
        xx, yy = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
        v = np.clip((xx - 150) / 1140, -.2, 1.2)
        bent = cv2.remap(a.copy(), xx, yy + (150 * v * v - 40).astype(np.float32) * k, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        a[:] = bent
        sh.s.mark_dirty()
    c = sh.c
    c.save(); c.translate(150 + 5 * math.sin(T * 1.3), H * .70 + 5 * math.sin(T * 1.7)); c.scale(3.8, 3.8)
    c.save(); c.translate(3, 8); strip(c, 0, 0, 300, 22, B * (1 - k), (.05, .03, .03), 0); c.restore()
    ruler(c, 0, 0, b=B * (1 - k))
    for x in (12, 270):  # his thumbs
        y = bow(x / 300, B * (1 - k)); c.save(); c.translate(x, y + 22); rounded(c, -10, -10, 22, 190, 10); fill(c, (.92, .72, .68), 2.6); c.restore()
    c.restore()
    for y in (0, H):  # eyelids
        h = 60 + 520 * hit(T, t1 - .05, .10)
        c.save(); c.translate(W / 2, y); c.scale(1, 1 if y == 0 else -1); c.move_to(-W, -10); c.line_to(W, -10); c.line_to(W, h * .2); c.curve_to(W * .4, h * 1.3, -W * .4, h * 1.3, -W, h * .2); c.close_path(); c.set_source_rgba(.05, .03, .04, .92); c.fill(); c.restore()
    return sh


# ------------------------------------------------------------------ whose ruler

@shot(at('good', -.12))
def s_mirror(T, d, u):
    """He asks the mirror. The mirror has the same ruler."""
    e = T - at('whose')
    lift = ease(e / .8)
    sh = Shot(8, -150, 2.35 + .03 * d, 1.0, aperture=8)
    workshop(sh, T, light=.75, x=-120)

    def glass(q):
        rounded(q, 20, -300, 210, 292, 20); fill(q, OAK, 5)
        q.save(); rounded(q, 34, -286, 182, 264, 12); q.clip(); q.set_source_rgb(.50, .56, .55); q.paint()
        g = cairo.LinearGradient(34, -286, 216, -22); g.add_color_stop_rgba(0, 1, .92, .74, .55); g.add_color_stop_rgba(.5, 1, .92, .74, 0); q.set_source(g); q.paint()
        maker(q, 146, T, 1.36, -1, won=1, y=-14, expr='smug', hand_r_target=(34 + 14 * lift, -62 - 34 * lift), hand_l_target=(26, -56), blink=blink(T), head_tilt=-.05)
        if lift > 0:
            q.save(); q.translate(146 - 1.36 * 48, -14 - 1.36 * 96 + 60 * (1 - lift)); q.scale(-.42, .42); q.rotate(-1.05); ruler(q, -150, -11); q.restore()
        q.move_to(60, -30); q.line_to(170, -286); q.line_to(196, -286); q.line_to(86, -30); q.close_path(); q.set_source_rgba(1, 1, 1, .13); q.fill(); q.restore()
    sh.live(1.06, glass, mirror=.08, rim=RIM)

    def me(q):
        maker(q, -122, T, 1.42, 1, won=1, expr='smug' if e < .9 else 'deadpan', hand_r_target=(34 + 14 * lift, -62 - 34 * lift), hand_l_target=(26, -56), blink=blink(T), head_tilt=-.05 + .12 * ease((e - .9) / .5))
        if lift > 0:
            q.save(); q.translate(-122 + 1.42 * 48, -1.42 * 96 + 60 * (1 - lift)); q.scale(.46, .46); q.rotate(-1.05); ruler(q, -150, -11); q.restore()
    sh.live(1.0, me, mirror=.10, rim=RIM)
    sh.vignette(.5)
    return sh


@shot(at('lends', -.15))
def s_lends(T, d, u):
    """She holds hers out. It is old, and it is straight."""
    k = ease((d - .2) / .7)
    take = ease((d - 1.0) / .4)
    sh = Shot(6, -152, 2.5 + .08 * d, 1.0, aperture=8)
    workshop(sh, T)

    def draw(q):
        maker(q, -112, T, 1.36, 1, won=1, expr='deadpan', hand_r_target=(40 + 26 * take, -62 - 24 * take), hand_l_target=(26 + 24 * take, -56 - 22 * take), blink=blink(T), look_y=.4)
        master(q, 116, T, 1.5, -1, hand_r_target=(34 + 34 * k, -58 - 20 * k), hand_l_target=(24 + 30 * k, -56 - 16 * k), lean=.06 * k, blink=blink(T + 1), head_tilt=.08)
        q.save(); q.translate(20 - 22 * take, -118 - 6 * k); q.rotate(-.05); q.scale(.62, .62); ruler(q, -150, -10 + 60 * (1 - k), b=0, col=(.66, .44, .26)); q.restore()
    sh.live(1.0, draw, mirror=.10, rim=RIM)
    sh.vignette(.45)
    return sh


@shot(at('sees', -.12))
def s_sees(T, d, u):
    """Straight ruler, bent shelf, and daylight in between."""
    down = ease((d - .1) / .7)
    see = past('sees', -.75)
    e = T - see
    face = e > .1
    sh = Shot(key(d, (0, -4), (4, 6)), -188, key(e, (0, 2.3), (.8, 2.5)), 1.0, aperture=8)
    workshop(sh, T, light=1 - .45 * ease(e / 1.2))
    sh.live(1.03, lambda q: (q.save(), q.translate(100, 0), shelf(q), q.restore()), rim=RIM)

    def draw(q):
        y = -232 - 24 * (1 - down)
        if down >= 1:  # the gap lights up
            q.move_to(-50, -210)
            for i in range(25): q.line_to(-50 + 300 * i / 24, -210 + bow(i / 24))
            q.line_to(250, -210); q.close_path(); q.set_source_rgba(1, .90, .55, .85 * ease((d - .8) / .5)); q.fill()
        ruler(q, -50, y, b=0, col=(.66, .44, .26))
        crate(q, -148)
        maker(q, -148, T, 1.42, 1, y=-84, won=1, expr='shock' if face else 'smug', hand_r_target=(66 - 20 * ease(e / .8), -92 - 12 * (1 - down) + 24 * ease(e / .8)), hand_l_target=(56 - 20 * ease(e / .8), -86 - 12 * (1 - down) + 24 * ease(e / .8)), look_x=.7, blink=1 if .0 < e < .12 or .24 < e < .34 else 0, head_tilt=.06 + .10 * ease(e / 1.0), squash=.05 * ease(e / 1.0))
    sh.live(1.0, draw, mirror=.10, rim=RIM)
    if d > .8:
        sh.glow(180, -196, 1, 150, (1, .90, .55), .55 * ease((d - .8) / .5))
    sh.vignette(.5)
    return sh


@shot(at('sinking', -.12))
def s_sinking(T, d, u):
    """He takes the medal off, and she sits down beside him."""
    off = ease((d - .5) / .7)
    sit = ease((d - 1.0) / .8)
    sh = Shot(38, -120, 2.3 + .05 * d, 1.0, aperture=7)
    workshop(sh, T, light=.45, col=(1, .62, .36))

    def draw(q):
        q.save(); q.translate(120, 0); q.restore()
        rat(q, -70, 0, 1.36, 1, HIM, t=T, squash=.13, head_tilt=.30, look_y=.8, expr='deadpan', blink=.35 + .5 * blink(T), hand_r_target=(20 + 26 * off, -80 + 26 * off), hand_l_target=(24, -48))
        q.save(); q.translate(-70, 0); q.scale(1.36, 1.36 * .87); pencil(q, -10, -146, -.35); q.restore()
        medal(q, -70 + 1.36 * (20 + 26 * off), -1.36 * (82 - 30 * off) * .9, .8, .3 * math.sin(d * 3) * off)
        master(q, 270 - 116 * sit, T, 1.5, -1, walk_phase=T * 8 if 0 < sit < 1 else None, squash=.13 * ease((d - 1.7) / .5), head_tilt=.12, blink=blink(T + 1), hand_r_target=(34, -50), hand_l_target=(24, -48))
    sh.live(1.0, draw, mirror=.12, rim=(-4, 4, (1, .62, .36), .8))
    sh.vignette(.6)
    return sh


@shot(at('eye', -.12))
def s_eye(T, d, u):
    """Another shelf. The marble goes on, thinks about it, and stays."""
    p = F.off['eye']
    put = key(T, (p - .5, 0), (p + .35, 1))
    away = key(T, (p + .45, 0), (p + 1.0, 1))
    e = T - p - .35
    roll = -104 + 138 * (1 - math.exp(-max(0, e - .1) * 1.35))
    glad = ease((e - 2.2) / .5)
    sh = Shot(key(T, (at('eye'), 40), (p, 0), (END, 10)), key(T, (at('eye'), -190), (END, -178)), key(T, (at('eye'), 2.0), (p + .6, 2.3), (p + 2.3, 2.3), (END, 1.8)), 1.0, aperture=8)
    workshop(sh, T, light=.95, col=(1, .84, .58))
    sh.plate(CAB, 1.75, 330, 0, tint=(.10, .06, .07, .22))

    def piece(q):
        shelf(q, 0, col=(.86, .66, .40))
        if put >= 1:
            marble(q, roll, -210, spin=roll / 10)
    sh.live(1.03, piece, mirror=.10, rim=RIM)

    def draw(q):
        crate(q, -200)
        maker(q, -200, T, 1.36, 1, y=-84, won=0, expr='smug' if glad > .5 else 'deadpan', hand_r_target=(40 + 26 * put * (1 - away), -60 - 34 * put * (1 - away)), hand_l_target=(26, -56), lean=.08 * put * (1 - away), blink=0 if 0 < e < 2 else blink(T), head_tilt=.06, look_x=.8 if glad < .5 else .2, squash=.03 * math.sin(T * 9) * (0 < e < 2))
        master(q, 246, T, 1.5, -1, blink=blink(T + 1) if glad < .5 else max(blink(T), .55), head_tilt=.06 + .16 * hit(e, 2.7, .2) + .14 * hit(e, 3.2, .2), hand_r_target=(34, -58), hand_l_target=(24, -56))
        if 0 < put < 1:
            k = put
            marble(q, -200 + 1.36 * (44 + 26.6 * k), -84 - 1.36 * (60 + 32.6 * k), spin=0)
    sh.live(1.0, draw, mirror=.10, rim=RIM)
    sh.vignette(.45)
    return sh


frame, vtt, VOICE = F.frame, F.vtt, F.voice
if __name__ == '__main__':
    import sys
    F.main(sys.argv)
