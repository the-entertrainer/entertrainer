"""The cast and the street, ready to place in a shot: one call each, feet on the floor."""
from film import *  # stage.py puts the rigs on the path, so it comes first
from animals_part_rig_v6 import RAT_PROFILES, draw_animals_pigeon, draw_animals_rat, set_ink
from sunk_cost_world import (BAR, CITY, CLOUDS, CREAM, INK, SEG, SHOPS, STREET, box, cloud, far_bird, fly, ground, hsh, perch, rain, ripples, road, sky)

GOLD, WOOD, RED = (.95, .72, .30), (.30, .19, .13), (.62, .13, .15)
WARM, COOL = (1, .80, .48), (.60, .80, 1)


def pigeon(c, x, y=0.0, s=1.3, face=1, lean=0.0, squash=0.0, **k):
    c.save(); c.translate(x, y); c.rotate(lean * face); c.scale(1 + squash * .5, 1 - squash)
    draw_animals_pigeon(c, 0, 0, scale=s, facing=face, draw_shadow=False, **k)
    c.restore()


def rat(c, x, y=0.0, s=1.0, face=1, who='chintu', lean=0.0, squash=0.0, t=0.0, **k):
    c.save(); c.translate(x, y); c.rotate(lean * face); c.scale(1 + squash * .5, 1 - squash)
    draw_animals_rat(c, 0, 0, scale=s, facing=face, who=who, t=t, draw_shadow=False, **k)
    c.restore()


def walk(T, rate=9.0):
    return dict(walk_phase=T * rate)


def blink(t, every=2.7, phase=1.3):
    return clamp(math.exp(-((t % every - phase) / .06) ** 2))


def rounded(c, x, y, w, h, r):
    c.new_sub_path()
    for cx, cy, a in ((x + w - r, y + r, -.5), (x + w - r, y + h - r, 0), (x + r, y + h - r, .5), (x + r, y + r, 1)):
        c.arc(cx, cy, r, a * math.pi, (a + .5) * math.pi)
    c.close_path()


def fill(c, col, lw=2.6, a=1.0):
    c.set_source_rgba(*col, a)
    if lw:
        c.fill_preserve(); set_ink(c, lw); c.stroke()
    else:
        c.fill()


def street(sh, T, night=.8, dim=.34, wet=.18, haze=.22, x=0.0):
    """The lane at dusk or night, from the sky down to the kerb."""
    c = sh.c
    dark = lambda k: (*mix((.24, .19, .27), (.04, .07, .15), night), clamp(k))
    sky(sh, 0, night)
    ground(sh, T, night, 1)
    sh.plate(CITY, 9.0, x, -40, tint=dark(.62))
    sh.plate(STREET, 4.6, x, 0, tint=dark(.55))
    sh.wash(mix((.52, .38, .36), (.12, .18, .30), night), haze)
    sh.plate(SHOPS, 2.6, x, 0, tint=dark(dim), mirror=wet)
    for gx, gy, r, col, a in ((-420, -330, 300, (1, .66, .28), .5), (130, -300, 260, (1, .70, .34), .32), (860, -330, 330, (.20, .95, .55), .30)):
        sh.glow(x + gx, gy, 2.55, r, col, a * (.3 + .7 * night))


def dust(sh, T, n=26, a=.35, col=(1, .93, .75), seed=3):
    c = sh.c
    for i in range(n):
        x, y = W * ((hsh(i, seed) + T * .008 * (1 + hsh(i, seed + 1))) % 1), H * ((hsh(i, seed + 2) - T * .012 * (1 + hsh(i, seed + 3))) % 1)
        c.arc(x + 14 * math.sin(T * .7 + i), y, 1.2 + 2.6 * hsh(i, seed + 4), 0, math.tau)
        c.set_source_rgba(*col, a * (.3 + .7 * hsh(i, seed + 5))); c.fill()
