"""The wedding, in layers, seen through a real camera. Lens, focus and light are dials."""
import random

from cast import INK, L, WHITE, Node, add, egg, guest, limb, mag, mul, recip, tukka, m  # noqa: F401
from synrig import Rig

GUESTS = [  # kind, x, z, facing
    ('auntie', -7.2, 5.6, 1), ('sari', -1.6, 6.0, 1), ('boss', 1.5, 7.2, 1), ('suit', 4.4, 5.8, -1),
    ('kid', 7.4, 5.4, -1), ('uncle', 11.0, 6.2, -1),
]
rng = random.Random(8)
CROWD = [(x + rng.uniform(-.5, .5), rng.uniform(11, 15.5)) for x in [-15 + 1.75 * i for i in range(22)]]
SKINS = ['#7E4B30', '#A9683C', '#C98A5E', '#E3A877']
CLOTH = ['#B8476B', '#D98B2B', '#3F7F86', '#6A5AA0', '#C6512F', '#4F8A57', '#A33A4A']

class World:
    def __init__(self):
        R = self.R = Rig(bg='#5A2E55')
        d = lambda n, rest: R.dial(n, 'real', rest)
        self.cx, self.cy, self.cz, self.lens = d('cam_x', 0.), d('cam_y', 3.2), d('cam_z', -10.), d('cam_lens', 10.)
        self.focus, self.ap = d('focus_z', 0.), d('aperture', .22)
        self.dark, self.dark_far, self.warm, self.stare = d('dark', 0.), d('dark_far', 0.), d('warm', 0.), d('stare', 0.)
        self.lamps, self.fg = d('lamps', 1.), d('foreground', 1.)
        self.bx, self.beam = d('beam_x', 0.), d('beam', 0.)
        self.plant = R.dial('plant', 'angle', 0.)
        self.acts = [d(f'guest_{i}_act', 0.) for i in range(len(GUESTS))]
        self.gbeams = [d(f'guest_{i}_beam', 0.) for i in range(len(GUESTS))]
        self.cbeams = [d(f'crowd_beam_{i}', 0.) for i in range(4)]
        self.drop_x, self.drop_y, self.drop = d('drop_x', 0.), d('drop_y', 0.), d('drop', 0.)
        self.sway = R.dial('sway', 'angle', 0.)
        self.sf = self.size(self.focus)
        self.build()

    # ── the camera ──
    def size(self, z):
        """How big one unit looks at depth z."""
        return Node('scale', 'real', link=self.lens, scalar=recip(add(z, self.cz, -1.0)))

    def at(self, x, y, z):
        s = self.size(z)
        return (Node('scale', 'real', link=add(x, self.cx, -1.0), scalar=s), Node('scale', 'real', link=add(y, self.cy, -1.0), scalar=s))

    def plane(self, desc, z, disc=False):
        """A slice of depth that shares one lens blur. The blur grows with distance from the focus."""
        blur = Node('scale', 'real', link=mag(add(self.size(z), self.sf, -1.0)), scalar=self.ap)
        return self.R.group(desc, -z, blur=blur, blur_type=4 if disc else 1)

    def layer(self, desc, z, x=0., y=0., amount=1.0, flip=1.0):
        """Things standing at (x, y, z), each with its own parallax."""
        s = self.size(z)
        return self.R.group(desc, -z, self.at(x, y, z), scale=(mul(s, flip), s), amount=amount)

    # ── the place ──
    def build(self):
        R = self.R
        self.floor()
        with self.plane('far away', 19):
            with self.layer('haveli wall', 24):
                R.fill('wall', [(-60, -1), (60, -1), (60, 30), (-60, 30)], '#8C3F52', 0, smooth=False)
                for i in range(-7, 8):
                    x = i * 6.2 + 1
                    R.fill('arch', [(x - 2.1, 0), (x - 2.1, 5.2), (x - 1.5, 7.0), (x, 8.3), (x + 1.5, 7.0), (x + 2.1, 5.2), (x + 2.1, 0)], '#4B2452', .01, smooth=.5, corners=(0, 1, 3, 5, 6), ink=.12)
                    R.fill('window glow', [(x - 1.3, 0), (x - 1.3, 4.6), (x, 6.4), (x + 1.3, 4.6), (x + 1.3, 0)], '#F2A541', .02, smooth=.4, corners=(0, 1, 2, 3, 4))
                    R.line('column', [(x + 3.1, 0), (x + 3.1, 9.5)], '#A85060', .02, .8, smooth=False, ink=.1)
                R.line('cornice', [(-50, 10), (50, 10)], '#C46A66', .03, .9, smooth=False, ink=.1)
                for i in range(-26, 27):
                    R.dot('cornice bead', (i * 1.8, 9.4), .34, '#F2C14E', .04)
            with self.layer('drapes', 19):
                for i in range(-8, 9):
                    x = i * 4.4
                    R.fill('swag', [(x - 2.2, 11.5), (x + 2.2, 11.5), (x + 1.9, 9.6), (x, 8.5), (x - 1.9, 9.6)], ('#E4572E', '#F2B632')[i % 2], .01 * (i % 2), smooth=.6, corners=(0, 1), ink=.07)
                    R.line('tail', [(x + 2.2, 10.6), (x + 2.15, 8.6), (x + 2.3, 7.2)], '#D7345B', .03, .5, [.6, 1, 1.4], ink=.07)
            with self.layer('mandap', 16.5, x=2.5):
                R.line('platform', [(-4.6, .35), (4.6, .35)], '#C6512F', 0, .7, smooth=False, ink=.07)
                for sx in (-4, 4):
                    R.line('pillar', [(sx, .6), (sx, 6.2)], '#F4E3C3', .01, .5, smooth=False, ink=.07)
                    for k in range(9):
                        R.dot('marigold', (sx + .33 * (-1) ** k, 1 + .62 * k), .27, ('#F28C28', '#F7C948')[k % 2], .03, ink=.05)
                R.fill('canopy', [(-5, 6), (5, 6), (4.0, 7.6), (0, 9.0), (-4.0, 7.6)], '#D7345B', .02, smooth=.4, corners=(0, 1, 3), ink=.08)
                for k in range(17):
                    R.dot('marigold', (-4.4 + .55 * k, 5.75 - .5 * abs(m.sin(k * m.pi / 4))), .27, ('#F28C28', '#F7C948')[k % 2], .03, ink=.05)
        with self.plane('far lights and guests', 12, disc=True):
            self.strings(11, 9.4)
            self.crowd()
        with self.plane('near lights', 3.2, disc=True):
            self.strings(3.2, 7.3)
        with self.plane('guests', 6):
            for i, (kind, x, z, f) in enumerate(GUESTS):
                with self.layer(f'guest {i}: {kind}', z, x, flip=float(f)):
                    R.fill('shadow', egg(.1, .0, .85, .13), INK, -.5, alpha=.25)
                    guest(R, i, kind, self.acts[i])
        with self.plane('stage', 0):
            self.buffet()
            with self.layer('stage', 0):

                R.fill('shadow', [(add(self.shadow_x(), px), py) for px, py in egg(.1, .0, .75, .13)], INK, -.5, alpha=.28)
                self.D = tukka(R)
                with R.group('drop', .3, (self.drop_x, self.drop_y), amount=self.drop):
                    R.fill('gravy drop', [(0, .17), (.085, -.02), (0, -.11), (-.085, -.02)], '#8A3A12', 0, corners=(0,), ink=.025)
            with self.layer('potted palm', -.8, 8.3):
                with R.group('palm', .0, (0, 1.1), self.plant):
                    for k, (a, ln) in enumerate(((158, 2.5), (-160, 2.6), (178, 3.0), (138, 2.1), (-140, 2.2), (118, 1.6), (-120, 1.7), (168, 1.9), (-172, 2.0))):
                        r = m.radians(a)
                        tip = (m.sin(r) * ln * 1.05, -m.cos(r) * ln)
                        mid = (tip[0] * .42, tip[1] * .66 + .12)
                        R.line('leaf', [(0, 0), mid, tip], ('#3E8E5A', '#2F7550', '#57A66A')[k % 3], .001 * k, .52, [.25, 1, .05], ink=.045)
                        R.line('leaf rib', [(0, 0), mid, (tip[0] * .9, tip[1] * .93)], '#1F5A3C', .001 * k + .0008, .04)
                R.fill('pot', [(-.62, 1.2), (.62, 1.2), (.42, 0), (-.42, 0)], '#C6512F', .1, smooth=False, ink=.055)
                R.line('pot rim', [(-.62, 1.18), (.62, 1.18)], '#E0733F', .11, .26, ink=.055)
                R.line('pot band', [(-.50, .62), (0, .54), (.50, .62)], '#F7C948', .11, .1)
        self.light()
        self.front()

    def strings(self, z, y0):
        R = self.R
        with self.layer('string lights', z):
            for i in range(-14, 15):
                x, dip = i * 1.15, .55 * (1 - abs(m.sin(i * m.pi / 5)))
                if i < 14:
                    R.line('wire', [(x, y0 - dip), (x + 1.15, y0 - .55 * (1 - abs(m.sin((i + 1) * m.pi / 5))))], INK, 0, .035)
                R.dot('bulb', (x, y0 - dip - .16), .15, '#6B4A3A', .01)
                R.dot('bulb lit', (x, y0 - dip - .16), .17, '#FFE08A', .012, alpha=self.lamps)

    def shadow_x(self):
        return self.R.dials['t_x'] if 't_x' in self.R.dials else self.R.dial('t_x', 'real', 0.)

    def floor(self):
        R = self.R
        P = lambda x, z: self.at(x, 0., z)
        with R.group('floor', -23.9):
            R.fill('ground', [P(-60, 24), P(60, 24), P(60, -2.5), P(-60, -2.5)], '#A8483F', 0, smooth=False)
            for i in range(-9, 11):  # a chequered court, so the ground moves with the camera
                for j, (z0, z1) in enumerate(((-2.5, 1), (1, 5), (5, 9.5), (9.5, 15))):
                    if (i + j) % 2:
                        R.fill('tile', [P(i * 3, z0), P(i * 3 + 3, z0), P(i * 3 + 3, z1), P(i * 3, z1)], '#BC5A49', .01, smooth=False)
            R.fill('carpet', [P(-60, 1.9), P(60, 1.9), P(60, -1.6), P(-60, -1.6)], '#8E2440', .02, smooth=False)
            for z in (1.75, -1.45):
                R.fill('carpet edge', [P(-60, z), P(60, z), P(60, z - .2), P(-60, z - .2)], '#F2B632', .03, smooth=False)

    def crowd(self):
        R, r = self.R, random.Random(4)
        for z0, z1 in ((13.2, 20), (0, 13.2)):  # two planes of far guests
            zc = 14.4 if z1 == 20 else 12.0
            with self.layer('far guests', zc):
                for x, z in CROWD:
                    if not z0 <= z < z1:
                        continue
                    c, s, h = r.choice(CLOTH), r.choice(SKINS), r.uniform(.92, 1.12)
                    w = r.choice((.45, .8))
                    R.fill('body', [(x - .25, 2.7 * h), (x + .25, 2.7 * h), (x + .5, 1.8), (x + w, .1), (x - w, .1), (x - .5, 1.8)], c, 0, smooth=.6, corners=(3, 4), ink=.06)
                    R.fill('head', egg(x + .02, 3.55 * h, .52, .72, 8), s, .01, ink=.06)
                    kind = r.randrange(3)
                    if kind == 0:
                        R.fill('turban', egg(x - .04, 4.05 * h, .66, .42, 8), r.choice(CLOTH), .02, ink=.06)
                    else:
                        R.fill('hair', [(x - .56, 3.5 * h), (x - .3, 3.95 * h), (x + .45, 3.95 * h), (x + .2, 4.38 * h), (x - .45, 4.25 * h)], '#241D2A', .02, ink=.05)
                    for e in (.10, .36):
                        R.dot('eye', (x + e, 3.66 * h), .12, WHITE, .03, ink=.03)
                        R.dot('pupil', (x + e + .03, 3.60 * h), .05, INK, .04)

    def buffet(self):
        R = self.R
        with self.layer('buffet', .9, -7.6):
            R.fill('cloth', [(-3.4, 1.55), (1.75, 1.55), (1.95, 0), (-3.6, 0)], '#F4E3C3', 0, smooth=False, ink=.05)
            for k in range(8):
                x = -3.3 + .70 * k
                R.fill('frill', [(x, 1.55), (x + .70, 1.55), (x + .35, 1.12)], '#D7345B', .01, smooth=.5, corners=(0, 1), ink=.035)
            R.fill('pot', [(-.85, 2.5), (.75, 2.5), (.95, 2.0), (.55, 1.55), (-.65, 1.55), (-1.05, 2.0)], '#C98B2B', .02, smooth=.8, ink=.05)
            R.line('pot rim', [(-.92, 2.52), (.82, 2.52)], '#E8B23A', .03, .2, ink=.045)
            R.fill('gravy', egg(-.05, 2.62, .72, .10), '#8A3A12', .025, ink=.03)
            R.line('ladle', [(.30, 2.6), (.75, 3.5)], '#C9CED8', .024, .08, ink=.03)
            for k, (gx, gy) in enumerate(((1.0, 1.75), (1.25, 1.75), (1.5, 1.75), (1.12, 1.97), (1.38, 1.97), (1.25, 2.19))):
                R.dot('gulab jamun', (gx, gy), .16, '#8E3B1F', .03 + .001 * k, ink=.035)
            for k in range(4):
                R.dot('laddoo', (-2.9 + .42 * k, 1.80), .23, '#F2A541', .03, ink=.04)
            for k in range(3):
                R.dot('laddoo', (-2.69 + .42 * k, 2.14), .23, '#F2A541', .035, ink=.04)
            for k in (-.4, .1, .5):
                with R.group('steam', .05, (k, 2.9), self.sway, amount=.55):
                    R.line('steam', [(0, 0), (.14, .35), (-.08, .7), (.08, 1.1)], WHITE, 0, .09, [.2, 1, .8, .1])

    # ── the light ──
    def cone(self, x, z, amount, color=WHITE, width=1.5):
        """A theatre beam: drawn in the same space as what it falls on."""
        R = self.R
        s, base = self.size(z), self.at(x, 0., z)
        with R.group('beam', 1, base, scale=(s, s), amount=amount):
            R.fill('beam', [(-.6, 30), (1.4, 30), (width, .0), (width * .7, -.24), (0, -.34), (-width * .7, -.24), (-width, .0)], color, 0, smooth=.5, corners=(0, 1, 2, 6))

    def pool(self, x, z, amount, width):
        """The lit patch of floor under a beam."""
        s = self.size(z)
        with self.R.group('pool', .5, self.at(x, -.12, z), scale=(s, s), amount=amount):
            self.R.fill('pool', egg(0, 0, width * 1.02, .30, 12), WHITE, 0)

    def holes(self, color, far=True):
        """Every beam, as shapes of one colour: white cuts through night, black through haze."""
        for i, (kind, x, z, f) in enumerate(GUESTS):
            self.cone(x, z, self.gbeams[i], color, 1.5)
        for k in range(4):
            with self.R.group('far beams', .5, amount=self.cbeams[k]):
                for j, (x, z) in enumerate(CROWD):
                    if j % 4 == k:
                        self.cone(x, 12.0 if z < 13.2 else 14.4, 1.0, color, .95)
        self.cone(self.bx, 0., self.beam, color, 1.7)

    def light(self):
        R = self.R
        full = [(-12, -8), (12, -8), (12, 8), (-12, 8)]
        with R.group('night behind', -8.5, amount=mul(self.dark_far, .72), blend=6):
            R.fill('night', full, '#28307A', 0, smooth=False)
            for k, (x, z) in enumerate(CROWD):
                self.cone(x, 12.0 if z < 13.2 else 14.4, self.cbeams[k % 4], width=.95)
            for i, (kind, x, z, f) in enumerate(GUESTS):
                self.pool(x, z, self.gbeams[i], 1.5)
            self.pool(self.bx, 0., self.beam, 1.7)
        with R.group('night', 3, amount=mul(self.dark, .93), blend=6):
            R.fill('night', full, '#28307A', 0, smooth=False)
            self.holes(WHITE)
        with R.group('blue air', 3.1, amount=mul(self.dark, .62), blend=16):
            R.fill('air', full, '#101C5C', 0, smooth=False)
            self.holes('#000000')
        with R.group('haze', 3.2, amount=mul(self.dark, .10), blend=16):
            self.cone(self.bx, 0., self.beam, '#FFF3CF', 1.6)
            for i, (kind, x, z, f) in enumerate(GUESTS):
                self.cone(x, z, self.gbeams[i], '#CFE3FF', 1.45)
        # what he imagines: every eye in the dark
        r = random.Random(12)
        spots = [(x + f * .3, 4.05 if k != 'kid' else 2.6, z, .30) for k, x, z, f in GUESTS] + [(x + .23, 3.7 + r.uniform(-.5, .9), 12.0 if z < 13.2 else 14.4, r.uniform(.24, .34)) for x, z in CROWD]
        with R.group('eyes in the dark', 3.4, amount=self.stare):
            for x, y, z, e in spots:
                s, p = self.size(z), self.at(x, y, z)
                t = Node('range', 'real', min=-.13, max=.13, link=mul(add(self.bx, x, -1.0), .05))
                # they belong behind him and behind the palm
                gap = lambda q: Node('range', 'real', min=0.0, max=1.0, link=add(mul(mag(add(p[0], self.at(add(q, .35), 0., 0.)[0], -1.0)), 5.0), -9.4))
                show = Node('scale', 'real', link=gap(self.R.dials['t_x']), scalar=gap(8.3))
                with R.group('eyes', 0, p, scale=(s, s), amount=show):
                    for dx in (-e * .8, e * .8):
                        R.fill('eye', egg(dx, 0, e * .78, e * 1.15, 8), '#F4F1E4', 0)
                        R.dot('pupil', (add(dx, t), -.06), e * .33, INK, .01)
        with R.group('warm light', 3.6, amount=mul(self.warm, .55), blend=6):
            R.fill('amber', full, '#FFDDA6', 0, smooth=False)

    def shade(self):
        """Night, laid only on what is already drawn in this layer."""
        with self.R.group('night on it', 9, amount=mul(self.dark, .86), blend=13):
            self.R.fill('night', [(-4, -1), (4, -1), (4, 9), (-4, 9)], '#10174A', 0, smooth=False)

    def front(self):
        """Blurred things close to the lens. They are lit with everything else."""
        R = self.R
        with self.plane('close to the lens', -3.8):
            for x, z in ((-7.4, -4.6), (-1.0, -4.2), (4.2, -4.8), (11.4, -4.3)):
                with self.layer('garland', z, x, amount=self.fg):
                    for k in range(10):
                        R.dot('marigold', (.09 * m.sin(k * 1.7), 6.4 - .27 * k), .17, ('#F28C28', '#F7C948')[k % 2], .001 * k, ink=.03)
                    self.shade()
            for x, c in ((1.2, '#3F7F86'), (5.2, '#6A5AA0')):
                with self.layer('guest near the lens', -3.2, x, -.55, amount=self.fg):
                    R.fill('shoulders', [(-.9, 0), (-.95, 1.7), (-.4, 2.35), (.4, 2.35), (.95, 1.7), (.9, 0)], c, 0, smooth=.7, corners=(0, 5), ink=.05)
                    R.fill('back of head', egg(0, 2.85, .48, .60), '#1F1B24', .01, ink=.05)
                    self.shade()
