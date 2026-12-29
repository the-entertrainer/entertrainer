"""The soundtrack for bamboo.py. SFX=dir python3 bamboo_sound.py OUT.wav LANG"""
from sound import *
from bamboo import F

at, past, END = F.at, F.past, F.end
m = Mix(F, sys.argv[2], tonic=146.8)
rng = m.rng
under = lambda a, b: ((a - .4, None), (a, None))
m.bed('birds-outdoor-bed.m4a', m.line((0, 1), (at('year2', -.1), .9), (at('year2'), .15), (at('year3', -.1), .15), (at('year3'), .7), (at('laugh', 2.5), .6), (at('year4', -.1), .2), (at('year4'), 0), (at('up', 1.6), 0), (at('up', 3), 1), (at('title', 2.5), .8), (at('halftrue'), .1), (at('better', 1), 0), (at('speed'), .8), (at('silent', .5), .8), (at('silent', 1.8), .06), (at('back', .3), .3), (at('stem'), .7), (at('sun', 1.6), .6), (at('sun', 3), .08), (at('thicker'), .2), (at('alone'), .2), (at('stood'), .7), (at('patience'), .25), (at('today'), .8), (at('seed'), .6), (at('leaf', -.1), .3), (at('leaf'), 0), (at('begin', .5), .1), (at('begin', 2), .9), (END, 1)), .013)
m.bed('rain-stream-dripping-bed.m4a', m.line((at('year4', -.15), 0), (at('year4'), 1), (at('up', .6), .9), (at('up', 2.4), 0), (at('pays', 2.5), 0), (at('pays', 4), .25), (at('alone', .4), .5), (at('alone', 2), 0), (at('leaf', -.15), 0), (at('leaf'), 1), (at('begin'), .8), (at('begin', 1.8), 0)), .030)
m.score('open', 0, past('year4', -1.4), .046, fade=(.8, .4))
m.score('main', at('up', .15), at('silent', .2), .050, fade=(.4, 1.6))
m.score('end', at('stem', -.3), at('patience', .2), .046, fade=(1.6, 2.0))
m.score('end', at('leaf', .3), END, .058, a=24, fade=(2.0, 1.4))


def water(a, b, g=.05, pan=.1):
    n = round((b - a) * SR); t = np.arange(n) / SR; m.put(m.band(b - a, 900, 5200) * np.minimum(1, np.minimum(t / .15, (b - a - t) / .2)) * (.7 + .3 * np.sin(2 * np.pi * 7 * t)), a, g * .55, pan)
    for u in np.arange(a, b, .06): m.put(drop(rng.uniform(600, 1500)), u + rng.uniform(0, .05), g * rng.uniform(.2, .8), pan + rng.uniform(-.2, .2))


water(.05, at('year1', -.1), .07); water(at('year1', -.1), at('year2', -.1), .06); water(at('year3', -.1), at('laugh', -.1), .06); water(at('laugh'), at('year4', -.1), .02); water(at('year4'), at('year4', 1.2), .06)
for k in ('year1', 'year2', 'year3', 'year4'):  # a year goes
    m.swish(at(k, -.35), .4, 300, 2600, .07); m.put(bell(m.hz("S'"), 1.6, 2.2), at(k, -.08), .035)
x = age(at('year3') - at('year2')); m.put(m.band(len(x) / SR, 300, 900) * np.hanning(len(x)), at('year2', -.1), .035)
for i in range(6):  # the laughing, running out
    for p, hz in ((-.5, 300), (-.1, 210), (.2, 380), (.5, 330)): m.put(chirp(hz * rng.uniform(.95, 1.1), 260, .11), at('laugh', .02) + .19 * i + rng.uniform(0, .05), .030 * (1 - i / 7), p)
m.coo(at('laugh', 2.3), .025, .5, 240)
c = past('year4', -1.0)
m.fx('low-impact-thunder-short.m4a', at('year4', .1), .12, 0, 2.2, fade=(.05, 1))
for t, g in ((-.65, .05), (-.4, .07), (-.15, .10), (0, .20)): m.put(m.band(.14, 500, 4200) * np.exp(-age(.14) * 34) + .7 * wood(240, .14), c + t, g)
x = age(1.5); m.put(np.sin(2 * np.pi * np.cumsum(120 + 160 * x / 1.5 + 9 * np.sin(2 * np.pi * 13 * x)) / SR) * np.hanning(len(x)), c, .05)


def grow(a, b, lo, hi, g=.05):
    """A stem going up: it creaks, and every joint clicks."""
    n = round((b - a) * SR); x = np.arange(n) / n; f = lo * (hi / lo) ** x
    m.put(np.sin(2 * np.pi * np.cumsum(f * (1 + .03 * np.sin(2 * np.pi * 11 * x * (b - a)))) / SR) * np.sin(np.pi * x) ** .6, a, g * .5)
    for i in range(int((b - a) * 7)): u = i / ((b - a) * 7); m.put(wood(lo * 2 * (hi / lo) ** u, .08), a + (b - a) * u, g * .9, rng.uniform(-.3, .3))


L = past('up', 2.0) - at('up'); grow(at('up'), at('up') + L * .72, 130, 620, .07); m.fx('whoosh-thunder.m4a', at('up', L * .22), .10, 0, 3, fade=(1, 1.4)); m.fx('water-ocean-wave-whoosh.m4a', at('title', -.5), .10, 0, 4, fade=(.4, 2.0))
m.put(thump(60, .6), at('halftrue', -.1), .10); m.fx('paper-turn.m4a', at('halftrue', 0), .08)
h = at('halftrue') + (past('halftrue') - at('halftrue')) * .55
for i in range(9): m.put(m.band(.1, 1800, 6500) * np.hanning(round(.1 * SR)), h + .09 * i, .03, .3)
m.fx('paper-turns-several.m4a', at('better', .5), .12, 0, 1.3, rate=.8)
S0 = past('speed', .35) - at('speed'); grow(at('speed', .6), at('speed') + S0 - .8, 150, 260, .03); m.swish(at('speed', .3), .3, 300, 2200, .03)
m.fx('whoosh-paper.m4a', at('silent', .3), .10, 0, 2.2, fade=(.6, .8), rate=.6); x = age(at('back') - at('silent', 1)); m.put(m.band(len(x) / SR, 40, 160) * np.minimum(1, x / 1.0), at('silent', 1), .05)
be = (at('stem') - at('back')) * .60; m.fx('rewind-time-reverse.mp3', at('back', -.1), .13, 0, be + .1, fade=(.05, .3)); m.put(wood(300, .2), at('back', be), .08)
m.put(bell(m.hz("P''"), 3, 1.2), at('stem', .1), .035, .1); m.put(bell(m.hz("S''"), 3, 1.2), at('stem', .22), .03, -.1)


def beads(a, b, every, g=.018, up=0):
    """Sunlight going down a stem, one small note at a time."""
    N = ["S''", "P'", "G'", "R'", "S'", "D", "P", "G"]
    for i, t in enumerate(np.arange(a, b, every)): m.put(bell(m.hz(N[(i * (3 if up else 1)) % 8]), .9, 5), t, g, .5 * np.sin(i * 1.7)); m.put(drop(700), t, g * .5)


beads(at('sun', 1.4), at('under'), .30, .03); beads(at('under'), at('thicker'), .55); beads(at('thicker'), at('pays'), .40); beads(at('pays'), at('alone'), .27); beads(at('alone', .5), at('stood'), .17, .02, 1); beads(at('stood'), at('patience'), .5, .012)
x = age(at('patience') - at('under')); m.put(m.band(len(x) / SR, 40, 150) * np.minimum(1, np.minimum(x / 1, (len(x) / SR - x) / 1)), at('under'), .022)
for k in ('thicker', 'pays'): m.put(wood(260, .15), at(k, .5), .05); m.put(wood(320, .15), at(k, .8), .05)
grow(at('alone', .4), at('alone', 3.8), 110, 440, .05); m.put(thump(48, 1.6, 1, 2.4), at('alone', .4), .16)
for t in (.6, 1.4): m.steps(at('patience', t), at('patience', t + .3), .16, .02)
m.put(drop(1100, .2), at('sign', 2.05), .10); m.put(bell(m.hz("G''"), 1.4, 2.6), at('sign', 2.1), .02)
cu = at('today', -.12) + (past('today') - at('today')) * .46
m.flutter(at('today', .2), at('today', 1.05), .07, 17, 0, 200, 1500); m.put(wood(420, .12), at('today', 1.06), .08, .1); m.coo(at('today', 1.4), .03, .1, 420)
m.swish(cu - .1, .3, 300, 5000, .07); m.flutter(cu + .35, cu + 1.1, .06, 14, 0, 200, 1500); m.put(thump(95, .3), cu + 1.22, .16); m.put(chirp(620, -900, .16), cu + 1.25, .04)
dg = past('seed', -1.25); water(dg - .1, dg + .35, .10, -.1); m.put(bell(1300, .7, 7), dg + .8, .05); m.coo(dg + 1.0, .0, 0)
m.swish(at('leaf', .4), .5, 400, 2600, .04); x = age(at('begin', .8) - at('leaf', 1.2))
for t in np.arange(at('leaf', 1.2), at('begin', .8), .11): m.put(wood(rng.uniform(500, 900), .05), t + rng.uniform(0, .07), rng.uniform(.01, .03), .1)
m.steps(at('begin', .4), at('begin', 1.2), .13, .02, (.6, .2), 260)
water(at('keep', -.1), END - .2, .055); m.fx('water-ocean-wave-whoosh.m4a', at('keep', 1.5), .05, 0, 5, fade=(1.5, 2))
m.finish(sys.argv[1], True)
