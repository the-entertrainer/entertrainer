"""The bus stop, the crow and everything that happens to him. `story(t, ...)` draws one moment; sunk_cost.py edits the film."""
from stage import *
import poub_architecture_kit as kit
import set_ep02_shot03_hitchhike as s03
import set_kharidabad_landfill_yard as yard
import set_ublock_main_gali_panorama as gali
from animals_part_rig_v6 import draw_animals_rat, set_ink

END = 31.0
T_TRUCK, T_LOOK, T_FLY, T_SNAP, T_TITLE = 16.3, 19.0, 22.6, 23.35, 27.2
POLE, LEG = -205, 8
CREAM, INK = (.93, .89, .78), (.07, .07, .09)
hsh = lambda i, k=1.0: (math.sin(i * 127.1 * k + k * 11.7) * 43758.5453) % 1

G = {}  # what the edit asks of this one picture


def minutes(t):
    if 'mins' in G:
        return G['mins']
    return int(key(t, (0, 7), (5.5, 12)) if t < 5.5 else 12 + 25 * clamp((t - 5.7) / 4.6) if t < 10.5 else min(41, 38 + (t - 10.5) * .5))


# ------------------------------------------------------------------ the place

def city(c):
    c.translate(0, -1500)
    for i in range(9):
        w, h = 330 + 120 * hsh(i), 1500 + 900 * hsh(i, 2)
        kit.draw_detailed_cyberhub_tower(c, i * 520 - 2400, 1500 - h, w, h, seed=i + 3, detail_level='mid')


def street(c):
    cols = ((.34, .27, .24), (.21, .33, .36), (.41, .34, .25), (.26, .29, .34))
    for i in range(9):
        w, h = 560, 1050 + 380 * hsh(i, 3)
        kit.draw_detailed_ublock_building(c, i * 575 - 2600, -h, w, h, base_col=cols[i % 4], seed=i + 1)


def shops(c):
    c.scale(1.5, 1.5)
    c.translate(-1480, -gali.CURB_Y)
    gali._draw_building_2_alley_transformer(c, 560.0, 1.0)
    gali._draw_building_3_sharma_chai_pg(c, 840.0, 1.0)
    gali._draw_building_4_ochre_kirana_neem(c, 1460.0, 1.0)
    gali._draw_building_7_medical_salmon(c, 2080.0, 1.0)


def box(c, x, y, w, h, col, lw=2.6):
    c.rectangle(x, y, w, h)
    c.set_source_rgb(*col)
    c.fill_preserve()
    set_ink(c, lw)
    c.stroke()


def stop(c):
    """The bus stop: a pole, a sign, and a roof that does not quite reach him."""
    box(c, POLE - 5, -420, 10, 420, (.30, .33, .36))
    box(c, POLE - 17, -9, 34, 9, (.20, .22, .25))
    box(c, POLE - 48, -470, 96, 74, (.80, .62, .16), 3.2)
    c.select_font_face('Bebas Neue', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(58)
    c.set_source_rgb(.09, .10, .12)
    c.move_to(POLE - 41, -412)
    c.show_text('BUS')
    box(c, 176, -330, 9, 330, (.22, .26, .29))
    box(c, 470, -330, 9, 330, (.22, .26, .29))
    c.rectangle(186, -318, 284, 250)
    c.set_source_rgba(.45, .60, .66, .16)
    c.fill()
    c.set_source_rgba(.8, .9, .95, .13)
    for x in (215, 300, 330):
        c.move_to(x, -318); c.line_to(x + 34, -318); c.line_to(x - 40, -68); c.line_to(x - 74, -68)
        c.close_path(); c.fill()
    c.move_to(140, -352); c.line_to(530, -338); c.line_to(530, -322); c.line_to(140, -334); c.close_path()
    c.set_source_rgb(.17, .33, .38); c.fill_preserve(); set_ink(c, 2.8); c.stroke()
    box(c, 205, -56, 250, 11, (.42, .30, .20))
    for x in (225, 425):
        box(c, x, -45, 9, 45, (.20, .22, .25))


CITY, STREET, SHOPS, STOP = Plate(-2600, -2600, 2500, 60, .34, city), Plate(-2700, -1700, 2700, 40, .5, street), \
    Plate(-1450, -1750, 1950, 30, .8, shops), Plate(-280, -490, 560, 12, 2.7, stop)

SEG = {'0': 'abcdef', '1': 'bc', '2': 'abged', '3': 'abgcd', '4': 'fgbc', '5': 'afgcd', '6': 'afgedc', '7': 'abc', '8': 'abcdefg', '9': 'abcdfg'}
BAR = {'a': (2, 0, 14, 3), 'g': (2, 14, 14, 3), 'd': (2, 28, 14, 3), 'f': (0, 2, 3, 12), 'b': (15, 2, 3, 12), 'e': (0, 17, 3, 12), 'c': (15, 17, 3, 12)}


def meter(c, t):
    """An auto meter on the pole, charging him for time."""
    x, y = POLE - 46, -262
    p = G.get('paper', (t * (1 if t < 5.5 or t > 10.5 else 2.2)) % 1.0)
    if t < T_FLY + .4 and p is not None:  # the next receipt coming out
        n = 34 * ease(p * 1.6)
        c.rectangle(x + 28, y + 70, 36, n); c.set_source_rgb(*CREAM); c.fill_preserve(); set_ink(c, 1.8); c.stroke()
    box(c, x, y, 92, 72, (.82, .64, .15), 3)
    box(c, x + 9, y + 10, 74, 42, (.06, .05, .06), 2)
    for k, ch in enumerate(f'{minutes(t):02d}'):
        for s in 'abcdefg':
            bx, by, w, h = BAR[s]
            c.set_source_rgba(1, .22, .12, (0 if G.get('off') else 1 if t < T_SNAP + .25 or t < T_SNAP + .6 and t * 14 % 2 < 1 else .10) if s in SEG[ch] else .10)
            c.rectangle(x + 22 + k * 28 + bx, y + 15 + by, w, h); c.fill()
    c.set_source_rgb(.10, .10, .12); c.rectangle(x + 24, y + 60, 44, 5); c.fill()


# ------------------------------------------------------------------ the chain of receipts

def ring(c, x, y, a, flat, wet=0.0):
    """One receipt bent into a link."""
    c.save(); c.translate(x, y); c.rotate(a)
    col = mix(CREAM, (.66, .64, .60), wet)
    c.save(); c.scale(15, 5 if flat else 9.5); c.arc(0, 0, 1, 0, math.tau); c.restore()
    c.set_line_width(9.5); c.set_source_rgb(*INK); c.stroke_preserve()
    c.set_line_width(6.2); c.set_source_rgb(*col); c.stroke()
    c.set_source_rgba(.25, .24, .28, .6); c.set_line_width(1)
    for k in (-6, -2, 2, 6):
        c.move_to(k, (5 if flat else 9.5) - 2); c.line_to(k, (5 if flat else 9.5) + 1.5); c.stroke()
    c.restore()


def chain_points(t, foot):
    """From the pole to his ankle. More minutes, more chain, a bigger heap."""
    n = 6 + int(clamp(minutes(t) / 41) * 44)
    pull = G.get('pull', key(t, (T_FLY, 0), (T_SNAP - .05, 1)))
    pts = []
    for i in range(n):
        u = i / (n - 1)
        x = POLE + 8 + (foot[0] - POLE - 8) * u
        heap = math.exp(-((u - .55) / .27) ** 2)
        layer = (i * 7 % 5) / 4
        y0 = -5 - heap * layer * min(46, n * .95)
        x0 = x + math.sin(i * 2.4) * 16 * heap
        if u < .16:
            y0 = -5 - 52 * (1 - u / .16) ** 1.6
        if u > .93:
            y0 = -7
        y1 = -57 + (foot[1] + 57) * u + math.sin(u * math.pi) * 22 * (1 - pull)
        pts.append((x0 + (x - x0) * pull, y0 + (y1 - y0) * pull, math.sin(i * 1.9) * .6 * (1 - pull) + math.atan2(foot[1] + 57, foot[0] - POLE) * pull))
    return pts


def chain(c, t, foot, near=False):
    pts = chain_points(min(t, T_SNAP), foot if t < T_SNAP else FOOT_SNAP)
    wet = G.get('wet', key(t, (T_TRUCK + .3, 0), (T_TRUCK + .8, 1)))
    lift = G.get('lift', 0)
    if lift:  # paper on the wind
        for i, (x, y, a) in enumerate(pts):
            u = max(0, lift * 1.7 - .7 * hsh(i, 6))
            ring(c, x + G.get('wind', 40) * u * u * (1 + hsh(i)) + 14 * math.sin(u * 7 + i), y - 190 * u ** 1.5 * (1 + hsh(i, 2)), a + u * 5 * (hsh(i, 3) - .5), i % 2, wet)
        return
    if t >= T_SNAP:  # it was only ever paper
        d = t - T_SNAP
        for i, (x, y, a) in enumerate(pts):
            vx, vy = (hsh(i) - .5) * 260, -120 - 200 * hsh(i, 2)
            yy = min(-4, y + vy * d + 430 * d * d)
            ring(c, x + vx * min(d, 1.1), yy, a + (hsh(i, 3) - .5) * 9 * min(d, 1), i % 2, wet)
        return
    for i, (x, y, a) in enumerate(pts):
        ring(c, x, y, a, i % 2, wet)


# ------------------------------------------------------------------ Pappu

def flight(t):
    d = t - T_FLY
    strain = key(d, (.1, 0), (.42, 26), (.72, 34))
    up = strain if t < T_SNAP else 34 + 270 * (t - T_SNAP) ** 1.45
    return LEG + 5 + 24 * clamp(d / .6) + 62 * max(0, t - T_SNAP) ** 1.15, -88 - up


FOOT_SNAP = (flight(T_SNAP)[0] - 6, flight(T_SNAP)[1] + 86)


def perch(c, t, x=0.0, face=1, look=0.0, hope=0.0, soak=0.0, crouch=0.0, blink=None, bored=.5, squash=0.0, scale=1.42, up=0.0, y=0.0):
    """The crow standing. look: down at the chain, up: at the sky."""
    b = max(math.exp(-((t % 2.7 - 1.3) / .06) ** 2), blink or 0)
    c.save(); c.translate(LEG + x + math.sin(t * 70) * 1.2 * soak, y)
    c.scale(1 + squash * .4 + crouch * .08, 1 - squash + math.sin(t * 2.6) * .008 + hope * .07 - crouch * .16 - soak * .05)
    s03.draw_pappu_kauwa(c, 0, -9 * scale / 1.42, scale=scale, facing=face, mode='perched', blink=clamp(b), pitch=.20 * look - .17 * up + .03 * bored * (1 - hope) - .06 * hope,
                         brow_ang=.24 + .10 * bored - .5 * hope - .28 * look - .30 * up, mouth_open=.42 * hope)
    c.restore()


def fly(c, x, y, phase, pitch=-.2, face=1, scale=1.42, mouth=0.0):
    s03.draw_pappu_kauwa(c, x, y, scale=scale, mode='flying', facing=face, wing_phase=phase, pitch=pitch, brow_ang=.05, mouth_open=mouth)


def pappu(c, t):
    k = 1.42
    if 'act' in G:
        G['act'](c)
        return
    if t >= T_FLY:
        x, y = flight(t)
        strain = t < T_SNAP
        s03.draw_pappu_kauwa(c, x, y, scale=k, mode='flying', wing_phase=(t - T_FLY) * (27 if strain else 19) + 1.2,
                             pitch=-.30 if strain else key(t, (T_SNAP, -.42), (T_SNAP + 2.5, -.16)), brow_ang=.45 if strain else .05,
                             mouth_open=.5 if strain else 0)
        return
    left = T_TRUCK - 1.7 < t < T_TRUCK + .1 or t < 1.9 or 3.4 < t < 4.7 or 6.2 < t < 7.2 or T_LOOK + .3 < t < T_LOOK + 2.05
    face = -1 if left else 1
    breath = math.sin(t * 2.6) * .008
    hope = key(t, (14.5, 0), (15.0, 1), (16.2, 1), (16.5, 0))
    soak = key(t, (T_TRUCK + .35, 0), (T_TRUCK + .6, 1), (T_LOOK + 1.5, .75), (T_LOOK + 2.2, 0))
    crouch = key(t, (T_FLY - .5, 0), (T_FLY - .12, 1), (T_FLY, .3))
    turn = min(abs(t - q) for q in (1.9, 3.4, 4.7, 6.2, 7.2, T_LOOK + .3, T_LOOK + 2.05, T_TRUCK - 1.7, T_TRUCK + .1))
    dip = math.exp(-(turn / .07) ** 2) * .10
    bored = .5 + .5 * math.sin(t * 1.1)
    shiver = math.sin(t * 70) * 1.3 * soak * (1 if t > 18 else .3)
    look = key(t, (T_LOOK + .3, 0), (T_LOOK + .9, 1), (T_LOOK + 2.0, 1), (T_LOOK + 2.5, 0))  # down at the chain
    up = key(t, (T_LOOK + 2.1, 0), (T_LOOK + 2.7, 1), (T_FLY - .5, 1), (T_FLY - .2, .4))  # then at the sky
    blink = max(math.exp(-((t % 2.7 - 1.3) / .06) ** 2), 1.0 if T_TRUCK + .35 < t < T_TRUCK + 1.5 else 0)
    c.save()
    c.translate(LEG + shiver, 0)
    c.scale(1 + dip * .4 + crouch * .08 + soak * .02, 1 - dip + breath + hope * .07 - crouch * .16 - soak * .06)
    s03.draw_pappu_kauwa(c, 0, -9, scale=k, facing=face, mode='perched', blink=clamp(blink), pitch=.03 * soak + .20 * look - .17 * up + .03 * bored * (1 - hope) - .06 * hope,
                         brow_ang=.24 + .10 * bored - .5 * hope + .1 * soak - .28 * look - .30 * up, mouth_open=.42 * hope)
    c.restore()
    if soak > 0 and t < T_FLY:
        c.set_source_rgba(.75, .88, .96, .85 * soak)
        for i in range(9):
            u = (t * (1.1 + .5 * hsh(i)) + hsh(i, 2)) % 1
            x = LEG - 48 + 100 * hsh(i, 3)
            c.arc(x, -150 + 40 * hsh(i, 4) + 125 * u * u, 2.6, 0, math.tau); c.fill()


# ------------------------------------------------------------------ passers-by

def chintu(c, t):
    """He gives it one look and walks."""
    x = G['rat']
    c.save(); c.translate(0, 0)
    draw_animals_rat(c, x, 0, scale=.92, facing=1, who='chintu', expr='smug', walk_phase=t * 11, lift=abs(math.sin(t * 11)) * 4, t=t, hand_r_target=(20, -118), draw_shadow=False)
    c.move_to(x + 20, -112); c.line_to(x + 14, -196); c.set_line_width(4); c.set_source_rgb(.24, .36, .20); c.stroke()
    c.move_to(x - 74, -176); c.curve_to(x - 40, -232, x + 50, -238, x + 104, -178); c.curve_to(x + 50, -196, x - 30, -194, x - 74, -176); c.close_path()
    c.set_source_rgb(.33, .52, .27); c.fill_preserve(); set_ink(c, 2.6); c.stroke()
    c.move_to(x - 66, -180); c.curve_to(x - 20, -212, x + 40, -214, x + 96, -182); set_ink(c, 1.5, .6); c.stroke()
    c.restore()


def snail(c, t):
    x = G['snail'] + math.sin(t * 5) * 5
    st = 1 + .08 * math.sin(t * 5)
    c.save(); c.translate(x, 0); c.scale(1.5 * st, 1.5)
    c.move_to(-34, 0); c.curve_to(-22, -12, 14, -10, 22, -22); c.curve_to(26, -32, 40, -30, 38, -18); c.curve_to(36, -4, 28, 0, 18, 0); c.close_path()
    c.set_source_rgb(.72, .62, .46); c.fill_preserve(); set_ink(c, 2); c.stroke()
    for dx in (30, 37):
        c.move_to(dx, -27); c.line_to(dx + 4, -43); set_ink(c, 2); c.stroke()
        c.arc(dx + 4, -44, 2.8, 0, math.tau); c.set_source_rgb(.05, .05, .06); c.fill()
    c.arc(-6, -22, 19, 0, math.tau); c.set_source_rgb(.56, .30, .20); c.fill_preserve(); set_ink(c, 2.3); c.stroke()
    c.move_to(-6, -22)
    for k in range(40):
        a, r = k * .32, k * .40
        c.line_to(-6 + r * math.cos(a), -22 + r * math.sin(a))
    set_ink(c, 1.7, .8); c.stroke()
    c.restore()


def truck_x(t):
    return -1900 + (t - 14.5) * 1010


def truck(c, t):
    c.translate(0, 26 + math.sin(t * 60) * 2)
    yard.draw_articulated_bobby_truck(c, truck_x(t), 0, scale=2.0, wheel_rot=t * 9, t=t)


def splash(c, t):
    u = (t - T_TRUCK - .12) / .95
    if not 0 < u < 1:
        return
    for i in range(70):
        a, v = -2.5 + 1.9 * hsh(i), 330 + 420 * hsh(i, 2)
        x, y = -130 + 300 * hsh(i, 3) + math.cos(a) * v * u, 20 + math.sin(a) * v * u + 560 * u * u
        c.arc(x, y, (4 + 11 * hsh(i, 4)) * (1 - .6 * u), 0, math.tau)
        c.set_source_rgba(.60, .72, .78, .8 * (1 - u)); c.fill()


# ------------------------------------------------------------------ weather and ground

def rain(sh, t, amount):
    if amount <= 0:
        return
    c = sh.c
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    drift = -sh.y * sh.size(1.0)
    for n, ln, lw, a, sp in ((150, 34, 1.3, .20, 1500), (70, 70, 2.2, .20, 2300), (16, 150, 6, .10, 3600)):
        c.set_source_rgba(.74, .84, .95, a * amount)
        c.set_line_width(lw)
        for i in range(n):
            x = hsh(i, lw) * (W + 300) - 60
            y = (hsh(i, lw + 1) * 1400 + t * sp * (.9 + .2 * hsh(i, 5)) + drift) % 1400 - 200
            c.move_to(x - y * .10, y); c.line_to(x - (y + ln) * .10, y + ln)
        c.stroke()


def ground(sh, t, night, wet):
    c = sh.c
    ys = lambda z, y=0: sh.at(0, y, z)[1]
    top, curb = ys(9), ys(.86)
    if top > H:
        return
    g = cairo.LinearGradient(0, top, 0, max(top + 1, curb))
    g.add_color_stop_rgb(0, *mix((.34, .33, .35), (.10, .13, .20), night))
    g.add_color_stop_rgb(1, *mix((.38, .37, .37), (.17, .20, .26), night))
    c.set_source(g); c.rectangle(0, top, W, H); c.fill()
    c.set_line_width(1.6); c.set_source_rgba(.03, .04, .07, .38)
    for z in (1.0, 1.2, 1.45, 1.8, 2.2):
        c.move_to(0, ys(z)); c.line_to(W, ys(z)); c.stroke()
    for i in range(-14, 15):
        a, b = sh.at(i * 120, 0, .86), sh.at(i * 120, 0, 2.55)
        c.move_to(*a); c.line_to(*b); c.stroke()


def road(sh, night):
    c = sh.c
    a, b = sh.at(0, 0, .86)[1], sh.at(0, 26, .86)[1]
    if a > H:
        return
    c.rectangle(-5, a, W + 10, b - a); c.set_source_rgb(*mix((.46, .44, .42), (.20, .23, .29), night)); c.fill_preserve(); c.set_source_rgba(.03, .04, .06, .9); c.set_line_width(3); c.stroke()
    g = cairo.LinearGradient(0, b, 0, H)
    g.add_color_stop_rgb(0, *mix((.18, .19, .22), (.06, .08, .13), night)); g.add_color_stop_rgb(1, .05, .06, .09)
    c.set_source(g); c.rectangle(0, b, W, H); c.fill()


def ripples(sh, t):
    c = sh.c
    for i in range(46):
        u = (t * 1.9 + hsh(i, 2)) % 1
        z = .9 + 1.5 * hsh(i + int(t * 1.9 + hsh(i, 2)), 3)
        x, y = sh.at(-520 + 1040 * hsh(i + int(t * 1.9 + hsh(i, 2)), 4), 0, z)
        if y > H + 20:
            continue
        r = 13 * u * sh.size(z)
        c.save(); c.translate(x, y); c.scale(r + .1, r * .24 + .1); c.arc(0, 0, 1, 0, math.tau); c.restore()
        c.set_source_rgba(.75, .86, .95, .34 * (1 - u)); c.set_line_width(1.6); c.stroke()


def sky(sh, up, night):
    c = sh.c
    low = mix((.44, .36, .38), (.10, .15, .27), night)
    hi = mix((.20, .24, .34), (.03, .05, .12), night)
    a, b, m = mix(hi, (.36, .56, .70), up), mix(low, (1.0, .74, .40), up), mix(mix(hi, low, .5), (.93, .72, .56), up)
    g = cairo.LinearGradient(0, 0, 0, H * .86)
    for p, col in ((0, a), (.55, m), (1, b)):
        g.add_color_stop_rgb(p, *col)
    c.set_source(g); c.paint()


def cloud(c, seed, w, col, dark):
    for pas, (dy, cc) in enumerate(((16, dark), (0, col))):
        for i in range(12):
            u = i / 11
            r = (46 + 66 * math.sin(u * math.pi) * (.7 + .5 * hsh(i, seed))) * w / 620
            c.arc((u - .5) * w, dy - r * .35 * hsh(i, seed + 1), r, 0, math.tau)
            c.set_source_rgb(*cc); c.fill()


CLOUDS = [Plate(-560, -250, 560, 230, .9, lambda c, i=i: cloud(c, i + 1.3, 720, (1.0, .87, .70), (.72, .55, .58))) for i in range(4)]


def far_bird(c, x, y, k, ph):
    f = math.sin(ph)
    c.move_to(x - 16 * k, y - 9 * k * f); c.curve_to(x - 8 * k, y - 7 * k * f, x - 3 * k, y - 2 * k, x, y); c.curve_to(x + 3 * k, y - 2 * k, x + 8 * k, y - 7 * k * f, x + 16 * k, y - 9 * k * f)
    c.set_source_rgba(.22, .16, .20, .8); c.set_line_width(2.6 * k); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()


# ------------------------------------------------------------------ the camera

def camera(t):
    if t < 5.5:
        return Shot(-98, key(t, (0, -212), (5.5, -198)), key(t, (0, 1.88), (5.5, 2.06)), 1.0, t=t, aperture=7)
    if t < 10.5:
        return Shot(key(t, (5.5, 20), (10.5, -30)), -205, 1.62, 1.0, t=t, aperture=5)
    if t < 14.5:
        return Shot(key(t, (10.5, -60), (14.5, -10)), -98, 2.75, 1.0, t=t, aperture=8)
    if t < T_LOOK:
        d = t - T_TRUCK
        return Shot(-40, -190, key(t, (14.5, 1.75), (19, 2.05)), 1.0, t=t, aperture=6, shake=5 * math.exp(-(d / .5) ** 2))
    if t < T_FLY + .25:
        return Shot(key(t, (T_LOOK, -66), (20.6, -66), (21.5, -14)), key(t, (T_LOOK, -92), (20.3, -92), (21.5, -132)), key(t, (T_LOOK, 3.1), (22.6, 2.75)), 1.0, t=t, aperture=9)
    x, y = flight(t)
    u = ease((t - T_FLY - .25) / 1.0)
    return Shot(-14 + (x + 10 + key(t, (T_SNAP, 0), (END, 30)) + 14) * u, -132 + (y + 42 + key(t, (T_TITLE - 1, 0), (T_TITLE + 1.2, -200)) + 9 * math.sin(t * 2.7) * ease((t - 26) / 1.5) + 132) * u,
                key(t, (T_FLY + .25, 2.75), (T_SNAP + .9, 1.55), (END, 1.25)), 1.0, t=t, aperture=6, shake=1.5 * (t < T_SNAP))


def sunshine(sh, t, a0):
    c, sun = sh.c, (W * .70, H * .70 - 60 * ease((t - 25) / 5))
    for r, a in ((760, .55), (300, .55), (90, 1)):
        g = cairo.RadialGradient(*sun, 0, *sun, r)
        g.add_color_stop_rgba(0, 1, .93, .72, a * a0); g.add_color_stop_rgba(.5, 1, .82, .50, a * a0 * .35); g.add_color_stop_rgba(1, 1, .75, .4, 0)
        c.set_source(g); c.arc(*sun, r, 0, math.tau); c.fill()


def flown(t):
    """How far he has travelled once he levels out. The air goes past him by this much."""
    return 640 * .5 * math.log1p(math.exp((t - 25.9) / .5))


def clouds(sh, t, up, high, behind):
    """First the layer he climbs through, then a sea of cloud streaming by below him, near rows faster than far ones."""
    if high < 700:
        return
    tint = (*mix((.17, .22, .34), (1, .80, .58), up), .62 * (1 - up) + .10)
    d = flown(t)
    layer = [((.55, .75, 1.25, 1.7, 2.6, 4.0)[i % 6], (hsh(i, 3) - .5) * 1700 - .35 * d, -1100 - 760 * hsh(i, 2), i, 1, tint) for i in range(18)]
    rise = 1 - ease((high - 1500) / 900)

    def stream(n, z, gap, y, tall, first, alpha=1.0, tone=None):
        span = n * gap
        for i in range(n):
            x = (i * gap + gap * .5 * hsh(first + i, 8) - d + span / 2) % span - span / 2
            layer.append((z, sh.x + x, sh.y + (y + 700 * rise - tall * hsh(first + i, 7)) / sh.size(z), first + i, alpha, tone or tint))
    pink = lambda k: (*mix((.17, .22, .34), (.98, .66, .52), up), .62 * (1 - up) + k)
    stream(9, 3.6, 620, 250, 60, 40, 1, pink(.42))
    stream(9, 2.5, 520, 330, 100, 60, 1, pink(.24))
    stream(9, 1.6, 420, 455, 120, 80, 1, pink(.10))
    stream(7, .62, 420, 720, 60, 100, 1)
    if up > .6:  # single puffs at his own height, so you can see him pass them
        a = ease((up - .6) / .4)
        stream(4, 5.2, 2300, 120, 170, 120, .55 * a, pink(.30))
        stream(3, 2.9, 1900, 150, 130, 140, .80 * a, pink(.12))
        stream(2, .80, 1700, 640, 60, 160, .8 * a)
    for z, x, y, i, al, tn in sorted(layer, key=lambda q: -q[0]):
        if (z > 1) == behind:
            sh.plate(CLOUDS[i % 4], z, x, y, tint=tn, alpha=al * key(high, (700, 0), (1000, .97)))


def rush(sh, t, a):
    """Thin streaks of air."""
    c = sh.c
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(9):
        z = .7 + 1.6 * hsh(i, 31)
        x = (hsh(i, 32) * 2600 - 1.7 * flown(t) * sh.size(z)) % 2600 - 500
        y = 420 + 520 * hsh(i, 33)
        n = 260 / z
        g = cairo.LinearGradient(x, 0, x + n, 0)
        g.add_color_stop_rgba(0, 1, .98, .92, 0); g.add_color_stop_rgba(.25, 1, .98, .92, .42 * a); g.add_color_stop_rgba(1, 1, .98, .92, 0)
        c.set_source(g); c.set_line_width(3.4 / z); c.move_to(x, y); c.line_to(x + n, y); c.stroke()


def story(t, cam=None, **asked):
    G.clear()
    G.update(asked)
    sh = cam or camera(t)
    clock = G.get('clock', t)
    c = sh.c
    high = -sh.y
    up = ease((high - 900) / 900)          # through the cloud, into the light
    night = G['night'] if 'night' in G else key(t, (3, .30), (5.5, .42), (10.5, .95), (END, 1))
    dark = lambda k: (*mix((.20, .19, .27), (.04, .07, .15), night), clamp(k * (.55 + .45 * night)))
    sky(sh, up, night)
    if high < 2300:
        ground(sh, t, night, 1)
        sh.plate(CITY, 9.0, 0, -40, tint=dark(.62))
        sh.plate(STREET, 4.6, 0, 0, tint=dark(.55))
        sh.wash(mix((.42, .36, .38), (.12, .18, .30), night), .26 * (1 - up))
        if G.get('dawn'):
            sh.wash((1, .62, .30), .20 * G['dawn'])
        sh.plate(SHOPS, 2.6, 0, 0, tint=dark(.34), mirror=.22)
        # shop lights that are only blobs from here
        for x, y, z, r, col, a in ((-420, -330, 2.55, 300, (1, .66, .28), .5), (130, -300, 2.55, 260, (1, .70, .34), .32), (860, -330, 2.55, 330, (.20, .95, .55), .42), (-900, -620, 4.5, 330, (1, .75, .4), .35), (1200, -700, 4.5, 300, (.5, .75, 1), .3)):
            sh.glow(x, y, z, r, col, a * (.35 + .65 * night))
            sh.glow(x, -y * .35, z, r * .8, col, a * .35 * night)
        if high < 700:
            if 'rat' in G:
                sh.live(1.32, lambda q: chintu(q, t), tint=dark(.22), mirror=.20, rim=(3, 3, (1, .72, .42), .5))
            if G.get('rain', 1) > .3:
                ripples(sh, clock)
        sh.plate(STOP, 1.06, 0, 0, tint=dark(.16), mirror=.18)
        lamp = 1.0 if (t * 7 % 11) > .5 else .7
        sh.glow(300, -330, 1.06, 330, (.62, .84, 1), .42 * lamp)
        sh.live(1.04, lambda q: meter(q, t), mirror=.12)
        sh.glow(POLE, -231, 1.04, 100, (1, .20, .10), .34 + .10 * math.sin(t * 6))
    if up > .02:  # the street falls away under the cloud
        c.push_group(); sky(sh, up, night); c.pop_group_to_source(); c.paint_with_alpha(ease((high - 1000) / 500))
        sunshine(sh, t, up * ease((high - 1000) / 500))
    clouds(sh, t, up, high, True)
    foot = (LEG - 6, -7) if t < T_FLY else (flight(t)[0] - 6, flight(t)[1] + 86)
    head = key(t, (14.6, 0), (15.9, 1), (16.25, 1), (16.4, 0))
    warm = up
    edge = mix(mix((.55, .80, 1), (1, .92, .70), head), (1, .72, .38), warm)
    foot = G.get('foot', foot)
    if 'behind' in G:
        G['behind'](sh)
    if G.get('dim'):
        sh.wash((.02, .03, .07), .72 * G['dim'])
    gold = G.get('gold', 0)
    if high < 1500 and G.get('chain', 1) > 0:
        if gold:
            sh.glow(-95, -30, 1.0, 330, (1, .72, .30), .60 * gold)
        sh.live(1.0, lambda q: chain(q, t, foot), mirror=.20 * G.get('chain', 1), alpha=G.get('chain', 1), tint=(1, .78, .38, .34 * gold) if gold else None, rim=(-3, 3, mix(edge, (1, .86, .5), gold), .3 + .6 * gold))
    side = (3.5 if head > .3 else -4) if warm < .5 else -4
    sh.live(1.0, lambda q: pappu(q, t), mirror=.22 if high < 700 else 0, rim=(side, 4 if warm < .5 else -3, edge, .95 + .4 * head))
    if head > 0:  # he hopes
        sh.glow(-420, -90, 1.0, 620, (1, .90, .66), .62 * head)
    if high < 1200:
        if 'snail' in G:
            sh.live(.90, lambda q: snail(q, t), mirror=.2, rim=(-3, 3, (.6, .85, 1), .6), soft=1.2)
        road(sh, night)
        if 'front' in G:
            G['front'](sh)
        if 14.5 <= t < T_LOOK:
            sh.live(.72, lambda q: truck(q, t), tint=dark(.18), soft=5)
            sh.live(.84, lambda q: splash(q, t), soft=1.0)
        # near things, out of focus: wires, a drip, leaves
        def near(q):
            for k, y in enumerate((-262, -248)):
                q.move_to(-500, y); q.curve_to(-160, y + 26 + 8 * k, 160, y + 26, 500, y - 6)
            q.set_source_rgba(.02, .03, .06, .9); q.set_line_width(3.4); q.stroke()
            for i in range(7):
                a = -.5 + .22 * i + .04 * math.sin(t * 1.7 + i)
                q.save(); q.translate(226, 6); q.rotate(a - .9); q.scale(1, .22); q.arc(62, 0, 58, 0, math.tau); q.restore()
                q.set_source_rgb(.03, .07, .08); q.fill()
        if high < 420 and G.get('near', not 19 <= t < 22.9):
            sh.live(.46, near, soft=13)
    rain(sh, clock, (1 - up) * G.get('rain', 1))
    clouds(sh, t, up, high, False)
    if up > .5:
        rush(sh, t, up)
    if high > 700:
        if up > .5:
            for i in range(5):
                far_bird(c, W * (.16 + .05 * i) - 26 * (t - 26), H * (.45 + .02 * ((i * 3) % 4)) - 6 * (t - 26), .8 + .25 * (i % 2), t * 9 + i)
    sh.wash((1, .68, .34), .05 * up, cairo.OPERATOR_ADD)
    sh.vignette(.55 - .33 * up)
    return sh
