"""The Bamboo Tree Principle. python3 bamboo.py SECOND OUT.png"""
from cast import *

F = Film('bamboo', (('THE BAMBOO TREE', 168, 6), ('PRINCIPLE', 168, 9)), title_y=430)
END, at, past, shot = F.end, F.at, F.past, F.shot
HIM = 'papa'
GREEN, YOUNG, LEAF = (.36, .60, .26), (.62, .80, .36), (.30, .58, .28)
SOIL, SUN = (.30, .19, .13), (1, .82, .46)
SPRIG = 268.0  # the little stem that is there from the first picture on


def mixn(a, b, k):
    return a + (b - a) * k


# ------------------------------------------------------------------ bamboo

def leaf(c, x, y, a, l=30.0, col=LEAF, lw=2.0):
    c.save(); c.translate(x, y); c.rotate(a)
    c.move_to(0, 0); c.curve_to(l * .3, -l * .20, l * .7, -l * .14, l, 0); c.curve_to(l * .7, l * .12, l * .3, l * .16, 0, 0); c.close_path(); fill(c, col, lw)
    c.restore()


def culm(c, x, h, w, T=0.0, full=1.0, seed=0, col=GREEN, y=0.0, sway=1.0):
    """One stem of height h. full 0 is a bare shoot in its brown sheath, 1 has all its leaves. Returns its tip."""
    if h < 2: return x, y
    n = max(2, int(h / max(26, w * 2.6)))
    bend = lambda u: sway * (.012 * h * math.sin(T * 1.1 + seed) + .03 * h * math.sin(seed * 2.1)) * u ** 2.4
    wide = lambda u: w * (1 - .72 * u ** 1.5)
    P = [(x + bend(i / n), y - h * i / n, wide(i / n)) for i in range(n + 1)]
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    for i in range(n):
        (x0, y0, a), (x1, y1, b) = P[i], P[i + 1]
        g = clamp((i / n - .80) / .2) * (1 - full)
        c.move_to(x0 - a / 2, y0); c.line_to(x1 - b * .46, y1 + 1); c.line_to(x1 + b * .46, y1 + 1); c.line_to(x0 + a / 2, y0); c.close_path()
        fill(c, mix(mix(col, YOUNG, .5 * i / n), (.55, .40, .22), g), max(1.6, min(3.2, w * .16)))
        if w > 9:
            c.move_to(x0 - a * .22, y0 - 4); c.line_to(x1 - b * .20, y1 + 6); c.set_source_rgba(1, 1, .80, .30); c.set_line_width(w * .14); c.stroke()
            c.move_to(x1 - b * .62, y1); c.line_to(x1 + b * .62, y1); c.set_line_cap(cairo.LINE_CAP_ROUND); set_ink(c, max(2.4, w * .20)); c.stroke()
    tx, ty, tw = P[-1]
    if full < 1:  # the sheath: a brown, pointed, tightly wrapped tip
        k = (1 - full); l = (30 + w * 1.5) * k
        for i in range(3):
            c.move_to(tx - (tw + 5) * (1 - .18 * i), ty + 16 - 12 * i); c.line_to(tx + (2 - i) * 1.5, ty - l * (.5 + .25 * i)); c.line_to(tx + (tw + 5) * (1 - .18 * i), ty + 16 - 12 * i); c.close_path(); fill(c, mix((.52, .34, .18), YOUNG, .22 * i), max(1.8, min(3, w * .14)))
        ty -= l
    if full > 0:
        m = max(3, min(16, n))
        for i in range(m):
            u = .42 + .56 * i / m if h > 120 else .35 + .6 * i / m
            k = clamp(full * 1.6 - .6 * i / m)
            if k <= 0: continue
            px, py = x + bend(u), y - h * u
            for j in range(2 if h < 120 else 3):
                s = 1 if (i + j) % 2 else -1
                l = (10 + min(44, h * .085)) * (1.1 - .3 * u) * (.75 + .5 * hsh(i * 3 + j, seed)) * k
                a = ((-.35 if h < 120 else .62) - .5 * hsh(i * 5 + j, seed + 1)) + .10 * math.sin(T * 1.8 + i + j + seed)
                leaf(c, px, py, a if s > 0 else math.pi - a, l, mix(LEAF, YOUNG, hsh(i + j * 7, seed + 2) * .7), max(1.2, min(2.2, l * .06)))
    return tx, ty


def sprig(c, x=SPRIG, h=40.0, T=0.0, w=4.0, y=0.0):
    """One thin stem, as tall as your hand."""
    culm(c, x, h, w, T, 1, 3, YOUNG, y, 2)


# ------------------------------------------------------------------ the place

def hills(c):
    for j, (y, amp, col) in enumerate(((-210, 90, (.56, .70, .66)), (-120, 70, (.44, .62, .50)))):
        c.move_to(-4700, 20)
        for i in range(189): c.line_to(-4700 + 50 * i, y - amp * math.sin(i * .21 + j * 1.9) - amp * .4 * math.sin(i * .5 + j))
        c.line_to(4700, 20); c.close_path(); c.set_source_rgb(*col); c.fill()
    for i in range(80):
        x = -4650 + 118 * i; y = -60 - 40 * hsh(i, 31); r = 26 + 26 * hsh(i, 32)
        c.arc(x, y, r, 0, math.tau); c.arc(x + r, y + 10, r * .8, 0, math.tau); c.set_source_rgb(*mix((.30, .50, .36), (.38, .58, .36), hsh(i, 33))); c.fill()


def house(c):
    """A small house with a tiled roof."""
    box(c, -170, -270, 340, 270, (.90, .74, .52), 4)
    c.rectangle(-170, -62, 340, 62); c.set_source_rgb(.62, .30, .22); c.fill_preserve(); set_ink(c, 4); c.stroke()
    c.move_to(-216, -258); c.line_to(-130, -392); c.line_to(130, -392); c.line_to(216, -258); c.close_path(); fill(c, (.72, .32, .22), 4)
    for j in range(5):
        c.move_to(-200 + 17 * j, -276 - 25 * j); c.line_to(200 - 17 * j, -276 - 25 * j)
    for i in range(-6, 7): c.move_to(i * 31, -258); c.line_to(i * 19, -392)
    c.set_source_rgba(.25, .10, .08, .45); c.set_line_width(3); c.stroke()
    box(c, -56, -190, 86, 190, (.24, .42, .44), 4); c.arc(16, -92, 5, 0, math.tau); fill(c, GOLD, 2)
    box(c, 70, -196, 70, 74, (.98, .84, .52), 4); c.move_to(105, -196); c.line_to(105, -122); c.move_to(70, -159); c.line_to(140, -159); set_ink(c, 4); c.stroke()
    box(c, -146, -186, 62, 66, (.30, .22, .20), 4)


HILLS = Plate(-4700, -420, 4700, 24, .36, hills)
HOUSE = Plate(-224, -400, 224, 6, 1.4, house)
MOODS = {'gold': ((.98, .74, .44), (1.0, .92, .72), (.66, .56, .34)), 'mist': ((.60, .70, .76), (.84, .87, .84), (.46, .50, .42)), 'hot': ((.42, .72, .84), (.92, .94, .80), (.72, .62, .36)),
         'rain': ((.20, .30, .36), (.46, .56, .56), (.30, .38, .30)), 'clear': ((.36, .68, .80), (.96, .95, .76), (.46, .62, .32)), 'dawn': ((.42, .52, .66), (1.0, .82, .60), (.48, .50, .34))}


def field(sh, T, mood='gold', other=None, k=0.0, x=0.0, home=True, sun=(-330, -470), wall=3.0):
    """Sky, hills, his house and the ground, in one weather or on the way to another."""
    c = sh.c
    top, low, grass = (mix(a, b, k) for a, b in zip(MOODS[mood], MOODS[other or mood]))
    wet = (mood == 'rain') * (1 - k) + (other == 'rain') * k
    a = sh.at(0, 0, 7)[1]
    g = cairo.LinearGradient(0, min(0, a - 900), 0, a); g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *low)
    c.set_source(g); c.paint()
    if wet < 1:
        sh.glow(sun[0], sun[1], 7, 1500, SUN, .50 * (1 - wet)); X, Y = sh.at(sun[0] * 1.0, sun[1], 7); c.arc(X, Y, 46, 0, math.tau); c.set_source_rgba(1, 1, .96, (1 - wet) * .9); c.fill()
    for i, p in enumerate(CLOUDS):
        sh.plate(p, 8, -2400 + 1500 * i + (T * 60) % 1500, -1050 - 240 * hsh(i, 35), tint=(*mix((1, .97, .90), (.40, .47, .50), wet), .72), alpha=.75)
    sh.plate(HILLS, 5.5, x, 0, tint=(*low, .34))
    if home: sh.plate(HOUSE, wall, x + 330, 0, tint=(*low, .16 + .14 * wet))
    y0 = sh.at(0, 0, 5.5)[1]
    g = cairo.LinearGradient(0, y0, 0, max(y0 + 10, H)); g.add_color_stop_rgb(0, *mix(grass, low, .25)); g.add_color_stop_rgb(1, *mix(grass, (.12, .14, .10), .35)); c.set_source(g); c.rectangle(0, y0, W, H); c.fill()
    for i in range(90):  # tufts
        z = 4.2 - 3.6 * (i / 90) ** .8
        X, Y = sh.at(-1300 + 2600 * hsh(i, 36) + x * .5, 0, z); s = sh.size(z)
        if -20 < X < W + 20 and Y < H + 20:
            for d in (-1, 0, 1): c.move_to(X, Y); c.line_to(X + 5 * d * s + 2 * s * math.sin(T * 1.6 + i), Y - (9 + 6 * hsh(i, 37)) * s)
            c.set_source_rgba(*mix(grass, (.10, .22, .10), .45), .8); c.set_line_width(max(1.2, 1.7 * s)); c.stroke()


def patch(c, x=60, w=150, wet=0.0):
    """Bare earth."""
    c.save(); c.translate(x, 0); c.scale(1, .15); c.arc(0, 0, w, 0, math.tau); c.restore(); c.set_source_rgb(*mix((.50, .34, .22), (.28, .18, .12), wet)); c.fill_preserve(); set_ink(c, 2.6); c.stroke()
    for i in range(14):
        a, r = 6.28 * hsh(i, 38), w * .85 * math.sqrt(hsh(i, 39))
        c.save(); c.translate(x + r * math.cos(a), r * .15 * math.sin(a)); c.scale(1, .5); c.arc(0, 0, 3 + 5 * hsh(i, 40), 0, math.tau); c.restore(); c.set_source_rgba(.18, .10, .07, .5); c.fill()


def straw(c, x, y, s=1.0, a=0.0):
    """His hat."""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    c.move_to(-58, 4); c.curve_to(-34, -4, -22, -34, 0, -40); c.curve_to(22, -34, 34, -4, 58, 4); c.curve_to(30, 14, -30, 14, -58, 4); c.close_path(); fill(c, (.94, .78, .44), 2.8)
    for i in (-2, -1, 0, 1, 2): c.move_to(i * 4, -38 + 2 * abs(i)); c.line_to(i * 21, 6)
    c.set_source_rgba(.45, .28, .10, .5); c.set_line_width(1.8); c.stroke(); c.restore()


def farmer(c, x, T, s=1.24, face=1, y=0.0, hat=True, **k):
    lean, squash = k.get('lean', 0), k.get('squash', 0)
    rat(c, x, y, s, face, HIM, t=T, **k)
    if hat:
        c.save(); c.translate(x, y); c.rotate(lean * face); c.scale(face * s, s * (1 - squash)); straw(c, 6, -164, .92, -.06 + .8 * k.get('head_tilt', 0)); c.restore()


def can(c, x, y, a=0.0, s=1.0, col=(.26, .52, .56)):
    """A tin watering can. (x, y) is its handle."""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    c.move_to(20, 34); c.line_to(62, 8); c.line_to(66, 14); c.line_to(24, 44); c.close_path(); fill(c, col, 2.4)
    c.move_to(58, 0); c.line_to(74, 12); c.line_to(66, 20); c.line_to(54, 10); c.close_path(); fill(c, mix(col, (1, 1, 1), .2), 2.4)
    c.arc(0, 12, 19, math.pi * 1.02, math.pi * 1.98); set_ink(c, 8); c.stroke_preserve(); c.set_source_rgb(*mix(col, (1, 1, 1), .25)); c.set_line_width(4); c.stroke()
    box(c, -24, 12, 48, 44, col, 2.8); c.rectangle(-24, 22, 48, 6); c.set_source_rgba(1, 1, 1, .25); c.fill(); c.restore()


def pour(c, x, y, T, on=1.0, n=26, spread=22):
    """Drops from the rose of the can down to the ground."""
    if on <= 0: return
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        f = (T * 2.1 + i / n) % 1
        X = x + (24 + spread * hsh(i, 21)) * f; Y = y + (0 - y) * f * f
        c.move_to(X, Y); c.line_to(X + 2, min(0, Y + 10)); c.set_source_rgba(.62, .86, .96, .9 * on); c.set_line_width(3); c.stroke()
        if f > .85: c.save(); c.translate(X, 0); c.scale(1, .3); c.arc(0, 0, 14 * (f - .8) / .2, 0, math.tau); c.restore(); c.set_source_rgba(.8, .94, 1, .5 * on); c.set_line_width(1.8); c.stroke()


def watering(c, x, T, on=1.0, s=1.24, **k):
    """He pours. The can is in his hand."""
    farmer(c, x, T, s, 1, hand_r_target=(60, -82), hand_l_target=(44, -76), lean=.06 * on, **k)
    hx, hy = x + s * 62 + 8 * on, -s * 84
    can(c, hx, hy, .34 * on)
    a = .34 * on; px, py = 68, 14
    pour(c, hx + px * math.cos(a) - py * math.sin(a), hy + px * math.sin(a) + py * math.cos(a), T, on)


# ------------------------------------------------------------------ four years of nothing

RIM = (-4, 4, (1, .88, .60), .8)


@shot(0)
def s_waters(T, d, u):
    """Water on bare earth. Then who is pouring it."""
    sh = Shot(key(d, (0, 62), (1.5, 0)), key(d, (0, -40), (1.6, -138)), key(d, (0, 4.4), (1.7, 2.1), (4, 1.95)), 1.0, aperture=7)
    field(sh, T, 'dawn')
    sh.live(1.0, lambda q: (patch(q, wet=ease(d / 2)), sprig(q, h=30, T=T), watering(q, -92, T, 1, blink=blink(T))), mirror=.0, rim=RIM)
    sh.vignette(.4)
    return sh


def year(T, d, n, mood):
    """The same frame each year. The same earth."""
    sh = Shot(0, -142, 1.9 + .03 * d, 1.0, aperture=6)
    field(sh, T, mood, sun=(-330 + 40 * d, -470 - 10 * d))

    def draw(q):
        patch(q, wet=.55 if mood == 'mist' else .2)
        sprig(q, h=30 + 7 * n, T=T, w=3.6 + .7 * n)
        if mood == 'gold': watering(q, -92, T, 1, blink=blink(T))
        elif mood == 'mist': farmer(q, -96, T, 1.24, 1, squash=.06, head_tilt=.16, look_y=.6, blink=blink(T), hand_r_target=(40, -60)); can(q, -170, -56)
        else: watering(q, -92, T, 1, blink=.4)
    sh.live(1.0, draw, rim=RIM if mood != 'mist' else (-3, 3, (.9, .95, 1), .5))
    c = sh.c
    if mood == 'gold':  # leaves coming down
        for i in range(16):
            f = (T * .16 + hsh(i, 25)) % 1; leaf(c, W * hsh(i, 26) + 60 * math.sin(T + i), H * f * 1.1, T * 1.5 + i, 26, (.90, .56, .20), 2)
    elif mood == 'mist': sh.wash((.86, .90, .90), .20)
    else:  # heat
        sh.wash((1, .84, .5), .10, cairo.OPERATOR_ADD)
    sh.vignette(.35)
    return sh


@shot(at('year1', -.10))
def s_y1(T, d, u):
    return year(T, d, 1, 'gold')


@shot(at('year2', -.10))
def s_y2(T, d, u):
    return year(T, d, 2, 'mist')


@shot(at('year3', -.10))
def s_y3(T, d, u):
    return year(T, d, 3, 'hot')


def fence(c):
    for i in range(9):
        x = -330 + 84 * i; c.move_to(x - 17, 0); c.line_to(x - 17, -92); c.line_to(x, -112); c.line_to(x + 17, -92); c.line_to(x + 17, 0); c.close_path(); fill(c, (.72, .54, .36), 3)
    for y in (-80, -36): box(c, -370, y, 740, 13, (.60, .43, .28), 3)


@shot(at('laugh', -.12))
def s_laugh(T, d, u):
    """Along the fence. The laugh runs out."""
    k = ease((d - 1.2) / .6)
    turn = ease((d - 2.2) / .5)
    ha = (1 - k) * abs(math.sin(T * 10))
    sh = Shot(key(u, (0, -40), (1, 30)), -140, 2.05 + .04 * d, 1.0, aperture=7)
    field(sh, T, 'hot', 'mist', .6 * k, home=False)
    sh.live(2.3, lambda q: (patch(q, 0), watering(q, -110, T, 1)), rim=RIM, soft=3)

    def them(q):
        pigeon(q, -236, -26 - 8 * ha, 1.2, 1, expr='shock' if k < .5 else 'deadpan', head_bob=6 * ha, blink=max(.8 * ha, blink(T)), lean=-.08 * ha)
        rat(q, -92, -20 - 6 * ha, 1.18, 1, 'bully', t=T, expr='smug' if k < .5 else 'deadpan', mouth_open=.9 * ha, head_tilt=-.10 * ha + .14 * k, blink=blink(T + 1))
        rat(q, 84, -20 - 6 * ha, 1.18, -1 if turn < .5 else 1, 'mummy', t=T, mouth_open=.8 * ha, head_tilt=.10 * k + .06 * math.sin(T * 3.4) * k, blink=blink(T + 2), hand_r_target=(20, -84) if k > .5 else None)
        pigeon(q, 236, -26 - 7 * ha, 1.15, -1, head_bob=6 * ha + 2 * math.sin(T * 2), blink=blink(T + .6), expr='deadpan')
    sh.live(1.02, them, rim=RIM)
    sh.live(1.0, fence, rim=RIM)
    sh.vignette(.4)
    return sh


@shot(at('year4', -.12))
def s_y4(T, d, u):
    """The rains. He waters it anyway. Then the earth moves."""
    crack = past('year4', -1.0)
    e = T - crack
    if T < at('year4', 1.25):
        sh = Shot(0, -142, 1.95 + .03 * d, 1.0, aperture=6)
        field(sh, T, 'rain')
        sh.live(1.0, lambda q: (patch(q, wet=1), sprig(q, h=60, T=T * 2, w=6.4), watering(q, -92, T, 1, blink=.3)), mirror=.18, rim=(-3, 3, (.8, .92, 1), .5))
        rain(sh, T, .8)
        sh.vignette(.45)
        return sh
    sh = Shot(60, -34 - 8 * ease(e), 5.0 + .3 * ease((e + 1) / 2), 1.0, aperture=11, shake=2.5 * hit(e, .1, .12), t=T)
    field(sh, T, 'rain')
    g = clamp(e / 1.6)

    def tip(q):
        patch(q, 60, 150, 1)
        for i in range(7):  # cracks
            a = -.5 + math.tau * i / 7; l = 34 * ease((e + .7) / .8)
            if l > 0: q.move_to(60, 2); q.line_to(60 + l * .5 * math.cos(a), 2 + l * .12 * math.sin(a) + 1); q.line_to(60 + l * math.cos(a + .2), 2 + l * .16 * math.sin(a + .2)); set_ink(q, 2.6); q.stroke()
        if e > 0:
            h = 56 * ease(g)
            q.save(); q.rectangle(-100, -300, 400, 303); q.clip(); culm(q, 60, h, 26, 0, 0, 1, sway=0); q.restore()
            for s in (-1, 1):
                q.move_to(60 + 8 * s, 6); q.curve_to(60 + 14 * s, -12 * ease(g * 2), 60 + 30 * s, -10 * ease(g * 2), 60 + 38 * s, 6); q.close_path(); fill(q, (.30, .19, .13), 2.6)
    sh.live(1.0, tip, rim=(-2, 2, (.85, .95, 1), .7))
    rain(sh, T, .6)
    sh.vignette(.55)
    return sh


GIANT = 1500.0


@shot(at('up', -.12))
def s_up(T, d, u):
    """Past his hat, past the roof, out of the picture."""
    L = past('up', 2.0) - at('up', -.12)
    g = ease(clamp((d - .1) / (L * .72)))
    h = 40 + (GIANT - 40) * g ** 1.7
    k = ease((d - L * .30) / 1.4)
    top = -h
    sh = Shot(key(u, (0, 20), (1, 60)), min(-150, mixn(-150, top + 120, ease((h - 260) / 500))), mixn(1.75, 1.02, ease(d / (L * .6))), 1.0, aperture=4)
    field(sh, T, 'rain', 'clear', k, sun=(-330, -470))

    def draw(q):
        patch(q, 60, 150, 1 - .5 * k)
        for i, (x, w, hh) in enumerate(((SPRIG, 7, 70), (-300, 20, 950), (-430, 26, 1200), (240, 22, 1050), (430, 28, 1330), (-560, 24, 1150), (590, 24, 1180))):
            culm(q, x, hh * (1 if i == 0 else clamp(g ** 1.5 * (1.05 - .04 * i))), w, T, 1 if i == 0 else ease((g - .75) / .25), i + 3)
        farmer(q, -96, T, 1.24, 1, head_tilt=-.10 - .34 * ease((h - 100) / 300), look_y=-.8, expr='shock' if h < 700 else 'smug', blink=0, hand_r_target=(40, -60))
        can(q, -170, -56)
        culm(q, 60, h, 24 + 12 * g, T, ease((g - .82) / .18), 1)
    sh.live(1.0, draw, rim=(-4, 4, (1, .94, .66), .5 + .4 * k))
    if k < .8: rain(sh, T, .8 * (1 - k))
    sh.vignette(.3)
    return sh


@shot(at('title', -.45))
def s_title(T, d, u):
    """From the ground, looking straight up."""
    sh = Shot(0, 0, 1, 1); c = sh.c
    g = cairo.RadialGradient(W / 2, H * .42, 20, W / 2, H * .42, 900); g.add_color_stop_rgb(0, 1, .97, .78); g.add_color_stop_rgb(.35, .62, .84, .78); g.add_color_stop_rgb(1, .10, .30, .24); c.set_source(g); c.paint()
    c.save(); c.translate(W / 2, H * .42); c.rotate(.05 * d)
    for i in range(22):
        a = i * math.tau / 22 + .16 * hsh(i, 11); r0, r1 = 1000, 150 + 190 * hsh(i, 12)
        w = 30 + 26 * hsh(i, 13); sway = 10 * math.sin(T * 1.2 + i)
        ca, sa = math.cos(a), math.sin(a)
        n = 9
        for j in range(n):
            u0, u1 = (j / n) ** .7, ((j + 1) / n) ** .7
            p, q_ = r0 + (r1 - r0) * u0, r0 + (r1 - r0) * u1; a0, a1 = w * (1 - .82 * u0), w * (1 - .82 * u1); s0, s1 = sway * u0 ** 2, sway * u1 ** 2
            c.move_to(p * ca - (a0 + s0) * sa, p * sa + (a0 + s0) * ca); c.line_to(q_ * ca - (a1 + s1) * sa, q_ * sa + (a1 + s1) * ca); c.line_to(q_ * ca + (a1 - s1) * sa, q_ * sa - (a1 - s1) * ca); c.line_to(p * ca + (a0 - s0) * sa, p * sa - (a0 - s0) * ca); c.close_path()
            fill(c, mix((.14, .34, .20), GREEN, u1), 3.4 * (1 - .6 * u1))
        for j in range(8):
            r = r1 + 16 * j; leaf(c, r * ca - sway * sa, r * sa + sway * ca, a + math.pi + (1 if j % 2 else -1) * (.6 + .5 * hsh(i + j, 14)), 60 + 40 * hsh(i * 9 + j, 15), mix((.16, .40, .22), LEAF, hsh(j, i)), 2)
    c.restore()
    dust(sh, T, a=.6)
    sh.wash((.02, .10, .07), .34)
    sh.vignette(.6)
    return sh


# ------------------------------------------------------------------ the book, and the page under it

def picture(T):
    """The fable, as a plate in a book."""
    sh = Shot(40, -330, 1.0, 1.0, aperture=0)
    field(sh, T, 'clear')
    sh.live(1.0, lambda q: (patch(q), farmer(q, -96, T, 1.24, 1, head_tilt=-.4, look_y=-.8, expr='smug'), culm(q, 60, 1000, 36, T, 1, 1)), rim=RIM)
    return sh.s


@shot(at('halftrue', -.15))
def s_book(T, d, u):
    """A beautiful picture. One half of it is only pencil."""
    sh = Shot(0, 0, 1, 1); c = sh.c
    g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgb(0, .34, .20, .14); g.add_color_stop_rgb(1, .20, .11, .08); c.set_source(g); c.paint()
    z = key(d, (0, 1.45), (1.1, 1.0)); turn = ease((T - at('better') - .5) / 1.2)
    c.save(); c.translate(W / 2, H / 2 + 10); c.scale(z, z); c.rotate(-.02)
    c.rectangle(-606, -430, 1240, 890); c.set_source_rgba(0, 0, 0, .35); c.fill()
    box(c, -620, -440, 1240, 880, (.36, .16, .14), 7); box(c, -600, -424, 1200, 848, (.96, .92, .80), 5)
    for i in range(5): c.move_to(-600 - 0, 424 + 3 * i); c.line_to(600, 424 + 3 * i)
    c.set_source_rgba(.4, .3, .2, .6); c.set_line_width(1.4); c.stroke()

    def plate_(s, x0, w):
        c.save(); c.rectangle(x0, -370, w, 740); c.clip(); c.scale(1120 / W, 1120 / W); c.set_source_surface(s, -W / 2, -H / 2); c.paint(); c.restore()
    s = picture(T)
    plate_(s, -560, 1120)
    half = ease((T - at('halftrue') - (F.off['halftrue'] - at('halftrue')) * .55) / .8)
    if half > 0:  # the colour runs out of the right side: a drawing, unfinished
        s.flush(); a = np.ndarray((H, W, 4), np.uint8, s.get_data())[..., :3]
        y = cv2.cvtColor(a.copy(), cv2.COLOR_BGR2GRAY)
        e = cv2.dilate(cv2.Canny(y, 50, 120), np.ones((2, 2), np.uint8))
        out = np.zeros((H, W, 4), np.uint8); out[..., 3] = 255
        k = (e / 255.0)[..., None]; out[..., :3] = (np.array([204, 235, 245]) * (1 - k) + np.array([110, 100, 96]) * k).astype(np.uint8)
        q = cairo.ImageSurface.create_for_data(out, cairo.FORMAT_ARGB32, W, H, W * 4)
        w = 560 * half; plate_(q, 560 - w, w + 1); q.finish()
    c.rectangle(-560, -370, 1120, 740); set_ink(c, 4); c.stroke()
    if turn > 0:  # the page lifts; under it, the ground cut open
        k = math.cos(math.pi * turn)
        c.save(); c.rectangle(-596, -420, 1192, 840); c.clip()
        w = 1200 * (1 - turn) if turn < 1 else 0
        c.rectangle(-600 + w, -424, 1200 - w, 848); c.set_source_rgb(*mix(SOIL, (.96, .92, .80), .12)); c.fill()
        c.save(); c.rectangle(-600 + w, -424, 1200 - w, 848); c.clip(); c.translate(0, -60); c.scale(.92, .92); soil(c, T, -700, 1400, 560); network(c, T, 4.0, 0, beads=1); c.restore()
        g = cairo.LinearGradient(-600 + w - 120, 0, -600 + w + 60, 0); g.add_color_stop_rgba(0, .96, .92, .80, 1); g.add_color_stop_rgba(.66, .80, .74, .60, 1); g.add_color_stop_rgba(.67, 0, 0, 0, .45); g.add_color_stop_rgba(1, 0, 0, 0, 0)
        c.set_source(g); c.rectangle(-600 + w - 120, -424, 180, 848); c.fill(); c.restore()
    c.restore()
    sh.vignette(.5)
    return sh


# ------------------------------------------------------------------ the ground, cut open

STEMS = ((-430, 1, 44, 4), (-300, 2, 120, 7), (-215, 2, 150, 8), (-85, 3, 270, 13), (15, 3, 310, 14), (150, 4, 480, 20))  # where, which year, how tall, how thick
GX = 300.0  # and where the giant comes up


def rz(x):
    """How deep the creeping stem runs at x."""
    return 84 + 34 * math.sin((x + 430) * .0125) + .05 * (x + 430)


def soil(c, T, x0=-1100, w=2200, h=640):
    for i, (y, col) in enumerate(((0, (.36, .23, .15)), (70, (.30, .19, .13)), (190, (.25, .15, .11)), (330, (.19, .12, .10)))):
        c.move_to(x0, y)
        for j in range(41): c.line_to(x0 + w * j / 40, y + (7 * math.sin(j * .9 + i * 2) if i else 0))
        c.line_to(x0 + w, h); c.line_to(x0, h); c.close_path(); c.set_source_rgb(*col); c.fill()
    for i in range(60):
        x, y = x0 + w * hsh(i, 45), 24 + 440 * hsh(i, 46); r = 5 + 13 * hsh(i, 47) ** 2
        c.save(); c.translate(x, y); c.scale(1, .7); c.arc(0, 0, r, 0, math.tau); c.restore(); c.set_source_rgba(*mix((.55, .44, .34), (.12, .07, .06), hsh(i, 48)), .55); c.fill()
    c.move_to(x0, 0); c.line_to(x0 + w, 0); set_ink(c, 4); c.stroke()


def bead(c, x, y, r=6.0, a=1.0):
    """A little sunlight, on its way down."""
    g = cairo.RadialGradient(x, y, 0, x, y, r * 3.4); g.add_color_stop_rgba(0, 1, .90, .45, .85 * a); g.add_color_stop_rgba(1, 1, .7, .2, 0); c.set_source(g); c.arc(x, y, r * 3.4, 0, math.tau); c.fill()
    c.arc(x, y, r * .72, 0, math.tau); c.set_source_rgba(1, .98, .78, a); c.fill()


def network(c, T, yr, giant=0.0, beads=0.0, full=1.0, only=None):
    """Everything at year yr: stems above, the creeping stem and its buds and roots below."""
    reach = mixn(-430, GX, clamp((yr - .9) / 3.1))
    # roots first
    n = 46
    for i in range(n):
        x = -430 + (GX + 430) * i / n
        if x > reach: break
        g = clamp((reach - x) / 120)
        for s in (-1, 1):
            l = (22 + 40 * hsh(i, 55)) * g * (1 if s > 0 else .5)
            c.move_to(x, rz(x)); c.curve_to(x + 5, rz(x) + l * .4 * s, x - 8, rz(x) + l * .7 * s, x + 14 * (hsh(i, 56) - .5) * 2, rz(x) + l * s)
    c.set_source_rgba(.86, .74, .54, .75); c.set_line_width(2); c.stroke()
    # the creeping stem, thicker where it is older
    step = 9
    xs = np.arange(-430, reach + .1, step)
    for w_, col in ((5.5, INK), (0, None)):
        for j, x in enumerate(xs[:-1]):
            th = (7 + 3.6 * clamp(yr - 1 - (x + 430) / 240, 0, 3)) * (.6 + .4 * clamp((reach - x) / 60))
            c.move_to(x, rz(x)); c.line_to(x + step, rz(x + step)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(th + w_)
            c.set_source_rgb(*(col or mix((.90, .78, .50), (.80, .66, .38), (j % 4) / 4))); c.stroke()
    for j, x in enumerate(xs[::4]):
        c.move_to(x, rz(x) - 6); c.line_to(x, rz(x) + 6); c.set_source_rgba(.40, .26, .14, .8); c.set_line_width(2.2); c.stroke()
        if j % 3 == 1 and reach - x > 40:  # buds, waiting
            b = clamp((reach - x - 40) / 90); c.save(); c.translate(x + 6, rz(x) - 7); c.rotate(-.5); c.move_to(-5 * b, 0); c.curve_to(-6 * b, -9 * b, 0, -16 * b, 3 * b, -18 * b); c.curve_to(6 * b, -10 * b, 6 * b, -4 * b, 5 * b, 0); c.close_path(); fill(c, (.72, .82, .40), 1.8); c.restore()
    if len(xs) > 1:  # its growing point
        c.save(); c.translate(reach, rz(reach)); c.rotate(math.atan2(rz(reach) - rz(reach - 6), 6)); c.move_to(-6, -7); c.line_to(22, 0); c.line_to(-6, 7); c.close_path(); fill(c, (.96, .90, .66), 2.2); c.restore()
    for i, (x, y, h, w) in enumerate(STEMS):
        up = rz(x) * (1 - ease(clamp((yr - y + .42) / .36)))
        if up < rz(x) - 2:  # it pushes up through the soil first
            c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(x, rz(x)); c.line_to(x, up); set_ink(c, w + 5); c.stroke(); c.move_to(x, rz(x)); c.line_to(x, up); c.set_source_rgb(.86, .80, .50); c.set_line_width(w); c.stroke()
        k = ease(clamp((yr - y + .10) / .5))
        if k > 0:
            culm(c, x, h * k, w, T, k * full, i + 3, YOUNG if i == 0 else GREEN)
    if giant > 0:
        c.move_to(GX, rz(GX)); c.line_to(GX, 0); set_ink(c, 40); c.stroke(); c.move_to(GX, rz(GX)); c.line_to(GX, 0); c.set_source_rgb(.86, .80, .50); c.set_line_width(33); c.stroke()
        culm(c, GX, 1300 * giant, 34, T, ease((giant - .8) / .2), 1)
    if beads > 0:
        for i, (x, y, h, w) in enumerate(STEMS):
            if yr < y + .4: continue
            m = 2 + i
            for j in range(m):
                f = (T * .30 + j / m + hsh(i, 57)) % 1
                down, side = h * .8 + rz(x), max(0, reach - x)
                p = f * (down + side)
                X, Y = (x, -h * .8 + p) if p < down else (x + p - down, rz(x + p - down))
                bead(c, X, Y, 4.5 + .5 * i, beads * min(1, 8 * f, 8 * (1 - f)))
        if giant > 0:
            for j in range(12):
                f = (T * .5 + j / 12) % 1; bead(c, GX, rz(GX) - f * (rz(GX) + 1100 * giant), 8, beads * (1 - f))


def cut(sh, T, mood='clear', other=None, k=0.0, dark=0.0):
    """Sky and hills above the line, earth below it."""
    field(sh, T, mood, other, k, home=False)
    sh.live(1.0, lambda q: soil(q, T), soft=0)
    if dark: sh.wash((.02, .03, .03), dark)


# ------------------------------------------------------------------ what is real

@shot(at('speed', -.15))
def s_speed(T, d, u):
    """One day. He hangs his hat on it in the morning."""
    L = past('speed', .35) - at('speed', -.15)
    k = clamp((d - .7) / (L - 1.5))
    h = 128 + 200 * k
    sh = Shot(key(u, (0, 0), (1, 10)), key(u, (0, -150), (1, -205)), key(u, (0, 2.1), (1, 1.78)), 1.0, aperture=6)
    a = -.2 + 3.5 * k
    field(sh, T, 'dawn', 'clear', ease(k * 3), sun=(-700 + 1500 * k, -160 - 620 * math.sin(math.pi * clamp(k, .02, .98))))
    sleepy = ease((k - .35) / .12)

    def draw(q):
        patch(q, 60, 150, .3)
        farmer(q, -84, T, 1.24, 1, hat=False, expr='deadpan', blink=max(blink(T), sleepy * (k < .9)), head_tilt=.20 * sleepy * (k < .9) - .42 * ease((k - .9) / .06), squash=.03 * sleepy * math.sin(T * 1.6), look_y=-.8 * (k > .9), hand_r_target=(62, -100) if d < .8 else (30, -58))
        culm(q, 60, h, 30, T, 0, 1, sway=.4)
        straw(q, 60, -h - 62, 1.12, .05 * math.sin(T * 2))
    sh.live(1.0, draw, rim=(-4 + 8 * k, 4, (1, .92, .64), .9))
    if k > .85: sh.wash((.96, .52, .24), .16 * ease((k - .85) / .15))
    sh.vignette(.35)
    return sh


@shot(at('silent', -.15))
def s_silent(T, d, u):
    """Down, past the hat, past the grass, into the dark."""
    k = ease((d - .5) / 2.0)
    sh = Shot(mixn(60, -100, k), mixn(-170, 150, k), mixn(1.8, 2.1, k), 1.0, aperture=5)
    cut(sh, T, 'clear', dark=0)
    sh.live(1.0, lambda q: (network(q, T, 4.05, 0, beads=k), culm(q, 60, 330, 30, T, 0, 1, sway=.4), farmer(q, -96, T, 1.24, 1, hat=False, head_tilt=-.3)), rim=RIM, soft=0)
    sh.vignette(.55)
    return sh


@shot(at('back', -.12))
def s_back(T, d, u):
    """Everything goes back in."""
    end = at('stem', -.12) - at('back', -.12)
    k = ease(d / (end * .60))
    look = ease((d - end * .62) / (end * .38))
    sh = Shot(mixn(0, SPRIG - 16, look), mixn(mixn(-420, -142, k), -40, look), mixn(mixn(1.0, 1.9, k), 3.4, look), 1.0, aperture=6)
    field(sh, T - 6 * k, 'clear', 'gold', k)

    def draw(q):
        patch(q, wet=.2)
        g = 1 - k
        for i, (x, w, hh) in enumerate(((-300, 20, 950), (-430, 26, 1200), (240, 22, 1050), (430, 28, 1330))): culm(q, x, hh * g ** 1.4, w, T, 1, i + 4)
        culm(q, 60, GIANT * g ** 1.4, 36 * (.5 + .5 * g), T, 1, 1)
        sprig(q, h=37 + 30 * g, T=T, w=4.3)
        if look < .5 or True: watering(q, -92 - 320 * look, -T, 1 - look)
    sh.live(1.0, draw, rim=RIM)
    c = sh.c
    if k < 1:
        for i in range(10):  # the tape running back
            y = H * hsh(i, int(T * 24)); c.rectangle(0, y, W, 2 + 5 * hsh(i, 5)); c.set_source_rgba(1, 1, .9, .13 * (1 - k)); c.fill()
    sh.vignette(.4)
    return sh


@shot(at('stem', -.12))
def s_stem(T, d, u):
    """It was in the picture the whole time."""
    sh = Shot(SPRIG - 10, -22, key(d, (0, 5.2), (3, 6.4)), 1.0, aperture=13)
    field(sh, T, 'gold')

    def draw(q):
        patch(q, 60, 150, .2)
        sprig(q, h=40, T=T, w=4.4)
        x = SPRIG - 24; k = ease((d - .6) / .6)  # his hand, held beside it
        if k > 0:
            y = 6 + 40 * (1 - k)
            q.save(); q.translate(x - 8 * (1 - k), y); q.set_line_cap(cairo.LINE_CAP_ROUND); q.set_line_join(cairo.LINE_JOIN_ROUND)
            for lw, col in ((1.7, INK), (0, (.95, .76, .72))):
                q.set_source_rgb(*col)
                for x0, y0, x1, y1, w in ((0, 30, 0, -12, 8.4), (-3.4, -16, -5.4, -33, 3.4), (-.2, -18, -.6, -39, 3.4), (3, -17, 4, -36, 3.4), (4, -8, 11, -20, 3.4)): q.move_to(x0, y0); q.line_to(x1, y1); q.set_line_width(w + lw); q.stroke()
                q.set_line_width(12 + lw); q.move_to(-.4, -10); q.line_to(-.2, -13); q.stroke()
            q.restore()
    sh.live(1.0, draw, rim=(-1.6, 1.6, SUN, .9))
    sh.glow(SPRIG, -30, 1, 40, (1, .95, .6), .45 * ease((d - .3) / .8))
    sh.vignette(.5)
    return sh


@shot(at('sun', -.12))
def s_sun(T, d, u):
    """Light lands on a leaf, and goes down."""
    f = clamp((d - 1.5) / 2.0)
    down = ease(f)
    sh = Shot(-410, mixn(-30, 60, ease((d - 1.7) / 1.8)), 4.4 - .7 * ease((d - 1.7) / 2), 1.0, aperture=9)
    cut(sh, T, 'clear')
    c = sh.c
    c.save(); c.set_operator(cairo.OPERATOR_ADD)  # a shaft
    p = [sh.at(-560, -400, 1), sh.at(-520, -400, 1), sh.at(-404, -20, 1), sh.at(-452, -20, 1)]; c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.set_source_rgba(1, .90, .55, .20 * ease(d / .8)); c.fill(); c.restore()

    def draw(q):
        network(q, T, 1.42 + .08 * ease((d - 3) / 1.5), 0)
        for i in range(3):
            e = clamp((d - 1.4 - .55 * i) / 1.6)
            if 0 < e < 1: bead(q, -430, -34 + (rz(-430) + 34) * ease(e), 3.4)
            s = ease((d - .3 - .2 * i) / .8)
            if d < 1.6 + .55 * i: bead(q, mixn(-520, -430 + (14, -12, 8)[i], s), mixn(-260, -30 + 5 * i, s), 2.6, s)
    sh.live(1.0, draw, rim=(1.6, -1.6, SUN, .6), soft=0)
    sh.vignette(.5)
    return sh


@shot(at('under', -.12))
def s_under(T, d, u):
    """It creeps. It stores. It makes buds."""
    L = at('thicker') - at('under')
    yr = mixn(1.5, 2.0, ease(d / L * 1.05))
    reach = mixn(-430, GX, clamp((yr - .9) / 3.1))
    sh = Shot(reach - 40, 62, 3.3, 1.0, aperture=9)
    cut(sh, T, 'gold')

    def draw(q):
        network(q, T, yr, 0, beads=1)
        for i in range(3):  # a neighbour, passing
            q.arc(reach - 150 - 9 * i + 20 * math.sin(T * .7), 168 + 3 * math.sin(T * 4 - i), 6, 0, math.tau); fill(q, (.84, .50, .46), 1.8)
    sh.live(1.0, draw, rim=(1.6, -1.6, SUN, .5), soft=0)
    sh.vignette(.55)
    return sh


def years(T, a, b, frm, to, zoom0, zoom1):
    """The seasons go over the top while the whole thing works underneath."""
    k = clamp((T - a) / (b - a))
    yr = mixn(frm, to, k)
    reach = mixn(-430, GX, clamp((yr - .9) / 3.1))
    names = ('gold', 'mist', 'hot', 'rain', 'clear')
    f = clamp(yr - 1, 0, 3.99); i = int(f)
    sh = Shot(mixn(reach - 170, -60, k * (to > 3.5)), mixn(30, -90, k), mixn(zoom0, zoom1, k), 1.0, aperture=4)
    cut(sh, T, names[i], names[i + 1], ease((f - i - .5) / .5))
    sh.live(1.0, lambda q: network(q, T, yr, 0, beads=1), rim=(2, -2, SUN, .5), soft=0)
    sh.vignette(.45)
    return sh


@shot(at('thicker', -.12))
def s_thicker(T, d, u):
    return years(T, at('thicker', -.12), at('pays', -.12), 2.0, 3.0, 2.5, 2.0)


@shot(at('pays', -.12))
def s_pays(T, d, u):
    return years(T, at('pays', -.12), at('alone', -.12), 3.0, 4.45, 2.0, 1.36)


@shot(at('alone', -.12))
def s_alone(T, d, u):
    """The giant. And who is paying for it."""
    g = ease(clamp((d - .5) / 3.4)) ** 1.3
    sh = Shot(key(u, (0, 60), (1, -40)), key(u, (0, -90), (.45, -260), (.75, 10), (1, -40)), key(u, (0, 1.5), (.45, .98), (.75, 1.3), (1, 1.24)), 1.0, aperture=3)
    cut(sh, T, 'rain', 'clear', ease((d - .8) / 1.6))
    sh.live(1.0, lambda q: network(q, T, 4.6, .06 + .94 * g, beads=1), rim=(3, -3, SUN, .6), soft=0)
    if d < 2: rain(sh, T, .5 * (1 - ease(d / 1.8)))
    sh.vignette(.4)
    return sh


@shot(at('stood', -.12))
def s_stood(T, d, u):
    """He lays his ear against it."""
    rise = ease((T - at('stood') - (F.off['stood'] - at('stood')) * .62) / 1.8)
    sh = Shot(key(u, (0, 10), (1, 0)), mixn(-150, -420, rise), mixn(2.2, 1.02, rise), 1.0, aperture=6)
    cut(sh, T, 'clear')

    def draw(q):
        q.save(); q.translate(-240, 0); network(q, T, 4.6, 1, beads=1); q.restore()
        farmer(q, -48, T, 1.24, 1, hat=True, blink=1 if d > 1.2 else blink(T), lean=.10 * ease(d / 1.0), hand_r_target=(58, -98), hand_l_target=(46, -70), head_tilt=.04)
    sh.live(1.0, draw, rim=(3, -3, SUN, .6), soft=0)
    sh.vignette(.4)
    return sh


# ------------------------------------------------------------------ how to tell

@shot(at('patience', -.12))
def s_patience(T, d, u):
    """Two patches, the same can. One has a leaf."""
    sh = Shot(0, -132, 1.75 + .02 * d, 1.0, aperture=6)
    field(sh, T, 'mist', home=False)
    look = math.sin(d * 1.5)

    def draw(q):
        patch(q, -240, 130, .5); patch(q, 240, 130, .5)
        sprig(q, 240, 46, T, 5)
        farmer(q, 0, T, 1.24, 1 if look < 0 or d > 3.2 else -1, blink=blink(T), head_tilt=.10, look_y=.5, hand_r_target=(40, -56)); can(q, 0 + (-66 if look < 0 or d > 3.2 else 66), -56)
    sh.live(1.0, draw, rim=(-3, 3, (1, .96, .84), .6))
    sh.vignette(.4)
    return sh


@shot(at('sign', -.12))
def s_sign(T, d, u):
    sh = Shot(240, -30, 5.2 + .25 * d, 1.0, aperture=13)
    field(sh, T, 'mist', 'gold', ease(d / 2.5), home=False)

    def draw(q):
        patch(q, 240, 130, .5); sprig(q, 240, 46 + 1.5 * d, T, 5)
        k = ease((d - .5) / 1.4); y = mixn(-52, -6, clamp((d - 1.9) / .3) ** 2)  # one drop
        q.arc(240 + 15, y, 2.6 * k, 0, math.tau); fill(q, (.72, .90, .98), 1)
    sh.live(1.0, draw, rim=(-1.6, 1.6, SUN, .9))
    sh.vignette(.5)
    return sh


@shot(at('today', -.12))
def s_today(T, d, u):
    """Last month: the ground. Today: the fence."""
    cutat = (F.off['today'] - at('today')) * (.46 if True else 0)
    now = d < cutat
    e = d if now else d - cutat
    sh = Shot(6, -118, 2.4 + .05 * d, 1.0, aperture=7)
    field(sh, T, 'clear' if now else 'mist', home=False)
    j = clamp((e - .35) / .8)
    flap = abs(math.sin(T * 17)) * (0 < j < 1)

    def draw(q):
        for x in (60, 150): box(q, x - 9, -112, 18, 112, (.72, .54, .36), 3)
        box(q, 20, -104, 190, 14, (.60, .43, .28), 3)
        pigeon(q, 150, -104, 1.0, -1, blink=blink(T), head_bob=2 * math.sin(T * 3))
        if now: x, y = mixn(-120, 66, ease(j)), mixn(0, -104, ease(j)) - 70 * math.sin(math.pi * j)
        else:
            x = mixn(-120, 26, j ** 1.2); y = -92 * math.sin(math.pi * clamp(j * .80)) * (j < 1); y = min(0, y)
            if j >= 1: x -= 16 * ease((e - 1.15) / .2)
        sq = .22 * hit(e, 1.25, .10) if not now else .10 * hit(e, 1.25, .08)
        q.save(); q.translate(x, y); 
        for s in (-1, 1):
            if 0 < j < 1: q.save(); q.translate(-4, -46); q.scale(s, 1); q.rotate(-.9 + 1.5 * flap); q.move_to(0, 0); q.curve_to(20, -16, 44, -12, 54, 2); q.curve_to(36, 14, 14, 14, 0, 8); q.close_path(); fill(q, (.62, .66, .72), 2.4); q.restore()
        q.restore()
        pigeon(q, x, y, .62, 1, expr='shock' if (not now and e > 1.05) else 'deadpan', squash=sq, lean=.25 * (not now) * (e > .9) * (1 - ease((e - 1.5) / .4)), blink=blink(T) if now else hit(e, 1.25, .2))
        if not now and 1.1 < e < 1.9:
            for i in range(6): f = (e - 1.1) / .8; q.arc(x + 14 + (i - 3) * 16 * f, -6 - 14 * f * hsh(i, 2), 6 * (1 - f), 0, math.tau); q.set_source_rgba(.80, .72, .58, .7); q.fill()
    sh.live(1.0, draw, rim=RIM if now else (-3, 3, (.9, .95, 1), .5))
    if not now: sh.wash((.62, .60, .56), .20)
    if abs(e) < .10 and not now: sh.wash((1, 1, .95), .5 * (1 - e / .10))
    sh.vignette(.4)
    return sh


@shot(at('seed', -.12))
def s_seed(T, d, u):
    """A neighbour's patch, a lake by now. He digs. It is a button."""
    dig = past('seed', -1.25)
    e = T - dig
    up = ease((e - .25) / .6)
    sh = Shot(0, key(e, (0, -140), (1, -150)), key(e, (-1, 2.0), (1, 2.5)), 1.0, aperture=7)
    field(sh, T, 'hot', home=False)

    def draw(q):
        patch(q, 30, 170, 1)
        q.save(); q.translate(30, 1); q.scale(1, .13); q.arc(0, 0, 138, 0, math.tau); q.restore(); fill(q, (.46, .70, .78), 2.4)
        for i in range(3): f = (T * .6 + i / 3) % 1; q.save(); q.translate(30, 1); q.scale(1, .13); q.arc(0, 0, 130 * f, 0, math.tau); q.restore(); q.set_source_rgba(1, 1, 1, .5 * (1 - f)); q.set_line_width(2); q.stroke()
        rat(q, 178, 0, 1.18, -1, 'bully', t=T, expr='deadpan' if e < .5 else 'shock', blink=blink(T), look_y=.5, hand_r_target=(56, -78)); can(q, 178 - 1.18 * 70, -100, 0, 1, (.70, .32, .24)) if e < .3 else can(q, 262, -56, 0, 1, (.70, .32, .24))
        if e < .3: 
            q.save(); q.translate(178 - 1.18 * 70, -100); q.scale(-1, 1); q.restore()
        reach = hit(e, .05, .22)
        farmer(q, -122, T, 1.24, 1, lean=.30 * reach, squash=.10 * reach, blink=blink(T + 1), hand_r_target=(60, -92 * up - 40 * (1 - up)) if e > -.3 else (34, -60), head_tilt=.10)
        if e > .15:
            x, y = -122 + 1.24 * 62, mixn(-4, -1.24 * 100, up)
            q.save(); q.translate(x + 6, y - 12); q.rotate(.3 * math.sin(T * 2)); q.arc(0, 0, 20, 0, math.tau); fill(q, (.92, .40, .30), 2.8); q.arc(0, 0, 14, 0, math.tau); q.set_source_rgba(0, 0, 0, .18); q.set_line_width(2); q.stroke()
            for dx in (-5, 5):
                for dy in (-5, 5): q.arc(dx, dy, 2.8, 0, math.tau); q.set_source_rgb(*INK); q.fill()
            q.restore()
    sh.live(1.0, draw, rim=RIM)
    sh.vignette(.4)
    return sh


@shot(at('leaf', -.12))
def s_leaf(T, d, u):
    """Rain again. He takes off his hat and holds it over something very small."""
    k = ease((d - .5) / .8)
    sh = Shot(key(u, (0, -20), (1, 34)), key(u, (0, -112), (1, -66)), key(u, (0, 2.2), (1, 3.3)), 1.0, aperture=9)
    field(sh, T, 'rain', home=False)
    rain(sh, T, .7)

    def draw(q):
        patch(q, 76, 130, 1); sprig(q, 88, 42, T, 4.8)
        farmer(q, -34, T, 1.24, 1, hat=False, squash=.12, lean=.10, head_tilt=.24, look_y=.6, blink=blink(T), hand_r_target=(66, -70), hand_l_target=(52, -62))
        straw(q, mixn(-34 + 8, 82, k), mixn(-196, -84, k), 1.1, .10 * k)
    sh.live(1.0, draw, mirror=.15, rim=(-3, 3, (.86, .95, 1), .6))
    rain(sh, T + 5, .3 * (1 - ease((d - 2) / 2)))
    sh.vignette(.55)
    return sh


@shot(at('begin', -.12))
def s_begin(T, d, u):
    """The sun comes back. Someone small has come to look."""
    k = ease(d / 1.6)
    sh = Shot(60, key(u, (0, -72), (1, -96)), key(u, (0, 3.2), (1, 2.35)), 1.0, aperture=9)
    field(sh, T, 'rain', 'dawn', k, home=False)
    hop = clamp((d - .5) / .8)

    def draw(q):
        patch(q, 76, 130, .8); sprig(q, 88, 42 + 2 * k, T, 4.8)
        farmer(q, -34, T, 1.24, 1, hat=True, squash=.12, lean=.06, head_tilt=.18, look_y=.5, blink=blink(T), hand_r_target=(40, -58))
        rat(q, mixn(420, 172, ease(hop)), -26 * abs(math.sin(hop * math.pi * 3)), .62, -1, 'pintu', t=T, head_tilt=.26 * ease((d - 1.4) / .4), blink=blink(T + 1), look_y=.6)
    sh.live(1.0, draw, mirror=.12 * (1 - k), rim=(-4, 4, SUN, .5 + .5 * k))
    sh.vignette(.45)
    return sh


@shot(at('keep', -.15))
def s_keep(T, d, u):
    """The first picture again, with a grove behind it, and someone else holding the can."""
    sh = Shot(key(u, (0, 74), (1, 0)), key(u, (0, -54), (1, -330)), key(u, (0, 3.3), (1, 1.04)), 1.0, aperture=5)
    field(sh, T, 'dawn', 'gold', ease(d / 4), home=True)

    def grove(q):
        for i in range(13): culm(q, -900 + 150 * i + 40 * hsh(i, 6), 900 + 500 * hsh(i, 7), 24 + 14 * hsh(i, 8), T, 1, i + 20, mix(GREEN, (.24, .46, .28), .5))
    sh.live(2.1, grove, tint=(1, .86, .60, .16))

    def draw(q):
        patch(q, wet=.8); sprig(q, 66, 34 + 1.2 * d, T, 4.4)
        farmer(q, -190, T, 1.24, 1, blink=max(blink(T), .35), head_tilt=.06, hand_r_target=(30, -56))
        s = .72; x = -62
        rat(q, x, 0, s, 1, 'pintu', t=T, hand_r_target=(60, -88), hand_l_target=(44, -80), blink=blink(T + 1), expr='smug')
        hx, hy = x + s * 62 + 6, -s * 90
        can(q, hx, hy, .34, .72); pour(q, hx + .72 * 59, hy + .72 * 36, T, 1, 18, 14)
    sh.live(1.0, draw, rim=(-4, 4, SUN, .9))
    for i in range(12):  # leaves drifting
        f = (T * .10 + hsh(i, 25)) % 1; leaf(sh.c, W * hsh(i, 26) + 70 * math.sin(T * .8 + i), H * f * 1.1 - 40, T + i, 22, mix(LEAF, YOUNG, hsh(i, 2)), 1.6)
    sh.vignette(.35)
    return sh


frame, vtt, VOICE = F.frame, F.vtt, F.voice
if __name__ == '__main__':
    import sys
    F.main(sys.argv)
