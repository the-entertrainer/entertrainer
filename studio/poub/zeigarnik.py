"""The Zeigarnik Effect. python3 zeigarnik.py SECOND OUT.png"""
from cast import *

F = Film('zeigarnik', (('THE ZEIGARNIK', 178, 6), ('EFFECT', 178, 9)), title_y=560)
END, at, past, shot = F.end, F.at, F.past, F.shot
PAPER, LAMP, NIGHT = (.97, .93, .82), (1, .82, .48), (.05, .08, .16)
HIM, WAITER, SHE = 'chintu', 'vikram', 'mummy'
BULB = (70, -372)
RIM = (4, -4, LAMP, .9)
MOON = (4, -4, (.60, .76, 1), .8)


# ------------------------------------------------------------------ the moth is a letter he did not finish

def wing(c, side, up):
    c.save(); c.scale(side, 1)
    if up:
        c.move_to(3, -8); c.line_to(16, -44); c.curve_to(34, -50, 56, -44, 62, -30); c.line_to(52, 6); c.curve_to(36, 10, 16, 8, 3, 2); c.close_path()
    else:
        c.move_to(3, 2); c.curve_to(18, 8, 34, 10, 44, 8); c.line_to(38, 34); c.curve_to(26, 42, 10, 34, 3, 14); c.close_path()
    fill(c, PAPER if up else (.90, .83, .68), 2.6)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    if up:  # his own handwriting, and it stops halfway
        for i, n in enumerate((1.0, 1.0, .45)):
            y = -32 + 11 * i
            c.move_to(17 - 2 * i, y)
            for j in range(1, int(9 * n) + 1): c.line_to(17 - 2 * i + 4 * j, y + 1.6 * math.sin(j * 2.4 + i))
        c.set_source_rgb(.22, .30, .50); c.set_line_width(2.2); c.stroke()
    c.restore()


def moth(c, x, y, s=1.0, flap=1.0, a=0.0, alpha=1.0):
    """flap 1 is wings flat open, 0 is shut."""
    c.save(); c.translate(x, y); c.rotate(a); c.scale(s, s)
    if alpha < 1: c.push_group()
    for side in (-1, 1):
        c.save(); c.scale(max(.12, abs(flap)), 1); wing(c, side, False); wing(c, side, True); c.restore()
    for side in (-1, 1):
        c.move_to(2 * side, -17); c.curve_to(6 * side, -30, 12 * side, -34, 17 * side, -34)
    set_ink(c, 2.4); c.stroke()
    c.save(); c.scale(.42, 1); c.arc(0, 2, 19, 0, math.tau); c.restore(); fill(c, (.78, .62, .42), 2.4)
    c.arc(0, -15, 7.5, 0, math.tau); fill(c, (.86, .72, .50), 2.4)
    for side in (-1, 1):
        c.arc(3.4 * side, -16, 2.5, 0, math.tau); c.set_source_rgb(*INK); c.fill()
        c.arc(3.4 * side + .8, -17, .8, 0, math.tau); c.set_source_rgb(1, 1, 1); c.fill()
    if alpha < 1:
        c.pop_group_to_source(); c.paint_with_alpha(alpha)
    c.restore()


def flutter(T, i=0):
    return .25 + .75 * abs(math.sin(T * (15 + 3 * hsh(i, 5)) + i))


def orbit(T, i=0, r=1.0):
    """Round and round a light, never the same way twice."""
    w = 2.1 + 1.2 * hsh(i, 1)
    p = 6.3 * hsh(i, 2)
    x = (78 + 34 * hsh(i, 3)) * math.sin(T * w + p) + 18 * math.sin(T * 5.3 + p)
    y = (44 + 30 * hsh(i, 4)) * math.sin(T * w * 1.31 + p * 2) + 12 * math.sin(T * 6.7 + p)
    return x * r, y * r


# ------------------------------------------------------------------ his room

def clock(c, x, y, r, h, m, lw=3.4):
    c.arc(x, y, r, 0, math.tau); fill(c, (.92, .88, .76), lw)
    for i in range(12):
        a = i * math.tau / 12; c.move_to(x + r * .78 * math.sin(a), y - r * .78 * math.cos(a)); c.line_to(x + r * .9 * math.sin(a), y - r * .9 * math.cos(a))
    set_ink(c, 2); c.stroke()
    for a, l, w in (((h + m / 60) * math.tau / 12, .48, 5), (m * math.tau / 60, .72, 3.4)):
        c.move_to(x, y); c.line_to(x + r * l * math.sin(a), y - r * l * math.cos(a)); c.set_line_cap(cairo.LINE_CAP_ROUND); set_ink(c, w); c.stroke()


def room(c):
    c.rectangle(-1300, -760, 2600, 770); c.set_source_rgb(.22, .34, .42); c.fill()
    for i in range(30):
        c.rectangle(-1300 + 90 * i, -760, 3, 770); c.set_source_rgba(.14, .23, .32, .5); c.fill()
    c.rectangle(-1300, -34, 2600, 44); c.set_source_rgb(.16, .22, .30); c.fill()
    box(c, 300, -560, 250, 290, (.10, .15, .32), 8)
    for i in range(16):
        c.arc(312 + 226 * hsh(i, 41), -548 + 266 * hsh(i, 42), 1.4 + 1.6 * hsh(i, 43), 0, math.tau); c.set_source_rgba(1, 1, .92, .8); c.fill()
    c.arc(482, -490, 34, 0, math.tau); c.set_source_rgb(.97, .95, .84); c.fill()
    c.arc(470, -497, 28, 0, math.tau); c.set_source_rgb(.10, .15, .32); c.fill()
    c.move_to(425, -560); c.line_to(425, -270); c.move_to(300, -415); c.line_to(550, -415); set_ink(c, 9); c.stroke_preserve(); c.set_source_rgb(.62, .52, .40); c.set_line_width(5); c.stroke()
    for x, w in ((262, 62), (528, 62)):
        c.move_to(x, -590); c.line_to(x + w, -590); c.curve_to(x + w - 8, -440, x + w + 8, -340, x + w, -226); c.line_to(x, -226); c.close_path(); fill(c, (.55, .22, .24), 4)
    box(c, 244, -600, 364, 14, (.42, .28, .20), 4)
    for i in range(3):
        box(c, -700 + 70 * i, -470 + 26 * (i % 2), 54, 70, mix((.76, .56, .30), (.40, .55, .50), hsh(i, 51)), 3)
    box(c, -760, -330, 280, 14, (.36, .24, .18), 4)
    for i in range(6):
        h = 50 + 40 * hsh(i, 52); box(c, -746 + 38 * i, -330 - h, 32, h, mix((.62, .25, .22), (.25, .42, .46), hsh(i, 53)), 3)


ROOM = Plate(-1300, -760, 1300, 10, 1.0, room)


def desk(c, letter=1.0):
    box(c, -130, -150, 260, 16, (.50, .33, .21), 3.4)
    for x in (-116, 100): box(c, x, -134, 16, 134, (.38, .25, .17), 3.2)
    box(c, -100, -134, 90, 34, (.44, .29, .19), 3)
    if letter > 0:
        c.save(); c.translate(-20, -152); c.transform(cairo.Matrix(1, 0, -.7, .32, 0, 0)); page(c, 0, -60, 82, 100, .45); c.restore()
    c.save(); c.translate(80, -150); box(c, -12, -26, 24, 26, (.25, .42, .46), 2.8); c.move_to(-4, -26); c.line_to(-12, -58); c.move_to(4, -26); c.line_to(12, -52); set_ink(c, 5); c.stroke(); c.restore()


def page(c, x, y, w, h, done=1.0, lines=6, col=PAPER, ink=(.22, .30, .50), lw=2.6):
    """A sheet of his handwriting, written as far as `done`."""
    box(c, x, y, w, h, col, lw)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    n = lines * done
    for i in range(lines):
        k = clamp(n - i)
        if k <= 0: break
        yy = y + h * (.16 + .72 * i / lines); a = w * (.76 if i < lines - 1 else .5)
        c.move_to(x + w * .12, yy)
        for j in range(1, int(16 * k) + 1): c.line_to(x + w * .12 + a * j / 16, yy + h * .014 * math.sin(j * 2.6 + i * 1.7))
    c.set_source_rgb(*ink); c.set_line_width(max(1.8, w * .022)); c.stroke()


def bulb(c, x, y, lit=1.0, swing=0.0, top=-900, r=17):
    c.save(); c.translate(x, top); c.rotate(swing); c.translate(0, y - top)
    c.move_to(0, top - y); c.line_to(0, -r * 2.3); set_ink(c, 3.6); c.stroke()
    box(c, -r * .5, -r * 2.4, r, r * 1.1, (.25, .24, .26), 2.6)
    c.move_to(-r * .5, -r * 1.3); c.curve_to(-r * .5, -r * .9, -r, -r * .7, -r, 0); c.arc_negative(0, 0, r, math.pi, 0); c.curve_to(r, -r * .7, r * .5, -r * .9, r * .5, -r * 1.3); c.close_path()
    fill(c, mix((.36, .42, .46), (1, .97, .78), lit), 2.8)
    c.move_to(-r * .3, -r * 1.1); c.line_to(-r * .3, -r * .1); c.line_to(0, -r * .4); c.line_to(r * .3, -r * .1); c.line_to(r * .3, -r * 1.1); c.set_source_rgb(*mix((.16, .18, .20), (.95, .60, .15), lit)); c.set_line_width(2); c.stroke()
    c.restore()


def bedroom(sh, T, lit=1.0, x=0.0, wall=1.7, swing=0.0, h=2, m=0):
    """The room by one bare bulb, or by the moon."""
    c = sh.c
    c.set_source_rgb(*mix((.03, .05, .11), (.10, .10, .14), lit)); c.paint()
    sh.plate(ROOM, wall, x, 0, tint=(*mix((.03, .06, .17), (.14, .10, .12), lit), .62 - .30 * lit))
    a = sh.at(0, 0, wall)[1]
    g = cairo.LinearGradient(0, a, 0, H); g.add_color_stop_rgb(0, *mix((.07, .10, .19), (.27, .20, .18), lit)); g.add_color_stop_rgb(1, *mix((.04, .06, .12), (.15, .11, .12), lit))
    c.set_source(g); c.rectangle(0, a, W, H); c.fill()
    sh.live(wall, lambda q: clock(q, -300 + x, -470, 48, h, m), tint=(*mix((.03, .06, .17), (.14, .10, .12), lit), .5 - .35 * lit), soft=2)
    if lit < 1:  # the moon, through the window, on the floor
        c.save(); c.set_operator(cairo.OPERATOR_ADD)
        p = [sh.at(310 + x, -550, wall), sh.at(540 + x, -550, wall), sh.at(120 + x, 0, .95), sh.at(-240 + x, 0, .95)]
        c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path()
        g = cairo.LinearGradient(0, p[0][1], 0, p[2][1]); g.add_color_stop_rgba(0, .45, .62, 1, .13 * (1 - lit)); g.add_color_stop_rgba(1, .45, .62, 1, .03 * (1 - lit)); c.set_source(g); c.fill(); c.restore()
    dust(sh, T, a=.25)


def light(sh, T, lit=1.0, swing=0.0, z=1.0, at_=BULB, moths=0, r=1.0, first=0):
    """The bulb, its glow, and whatever is going round it."""
    bx, by = at_
    x = bx - (by + 900) * math.sin(swing)
    if lit > 0:
        sh.glow(x, by, z, 430, LAMP, .62 * lit); sh.glow(x, by, z, 120, (1, .95, .75), .8 * lit)
    sh.live(z, lambda q: bulb(q, bx, by, lit, swing), rim=None)
    if moths:
        def swarm(q):
            for i in range(first, first + moths):
                ox, oy = orbit(T, i, r)
                moth(q, x + ox, by + oy + 6, .62 if i == 0 else .5, flutter(T, i), .4 * math.sin(T * 3 + i))
        sh.live(z * .995, swarm, rim=(0, -4, LAMP, .9))


def bed(sh, T, face='deadpan', lie=0.0, lean=0.0, lit=1.0, shut=0.0, act=None, breath=None, look=None, tint=None, x=-150, up=None, **k):
    """He is in it: sitting up against the pillow (lie 0) or down on it (lie 1)."""
    rim = RIM if lit > .5 else MOON
    tint = tint or (.05, .08, .20, .46 * (1 - lit))
    b = .5 + .5 * math.sin(T * 1.5) if breath is None else breath

    def back(q):
        rounded(q, x - 190, -262, 36, 262, 10); fill(q, (.42, .27, .19), 3.4)
        box(q, x - 160, -58, 470, 34, (.36, .23, .17), 3.2); box(q, x + 290, -120, 28, 120, (.42, .27, .19), 3.4)
        rounded(q, x - 158, -96, 452, 44, 14); fill(q, (.80, .82, .80), 3)
        q.save(); q.translate(x - 116 + 6 * lie, -128 + 18 * lie); q.rotate(-.95 + .85 * lie); rounded(q, -58, -24, 116, 48, 22); fill(q, (.95, .95, .90), 3); q.restore()
    sh.live(1.01, back, tint=tint, mirror=.08, rim=rim)

    def body(q):
        if lie: q.rectangle(-900, -900, 1800, 806); q.clip()
        ex = dict(expr=face, blink=max(shut, blink(T)) if shut < 1 else 1)
        if look: ex.update(look_x=look[0], look_y=look[1])
        ex.update(k)
        q.save(); q.translate(x - 22 * lie, -92 - 8 * lie); q.rotate((-1.22 * lie) + lean)
        rat(q, 0, 0, 1.22, 1, HIM, t=T, breath=b, **ex); q.restore()
        if act: act(q)
    sh.live(1.0, body, tint=tint, rim=rim)

    def quilt(q):
        h = (74 + 5 * b) * (1 - lie) + (92 + 9 * b) * lie
        q.move_to(x - 62 - 16 * lie, -52); q.curve_to(x - 66 - 16 * lie, -92 - h * .5, x - 44 - 6 * lie, -92 - h * .62, x - 6 + 8 * lie, -92 - h * (.62 + .1 * lie))
        q.curve_to(x + 60, -92 - h * (.62 + .12 * lie), x + 110, -118, x + 300, -108); q.line_to(x + 306, -40); q.line_to(x - 62 - 16 * lie, -40); q.close_path()
        q.save(); q.clip(); q.set_source_rgb(.72, .29, .27); q.paint()
        for i in range(-2, 12):
            for j in range(5):
                if (i + j) % 2 == 0:
                    q.rectangle(x - 80 + 42 * i, -190 + 38 * j, 42, 38); q.set_source_rgb(*((.93, .70, .38) if (i + 2 * j) % 3 else (.28, .46, .50))); q.fill()
        q.restore()
        q.move_to(x - 62 - 16 * lie, -52); q.curve_to(x - 66 - 16 * lie, -92 - h * .5, x - 44 - 6 * lie, -92 - h * .62, x - 6 + 8 * lie, -92 - h * (.62 + .1 * lie))
        q.curve_to(x + 60, -92 - h * (.62 + .12 * lie), x + 110, -118, x + 300, -108); q.line_to(x + 306, -40); q.line_to(x - 62 - 16 * lie, -40); q.close_path(); set_ink(q, 3.4); q.stroke()
    sh.live(.985, quilt, tint=tint, rim=rim)


def lids(c, h, col=(.03, .03, .05)):
    """His own eyelids, from inside. h is 0 open, 1 shut."""
    for y, s in ((0, 1), (H, -1)):
        c.save(); c.translate(W / 2, y); c.scale(1, s)
        d = 620 * h
        c.move_to(-W, -20); c.line_to(W, -20); c.line_to(W, d * .75 - 30); c.curve_to(W * .4, d * 1.1, -W * .4, d * 1.1, -W, d * .75 - 30); c.close_path(); c.set_source_rgb(*col); c.fill(); c.restore()


# ------------------------------------------------------------------ small things a person might do in a day

def icon(c, i, s=1.0, a=1.0, col=INK, warm=None):
    """Ten small jobs, drawn in a few strokes inside a 60-unit square."""
    c.save(); c.scale(s, s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    i %= 10
    if i == 0:    # a cup
        c.move_to(-16, -10); c.line_to(-12, 16); c.line_to(10, 16); c.line_to(14, -10); c.close_path(); c.new_sub_path(); c.arc(16, 1, 8, -1.3, 1.5)
    elif i == 1:  # an envelope
        c.rectangle(-22, -14, 44, 28); c.move_to(-22, -14); c.line_to(0, 4); c.line_to(22, -14)
    elif i == 2:  # a broom
        c.move_to(10, -24); c.line_to(-4, 6); c.move_to(-14, 2); c.line_to(6, 11); c.line_to(-2, 24); c.line_to(-24, 14); c.close_path()
    elif i == 3:  # a paper boat
        c.move_to(-24, 4); c.line_to(24, 4); c.line_to(14, 18); c.line_to(-14, 18); c.close_path(); c.move_to(-10, 4); c.line_to(0, -20); c.line_to(10, 4)
    elif i == 4:  # a key
        c.arc(-12, 0, 10, 0, math.tau); c.move_to(-2, 0); c.line_to(22, 0); c.line_to(22, 9); c.move_to(14, 0); c.line_to(14, 7)
    elif i == 5:  # a plant
        c.move_to(-11, 6); c.line_to(11, 6); c.line_to(8, 22); c.line_to(-8, 22); c.close_path(); c.move_to(0, 6); c.line_to(0, -12); c.curve_to(-16, -10, -16, -22, 0, -12); c.curve_to(14, -14, 16, -28, 0, -12)
    elif i == 6:  # a shirt
        c.move_to(-8, -20); c.curve_to(-4, -14, 4, -14, 8, -20); c.line_to(24, -10); c.line_to(17, 0); c.line_to(12, -4); c.line_to(12, 20); c.line_to(-12, 20); c.line_to(-12, -4); c.line_to(-17, 0); c.line_to(-24, -10); c.close_path()
    elif i == 7:  # a fish
        c.move_to(-20, 0); c.curve_to(-8, -18, 8, -14, 14, 0); c.curve_to(8, 14, -8, 18, -20, 0); c.move_to(14, 0); c.line_to(26, -11); c.line_to(26, 11); c.close_path(); c.new_sub_path(); c.arc(-10, -2, 1.5, 0, math.tau)
    elif i == 8:  # a bulb changed
        c.new_sub_path(); c.arc(0, -6, 14, math.pi * .8, math.pi * 2.2); c.line_to(6, 14); c.line_to(-6, 14); c.close_path(); c.move_to(-5, 20); c.line_to(5, 20)
    else:         # bricks
        c.rectangle(-22, 4, 21, 13); c.rectangle(1, 4, 21, 13); c.rectangle(-10, -11, 21, 13)
    if warm:
        p = c.copy_path(); c.set_source_rgba(*warm, a); c.fill(); c.append_path(p)
    c.set_source_rgba(*col, a); c.set_line_width(3.6); c.stroke(); c.restore()


def tick(c, x, y, s=1.0, a=1.0, col=(.20, .60, .38)):
    c.move_to(x - 9 * s, y); c.line_to(x - 2 * s, y + 8 * s); c.line_to(x + 12 * s, y - 10 * s); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*col, a); c.set_line_width(6 * s); c.stroke()


# ------------------------------------------------------------------ two in the morning

@shot(0)
def s_two(T, d, u):
    """The moth hits the bulb. He was nearly asleep."""
    k = d - .75
    swing = .10 * math.exp(-max(0, k) * .55) * math.sin(max(0, k) * 5.2) if k > 0 else 0
    sh = Shot(key(d, (0, 30), (1.4, -20), (4, -60)), key(d, (0, -290), (1.4, -230), (4, -205)), key(d, (0, 2.3), (1.4, 1.85), (4, 2.0)), 1.0, aperture=6)
    bedroom(sh, T, swing=swing)
    bed(sh, T, shut=1 - ease((k - .25) / .12) if k < .6 else .25, face='deadpan' if k < .3 else 'panic', head_tilt=-.12 * ease((k - .3) / .3), look=(.5, -.8))
    light(sh, T, swing=swing)
    x, y = (orbit(T, 0) if k > .5 else (mixn(-330, -20, ease(d / .75)), mixn(150, -4, ease(d / .75)))) if k < 0 or k > .5 else (mixn(-20, orbit(T, 0)[0], ease(k / .5)), mixn(-4, orbit(T, 0)[1], ease(k / .5)))
    sh.live(.99, lambda q: moth(q, BULB[0] + x, BULB[1] + y, .72, flutter(T), .3 * math.sin(T * 3) + 1.6 * hit(k, .12, .1)), rim=(0, -4, LAMP, .9))
    if 0 < k < .4:
        sh.glow(*BULB, 1, 260, (1, 1, .85), .8 * (1 - k / .4))
    sh.vignette(.5)
    return sh


def mixn(a, b, k):
    return a + (b - a) * k


@shot(at('ten', -.12))
def s_ten(T, d, u):
    """Ten things, ticked off. One by one the pictures leave the cards."""
    sh = Shot(-70, -232, 1.75 + .02 * d, 1.0, aperture=7)
    bedroom(sh, T, x=-40)
    bed(sh, T, face='deadpan', look=(.6 * math.sin(d * 1.3), -.7), head_tilt=-.10)
    light(sh, T, moths=1)
    gone = (at('ten') + F.off['ten']) / 2 - .2

    def cards(q):
        for i in range(10):
            a = math.pi * (1.10 + .80 * i / 9)
            x, y = -110 + 330 * math.cos(a), -190 + 215 * math.sin(a) + 4 * math.sin(T * 2 + i)
            k = pop(d - .12 - .11 * i)
            if d < .12 + .11 * i: continue
            e = T - gone - .16 * ((i * 7) % 10)
            f = ease(e / .5)
            q.save(); q.translate(x, y + 420 * max(0, e - .5) ** 2); q.rotate(.05 * math.sin(i * 3) + .9 * max(0, e - .5) * (-1) ** i); q.scale(.78 * k, .78 * k)
            box(q, -33, -38, 66, 76, mix(PAPER, (.60, .60, .60), f * .5), 2.8); icon(q, i, .9, 1 - f)
            if f < 1: tick(q, 20, -24, 1, 1 - f)
            q.restore()
    sh.live(.97, cards, rim=(0, 4, LAMP, .5), soft=0)
    sh.vignette(.5)
    return sh


@shot(at('one', -.12))
def s_one(T, d, u):
    """The one on the desk. It stops in the middle of a line, and then it stands up."""
    fold = ease((T - at('awake') + .55) / 1.0)
    fly_ = max(0, T - at('awake') - .75)
    sh = Shot(0, key(fly_, (0, -150), (1.2, -200)), key(d, (0, 2.0), (3, 2.9)), 1.0, aperture=9)
    bedroom(sh, T, x=-420, wall=1.8)
    sh.glow(-60, -420, 1.1, 420, LAMP, .40)
    sh.live(1.0, lambda q: desk(q, 0), mirror=.05, rim=(-4, 4, LAMP, .8))

    def sheet(q):
        if fold < .5:
            k = 1 - fold * 2
            q.save(); q.translate(0, -152); q.transform(cairo.Matrix(1, 0, -.55 * k, .32 + .68 * (1 - k), 0, 0)); q.scale(1 - .25 * (1 - k), 1); page(q, -46, -92, 92, 100, .42); q.restore()
        else:
            k = fold * 2 - 1
            f = flutter(T) if fly_ > 0 else mixn(.12, 1, bounce(k * .9))
            moth(q, 40 * math.sin(fly_ * 3), -196 - 170 * fly_ ** 1.5 + 4 * math.sin(fly_ * 14), 1.05, f, .22 * math.sin(fly_ * 5))
    sh.live(.99, sheet, rim=(-3, 4, LAMP, .7))
    if fold < .1:  # the pen, where he put it down
        sh.live(.98, lambda q: (q.save(), q.translate(52, -158), q.rotate(.35), box(q, -26, -3, 52, 7, (.75, .22, .22), 2.2), q.restore()))
    sh.vignette(.55)
    return sh


@shot(at('shuts', -.12))
def s_shuts(T, d, u):
    """Inside his eyelids there is more room for it."""
    s = ease((d - .35) / .35)
    sh = Shot(20, -300, 2.1, 1.0, aperture=6)
    bedroom(sh, T)
    light(sh, T, moths=1)
    c = sh.c
    lids(c, s)
    if s >= .95:
        k = ease((d - .62) / .4)
        x, y = W / 2 + 260 * math.sin(T * 1.9), H / 2 + 120 * math.sin(T * 2.7)
        g = cairo.RadialGradient(x, y, 0, x, y, 520); g.add_color_stop_rgba(0, 1, .55, .28, .42 * k); g.add_color_stop_rgba(1, 1, .4, .2, 0); c.set_source(g); c.paint()
        for i in range(7):  # the veins you see when a light is near
            c.move_to(W * hsh(i, 91), 0 if i % 2 else H); c.curve_to(W * hsh(i, 92), H * .3, W * hsh(i, 93), H * .5, W * hsh(i, 94), H * .5); c.set_source_rgba(.8, .25, .15, .16 * k); c.set_line_width(5); c.stroke()
        moth(c, x, y, (2.2 + 1.5 * ease((d - 1.0) / 1.6)) * (.4 + .6 * k), flutter(T), .3 * math.sin(T * 3), k)
    return sh


@shot(at('chases', -.12))
def s_chases(T, d, u):
    """Out of the window with it. He turns round. It is on his nose."""
    back = at('chases') + (F.off['chases'] - at('chases')) * .60
    e = T - back
    sw = math.sin(d * 13) * (d < 1.5)
    sh = Shot(key(d, (0, 0), (1.4, 60), (2.4, 10)), -215, key(d, (0, 1.9), (2.2, 2.1), (3.5, 2.5)), 1.0, aperture=6, shake=2 * abs(sw), t=T)
    bedroom(sh, T, swing=.05 * math.sin(T * 4))
    light(sh, T, swing=.05 * math.sin(T * 4))

    def act(q):
        if e < 0:
            q.save(); q.translate(-150 + 1.22 * 58, -92 - 1.22 * 96); q.rotate(.9 * sw + .2); rounded(q, -9, -96, 20, 104, 6); fill(q, (.86, .85, .78), 2.8)
            for i in range(4): q.move_to(-5, -84 + 20 * i); q.line_to(7, -84 + 20 * i)
            set_ink(q, 1.8); q.stroke(); q.restore()
    bed(sh, T, face='furious' if e < 0 else 'deadpan', lean=.10 * sw, act=act, hand_r_target=(58, -98) if e < 0 else None, hand_l_target=None, shut=0, look=(.8, -.4) if e < 0 else (.8, .2))
    if e < 0:
        k = clamp((d - 1.1) / .8)
        ox, oy = orbit(T, 0, .8)
        x, y = mixn(60 + ox, 420, ease(k)), mixn(-300 + oy, -430, ease(k))
        sh.live(mixn(.99, 1.6, k), lambda q: moth(q, x, y, .75, flutter(T), .5 * sw))
    else:
        k = ease(e / .75)
        x, y = mixn(330, -150 + 1.22 * 74, k), mixn(-430, -92 - 1.22 * 122, k) - 60 * math.sin(math.pi * k)
        sh.live(.98, lambda q: moth(q, x, y, .62, flutter(T) if k < 1 else .55 + .45 * math.sin(T * 3), .2 * (1 - k)), rim=(0, -4, LAMP, .9))
    sh.vignette(.5)
    return sh


@shot(at('friends', -.12))
def s_friends(T, d, u):
    """At the window, first the eyes."""
    burst = past('friends', .1)
    if T < burst:
        sh = Shot(425, -418, 4.3 + .25 * d, 1.7, aperture=7)
        bedroom(sh, T, lit=1)

        def out(q):
            q.rectangle(300, -560, 250, 290); q.clip()
            for i in range(13):
                k = ease((d - .15 - .07 * i) / .3)
                moth(q, 318 + 214 * hsh(i, 61), -540 + 250 * hsh(i, 62) + 4 * math.sin(T * 5 + i) + 20 * (1 - k), .52 + .3 * hsh(i, 63), .55 + .45 * abs(math.sin(T * 7 + i)), .3 * math.sin(i), k)
        sh.live(1.69, out, soft=0)
        sh.live(1.68, lambda q: (q.move_to(425, -560), q.line_to(425, -270), q.move_to(300, -415), q.line_to(550, -415), set_ink(q, 9), q.stroke_preserve(), q.set_source_rgb(.62, .52, .40), q.set_line_width(5), q.stroke()), soft=0)
        sh.vignette(.55)
        return sh
    return swarm(T, T - burst)


def swarm(T, e):
    sh = Shot(key(e, (0, 40), (5, 60)), key(e, (0, -240), (5, -262)), key(e, (0, 1.9), (5, 1.5)), 1.0, aperture=6)
    sw = .06 * math.sin(T * 4.4)
    bedroom(sh, T, swing=sw)
    bed(sh, T, face='shock' if e < 1.2 else 'panic', look=(.6, -.7), head_tilt=-.12, shut=0)
    light(sh, T, swing=sw)

    def all_(q):
        for i in range(30):
            k = ease((e - .03 * i) / .8)
            ox, oy = orbit(T, i, 1.0 + 2.6 * hsh(i, 66))
            moth(q, mixn(420, BULB[0] + ox, k), mixn(-420, BULB[1] + 20 + oy, k), .34 + .34 * hsh(i, 67), flutter(T, i), .5 * math.sin(T * 2 + i))
    sh.live(.97, all_, rim=(0, -4, LAMP, .8))
    sh.vignette(.55)
    return sh


@shot(at('title', -.15))
def s_title(T, d, u):
    sh = swarm(T, T - past('friends', .1))
    sh.wash((.03, .03, .07), .50)
    return sh


# ------------------------------------------------------------------ a café, a hundred years ago

SEPIA = (.86, .60, .34)


def cafe_wall(c):
    c.rectangle(-1300, -760, 2600, 770); c.set_source_rgb(.44, .27, .20); c.fill()
    c.rectangle(-1300, -250, 2600, 260); c.set_source_rgb(.30, .17, .13); c.fill()
    for i in range(20):
        box(c, -1290 + 130 * i, -236, 110, 210, (.34, .20, .15), 3)
    for x in (-720, -240, 240, 720):
        c.move_to(x - 80, -270); c.line_to(x - 80, -520); c.arc(x, -520, 80, math.pi, 0); c.line_to(x + 80, -270); c.close_path(); fill(c, (.96, .76, .46), 7)
        for k in (-27, 27): c.move_to(x + k, -270); c.line_to(x + k, -590)
        c.move_to(x - 80, -430); c.line_to(x + 80, -430); set_ink(c, 5); c.stroke()
    for x in (-480, 0, 480):
        c.arc(x, -470, 36, 0, math.tau); fill(c, (.55, .36, .22), 5); c.arc(x, -470, 26, 0, math.tau); fill(c, (.80, .62, .40), 3)


CAFE = Plate(-1300, -760, 1300, 10, 1.0, cafe_wall)


def cafe(sh, T, x=0.0, wall=2.0):
    c = sh.c
    c.set_source_rgb(.18, .10, .09); c.paint()
    sh.plate(CAFE, wall, x, 0, tint=(.24, .12, .08, .22))
    a = sh.at(0, 0, wall)[1]
    n = 9
    for i in range(-10, 11):  # a tiled floor
        for j in range(n):
            z0, z1 = wall * (1 - .09 * j), wall * (1 - .09 * (j + 1))
            if z1 <= .3 or (i + j) % 2: continue
            c.move_to(*sh.at(150 * i, 0, z0)); c.line_to(*sh.at(150 * i + 150, 0, z0)); c.line_to(*sh.at(150 * i + 150, 0, z1)); c.line_to(*sh.at(150 * i, 0, z1)); c.close_path(); c.set_source_rgb(.42, .27, .20); c.fill()
    for gx in (-480, 0, 480): sh.glow(x + gx, -430, wall, 330, (1, .72, .38), .34)
    dust(sh, T, a=.4)


def table(c, x, i=0):
    c.move_to(x, -96); c.line_to(x, -6); set_ink(c, 12); c.stroke_preserve(); c.set_source_rgb(.30, .19, .14); c.set_line_width(7); c.stroke()
    box(c, x - 34, -10, 68, 10, (.30, .19, .14), 2.8)
    c.save(); c.translate(x, -100); c.scale(1, .26); c.arc(0, 0, 78, 0, math.tau); c.restore(); fill(c, (.93, .88, .78), 3)


def hat(c, x, y, s=1.0, col=(.20, .17, .20)):
    c.save(); c.translate(x, y); c.scale(s, s); rounded(c, -20, -30, 40, 32, 9); fill(c, col, 2.6); rounded(c, -32, -4, 64, 9, 4); fill(c, col, 2.6); c.rectangle(-19, -11, 38, 7); c.set_source_rgb(.72, .24, .20); c.fill(); c.restore()


GUESTS = ((-400, 'p', 0, 7), (-128, 'ramesh', 5, 0), (150, 'p', 3, 9), (428, 'papa', 1, 8))


def guests(q, T, row, y=0, back=False):
    for n in row:
        x, who, a, b = GUESTS[n]
        f = 1
        if who == 'p':
            pigeon(q, x + 92 * -f, y, 1.12, f, blink=blink(T + n), head_bob=2 * math.sin(T * 2 + n)); hat(q, x - 92 * f + 6 * f, y - 172, .8, (.24, .22, .30))
        else:
            rat(q, x + 100 * -f, y, 1.08, f, who, t=T + n, blink=blink(T + n), hand_r_target=(52, -92), hand_l_target=(44, -84)); hat(q, x - 100 * f + 10 * f, y - 172, .85)
        table(q, x)


def order(c, x, y, i, a=1.0, s=1.0, T=0.0):
    """An order he is holding in his head."""
    c.save(); c.translate(x, y + 4 * math.sin(T * 2.4 + i)); c.scale(s, s)
    g = cairo.RadialGradient(0, 0, 4, 0, 0, 62); g.add_color_stop_rgba(0, 1, .80, .40, .55 * a); g.add_color_stop_rgba(1, 1, .7, .3, 0); c.set_source(g); c.arc(0, 0, 62, 0, math.tau); c.fill()
    c.arc(0, 0, 34, 0, math.tau); c.set_source_rgba(1, .90, .62, .96 * a); c.fill_preserve(); c.set_source_rgba(*INK, a); c.set_line_width(2.8); c.stroke()
    icon(c, i, .82, a); c.restore()


def waiter(c, x, T, s=1.42, face=1, y=0.0, tray=(), step=True, **k):
    if step: k.setdefault('walk_phase', T * 9)
    rat(c, x, y, s, face, WAITER, t=T, hand_r_target=(60, -100), **k)
    c.save(); c.translate(x, y); c.scale(face * s, s)
    c.move_to(2, -76); c.line_to(36, -76); c.line_to(42, -20); c.line_to(-6, -20); c.close_path(); fill(c, (.95, .94, .90), 2.4)
    c.move_to(10, -88); c.line_to(24, -96); c.line_to(24, -80); c.close_path(); fill(c, INK, 1.6); c.move_to(38, -88); c.line_to(24, -96); c.line_to(24, -80); c.close_path(); fill(c, INK, 1.6)
    c.save(); c.translate(64, -106); c.scale(1, .22); c.arc(0, 0, 36, 0, math.tau); c.restore(); fill(c, (.78, .80, .82), 2.4)
    for dx, i in tray:
        c.save(); c.translate(64 + dx, -122); icon(c, i, .62, 1, INK, (.96, .92, .82)); c.restore()
    c.restore()


@shot(at('cafe', -.15))
def s_cafe(T, d, u):
    sh = Shot(key(u, (0, -190), (1, 60)), -190, 1.55, 1.0, aperture=6)
    cafe(sh, T)
    sh.live(1.35, lambda q: guests(q, T, (0, 2)), tint=(.30, .16, .10, .22), mirror=.10, rim=(3, -4, (1, .80, .5), .7))
    sh.live(1.0, lambda q: waiter(q, mixn(-560, 120, u), T, tray=((-14, 0), (12, 5))), mirror=.12, rim=(3, -4, (1, .80, .5), .9))
    sh.live(.72, lambda q: (table(q, -180), hat(q, -150, -102, 1.0)), soft=6)
    sh.wash((.95, .70, .40), .07)
    sh.vignette(.5)
    return sh


ORDERS = [(n, k) for n in range(4) for k in (0, 1)]


def floor_(T, e, paid=None):
    """All the tables, and what each one asked for, held in the air."""
    sh = Shot(8, -190, 1.34 + .015 * e, 1.0, aperture=4)
    cafe(sh, T, wall=2.2)
    sh.live(1.12, lambda q: guests(q, T, (0, 1, 2, 3)), mirror=.10, rim=(3, -4, (1, .80, .5), .8))

    def heads(q):
        for j, (n, k) in enumerate(ORDERS):
            x, who, a, b = GUESTS[n]
            on = pop(e - .35 - .16 * j) if e > .35 + .16 * j else 0
            if paid is not None:
                w = paid + .16 * n
                out = ease((T - w) / .25)
                on *= 1 - out * .25
            else: out = 0
            if on > 0 and out < 1:
                order(q, x + 74 * k - 37, -262 - 22 * (k ^ (n % 2)), (a, b)[k], 1 - out, .92 * on, T)
            if 0 < out and T < w + .6 and k == 0:  # a wisp, like a candle
                v = (T - w) / .6
                q.move_to(x, -262); q.curve_to(x + 14 * math.sin(v * 9), -290 - 20 * v, x - 14, -310 - 20 * v, x + 6, -330 - 40 * v); q.set_source_rgba(.95, .88, .78, .5 * (1 - v)); q.set_line_width(5); q.stroke()
    sh.live(1.0, heads, soft=0)
    return sh


@shot(at('waiter', -.12))
def s_waiter(T, d, u):
    sh = floor_(T, d)
    sh.live(.92, lambda q: waiter(q, mixn(-330, 30, ease(u * 1.1)), T, 1.3, step=u < .9, tray=((-14, 0), (12, 5)), expr='smug', look_y=-.6), mirror=.12, rim=(3, -4, (1, .80, .5), .9))
    sh.wash((.95, .70, .40), .05)
    sh.vignette(.5)
    return sh


@shot(at('paid', -.12))
def s_paid(T, d, u):
    """A coin on the tray, and it is all gone."""
    drop = past('paid', -1.15)
    e = T - drop
    if e < 0:
        sh = Shot(110, -150, 2.7, 1.0, aperture=8)
        cafe(sh, T, x=-100)
        sh.live(1.1, lambda q: rat(q, 250, 0, 1.4, -1, 'papa', t=T, hand_r_target=(60, -100), hand_l_target=(30, -70), blink=blink(T)), rim=(3, -4, (1, .8, .5), .8))
        sh.live(1.0, lambda q: waiter(q, 6, T, 1.5, step=False, expr='smug', blink=blink(T + 1)), rim=(3, -4, (1, .80, .5), .9))
        y = mixn(-250, -168, clamp(1 + e / .35) ** 2)
        sh.live(.99, lambda q: [(q.save(), q.translate(102 + 9 * i, y - 8 * i), q.scale(1, .4 + .5 * abs(math.sin(T * 14 + i)) * (e < -.02)), q.arc(0, 0, 11, 0, math.tau), fill(q, GOLD, 2.4), q.restore()) for i in range(2)] if e > -.6 else None)
        sh.vignette(.5)
        return sh
    sh = floor_(T, 9 + e, drop)
    sh.live(.92, lambda q: waiter(q, 30, T, 1.3, step=False, expr='deadpan', head_tilt=.10 * math.sin(e * 3), look_x=math.sin(e * 3.4), look_y=-.4, blink=1 if .75 < e < .9 else 0), mirror=.12, rim=(3, -4, (1, .80, .5), .9))
    sh.wash((.20, .16, .24), .22 * ease(e / 1.2))
    sh.vignette(.5)
    return sh


# ------------------------------------------------------------------ twenty small jobs

STOPPED = {1, 3, 4, 6, 9, 10, 12, 15, 17, 18}


def lab(sh, T):
    c = sh.c
    c.set_source_rgb(.56, .62, .56); c.paint()
    a = sh.at(0, 0, 2.2)[1]
    c.rectangle(0, a - 190, W, 190); c.set_source_rgb(.44, .52, .48); c.fill()
    c.rectangle(0, a, W, H); c.set_source_rgb(.33, .26, .22); c.fill()
    sh.live(2.15, lambda q: (box(q, -520, -520, 240, 280, (.94, .90, .72), 8), box(q, 120, -500, 420, 250, (.20, .28, .28), 8), clock(q, -90, -470, 48, 10, 20)), soft=3)
    sh.glow(-400, -390, 2.1, 460, (1, .92, .70), .45)


@shot(at('jobs', -.15))
def s_jobs(T, d, u):
    """She lets him get nearly there, and then takes it away."""
    grid_at = at('jobs') + (F.off['jobs'] - at('jobs')) * .52
    if T >= grid_at:
        return grid(T, T - grid_at, 'fill')
    grab = grid_at - at('jobs') - 1.0
    e = d - grab
    n = min(6, int(d / (grab / 6.4)))
    sh = Shot(key(d, (0, 40), (4, 14)), -152, 2.15 + .05 * d, 1.0, aperture=6)
    lab(sh, T)
    take = ease(e / .5)
    him_x = -96

    def draw(q):
        rat(q, him_x, 0, 1.36, 1, 'pintu', t=T, expr='deadpan' if e < .2 else 'shock', hand_r_target=(66, -92 + 12 * abs(math.sin(d * 6)) * (e < 0)), hand_l_target=(54, -84), blink=blink(T) if e < 0 else 0, look_x=.8, mouth_open=.4 * ease((e - .3) / .2))
        rat(q, 196, 0, 1.45, -1, SHE, t=T, hand_r_target=(34 + 30 * hit(e, .1, .3), -70), hand_l_target=(26, -62), blink=blink(T + 1))
        q.save(); q.translate(196 - 1.45 * 24, -1.45 * 58); q.rotate(.12); box(q, -26, -34, 52, 66, (.55, .36, .22), 2.6); page(q, -21, -27, 42, 54, .8, 6, lw=1.6); q.restore()
        box(q, -46, -98, 176, 14, (.62, .43, .28), 3.2); box(q, -34, -84, 13, 84, (.46, .31, .21), 3); box(q, 104, -84, 13, 84, (.46, .31, .21), 3)
        q.save(); q.translate(46 + 260 * take, -98 - 26 * math.sin(math.pi * take))  # a tower of bricks
        for i in range(n): box(q, -23 + 3 * math.sin(i * 2.2), -21 * (i + 1), 46, 21, ((.86, .36, .26), (.96, .74, .30), (.26, .52, .56))[i % 3], 2.6)
        q.restore()
    sh.live(1.0, draw, mirror=.08, rim=(-3, 4, (1, .94, .74), .7))
    sh.vignette(.4)
    return sh


def grid(T, e, mode, m=0.0):
    """Twenty cards. The ring round each one is how far it got."""
    sh = Shot(0, 0, 1, 1); c = sh.c
    dark = 1 if mode != 'fill' else 0
    m = clamp(m)
    c.set_source_rgb(*mix((.36, .46, .44), (.07, .11, .17), dark * (1 if mode == 'later' else m))); c.paint()
    for i in range(20):
        x, y = W / 2 + 236 * (i % 5 - 2), H / 2 + 232 * (i // 5 - 1.5)
        stop = i in STOPPED
        k = pop(e - .03 * i) if mode == 'fill' else 1
        go = clamp((e - .4 - .05 * i) / 1.3) if mode == 'fill' else 1
        far = go * (.55 + .2 * hsh(i, 71)) if stop else go
        lit = m if stop else 0
        dim = m if not stop else 0
        if mode == 'later':  # the difference drains away
            lit, dim = (1 - .62 * m, 0) if stop else (.38 * m, 1 - m)
            lit = clamp(lit + .22 * math.sin(T * 4 + i * 2.3) * m)
        if lit > 0:
            g = cairo.RadialGradient(x, y, 20, x, y, 170); g.add_color_stop_rgba(0, 1, .74, .32, .60 * lit); g.add_color_stop_rgba(1, 1, .6, .2, 0); c.set_source(g); c.arc(x, y, 170, 0, math.tau); c.fill()
        c.save(); c.translate(x, y + (8 * math.sin(T * 6 + i) * lit if mode != 'fill' else 0)); c.rotate(.05 * math.sin(T * 7 + i) * lit); c.scale(k, k)
        c.arc(0, 0, 82, 0, math.tau); fill(c, mix(mix(PAPER, (.13, .18, .25), .92 * dim), (1, .92, .66), .5 * lit), 4)
        c.arc(0, 0, 68, 0, math.tau); c.set_source_rgba(*INK, .12); c.set_line_width(9); c.stroke()
        c.arc(0, 0, 68, -math.pi / 2, -math.pi / 2 + math.tau * far); c.set_source_rgba(*((.92, .45, .16) if stop else (.22, .58, .40)), 1 - .75 * dim); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
        icon(c, i * 7, 1.35, 1 - .75 * dim)
        c.restore()
        if go >= 1 and not stop:
            tick(c, x + 52, y - 52, 1.7, 1 - .7 * dim)
    sh.vignette(.35)
    return sh


@shot(at('far', -.1))
def s_far(T, d, u):
    return grid(T, d, 'far', ease((d - .5) / 1.4))


@shot(at('later', -.1))
def s_later(T, d, u):
    return grid(T, d, 'later', ease((d - .4) / 1.6))


@shot(at('pull', -.15))
def s_pull(T, d, u):
    """He walks away from it. It has hold of him."""
    turn = past('pull', -1.3)
    e = T - turn
    out = ease(d / 1.6)
    x = -40 - 190 * out + 262 * ease(e / 1.1)
    sh = Shot(key(e, (-2, -40), (1.2, 40)), -150, key(e, (-2, 2.0), (1.5, 2.35)), 1.0, aperture=7)
    lab(sh, T)
    done = ease((e - 1.25) / .3)
    tug = .5 + .5 * math.sin(T * 8)

    def puzzle(q):
        box(q, 130, -98, 200, 14, (.62, .43, .28), 3.2); box(q, 142, -84, 13, 84, (.46, .31, .21), 3); box(q, 300, -84, 13, 84, (.46, .31, .21), 3)
        q.save(); q.translate(230, -190)
        box(q, -74, -84, 148, 176, (.42, .28, .20), 3.4)
        q.save(); q.rectangle(-66, -76, 132, 160); q.clip(); q.set_source_rgb(.40, .66, .70); q.paint()
        q.arc(20, -10, 34, 0, math.tau); q.set_source_rgb(1, .76, .30); q.fill(); q.rectangle(-66, 36, 132, 60); q.set_source_rgb(.30, .50, .34); q.fill()
        for i in range(1, 3):
            q.move_to(-66 + 44 * i, -76); q.line_to(-66 + 44 * i, 84); q.move_to(-66, -76 + 53 * i); q.line_to(66, -76 + 53 * i)
        q.set_source_rgba(*INK, .55); q.set_line_width(2.4); q.stroke()
        if done < 1:
            q.rectangle(-66, -23, 44, 53); q.set_source_rgb(.12, .10, .12); q.fill()
        q.restore(); q.restore()
        if done < 1:
            px, py = (164 + 22, -190 + 3)
    sh.live(1.0, puzzle, mirror=.08, rim=(-3, 4, (1, .94, .74), .7))
    if done < 1: sh.glow(186, -187, 1, 90, (1, .72, .30), .55 + .25 * tug)

    def draw(q):
        if e < 1.2:  # the thread
            hx, hy = x + 26, -74
            q.move_to(hx, hy); q.curve_to(mixn(hx, 186, .4), hy + 30 * (1 - out) + 3 * math.sin(T * 40) * out, mixn(hx, 186, .7), -140, 186, -186); set_ink(q, 5.4); q.stroke_preserve(); q.set_source_rgb(1, .66, .24); q.set_line_width(2.8); q.stroke()
        f = -1 if e < 0 else 1
        rat(q, x, 0, 1.36, f, 'pintu', t=T, walk_phase=T * 9 if e < 1.1 else None, lean=.14 * out if e < 0 else .05, expr='deadpan' if e < 1.3 else 'smug', blink=blink(T), **(dict(hand_r_target=(66, -100), hand_l_target=(40, -70)) if e > .7 else {}))
        if .5 < e and done < 1:
            q.save(); q.translate(mixn(x + 1.36 * 66, 186, ease((e - 1.0) / .4)), mixn(-1.36 * 102, -186, ease((e - 1.0) / .4))); q.rectangle(-22, -26, 44, 53); fill(q, (.40, .66, .70), 2.6); q.restore()
    sh.live(.985, draw, mirror=.08, rim=(-3, 4, (1, .94, .74), .7))
    if done > 0: sh.glow(230, -190, 1, 240, (1, .95, .7), .7 * math.exp(-max(0, e - 1.5) * 3) * done)
    sh.vignette(.4)
    return sh


# ------------------------------------------------------------------ the light

@shot(at('lamp', -.15))
def s_lamp(T, d, u):
    """Inside his head, one bulb. The moth has no choice."""
    k = ease((d - .3) / .5)
    sh = Shot(0, 0, 1 + .02 * d, 1); c = sh.c
    g = cairo.RadialGradient(W * .53, H * .42, 60, W * .5, H * .5, 1000); g.add_color_stop_rgb(0, *mix((.09, .13, .23), (.24, .22, .27), k)); g.add_color_stop_rgb(1, .04, .06, .13); c.set_source(g); c.paint()
    dust(sh, T, a=.3)
    s = 6.0 + .06 * d
    bx, by = W * .455, H * .44

    def head(q):
        q.identity_matrix(); rat(q, W * .40, H * .44 + 134 * s, s, 1, HIM, t=T, blink=1, head_tilt=0)
    sh.live(1.0, head, tint=(.03, .05, .11, .93), rim=(7, -7, (.50, .66, 1), .55), soft=0)
    x, y = (bx - W / 2) / sh.size(1), (by - H / 2) / sh.size(1)
    c.save(); c.translate(bx, by)
    f = k * (1 - .5 * hit(d, .46, .03) - .4 * hit(d, .62, .03))
    for r, a in ((430, .55), (170, .8)):
        g = cairo.RadialGradient(0, 0, 4, 0, 0, r); g.add_color_stop_rgba(0, 1, .84, .50, a * f); g.add_color_stop_rgba(1, 1, .7, .3, 0); c.set_operator(cairo.OPERATOR_ADD); c.set_source(g); c.arc(0, 0, r, 0, math.tau); c.fill()
    c.set_operator(cairo.OPERATOR_OVER)
    bulb(c, 0, 0, f, 0, -300, 44)
    c.restore()
    e = d - 1.6
    ox, oy = orbit(T, 0, 1.75)
    q = ease(e / 1.6)
    moth(c, mixn(W + 160, bx + ox, q), mixn(H * .15, by + 10 + oy, q) - 60 * math.sin(math.pi * q), 1.55, flutter(T), .4 * math.sin(T * 3))
    sh.vignette(.55)
    return sh


@shot(at('only', -.15))
def s_only(T, d, u):
    """So he gets up and works. The clock runs. The pile does not."""
    e = T - past('isnt', -1.1)
    m = 2 * 60 + 40 + 150 * ease(d / (at('isnt') - at('only')))
    drop = ease(e / .28) if e > 0 else 0
    sh = Shot(key(u, (0, 20), (1, 6)), -178, 2.05 + .06 * d, 1.0, aperture=7, shake=6 * hit(e, .30, .08), t=T)
    bedroom(sh, T, x=40, h=int(m // 60), m=m % 60)
    light(sh, T, at_=(40, -330), swing=.02 * math.sin(T * 2), moths=3, r=.8)
    scr = math.sin(T * 17) * (e < -.2)

    def draw(q):
        rat(q, -58, 0, 1.36, 1, HIM, t=T, lean=.10 + .34 * drop, squash=.06 * drop, expr='panic' if e < -.4 else 'deadpan', blink=blink(T) if e < 0 else 1, head_tilt=.14 + .22 * drop, hand_r_target=(62 + 5 * scr, -96), hand_l_target=(52, -92))
        q.save(); q.translate(90, 0); desk(q, 0); q.restore()
        q.save(); q.translate(24, -152); q.transform(cairo.Matrix(1, 0, -.6, .32, 0, 0)); page(q, -26, -62, 84, 100, .45 + .1 * ease(d / 4)); q.restore()
        for i in range(9):
            q.save(); q.translate(150 + 3 * math.sin(i * 5), -154 - 9 * i); q.rotate(.05 * math.sin(i * 3)); box(q, -40, -9, 80, 9, mix(PAPER, (.80, .74, .60), hsh(i, 3)), 2); q.restore()
        if e < -.2:
            q.save(); q.translate(28 + 7 * scr, -140); q.rotate(.7); box(q, -4, -40, 8, 42, (.75, .22, .22), 2.2); q.restore()
    sh.live(1.0, draw, mirror=.08, rim=RIM)
    sh.vignette(.5)
    return sh


# ------------------------------------------------------------------ somewhere to land

PEOPLE = ((-250, 'ramesh', 2), (0, 'pintu', 5), (250, 'p', 9))


@shot(at('plan', -.15))
def s_plan(T, d, u):
    """Three people, three things not done, three moths. Then three small pages."""
    tell = at('plan') + (F.off['plan'] - at('plan')) * .52  # a piece of paper each
    write = past('plan', -1.5)
    sit = at('quiet') + (F.off['quiet'] - at('quiet')) * .38
    sh = Shot(key(T, (at('plan'), -14), (past('quiet'), 16)), -160, key(T, (at('plan'), 1.74), (past('quiet'), 1.84)), 1.0, aperture=6)
    lab(sh, T)
    sh.wash((.08, .14, .22), .38 - .20 * ease((T - sit) / 2))

    def draw(q):
        for i, (x, who, job) in enumerate(PEOPLE):
            p = ease((T - tell - .18 * i) / .5)
            w = clamp((T - write - .15 * i) / 1.1)
            l = ease((T - sit - .30 * i) / 1.0)
            calm = l >= 1
            hand = dict(hand_r_target=(58 + 5 * math.sin(T * 16) * (0 < w < 1), -88), hand_l_target=(46, -80))
            if who == 'p': pigeon(q, x - 62, 0, 1.16, 1, blink=blink(T + i) if not calm else .5, head_bob=2 * math.sin(T * (7 if not calm else 1.5)))
            else: rat(q, x - 66, 0, 1.14, 1, who, t=T + i, expr='panic' if l < .5 else 'smug', look_y=-.6 * (1 - p) + .4 * p, head_tilt=-.08 + .18 * p, blink=blink(T + i), **hand)
            box(q, x - 22, -78, 132, 12, (.62, .43, .28), 3); box(q, x - 12, -66, 11, 66, (.46, .31, .21), 2.8); box(q, x + 88, -66, 11, 66, (.46, .31, .21), 2.8)
            q.save(); q.translate(x + 82, -108); box(q, -24, -28, 48, 58, PAPER, 2.6); icon(q, job, .66); q.restore()  # the job, still waiting
            q.arc(x + 100, -138, 11, 0, math.tau); fill(q, (.90, .42, .20), 2.4)
            if p > 0:
                q.save(); q.translate(x + 16, -80 - 260 * (1 - p)); q.transform(cairo.Matrix(1, 0, -.5, .42 + .58 * (1 - p), 0, 0)); page(q, -26, -46, 58, 50, w, 1, lw=2.4); q.restore()
            ox, oy = orbit(T, i + 1, .55)
            mx, my = mixn(x - 18 + ox, x + 26, l), mixn(-262 + oy, -98, l) - 24 * math.sin(math.pi * l)
            moth(q, mx, my, .56 - .08 * l, flutter(T, i) if not calm else .75 + .2 * math.sin(T * 1.6 + i), .4 * math.sin(T * 3 + i) * (1 - l))
    sh.live(1.0, draw, mirror=.08, rim=(-3, 4, (1, .94, .74), .7))
    sh.vignette(.45)
    return sh


@shot(at('forget', -.15))
def s_forget(T, d, u):
    """Nose to nose with it. It is small, and it is not angry."""
    l = ease((d - .2) / 1.3)
    sh = Shot(key(u, (0, -100), (1, -88)), -262, 3.3 + .06 * d, 1.0, aperture=9)
    bedroom(sh, T, lit=.85)
    sh.glow(20, -420, 1.05, 300, LAMP, .5)
    bed(sh, T, face='deadpan', look=(.9, -.1), shut=0 if d < 3 else blink(T), head_tilt=.02)
    nx, ny = -150 + 1.22 * 76, -92 - 1.22 * 120
    ox, oy = orbit(T, 0, .7)
    tap = hit(T, past('forget', -.75), .06) + hit(T, past('forget', -.35), .06)
    sh.live(.985, lambda q: moth(q, mixn(60 + ox, nx + 2, l), mixn(-330 + oy, ny - 4, l) + 6 * tap, .60, flutter(T) if l < 1 else .72 + .22 * math.sin(T * 2.4), .10 * math.sin(T * 1.7)), rim=(0, -4, LAMP, .8))
    sh.vignette(.55)
    return sh


@shot(at('land', -.12))
def s_land(T, d, u):
    """He puts the newspaper down, and holds out a page."""
    p = ease((d - .9) / .7)
    sh = Shot(-20, -205, 2.15 + .05 * d, 1.0, aperture=7)
    bedroom(sh, T)
    light(sh, T, moths=1)

    def act(q):
        x, y = -150 + 1.22 * 60, -92 - 1.22 * mixn(60, 92, p)
        q.save(); q.translate(x + 26, y - 6); q.rotate(-.12); box(q, -40, -6, 82, 12, (.42, .28, .20), 2.6); q.transform(cairo.Matrix(1, 0, -.45, .42, 0, 0)); box(q, -34, -58, 78, 56, PAPER, 2.4); q.restore()
    bed(sh, T, face='deadpan', act=act, hand_r_target=(60, -mixn(60, 88, p)), hand_l_target=(48, -mixn(56, 82, p)), look=(.7, -.6), head_tilt=-.06)
    sh.vignette(.5)
    return sh


def note(T, wrote, l, lit=1.0):
    """The page, close. One line, a cup, a sun, and then the moth."""
    sh = Shot(0, 0, 1, 1); c = sh.c
    g = cairo.LinearGradient(0, 0, W, H); g.add_color_stop_rgb(0, *mix((.07, .10, .20), (.52, .33, .20), lit)); g.add_color_stop_rgb(1, *mix((.04, .06, .13), (.32, .19, .13), lit)); c.set_source(g); c.paint()
    for i in range(9):
        c.move_to(0, 60 + 130 * i); c.curve_to(W * .3, 40 + 130 * i, W * .6, 90 + 130 * i, W, 55 + 130 * i); c.set_source_rgba(0, 0, 0, .10); c.set_line_width(4); c.stroke()
    c.save(); c.translate(W / 2, H / 2 + 20); c.rotate(-.05); c.scale(1.02 + .01 * math.sin(T), 1.02)
    c.rectangle(-486, -296, 1000, 620); c.set_source_rgba(0, 0, 0, .28); c.fill()
    box(c, -500, -310, 1000, 620, mix((.42, .50, .66), PAPER, lit), 6)
    for i in range(6):
        c.move_to(-500, -190 + 90 * i); c.line_to(500, -190 + 90 * i)
    c.set_source_rgba(.35, .50, .65, .22); c.set_line_width(3); c.stroke()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    n = int(170 * clamp(wrote / .68)); pen = (-390, -20)
    for j in range(n):  # one line of handwriting
        v = j / 170; pen = (-390 + 600 * v + 9 * math.sin(j * 1.05), -20 - (20 + 16 * (hsh(j // 9, 77) > .7)) * max(0, math.sin(j * .92)) * (hsh(j // 13, 78) > .12) + 7 * math.sin(j * .92))
        c.line_to(*pen)
    c.set_source_rgb(.16, .24, .46); c.set_line_width(8); c.stroke()
    a, b = clamp((wrote - .68) / .16), clamp((wrote - .84) / .16)
    if a > 0:  # a sun coming up: tomorrow
        c.save(); c.translate(-330, 170)
        c.move_to(-70, 0); c.line_to(70, 0); c.new_sub_path(); c.arc(0, 0, 38, math.pi, math.pi * (1 + a))
        for i in range(int(5 * a) + (a > .1)): t = math.pi * (1.1 + .2 * i); c.move_to(56 * math.cos(t), 56 * math.sin(t)); c.line_to(76 * math.cos(t), 76 * math.sin(t))
        c.set_source_rgb(.90, .50, .14); c.set_line_width(8); c.stroke(); c.restore(); pen = (-330 + 40 * math.cos(math.pi * (1 + a)), 170 + 40 * math.sin(math.pi * (1 + a)))
    if b > 0:  # and tea
        c.save(); c.translate(-90, 150); c.scale(2.7, 2.7); icon(c, 0, 1, b, (.16, .24, .46))
        for i in (-6, 4): c.move_to(i, -16); c.curve_to(i - 5, -22, i + 5, -26, i, -32)
        c.set_source_rgba(.16, .24, .46, b); c.set_line_width(2.6); c.stroke(); c.restore(); pen = (-90 + 40 * b, 150 - 20 * b)
    if l is not None:
        f = l - 1
        k = ease(l)
        if l < 1.0:
            ox, oy = orbit(T, 0, 2.2)
            moth(c, mixn(500 + ox, 280, k), mixn(-520 + oy, 130, k) - 60 * math.sin(math.pi * k), 2.6 - .3 * k, flutter(T), .4 * math.sin(T * 3) * (1 - k))
        else:  # it settles, flattens, and is ink
            v = ease(f / 1.0)
            moth(c, 280, 130, 2.3, 1 if f > .4 else 1 - .5 * math.sin(f * 8) ** 2, -.12 * v, 1 - v)
            c.save(); c.translate(280, 130); c.rotate(-.12); c.scale(2.3, 2.3)
            for side in (-1, 1):
                c.save(); c.scale(side, 1)
                c.move_to(3, -8); c.line_to(16, -44); c.curve_to(34, -50, 56, -44, 62, -30); c.line_to(52, 6); c.curve_to(36, 10, 16, 8, 3, 2); c.move_to(3, 2); c.curve_to(18, 8, 34, 10, 44, 8); c.line_to(38, 34); c.curve_to(26, 42, 10, 34, 3, 14); c.move_to(2, -17); c.curve_to(6, -30, 12, -34, 17, -34); c.restore()
            c.new_sub_path(); c.save(); c.scale(.42, 1); c.arc(0, 2, 19, 0, math.tau); c.restore(); c.new_sub_path(); c.arc(0, -15, 7.5, 0, math.tau)
            c.set_source_rgba(.16, .24, .46, v); c.set_line_width(3.4); c.stroke(); c.restore()
    if 0 < wrote < 1:
        c.save(); c.translate(*pen); c.rotate(.65); c.scale(3.2, 3.2)
        c.move_to(0, 0); c.line_to(-4, -13); c.line_to(4, -13); c.close_path(); fill(c, (.95, .82, .62), 1.6); box(c, -4.5, -98, 9, 85, (.80, .24, .22), 1.8); c.restore()
    c.restore()
    if lit > 0:
        g = cairo.RadialGradient(W * .72, -60, 20, W * .72, -60, 1100); g.add_color_stop_rgba(0, 1, .84, .5, .55 * lit); g.add_color_stop_rgba(1, 1, .7, .3, 0); c.set_source(g); c.paint()
    sh.vignette(.45)
    return sh


@shot(at('line', -.12))
def s_line(T, d, u):
    return note(T, clamp((T - at('line') - .1) / (F.off['letter'] - at('line') - .5)), None)


@shot(past('letter', -1.4))
def s_ink(T, d, u):
    """It comes down. It was only ever a note."""
    return note(T, clamp((T - at('line') - .1) / (F.off['letter'] - at('line') - .5)), clamp(d / 1.35) + max(0, d - 1.35))


OFF = past('still', .15)


@shot(at('still', -.3))
def s_still(T, d, u):
    """The desk. Half a letter, one small note. Then the light."""
    lit = 1 - ease((T - OFF) / .10)
    sh = Shot(key(u, (0, 0), (1, 14)), -186, 3.5 + .10 * d, 1.0, aperture=8)
    bedroom(sh, T, lit=lit, x=-420, wall=1.8)
    if lit > 0: sh.glow(-60, -420, 1.1, 420, LAMP, .40 * lit)
    tint = (.05, .08, .20, .42 * (1 - lit))
    sh.live(1.0, lambda q: desk(q, 1), mirror=.05, tint=tint, rim=(-4, 4, LAMP, .8) if lit > .5 else MOON)

    def paper(q):
        q.save(); q.translate(38, -154); q.transform(cairo.Matrix(1, 0, -.5, .42, 0, 0)); page(q, -20, -56, 66, 54, 1, 1); q.translate(20, -20); q.scale(.30, .30)
        for side in (-1, 1):
            q.save(); q.scale(side, 1); q.move_to(3, -8); q.line_to(16, -44); q.curve_to(34, -50, 56, -44, 62, -30); q.line_to(52, 6); q.close_path(); q.restore()
        q.set_source_rgb(.16, .24, .46); q.set_line_width(5); q.stroke(); q.restore()
    sh.live(.99, paper, tint=tint)
    sh.vignette(.55)
    return sh


@shot(at('asleep', -.15))
def s_asleep(T, d, u):
    """Dark, moon, and a slow breath."""
    b = .5 - .5 * math.cos(d * math.tau / 3.4)
    sh = Shot(key(u, (0, -150), (1, 10)), key(u, (0, -190), (1, -225)), key(u, (0, 2.7), (1, 1.5)), 1.0, aperture=7)
    bedroom(sh, T, lit=0, h=2, m=26)
    light(sh, T, lit=0)
    bed(sh, T, lie=1, shut=1, lit=0, breath=b, face='deadpan', head_tilt=.02)
    sh.live(1.10, lambda q: (q.save(), q.translate(440, 0), desk(q, 1), q.restore()), tint=(.05, .08, .20, .45), rim=MOON)
    sh.vignette(.55)
    return sh


frame, vtt, VOICE = F.frame, F.vtt, F.voice
if __name__ == '__main__':
    import sys
    F.main(sys.argv)
