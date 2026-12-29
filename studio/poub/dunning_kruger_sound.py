"""The soundtrack for dunning_kruger.py. SFX=dir python3 dunning_kruger_sound.py OUT.wav LANG"""
from sound import *
from dunning_kruger import F, ROLL

at, past, END = F.at, F.past, F.end
m = Mix(F, sys.argv[2], tonic=130.8)
rng = m.rng
m.bed('birds-outdoor-bed.m4a', m.line((0, .7), (at('advice', -.1), .7), (at('advice'), 1), (at('her', -.1), 1), (at('her'), .55), (past('marble', -1.2), .5), (past('marble', -.2), .08), (ROLL + 2.4, .08), (at('look'), .2), (at('tests'), .25), (at('good'), .2), (at('sees', 2), .05), (at('sinking'), .15), (at('eye'), .4), (END, 1)), .008)
m.score('open', 0, past('marble', -1.05), .048, fade=(.2, .08))
m.score('main', at('title', -.4), at('good'), .044, fade=(.6, 2.0))
m.score('end', at('lends', .3), past('sees', -.8), .036, fade=(1.0, .15))
m.score('end', at('sinking', .3), END, .056, a=8, fade=(1.6, 1.0))

nail = lambda t, g=1.0: (m.put(wood(260, .2) + .8 * wood(720, .2), t, .26 * g, .1), m.put(bell(1900, .35, 12), t, .035 * g, .1))
for i in range(12):
    t = (i + .80) / 2.6
    if t < at('expert', -.15): nail(t)
e0 = at('expert', -.1)
m.swish(e0 + .4, .5, 600, 4000, .03); m.put(bell(1500, 1.4, 3), e0 + 1.15, .06); m.put(bell(2250, 1.4, 3), e0 + 1.22, .04); m.put(thump(90, .3), e0 + 1.15, .10)
for t, g in ((3.1, .16),): m.put(wood(520, .16), at('shelf', -.1) + t, g); m.put(wood(700, .1), at('shelf', -.1) + t + .06, g * .5)
m.put(bell(2600, 1.2, 3.5), at('straight', .3), .035); m.put(bell(3470, 1.2, 3.5), at('straight', .55), .025, .2)


def jabber(a, b, hz=420, pan=-.3, g=.012):
    """Talking without words."""
    t = a
    while t < b:
        d = rng.uniform(.07, .16); m.put(chirp(hz * rng.uniform(.85, 1.25), hz * rng.uniform(-1.4, 1.8), d), t, g, pan); t += d + rng.choice([.02, .05, .16])


jabber(at('advice', .1), at('her', -.2)); jabber(at('her', .1), at('her', 3.3), 430)
for i in range(6): m.swish(at('advice', .2) + .35 * i, .16, 300, 1800, .02, -.3)
m.coo(at('advice', 1.9), .03, .4, 260)
# the marble. Nothing else at all.
m.swish(past('marble', -1.05), .35, 900, 5000, .03, .2); m.put(bell(2100, .5, 11), past('marble', -.25), .11, -.3); m.put(bell(2100, .3, 16), past('marble', -.05), .05, -.3)
x = age(1.8); sp = np.clip(x / 1.75, 0, 1) ** 1.2
roll = m.band(1.8, 180, 1500) * sp * (.6 + .4 * np.sin(2 * np.pi * np.cumsum(5 + 26 * sp) / SR)); m.put(np.stack([roll * np.linspace(1, .4, len(x)), roll * np.linspace(.4, 1, len(x))], 1), ROLL, .13)
for i, (t, g) in enumerate(((2.08, .22), (2.42, .15), (2.74, .10), (3.04, .06), (3.3, .035), (3.5, .02))): m.put(bell(1900 - 60 * i, .4, 12) + .7 * wood(500, .4), ROLL + t, g, .3)
x = age(max(.3, at('title') - ROLL - 3.4)); m.put(m.band(len(x) / SR, 200, 1100) * np.linspace(.6, .15, len(x)), ROLL + 3.4, .03, .1); m.put(wood(820, .08), at('title', .9), .06)

# the ruler
m.swish(at('look', -.1), .5, 400, 3000, .06); m.put(pluck(130.8, 1.6, .7), at('bent', .1), .14); m.put(pluck(131.8, 1.6, .7), at('bent', .1), .10)
check = past('cut', -1.75)
for i, t in enumerate(np.arange(at('cut', .1), check - .1, .196)): m.put(m.band(.17, (700, 1100)[i % 2], (3200, 4600)[i % 2]) * np.hanning(round(.17 * SR)), t, .055, .1)
m.put(wood(520, .16), check + .65, .12); m.put(wood(520, .16), at('matched', .25), .16)
for i, n in enumerate(("S'", "G'", "P'")): m.put(bell(m.hz(n) * 2, 1, 4), at('matched', .3 + .07 * i), .03)
m.swish(at('trap', -.1), .35, 300, 2000, .06, -.4); m.swish(at('trap', .8), .35, 300, 2000, .06, .4); m.swish(at('trap', 1.5), .7, 200, 1600, .06); m.put(wood(300, .2), at('trap', 3.7), .10)

# a hundred steps
m.bed('paper-handling-long.m4a', m.line((at('tests', -.2), 0), (at('tests', .2), 1), (at('twelve', -.2), 1), (at('twelve'), 0)), .010)
for t in np.arange(at('tests', .1), at('twelve', -.3), .13): m.put(m.band(.08, 2500, 7000) * np.hanning(round(.08 * SR)), t + rng.uniform(0, .05), .008, rng.uniform(-.6, .6))
m.fx('whoosh-paper.m4a', at('twelve', .3), .07, 0, 2.0, fade=(.5, .8), rate=.7)
f0 = at('sixtytwo', -.1)
m.swish(f0 + .25, .75, 500, 3500, .07); m.put(thump(75, .5), f0 + 1.0, .26); m.put(wood(240, .25), f0 + 1.0, .16); m.fx('water-ocean-wave-whoosh.m4a', f0 + 1.0, .0001, 0, .1)
for i in range(24): m.put(pluck(130.8 * 2 ** (i / 12), .3), f0 + 1.12 + .033 * i, .022, -.4 + .035 * i)
m.swish(at('best', .8), .8, 500, 3000, .05); m.put(wood(260, .2), at('best', 1.7), .12); m.steps(at('best', 2.3), at('best', 3.1), .16, .02)
for i in range(6): m.put(m.band(.32, 900, 5200) * np.hanning(round(.32 * SR)), at('taught', .15) + .4 * i, .03)
for i in range(9): m.put(wood(560 - 22 * i, .1), at('taught', 2.95) + .24 * i, .055, .2 - .05 * i)
m.steps(at('taught', 3.1), at('mountain', -.3), .32, .025, (-.2, 0), 190)
for t in (.1, .45, .8, 1.1, 1.4): m.put(m.band(.22, 1800, 6000) * np.hanning(round(.22 * SR)), at('mountain', t), .026)
for i in range(5): m.swish(past('mountain', -1.5) + .24 * i, .22, 300, 1800, .06, .4 - .2 * i)
jabber(at('argue', .1), at('inside', -.2), 230, -.4, .013); jabber(at('argue', .4), at('inside', -.2), 300, .4, .013)
for t in np.arange(at('argue', .2), at('inside', -.4), .57): m.put(pluck(90, .4, .7), t, .03)
b = past('inside', -2.3); x = age(1.4)
m.put(np.sin(2 * np.pi * np.cumsum(90 + 50 * x / 1.4) / SR) * np.hanning(len(x)) + .5 * wood(170, .3)[0], b, .07); m.fx('trailer-hit-chains-wood.m4a', b, .05, .1, 1.4, fade=(.3, .6), rate=.6)

# whose
m.swish(at('whose', -.05), .5, 500, 3000, .03); m.put(bell(1750, 1.6, 2.4), at('whose', .9), .03)
m.swish(at('lends', .1), .5, 300, 1800, .03); m.put(wood(430, .14), at('lends', 1.1), .05)
m.put(wood(600, .18), at('sees', .55), .15); m.put(thump(55, .9, .8, 4), past('sees', -.70), .18)
m.put(bell(1500, .5, 9), at('sinking', .75), .03, -.1); m.steps(at('sinking', .9), at('sinking', 1.8), .3, .03, (.4, .1), 120)
p = past('eye')
m.put(bell(2100, .5, 11), p + .35, .10, -.2); x = age(2.6); v = np.exp(-x * 1.35); r = m.band(2.6, 180, 1300) * v * (.6 + .4 * np.sin(2 * np.pi * np.cumsum(3 + 22 * v) / SR)); m.put(r, p + .45, .10)
m.put(bell(1046, 2.4, 1.6), p + 3.0, .03); m.put(bell(1568, 2.4, 1.6), p + 3.05, .02)
m.finish(sys.argv[1], True)
