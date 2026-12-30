"""The Spotlight Effect. python3 spotlight.py SECOND OUT.png"""
from cast import *

F = Film('spotlight', (('THE SPOTLIGHT', 178, 9), ('EFFECT', 178, 9)), title_y=290)
END, at, past, shot = F.end, F.at, F.past, F.shot
LAMP = (1, .93, .72)


# ------------------------------------------------------------------ the accident and the light

def bread(c, s, face, half=None):
    """A slice of bread with a hole in it, lying round a neck. half: draw only the front of it."""
    c.save(); c.scale(face * s, s); c.translate(3, -97); c.rotate(.10)
    if half:
        c.rectangle(-90, 1, 180, 90); c.clip()
    for dy, crust in ((7, True), (0, False)):
        c.save(); c.translate(0, dy); c.scale(1, .50)
        c.new_path()
        c.move_to(-46, 50); c.line_to(-46, -12); c.curve_to(-72, -30, -58, -62, -24, -58); c.curve_to(-10, -66, 10, -66, 24, -58)
        c.curve_to(58, -62, 72, -30, 46, -12); c.line_to(46, 50); c.curve_to(30, 58, -30, 58, -46, 50); c.close_path()
        rim = c.copy_path()
        c.new_sub_path(); c.save(); c.scale(1, 1.05); c.arc(0, 0, 25, 0, math.tau); c.restore()
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.restore()
        c.set_source_rgb(*((.60, .35, .16) if crust else (.97, .87, .66))); c.fill()
        c.save(); c.scale(1, .50); c.append_path(rim); c.restore()
        c.set_source_rgb(*((.10, .07, .06) if crust else (.70, .43, .20))); c.set_line_width(2.6 if crust else 4.2); c.stroke()
    c.set_source_rgba(.80, .60, .34, .8)
    for i in range(12):
        a, r = i * 2.4, 34 + 10 * hsh(i)
        c.arc(r * math.cos(a), r * .46 * math.sin(a), 1.5, 0, math.tau); c.fill()
    c.restore()


def hero(c, x, y=0.0, s=1.4, face=1, lean=0.0, squash=0.0, worn=1, **k):
    c.save(); c.translate(x, y); c.rotate(lean * face); c.scale(1 + squash * .5, 1 - squash)
    if worn:
        bread(c, s, face)
    draw_animals_pigeon(c, 0, 0, scale=s, facing=face, draw_shadow=False, **k)
    if worn:
        bread(c, s, face, half=True)
    c.restore()


def string(c, x, s, face, T):
    """Thread wound round somebody's foot."""
    c.save(); c.translate(x, 0); c.scale(face * s, s)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for lw, col in ((5, INK), (2.6, (.86, .20, .24))):
        c.set_line_width(lw); c.set_source_rgb(*col)
        for i in range(4):
            c.move_to(4, -14 + 3.4 * i); c.line_to(17, -16 + 3.4 * i)
        c.move_to(16, -5); c.curve_to(38, 4, 44, -10, 60, -2 + 2 * math.sin(T * 3)); c.curve_to(70, 4, 76, -4, 84, 0)
        c.stroke()
    c.restore()


def pool(sh, x, z, a, r=125.0, col=LAMP):
    """Light on the ground."""
    c = sh.c
    px, py = sh.at(x, 0, z)
    k = sh.size(z)
    e = clamp(sh.at(0, 0, z * .86)[1] - py, 12, 400) / max(1, r * k) * 1.1
    c.save(); c.translate(px, py); c.scale(r * k, r * k * clamp(e, .10, .8))
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 1)
    g.add_color_stop_rgba(0, *col, .85 * a); g.add_color_stop_rgba(.72, *col, .60 * a); g.add_color_stop_rgba(.84, *col, .14 * a); g.add_color_stop_rgba(1, *col, 0)
    c.set_operator(cairo.OPERATOR_ADD); c.set_source(g); c.arc(0, 0, 1, 0, math.tau); c.fill(); c.restore()


def beam(sh, x, z, a, r=125.0, high=1100, lean=90.0, col=LAMP):
    """The cone in the air, soft at the edges."""
    if a <= 0:
        return
    c = sh.c
    px, py = sh.at(x, 0, z)
    qx, qy = sh.at(x + lean, -high, z)
    k = sh.size(z)
    c.save(); c.set_operator(cairo.OPERATOR_ADD)
    for w, al in ((1.0, .07), (.86, .09), (.70, .07)):
        g = cairo.LinearGradient(0, qy, 0, py)
        g.add_color_stop_rgba(0, *col, al * a * 1.8); g.add_color_stop_rgba(1, *col, al * a * .55)
        c.move_to(qx - 9 * k, qy); c.line_to(qx + 9 * k, qy); c.line_to(px + r * k * w, py); c.curve_to(px + r * k * w * .5, py + 14 * k, px - r * k * w * .5, py + 14 * k, px - r * k * w, py); c.close_path()
        c.set_source(g); c.fill()
    c.restore()


DARK = (.03, .05, .13, .56)


def lane(sh, T, people, night=.86, shade=.30):
    """The street and whoever stands in it. people: (z, x, light 0..1, draw); light also makes a cone and a pool."""
    street(sh, T, night=night, dim=.42)
    sh.wash((.02, .03, .09), shade)
    for z, x, a, draw in people:
        if a > 0:
            pool(sh, x, z, a)
    for z, x, a, draw in sorted(people, key=lambda p: -p[0]):
        sh.live(z, draw, tint=(*DARK[:3], DARK[3] * (1 - a)), mirror=.16, rim=(-3, 5, mix((.45, .55, .9), LAMP, a), .35 + .85 * a))
        beam(sh, x, z, a)
    road(sh, night)
    return sh


@shot(0)
def s_peck(T, d, u):
    """He pecks at a slice of bread, once too hard."""
    dip = key(d, (.15, 0), (.42, 1), (.62, .25), (.85, 1.0), (1.02, .3), (1.25, 1.12), (1.75, 1.12), (2.2, 0))
    worn = d > 1.3
    sh = Shot(key(d, (0, 34), (2.2, 6)), key(d, (0, -84), (1.8, -84), (2.6, -118)), key(d, (0, 2.9), (1.9, 3.05), (2.7, 2.75), (5, 2.95)), 1.0, aperture=8)
    c = sh.c
    street(sh, T, night=.30, dim=.20, haze=.16)
    shock = d > 2.25

    def draw(q):
        q.save(); q.translate(-22, 0)
        if not worn:
            q.save(); q.translate(126, -4 + 3 * hit(d, .85)); q.scale(1.5, .62)
            q.translate(0, 97 * .5); q.save(); q.translate(0, 0); bread_flat(q); q.restore(); q.restore()
        hero(q, 0, 0, 1.4, 1, lean=1.20 * dip, worn=worn, squash=.12 * math.exp(-max(0, d - 2.2) * 6) * math.cos((d - 2.2) * 15) * (d > 2.2),
             expr='shock' if shock else 'deadpan', blink=1 if 3.0 < d < 3.12 or 3.3 < d < 3.42 else 0, wing_flap=.6 * hit(d, 2.3, .18), mouth_open=.5 * hit(d, 2.45, .2))
        q.restore()
        for i in range(12):  # crumbs
            e = d - (.42 if i < 4 else .85 if i < 8 else 1.25)
            if 0 < e < .8:
                q.arc(104 + (hsh(i) - .4) * 210 * e, -10 - 170 * hsh(i, 2) * e + 420 * e * e, 2.6, 0, math.tau); q.set_source_rgb(.93, .78, .52); q.fill()
    sh.live(1.0, draw, mirror=.18, rim=(-4, 4, (1, .84, .60), .7))
    road(sh, .3)
    sh.vignette(.42)
    return sh


def bread_flat(c):
    c.move_to(-34, 0); c.line_to(-34, -44); c.curve_to(-52, -58, -40, -80, -16, -76); c.curve_to(-6, -82, 6, -82, 16, -76); c.curve_to(40, -80, 52, -58, 34, -44); c.line_to(34, 0); c.close_path()
    c.set_source_rgb(.97, .87, .66); c.fill_preserve(); c.set_source_rgb(.62, .36, .17); c.set_line_width(6); c.stroke_preserve(); set_ink(c, 1.8); c.stroke()


def onlookers(T, x0, turn=1.0, talk=0.0, lights=None):
    """Seven neighbours along the shops. turn: how much they look at x0."""
    out = []
    spec = ((-520, 1.62, 'r', 'papa'), (-330, 1.46, 'p', 0), (-215, 1.60, 'r', 'pintu'), (40, 1.56, 'p', 1), (190, 1.44, 'r', 'mummy'), (380, 1.60, 'p', 2), (560, 1.48, 'r', 'bully'))
    for i, (x, z, kind, who) in enumerate(spec):
        look = 1 if x0 > x else -1
        away = 1 if hsh(i, 21) > .5 else -1
        face = look if turn > hsh(i, 22) else away
        m = talk * max(0, math.sin(T * (9 + i) + i * 2)) * .6
        a = (lights or {}).get(i, 0)
        if kind == 'r':
            f = lambda q, x=x, i=i, face=face, m=m, who=who: rat(q, x, 0, 1.18, face, who, t=T + i, mouth_open=m, blink=blink(T + i), breath=.5 + .5 * math.sin(T * 2 + i))
        else:
            f = lambda q, x=x, i=i, face=face, m=m: pigeon(q, x, 0, 1.22, face, mouth_open=m, head_bob=2.5 * math.sin(T * 2.2 + i), blink=blink(T + i, 3.1))
        out.append((z, x, a, f))
    return out


@shot(at('past', -.1))
def s_wide(T, d, u):
    """The whole street, and he is at the wrong end of it."""
    x = -620 + 46 * d
    sh = Shot(key(u, (0, -330), (1, -190)), -190, key(u, (0, 1.72), (1, 1.52)), 1.0, aperture=4)
    lane(sh, T, onlookers(T, x, turn=key(d, (.5, 0), (1.8, 1))) + [(1.0, x, 0, lambda q: hero(q, x, 0, 1.4, 1, walk_phase=T * 7, head_bob=4 * math.sin(T * 14)))], night=.55, shade=.10)
    sh.vignette(.5)
    return sh


@shot(at('light', -.12))
def s_light(T, d, u):
    """The light finds him, and keeps up."""
    on = (d > .10) * (1 if d > .34 or int(d * 30) % 2 else .3)
    stop = key(d, (.0, 0), (.10, 1), (.95, 1), (1.15, 0))
    x = -330 + 118 * max(0, d - 1.05) ** 1.05
    sh = Shot(x + 26, -150, key(d, (0, 2.3), (3.6, 2.05)), 1.0, aperture=6)
    look = 1 if d > .85 or d < .5 else -1
    me = lambda q: hero(q, x, 0, 1.4, look, expr='shock' if d < 1.05 else 'deadpan', walk_phase=T * 7 if stop < .5 else None, head_bob=4 * math.sin(T * 14) * (1 - stop), squash=.10 * stop * math.exp(-max(0, d - .1) * 5), blink=1 if .2 < d < .42 else blink(T))
    lane(sh, T, onlookers(T, x, turn=1) + [(1.0, x, on, me)], shade=.30 * ease(d / .15) + .05)
    dust(sh, T, a=.25)
    sh.vignette(.62)
    return sh


@shot(at('seen', -.1))
def s_seen(T, d, u):
    """Close: beaks to ears, eyes along the wall."""
    cut = d > 1.65
    sh = Shot(8 if not cut else -6, -140, (2.7 if not cut else 2.55) * (1 + .03 * d), 1.0, aperture=9)
    c = sh.c
    street(sh, T, dim=.46, x=0 if not cut else 700)
    sh.wash((.02, .03, .09), .26)
    x = (-520 + 330 * d) if not cut else (640 - 330 * (d - 1.65))
    f = 1 if not cut else -1
    pool(sh, x, 2.1, 1)
    sh.live(2.1, lambda q: hero(q, x, 0, 1.4, f, walk_phase=T * 7), rim=(-3, 5, LAMP, 1))
    beam(sh, x, 2.1, 1)
    talk = max(0, math.sin(T * 19)) * .7
    side = 1 if x > 0 else -1
    if not cut:
        sh.live(1.0, lambda q: (rat(q, -64, 0, 1.28, 1, 'pintu', t=T, mouth_open=talk, lean=.10, hand_r_target=(52, -96), look_x=.6), pigeon(q, 82, 0, 1.36, side if d > .9 else -1, expr='shock' if d > .8 else 'smug', blink=blink(T))), tint=(.03, .05, .13, .30), rim=(-4, 4, (.6, .7, 1), .8))
    else:
        sh.live(1.0, lambda q: (pigeon(q, -84, 0, 1.36, 1, expr='smug', mouth_open=talk, lean=.10), rat(q, 60, 0, 1.24, -1 if d < 2.6 else 1, 'bully', t=T, expr='smug', mouth_open=.5 * max(0, math.sin(T * 13 + 2)) * (d > 2.5))), tint=(.03, .05, .13, .30), rim=(4, 4, (.6, .7, 1), .8))
    sh.vignette(.66)
    return sh


def roofs(q):
    """Water tanks and parapets, seen from above."""
    for i in range(-8, 26):
        x, h = -1500 + 190 * i, 70 * hsh(i, 61)
        q.rectangle(x, -330 - h, 192, 1400); q.set_source_rgb(.10 + .03 * hsh(i, 62), .09, .16); q.fill()
        q.rectangle(x - 6, -340 - h, 204, 14); q.set_source_rgb(.20, .15, .22); q.fill()
        if hsh(i, 63) > .45:
            rounded(q, x + 40, -420 - h, 74, 82, 14); q.set_source_rgb(.07, .06, .12); q.fill()
        for j in range(3):
            if hsh(i * 3 + j, 64) > .55:
                q.rectangle(x + 24 + 54 * j, -270 - h, 28, 40); q.set_source_rgb(.95, .66, .34); q.fill()


@shot(at('tonight', -.1))
def s_tonight(T, d, u):
    """The news goes down the wire, bird to bird."""
    sh = Shot(key(u, (0, -170), (1, 170)), -420, 1.5, 1.0, aperture=5)
    c = sh.c
    sky(sh, .35, .6)
    sh.plate(CITY, 9.0, 0, 200, tint=(.08, .08, .20, .72))
    sh.live(3.0, roofs, soft=5)
    y = lambda x: -400 + 26 * (1 - (x / 620) ** 2)
    front = -620 + 560 * d

    def wire(q):
        for dy in (0, 26):
            q.move_to(-900, y(-900) + dy); q.curve_to(-300, y(0) + 10 + dy, 300, y(0) + 10 + dy, 900, y(900) + dy); set_ink(q, 4); q.stroke()
        for i in range(12):
            x = -560 + 102 * i
            e = front - x
            pigeon(q, x, y(x) + 8, .78, 1 if e > 0 else -1, mouth_open=.8 * max(0, math.sin(T * 21 + i)) * (0 < e < 200), lean=.14 * (0 < e < 150), squash=.14 * hit(e, 0, 22), wing_flap=.7 * hit(e, 30, 40))
    sh.live(1.0, wire, tint=(.05, .05, .13, .62), rim=(-3, 3, (1, .62, .42), .9))
    sh.vignette(.5)
    return sh


FRIEND = dict(s=1.38)


def pair(T, d, sh, me=1.0, him=0.0, night=.86, hero_kw=None, friend_kw=None, shade=.30, raise_foot=0.0):
    x0, x1 = -92, 104

    def friend(q):
        k = dict(FRIEND, blink=blink(T + 1), face=-1); k.update(friend_kw or {})
        s, face = k.pop('s'), k.pop('face')
        q.save(); q.translate(x1, 0); q.rotate(-.07 * raise_foot); q.translate(-x1, 0)
        pigeon(q, x1, 0, s, face, **k)
        string(q, x1, s, face, T)
        q.restore()
    lane(sh, T, [(1.0, x0, me, lambda q: hero(q, x0, 0, 1.4, 1, **(hero_kw or {}))), (1.02, x1, him, friend)], night=night, shade=shade)
    return sh


@shot(at('asks', -.1))
def s_asks(T, d, u):
    x = min(-92, -330 + 150 * d)
    sh = Shot(key(d, (0, -120), (2.4, 6)), -140, key(d, (0, 2.2), (3, 2.45)), 1.0, aperture=7)
    still = x >= -92
    lane(sh, T, [(1.0, x, 1, lambda q: hero(q, x, 0, 1.4, 1, walk_phase=None if still else T * 7, head_bob=3 * math.sin(T * 14) * (not still), blink=blink(T))),
                 (1.02, 104, 0, lambda q: (pigeon(q, 104, 0, 1.38, 1 if d < 2.2 else -1, blink=blink(T + 1), head_bob=2 * math.sin(T * 2)), string(q, 104, 1.38, 1 if d < 2.2 else -1, T)))])
    dust(sh, T, a=.22)
    sh.vignette(.62)
    return sh


@shot(at('did', -.08))
def s_did(T, d, u):
    sh = Shot(-66, -164, 4.0 + .2 * d, 1.0, aperture=9)
    pair(T, d, sh, hero_kw=dict(mouth_open=.7 * max(0, math.sin(d * 26)) * (.08 < d < .62), lean=.05 * ease(d / .4), expr='deadpan'))
    sh.vignette(.62)
    return sh


@shot(at('what', -.05))
def s_what(T, d, u):
    e = T - at('foot')
    far = e < -.05
    sh = Shot(92 if far else key(e, (0, 60), (1.6, 10)), -166 if far else key(e, (0, -120), (2.4, -140)), (4.0 + .2 * d) if far else key(e, (0, 2.7), (2.4, 2.35)), 1.0, aperture=9 if far else 7)
    on = T > past('foot', .62)
    v = (T - past('foot', .62))
    him = 0 if not on else 1 if v > .22 or int(v * 30) % 2 else .3
    talk = max(0, math.sin(d * 24)) * .7
    look = key(e, (0, 0), (.4, 1), (1.3, 1), (1.7, .3)) if not far else 0
    pair(T, d, sh, him=him, raise_foot=look, hero_kw=dict(expr='deadpan', blink=1 if .9 < e < 1.0 else blink(T)),
         friend_kw=dict(expr='shock' if far or on else 'deadpan', mouth_open=talk * ((far and d < .4) or 0 < e < 1.1), lean=.10 * look, head_bob=6 * look))
    dust(sh, T, a=.22)
    sh.vignette(.62)
    return sh


# ------------------------------------------------------------------ the same street from above

CROWD = [(-430, 2.10, 'p', 0), (-150, 2.25, 'r', 'papa'), (150, 2.15, 'p', 0), (430, 2.3, 'r', 'mummy'),
         (-330, 1.52, 'r', 'pintu'), (-60, 1.60, 'p', 0), (255, 1.50, 'r', 'bully'),
         (-215, 1.06, 'hero', 0), (20, 1.10, 'friend', 0), (240, 1.04, 'r', 'ramesh')]


def above(T, sh, lit, glance=0.0):
    people = []
    for i, (x, z, kind, who) in enumerate(CROWD):
        a = lit(i)
        f = 1 if math.sin(T * (1.1 + .3 * hsh(i)) + i * 2) > 0 or not glance else -1
        f = f if glance else (1 if hsh(i, 9) > .5 else -1)
        near = min((abs(math.sin(T * (1.1 + .3 * hsh(i)) + i * 2)), 1))
        sq = .10 * math.exp(-(near / .12) ** 2) * (glance > 0)
        if kind == 'r':
            g = lambda q, x=x, i=i, f=f, sq=sq, who=who: rat(q, x, 0, 1.0, f, who, t=T + i, squash=sq, blink=blink(T + i), expr='shock' if glance else 'deadpan')
        elif kind == 'hero':
            g = lambda q, x=x, f=f, sq=sq: hero(q, x, 0, 1.15, f, squash=sq, blink=blink(T))
        elif kind == 'friend':
            g = lambda q, x=x, f=f, sq=sq: (pigeon(q, x, 0, 1.15, f, squash=sq, blink=blink(T + 1)), string(q, x, 1.15, f, T))
        else:
            g = lambda q, x=x, i=i, f=f, sq=sq: pigeon(q, x, 0, 1.08, f, squash=sq, blink=blink(T + i), head_bob=2 * math.sin(T * 2 + i))
        people.append((z, x, a, g))
    return lane(sh, T, people, shade=.42)


@shot(past('foot', 1.35))
def s_title(T, d, u):
    """Up over the roofs, where the two cones go on for ever."""
    sh = Shot(key(u, (0, 6), (1, 0)), key(u, (0, -300), (1, -440)), key(u, (0, 1.5), (1, 1.08)), 1.0, aperture=4)
    pair(T, d, sh, me=1, him=1, shade=.40, hero_kw=dict(blink=blink(T)))
    dust(sh, T, a=.4)
    sh.vignette(.6)
    return sh


SWITCH = [0] * len(CROWD)
for n, i in enumerate((8, 5, 9, 6, 4, 1, 2, 0, 3)):
    SWITCH[i] = past('everyone', -1.75 + .22 * n)
SWITCH[7] = at('everyone', .1)


@shot(at('above', -.25))
def s_above(T, d, u):
    sh = Shot(key(u, (0, -150), (.5, -90), (1, 0)), key(u, (0, -215), (1, -290)), key(u, (0, 2.0), (.45, 1.85), (1, 1.50)), 1.3, aperture=2.5)

    def lit(i):
        v = T - SWITCH[i]
        return 0 if v < 0 else 1 if v > .2 or int(v * 30) % 2 else .3
    above(T, sh, lit)
    dust(sh, T, a=.3)
    sh.vignette(.6)
    return sh


@shot(at('limp', -.12))
def s_limp(T, d, u):
    """She tries to walk as if nothing were wrong with her walk."""
    x = -150 + 100 * d
    hop = abs(math.sin(T * 6.5))
    sh = Shot(x + 24, -128, 2.6, 1.0, aperture=8)
    lane(sh, T, onlookers(T, 3000, turn=0) + [(1.0, x, 1, lambda q: pigeon(q, x, -9 * hop, 1.4, 1, lean=.13 * math.sin(T * 6.5), walk_phase=T * 6.5, head_bob=6 * hop, expr='shock' if hop > .7 else 'deadpan'))])
    dust(sh, T, a=.22)
    sh.vignette(.64)
    return sh


@shot(at('said', -.1))
def s_said(T, d, u):
    """He says it again, to a wall, and suffers again."""
    ow = key(d, (1.0, 0), (1.3, 1), (3.2, 1))
    sh = Shot(12, -118, 2.75 + .12 * d, 1.0, aperture=8)
    lane(sh, T, onlookers(T, 3000, turn=0) + [(1.0, 0, 1, lambda q: rat(q, 0, 0, 1.5, 1, 'papa', t=T, expr='panic' if ow > .5 else 'deadpan', mouth_open=.8 * max(0, math.sin(d * 18)) * (d < .9), blink=ow * (d % 1.6 > .25), head_tilt=.16 * ow,
                                                              hand_r_target=(44 - 4 * ow, -70 - 58 * ow), hand_l_target=(30, -66 - 56 * ow), squash=.10 * ow + .02 * math.sin(T * 26) * ow))])
    dust(sh, T, a=.22)
    sh.vignette(.64)
    return sh


@shot(at('sure', -.12))
def s_sure(T, d, u):
    sh = Shot(0, -270, key(u, (0, 1.62), (1, 1.48)), 1.3, aperture=2.5)
    above(T, sh, lambda i: 1, glance=1)
    dust(sh, T, a=.3)
    sh.vignette(.6)
    return sh


@shot(at('glare', -.15))
def s_glare(T, d, u):
    """What he sees: white, and shapes that must be staring. Then without the light: backs."""
    turn = past('glare', -1.35)
    dark = ease((T - turn) / .5)
    sh = Shot(8 * math.sin(T * 1.3), -150 + 4 * math.sin(T * 2.1), 1.9, 1.3, aperture=3)
    c = sh.c
    street(sh, T, dim=.42)
    sh.wash((.02, .03, .09), .26)
    blaze = 1 - dark
    if blaze > 0:
        sh.wash((1, .96, .84), .74 * blaze)
    for i, (x, z, k) in enumerate(((-300, 1.5, 'r'), (-110, 1.35, 'p'), (95, 1.45, 'r'), (290, 1.4, 'p'), (-430, 1.9, 'p'), (430, 1.8, 'r'))):
        away = 1 if x > 0 else -1

        def who(q, x=x, k=k, i=i, away=away):
            if k == 'r':
                rat(q, x, 0, 1.3, away, ('papa', 'mummy', 'pintu')[i % 3], t=T + i, head_tilt=.18 * dark, blink=blink(T + i))
            else:
                pigeon(q, x, 0, 1.4, away, head_bob=9 * dark, blink=blink(T + i))
        if dark < 1:  # in the glare they are only outlines with eyes on him
            def shape(q, x=x, i=i):
                q.save(); q.translate(x, 0); q.scale(1.4, 1.4 + .02 * math.sin(T * 3 + i))
                q.move_to(-46, 0); q.curve_to(-56, -70, -40, -104, -30, -112); q.curve_to(-40, -170, 40, -170, 30, -112); q.curve_to(42, -100, 56, -70, 46, 0); q.close_path()
                q.set_source_rgba(.36, .27, .20, .62 * blaze); q.fill(); q.restore()
            sh.live(z, shape, soft=5)
        if dark > 0:
            sh.live(z, who, alpha=dark, tint=(.03, .05, .13, .22), rim=(-3, 4, (.6, .7, 1), .7))
    if blaze > 0:
        for r, a in ((900, .9), (420, 1), (200, 1)):
            g = cairo.RadialGradient(W * .56, H * .10, 0, W * .56, H * .10, r)
            g.add_color_stop_rgba(0, 1, 1, .96, a * blaze); g.add_color_stop_rgba(.4, 1, .97, .86, .45 * a * blaze); g.add_color_stop_rgba(1, 1, .95, .8, 0)
            c.set_source(g); c.paint()
        for k, (f, r, a) in enumerate(((.3, 60, .20), (.55, 110, .13), (.8, 40, .22))):
            c.arc(W * (.56 - .3 * f), H * (.10 + .95 * f), r, 0, math.tau); c.set_source_rgba(1, .86, .6, a * blaze); c.fill()
    sh.vignette(.5 * dark + .1)
    return sh


# ------------------------------------------------------------------ the T-shirt

def shirt(c, s, face, hands=None):
    """Very pink, with a very happy face on it. hands: worn, with an arm reaching there; without, laid out flat."""
    pink, dark = (.98, .24, .55), (.86, .16, .45)
    c.save(); c.scale(face * s, s)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    if hands is None:
        c.move_to(-17, -100); c.curve_to(-8, -90, 8, -90, 17, -100); c.line_to(34, -95); c.line_to(60, -70); c.line_to(45, -54); c.line_to(36, -64); c.line_to(38, -16); c.line_to(-38, -16); c.line_to(-36, -64); c.line_to(-45, -54); c.line_to(-60, -70); c.line_to(-34, -95); c.close_path()
        fill(c, pink, 2.8); mid = 0
    else:
        c.move_to(-26, -101); c.curve_to(-8, -92, 12, -92, 22, -101); c.curve_to(36, -84, 43, -56, 43, -22); c.curve_to(20, -14, -24, -14, -47, -22); c.curve_to(-47, -56, -42, -84, -26, -101); c.close_path()
        fill(c, pink, 2.8); mid = 9
    c.save(); c.translate(mid, -42)
    c.arc(0, 0, 18, 0, math.tau); fill(c, (1, .88, .22), 2.2)
    for x in (-6, 6):
        c.arc(x, -5, 2.7, 0, math.tau); c.set_source_rgb(*INK); c.fill()
    c.arc(0, 1, 10, .15, math.pi - .15); c.close_path(); fill(c, (.75, .12, .20), 1.8)
    c.restore()
    if hands is not None:
        x, y = hands
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(-2, -66); c.curve_to(10, -54, 26, -52, x, y); c.set_line_width(7.5); set_ink(c, 7.5); c.stroke_preserve(); c.set_source_rgb(.95, .90, .80); c.set_line_width(3.4); c.stroke()
        c.arc(x, y, 4.4, 0, math.tau); fill(c, (.94, .72, .68), 2)
        c.move_to(-26, -92); c.curve_to(-14, -98, 0, -94, 6, -84); c.line_to(12, -62); c.line_to(-14, -55); c.close_path(); fill(c, dark, 2.8)
    c.restore()


def student(c, x, T, s=1.25, face=1, wear=1, who='ramesh', y=0.0, squash=0.0, **k):
    c.save(); c.translate(x, y); c.scale(1 + squash * .5, 1 - squash)
    draw_animals_rat(c, 0, 0, scale=s, facing=face, who=who, t=T, draw_shadow=False, **k)
    if wear:
        shirt(c, s, face, (46, -60))
    c.restore()


def room(c):
    box(c, -900, -640, 1800, 640, (.24, .33, .38), 1)
    box(c, -900, -190, 1800, 190, (.17, .24, .28), 3)
    for x in (-560, -300, 330, 590):
        box(c, x, -520, 180, 200, (.62, .72, .72), 4)
        c.move_to(x + 90, -520); c.line_to(x + 90, -320); c.move_to(x, -420); c.line_to(x + 180, -420); set_ink(c, 4); c.stroke()
    box(c, -110, -330, 220, 330, (.10, .12, .14), 5)


ROOM = Plate(-910, -650, 910, 10, 1.3, room)
SEATS = [(-400 + 200 * (j + .5 * (r % 2)) - 100 * (r % 2) + (0 if r % 2 else 0), 1.55 - .27 * r, r * 5 + j) for r in range(4) for j in range(5)]
GUESS = [0, 2, 3, 6, 8, 11, 12, 14, 17, 19]
SAW = [3, 8, 11, 17]


def hall(sh, T, eyes, door=1.0):
    """Twenty of them in rows, seen from behind him or from the back wall. eyes(i): 0..1, turned to look and lit."""
    c = sh.c
    c.set_source_rgb(.09, .12, .15); c.paint()
    sh.plate(ROOM, 2.3)
    a = sh.at(0, 0, 2.3)[1]
    g = cairo.LinearGradient(0, a, 0, H); g.add_color_stop_rgb(0, .22, .19, .18); g.add_color_stop_rgb(1, .10, .09, .10)
    c.set_source(g); c.rectangle(0, a, W, H); c.fill()
    glow = ease(door)
    sh.glow(0, -170, 2.2, 260, (1, .88, .64), .8 * glow)


def sitters(sh, T, eyes, x0=0.0):
    for x, z, i in sorted(SEATS, key=lambda q: -q[1]):
        e = eyes(i)
        who = ('papa', 'pintu', 'mummy', 'vikram', 'bully')[i * 3 % 5]
        look = (1 if x0 > x else -1)
        off = -look if hsh(i, 5) > .45 else look
        face = look if e > .5 else off
        sh.live(z, lambda q: (rat(q, x, 0, .92, face, who, t=T + i, blink=blink(T + i, 2.9) if e > .5 else .5, head_tilt=0 if e > .5 else .24, squash=.10 * hit(e, .5, .25)) if i % 4 else pigeon(q, x, 0, 1.0, face, blink=blink(T + i), head_bob=0 if e > .5 else 10, squash=.10 * hit(e, .5, .25))),
                tint=(.04, .07, .14, .58 * (1 - e)), rim=(0, 4, mix((.5, .6, .8), LAMP, e), .3 + .9 * e))
        if e > 0:
            sh.glow(x, -95, z, 120, LAMP, .30 * e)


@shot(at('shirt', -.15))
def s_shirt(T, d, u):
    """First the shirt, held up; then the door."""
    door = at('shirt') + (past('shirt') - at('shirt')) * .62
    if T < door:
        on = d > 2.1
        sh = Shot(0, -112, 2.9 + .08 * d, 1.0, aperture=8)
        c = sh.c
        c.set_source_rgb(.15, .21, .25); c.paint()
        sh.plate(ROOM, 2.4, 360, 0, tint=(.05, .08, .12, .45))
        sh.glow(0, -200, 1.4, 420, (1, .86, .62), .5)
        yy = key(d, (1.55, 0), (2.1, 1))

        def dress(q):
            student(q, 0, T, 1.55, 1, wear=on, expr='shock' if d < 1.5 or on else 'deadpan', blink=blink(T) if not 1.7 < d < 2.05 else 1, look_y=.5, hand_r_target=(40, -58) if on else (66, -84 - 60 * yy), hand_l_target=(26, -50) if on else (30, -84 - 60 * yy), squash=.12 * math.exp(-max(0, d - 2.1) * 6) * math.cos((d - 2.1) * 15) * on, head_tilt=.10 * on)
            if not on:
                q.save(); q.translate(92 - 80 * yy, 2 - 120 * math.sin(math.pi * yy) * .7); q.rotate(.05 * math.sin(d * 4)); shirt(q, 1.35, 1); q.restore()
        sh.live(1.0, dress, rim=(-4, 4, WARM, .8))
        sh.vignette(.5)
        return sh
    e = T - door
    x = 0
    z = 2.05 - .12 * ease(e / 1.6)
    sh = Shot(0, -250, key(e, (0, 1.72), (2.6, 1.86)), 1.6, aperture=2.5)
    hall(sh, T, lambda i: 0, door=e / .25)
    pool(sh, 0, z, ease((e - .9) / .15), 90)
    sh.live(z, lambda q: student(q, x, T, 1.1, 1 if int(e * 1.6) % 2 == 0 else -1, expr='shock', walk_phase=T * 8 if e < 1.4 else None, blink=blink(T)), rim=(0, 5, LAMP, .9))
    beam(sh, 0, z, ease((e - .9) / .15), 90)
    sitters(sh, T, lambda i: 0)
    sh.vignette(.55)
    return sh


@shot(at('half', -.1))
def s_half(T, d, u):
    q0, q1 = at('half') + (past('half') - at('half')) * .48, at('quarter') + .75
    order = {i: q0 + .09 * n for n, i in enumerate(GUESS)}
    gone = {i: q1 + .10 * n for n, i in enumerate([i for i in GUESS if i not in SAW])}

    def eyes(i):
        return ease((T - order[i]) / .16) * (1 - ease((T - gone[i]) / .2) if i in gone else 1) if i in order else 0
    sh = Shot(0, -270, key(u, (0, 1.86), (1, 2.02)), 1.6, aperture=2.0)
    hall(sh, T, eyes)
    ease_off = key(T, (q1 + .7, 0), (q1 + 1.3, 1))
    pool(sh, 0, 1.93, 1, 90)
    sh.live(1.93, lambda q: student(q, 0, T, 1.1, -1 if ease_off < .5 and T % 1.4 > .7 else 1, expr='shock' if ease_off < .6 else 'deadpan', blink=blink(T), squash=.03 * math.sin(T * 40) * (T > q0) * (1 - ease_off)), rim=(0, 5, LAMP, .9))
    beam(sh, 0, 1.93, 1, 90)
    sitters(sh, T, eyes)
    sh.vignette(.55)
    return sh


@shot(at('wait', -.12))
def s_wait(T, d, u):
    """A bench, a clock, and a light that slowly loses interest."""
    a, b = at('wait') + 2.0, past('used')
    k = ease((T - a) / (b - a - .6))
    sh = Shot(key(u, (0, 40), (1, 0)), -165, key(u, (0, 1.95), (1, 2.25)), 1.0, aperture=6)
    c = sh.c
    c.set_source_rgb(.13, .18, .21); c.paint()
    sh.plate(ROOM, 1.7, 420, 0, tint=(.04, .07, .11, .35))
    fy = sh.at(0, 0, 1.7)[1]
    c.rectangle(0, fy, W, H); c.set_source_rgb(.12, .11, .12); c.fill()
    glow = 1 - .82 * k
    sh.wash((.02, .03, .07), .30 * glow)

    def clock(q):
        q.translate(210, -360); q.arc(0, 0, 46, 0, math.tau); fill(q, (.93, .90, .80), 5)
        for h, l, w in ((k * 1.2, 24, 6), (k * 14.4 + .5, 36, 4)):
            q.move_to(0, 0); q.line_to(l * math.sin(h * math.tau / 1.2 * .5), -l * math.cos(h * math.tau / 1.2 * .5)); set_ink(q, w); q.stroke()
    sh.live(1.35, clock, rim=(-3, 4, WARM, .4))
    pool(sh, 0, 1.0, glow, 150 - 40 * k)
    swing = math.sin(T * 5) * k

    def bench(q):
        box(q, -190, -46, 380, 16, (.55, .36, .20), 3.4)
        for x in (-168, 150):
            box(q, x, -30, 18, 30, WOOD, 3)
    sh.live(1.03, bench, mirror=.12, rim=(-3, 4, LAMP, .4 + .4 * glow))
    sh.live(1.0, lambda q: student(q, 0, T, 1.4, 1 if k > .35 or T % 1.8 > .8 else -1, y=-46, expr='shock' if k < .3 else 'deadpan', blink=blink(T) if k < .75 else .45 + .5 * blink(T), head_tilt=.12 * (1 - k) + .05 * swing, squash=.02 * math.sin(T * 38) * (1 - k)), rim=(-3, 5, LAMP, .3 + .8 * glow))
    beam(sh, 0, 1.0, glow, 150 - 40 * k)
    dust(sh, T, a=.25 * glow)
    sh.vignette(.55)
    return sh


@shot(at('same', -.1))
def s_same(T, d, u):
    """Side by side: one stares at the shirt, one has forgotten it."""
    split = 7 * ease(d / .3)

    def side(first):
        sh = Shot(0, -116, 2.55 + .05 * d, 1.0, aperture=8)
        c = sh.c
        c.set_source_rgb(.13, .18, .21); c.paint()
        sh.plate(ROOM, 1.9, 300 if first else -260, 0, tint=(.04, .07, .11, .4))
        c.rectangle(0, sh.at(0, 0, 1.9)[1], W, H); c.set_source_rgb(.12, .11, .12); c.fill()
        a = 1.0 if first else .16
        sh.wash((.02, .03, .07), .34 * a)
        r = 120 + (14 * math.sin(T * 5) if first else 0)
        pool(sh, 0, 1.0, a, r)
        sh.live(1.0, lambda q: student(q, 0, T, 1.4, 1, expr='shock' if first else 'deadpan', head_tilt=.34 if first else -.02, look_y=.9 if first else 0, blink=0 if first else blink(T), squash=.018 * math.sin(T * 38) * first, mouth_open=0 if first else .12 * max(0, math.sin(T * 6))), rim=(-3, 5, LAMP, .35 + .8 * a))
        beam(sh, 0, 1.0, a, r)
        if first:
            dust(sh, T, a=.3)
        sh.vignette(.5)
        return sh
    a, b = side(True), side(False)
    out = Shot(0, 0, 1, 1); c = out.c
    c.set_source_rgb(.02, .02, .03); c.paint()
    for s, x0, off in ((a, 0, -W / 4), (b, W / 2 + split, W / 4)):
        c.save(); c.rectangle(x0, 0, W / 2 - split, H); c.clip(); c.set_source_surface(s.s, off, 0); c.paint(); c.restore()
    return out


# ------------------------------------------------------------------ whose light it is

def outfit(c, n, s, face):
    """Things a pigeon might have worn yesterday."""
    c.save(); c.scale(face * s, s)
    if n == 1:  # a party hat
        c.move_to(-26, -158); c.line_to(18, -160); c.line_to(-8, -222); c.close_path(); fill(c, (.20, .55, .95), 2.8)
        c.arc(-8, -224, 8, 0, math.tau); fill(c, (1, .85, .25), 2.2)
    elif n == 2:  # a scarf
        rounded(c, -34, -112, 68, 24, 11); fill(c, (.85, .18, .20), 2.8)
        rounded(c, 6, -96, 20, 56, 8); fill(c, (.85, .18, .20), 2.8)
    elif n == 3:  # sunglasses
        for x in (0, 26):
            rounded(c, x - 4, -146, 24, 17, 7); fill(c, (.05, .05, .07), 2)
        c.move_to(-26, -141); c.line_to(0, -139); set_ink(c, 4); c.stroke()
    elif n == 4:  # a marigold garland
        for i in range(17):
            a = math.pi * (i / 16)
            c.arc(2 + 36 * math.cos(a), -104 + 52 * math.sin(a), 7.5, 0, math.tau); fill(c, (1, .60, .08) if i % 2 else (1, .80, .16), 1.6)
    elif n == 5:  # a top hat
        box(c, -28, -210, 44, 48, (.12, .12, .15), 3); box(c, -42, -166, 72, 9, (.12, .12, .15), 3); c.rectangle(-27, -176, 42, 8); c.set_source_rgb(.75, .15, .2); c.fill()
    c.restore()


@shot(at('yesterday', -.15))
def s_yesterday(T, d, u):
    """Trying to remember: hat? scarf? glasses?"""
    a = at('yesterday') + (past('yesterday') - at('yesterday')) * .52
    stop = at('neither') + .1
    n = 0 if T < a else int((T - a) / .42) % 5 + 1 if T < stop else 0
    blur_ = 0
    sh = Shot(key(d, (0, 0), (6, 20)), -148, key(u, (0, 2.3), (1, 2.6)), 1.0, aperture=7)
    street(sh, T, night=.78, dim=.36)
    sh.wash((.02, .03, .09), .18)
    since = (T - a) % .42 if n else 1
    think = T > a - .6
    shrug = hit(T, stop + 1.6, .35) + hit(T, stop + 1.85, .35)
    pool(sh, -100, 1.0, .5)

    def two(q):
        pigeon(q, 112, 0, 1.4, 1 if T < stop + .7 else -1, blink=blink(T + 1), squash=.08 * math.exp(-since * 12) * (n > 0) + .10 * shrug, wing_flap=.5 * shrug)
        q.save(); q.translate(112, 0); outfit(q, n, 1.4, 1); q.restore()
        string(q, 112, 1.4, 1 if T < stop + .7 else -1, T)
        hero(q, -100, 0, 1.4, 1, expr='smug' if think and T < stop else 'deadpan', lean=.06 * think * (T < stop), blink=.35 if think and T < stop else blink(T), head_bob=2 * math.sin(T * 2), squash=.10 * hit(T, stop + 1.0, .3), wing_flap=.5 * hit(T, stop + 1.0, .3))
    sh.live(1.0, two, mirror=.18, rim=(-4, 4, (1, .84, .62), .8))
    beam(sh, -100, 1.0, .5)
    road(sh, .78)
    sh.vignette(.55)
    return sh


@shot(at('yours', -.15))
def s_yours(T, d, u):
    """Follow the beam up. Someone has been holding the lamp all along."""
    up = key(d, (.5, 0), (2.35, 1))
    y = -150 - 885 * up
    lx, ly = 190, -1060
    off_ = past('off', -.55)
    lit = T < off_
    x0 = -110
    sh = Shot(key(up, (0, x0 + 20), (1, 190)), y, key(d, (0, 2.2), (2.35, 2.05), (6, 2.35)), 1.0, aperture=6)
    c = sh.c
    street(sh, T, night=.86, dim=.42)
    cover = ease((up - .25) / .5)
    if cover > 0:
        g = cairo.LinearGradient(0, 0, 0, H); g.add_color_stop_rgba(0, .03, .05, .13, cover); g.add_color_stop_rgba(1, .10, .13, .26, cover)
        c.set_source(g); c.paint()
        for i in range(60):
            c.arc(W * hsh(i, 41), H * hsh(i, 42), 1 + 1.4 * hsh(i, 43), 0, math.tau); c.set_source_rgba(1, .97, .9, cover * (.25 + .5 * hsh(i, 44)) * (.7 + .3 * math.sin(T * 2 + i))); c.fill()
    sh.wash((.02, .03, .09), .20)
    ang = math.atan2(ly - 0, lx - x0)
    if lit:
        pool(sh, x0, 1.0, 1)
    sh.live(1.0, lambda q: hero(q, x0, 0, 1.4, 1, blink=blink(T), lean=-.04 * ease(d / .8)), mirror=.16, rim=(3, 5, LAMP, 1), tint=None if lit else DARK)
    if lit:  # the beam itself, from the lamp to the floor
        p, q0 = sh.at(lx - 30, ly + 34, 1), sh.at(x0, 0, 1)
        k = sh.size(1)
        c.save(); c.set_operator(cairo.OPERATOR_ADD)
        for w, al in ((1, .09), (.82, .11), (.62, .09)):
            c.move_to(p[0] - 26 * k, p[1] - 6 * k); c.line_to(p[0] + 22 * k, p[1] + 14 * k); c.line_to(q0[0] + 130 * k * w, q0[1]); c.line_to(q0[0] - 130 * k * w, q0[1]); c.close_path()
            g = cairo.LinearGradient(*p, *q0); g.add_color_stop_rgba(0, *LAMP, al * 3.4); g.add_color_stop_rgba(.35, *LAMP, al * 1.5); g.add_color_stop_rgba(1, *LAMP, al * .7)
            c.set_source(g); c.fill()
        c.restore()
    reach = ease((T - at('off') - .1) / .8)

    def loft(q):  # a small roof ledge, the lamp, and him behind it
        box(q, 232, ly + 150, 420, 26, (.34, .28, .30), 3.4); box(q, 250, ly + 176, 400, 400, (.24, .20, .24), 3)
        q.save(); q.translate(lx + 172, ly + 150); hero(q, 0, 0, 1.4, -1, blink=blink(T + .4), wing_flap=.9 * reach * (T < off_ + .5), lean=.10 * reach * (T < off_ + .4) , worn=1, squash=.10 * hit(T, off_, .09)); q.restore()
        q.save(); q.translate(lx, ly + 40)
        for x in (62, 112):
            q.move_to(-4, 0); q.line_to(x, 110)
        set_ink(q, 9); q.stroke()
        q.rotate(math.pi / 2 + .25)
        q.move_to(-34, -34); q.line_to(44, -46); q.line_to(44, 46); q.line_to(-34, 34); q.close_path(); fill(q, (.22, .24, .28), 4)
        box(q, -52, -20, 18, 40, (.16, .17, .20), 3)
        q.save(); q.translate(44, 0); q.scale(.24, 1); q.arc(0, 0, 45, 0, math.tau); q.restore(); fill(q, (1, .97, .86) if lit else (.30, .32, .38), 3.4)
        q.restore()
    if up > .15:
        sh.live(1.0, loft, rim=(-4, -3, LAMP if lit else (.5, .6, .95), .9 if lit else .6), tint=None if lit else (.03, .05, .13, .30))
    if lit:
        sh.glow(lx - 14, ly + 84, 1, 330, LAMP, .6 * up)
        sh.glow(lx - 14, ly + 84, 1, 90, (1, 1, .95), .5 * up)
        dust(sh, T, a=.4)
    sh.vignette(.55)
    return sh


@shot(past('off', .28))
def s_share(T, d, u):
    """No light but the shops. There is enough bread for two."""
    torn = d > 1.15
    peck = max(hit(d, .75, .16), hit(d, 1.1, .12))
    eat = max(hit(d, 2.2, .14), hit(d, 2.75, .14), hit(d, 3.4, .14))
    sh = Shot(key(u, (0, 6), (1, 0)), key(u, (0, -138), (1, -190)), key(u, (0, 2.35), (1, 1.85)), 1.0, aperture=6)
    street(sh, T, night=.66, dim=.20, haze=.16)
    sh.wash((1, .62, .30), .07, cairo.OPERATOR_ADD)

    def two(q):
        pigeon(q, 104, 0, 1.4, -1, lean=.30 * peck + .75 * eat, blink=blink(T + 1), expr='smug', squash=.03 * peck)
        string(q, 104, 1.4, -1, T)
        hero(q, -92, 0, 1.4, 1, expr='smug' if d > 1.3 else 'shock' if peck > .3 else 'deadpan', blink=blink(T) if d < 1.6 else max(blink(T), .3), lean=.03 * peck + .62 * hit(d, 3.1, .15), head_bob=2 * math.sin(T * 2))
        if torn:  # the piece he got
            e = min(1, (d - 1.15) / .35)
            q.save(); q.translate(30 - 6 * e, -120 + 114 * e * e); q.rotate(2.2 * e); rounded(q, -17, -11, 34, 21, 6); fill(q, (.97, .87, .66), 2.4); q.restore()
    sh.live(1.0, two, mirror=.2, rim=(-4, 4, (1, .72, .42), 1))
    for i, x in enumerate((-560, -400, 420, 560)):
        sh.live(1.5, lambda q: (rat(q, x + 30 * d * (1 if i % 2 else -1), 0, 1.1, 1 if i % 2 else -1, ('papa', 'mummy', 'pintu', 'bully')[i], t=T + i, walk_phase=T * 8)), tint=(.10, .08, .16, .30), mirror=.15, rim=(-3, 3, (1, .7, .4), .5))
    road(sh, .66)
    sh.vignette(.5)
    return sh


frame, vtt, VOICE = F.frame, F.vtt, F.voice
if __name__ == '__main__':
    import sys
    F.main(sys.argv)
