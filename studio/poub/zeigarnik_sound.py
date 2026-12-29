"""The soundtrack for zeigarnik.py. SFX=dir python3 zeigarnik_sound.py OUT.wav LANG"""
from sound import *
from zeigarnik import F, GUESTS, OFF, STOPPED

at, past, END = F.at, F.past, F.end
m = Mix(F, sys.argv[2], tonic=123.5)
rng = m.rng


def night(env, g=.0035):
    """Crickets, and a room with nobody in it."""
    t = m.T; c = np.sin(2 * np.pi * 4300 * t) * np.clip(np.sin(2 * np.pi * 21 * t), 0, 1) * (np.sin(2 * np.pi * .9 * t) > .1)
    d = np.sin(2 * np.pi * 3900 * t + 1) * np.clip(np.sin(2 * np.pi * 17 * t), 0, 1) * (np.sin(2 * np.pi * .61 * t + 2) > .3)
    m.room[:] += np.stack([c + .4 * d, .4 * c + d], 1) * (env * g)[:, None]


H = lambda a, b, v=1: ((a - .1, 0), (a, v), (b - .1, v), (b, 0))
night(m.line((0, 1), (at('friends'), 1), (past('friends'), 1), (past('friends', .2), .1), (at('cafe', -.2), 0), *H(at('only', -.15), at('plan', -.15)), *H(at('forget', -.15), at('line', -.2)), (at('still', -.3), 0), (at('still', -.2), .8), (OFF + .2, 1.2), (END, 1.6)))
ticks = lambda a, b, g=.016, every=.5: [m.put(wood((1700, 1400)[i % 2], .045), t, g, -.3) for i, t in enumerate(np.arange(a, b, every))]
ticks(.2, at('shuts')); ticks(at('forget'), at('line')); ticks(at('still'), END, .012, 1.0)
m.bed('crowd-chatter.m4a', m.line((at('cafe', -.3), 0), (at('cafe', .1), 1), (past('paid', -1.2), 1), (past('paid', -.8), .06), (at('jobs', -.2), .04), (at('jobs'), 0)), .014)
m.score('open', 0, past('friends', .05), .046, fade=(1.2, .1))
m.score('main', at('title', -.1), at('isnt', -1.15), .044, fade=(.4, .5))
m.score('main', at('plan', -.2), at('forget'), .036, a=30, fade=(1.0, 2.0))
m.score('end', at('forget', .2), END, .056, fade=(2.5, 2.0))

# the moth and the bulb
def tink(t, g=1.0): m.put(bell(3100, .5, 8), t, .06 * g, .1); m.put(wood(900, .08), t, .06 * g)
m.flutter(.1, 1.0, .035, 24, .1); tink(.75, 1.4); m.flutter(1.2, at('ten', 1), .012, 24, .2)
for i in range(4): m.put(m.band(.25, 900, 1500) * np.hanning(round(.25 * SR)), 1.0 + .6 * i, .009 / (i + 1), .2)
for i in range(10): t = at('ten', -.12) + .12 + .11 * i; m.fx('paper-turn.m4a', t, .028, 0, .2, -.5 + .1 * i, rate=1.4); m.put(pluck(m.hz('SrGmPDNSRG'[i] + "'" * (1 + (i > 6))) , .5), t, .02)
g0 = (at('ten') + past('ten')) / 2 - .2
for i in range(10): m.swish(g0 + .16 * ((i * 7) % 10), .4, 400, 2600, .018, -.5 + .1 * i)
m.fx('paper-handling-long.m4a', at('awake', -.55), .10, 1.0, 2.2, fade=(.1, .3)); m.flutter(at('awake', .6), at('shuts', .3), .05, 17)
m.put(thump(70, .3), at('shuts', .25), .10); x = age(at('chases') - at('shuts', .6)); m.put(m.band(len(x) / SR, 60, 240), at('shuts', .6), .02); m.flutter(at('shuts', .6), at('chases'), .06, 15)
for i in range(5): m.swish(at('chases', .02) + .24 * i, .2, 500, 5000, .07, (-.2, .3)[i % 2])
m.flutter(at('chases', .4), at('chases', 1.8), .03, 26, .4); b = at('chases') + (past('chases') - at('chases')) * .60; m.flutter(b, b + .8, .04, 22, .1); m.put(thump(300, .12, .6, 40), b + .76, .05)
fr = past('friends', .1)
for i in range(13): m.flutter(at('friends', .05) + .07 * i, fr, .007, 14 + i, rng.uniform(0, .8))
for i in range(16): m.flutter(fr, at('cafe', -.3 + .02 * i), .012, 15 + i, rng.uniform(-.9, .9))
m.fx('whoosh-paper.m4a', fr - .1, .14, 0, 1.6, fade=(.1, .8))
for i in range(6): tink(fr + .7 + .55 * i + rng.uniform(0, .2), .5)

# the café
cup = lambda t, g=.03, pan=0.0: m.put(bell(rng.uniform(2300, 3300), .4, 11), t, g, pan)
for t in np.arange(at('cafe', .1), past('paid', -1.4), .7): cup(t + rng.uniform(0, .5), rng.uniform(.008, .02), rng.uniform(-.8, .8))
m.steps(at('cafe'), at('cafe', 4.4), .34, .03, (-.4, .4), 170); m.steps(at('waiter'), at('waiter', 3.8), .34, .028, (-.4, .1), 170)
for j in range(8): m.put(bell(m.hz('SGPDSGPD'[j] + "'" * (2 + j // 4)), .9, 4), at('waiter', -.12) + .35 + .16 * j, .022, -.6 + .17 * j)
drop_ = past('paid', -1.15)
for i in range(2): m.put(bell(4100 + 500 * i, .9, 6), drop_ - .02 + .09 * i, .07, .1)
for n in range(4): m.put(m.band(.4, 700, 3500) * np.exp(-age(.4) * 9), drop_ + .16 * n, .05, -.5 + .33 * n); m.put(pluck(m.hz('PGrS'[n]), .8), drop_ + .16 * n, .035, -.5 + .33 * n)

# twenty small jobs
grid = at('jobs') + (past('jobs') - at('jobs')) * .52; grab = grid - 1.0
for i in range(6): m.put(wood(480 + 40 * i, .1), at('jobs', -.15) + (grab - at('jobs', -.15)) / 6.4 * (i + 1), .09)
m.swish(grab, .4, 300, 2400, .09, .2); m.put(chirp(700, 900, .18), grab + .35, .03, -.3)
for i in range(20): m.put(wood(700 + 18 * i, .06), grid + .03 * i, .022, -.6 + .3 * (i % 5))
for i in range(20):
    t = grid + .4 + .05 * i + 1.3
    if i in STOPPED: m.put(wood(210, .1), t - .5, .04, -.6 + .3 * (i % 5))
    else: m.put(bell(1568, .4, 9), t, .02, -.6 + .3 * (i % 5))
for i, k in enumerate(sorted(STOPPED)): m.put(pluck(m.hz('SGmPD'[i % 5] + "'"), 1.2), at('far', .5) + .13 * i, .035, -.6 + .3 * (k % 5))
x = age(2.2); m.put(bell(m.hz("P'"), 2.2, 1.5) * (.6 + .4 * np.sin(2 * np.pi * 4 * x)), at('later', .4), .025)
m.steps(at('pull'), at('pull', 1.5), .34, .03, (0, -.4)); tu = past('pull', -1.3)
m.put(pluck(82, 1.2, .75), tu - .05, .14, -.2); m.steps(tu + .1, tu + 1.0, .16, .03, (-.4, .2)); m.put(wood(560, .14), tu + 1.4, .16, .3)
for i, n in enumerate(("S'", "G'", "P'", "S''")): m.put(bell(m.hz(n), 1.4, 2.6), tu + 1.45 + .06 * i, .03, .3)

# the light
m.click(at('lamp', .15), .20); x = age(at('only') - at('lamp', .3)); m.put((np.sin(2 * np.pi * 100 * x) + .5 * np.sin(2 * np.pi * 200 * x)) * np.minimum(1, x / .4), at('lamp', .3), .009); m.flutter(at('lamp', 1.6), at('only', -.2), .035, 18, .2)
for t in np.arange(at('lamp', 3.4), at('only', -.4), .9): tink(t, .5)
e = past('isnt', -1.1)
for i, t in enumerate(np.arange(at('only', .05), e - .25, .15)): m.put(m.band(.1, 2200, 7000) * np.hanning(round(.1 * SR)), t, .024)
ticks(at('only'), e, .02, .16); m.put(thump(80, .5), e + .28, .34); m.put(wood(200, .3), e + .28, .22); m.fx('paper-turns-several.m4a', e + .3, .05, 0, .8)

# somewhere to land
tell = at('plan') + (past('plan') - at('plan')) * .52
for i in range(3): m.flutter(at('plan'), at('quiet') + (past('quiet') - at('quiet')) * .38 + .3 * i + .9, .014, 18 + i, -.5 + .5 * i); m.fx('paper-turn.m4a', tell + .18 * i + .2, .06, 0, .4, -.5 + .5 * i)
for i in range(16): m.put(m.band(.09, 2200, 7000) * np.hanning(round(.09 * SR)), past('plan', -1.4) + .08 * i, .02, -.5 + .5 * (i % 3))
q = at('quiet') + (past('quiet') - at('quiet')) * .38
for i in range(3): m.put(bell(m.hz(('S', 'G', 'P')[i] + "'"), 1.8, 2), q + .3 * i + 1.0, .035, -.5 + .5 * i)
m.flutter(at('forget'), at('forget', 1.3), .035, 18, .3)
for t in (.75, .35): m.put(thump(330, .1, .5, 50), past('forget', -t), .05)
m.flutter(at('land'), at('line', -.2), .014, 18, .3); m.fx('paper-turn.m4a', at('land', .8), .07, 0, .5)
end = past('letter', -.5)
for t in np.arange(at('line', .1), end, .13): m.put(m.band(.12, 1600, 6200) * np.hanning(round(.12 * SR)), t + rng.uniform(0, .03), rng.uniform(.018, .04))
i0 = past('letter', -1.4); m.flutter(i0, i0 + 1.35, .05, 16, .4); m.put(thump(260, .16, .6, 28), i0 + 1.35, .09, .3); m.fx('paper-turn.m4a', i0 + 1.5, .05, 0, .5, .3, rate=.8); m.put(bell(m.hz("P'"), 2.6, 1.3), i0 + 1.7, .035, .3)
m.click(OFF, .28); m.put(thump(55, .4), OFF, .08)
for i in range(int((END - at('asleep')) / 3.4) + 1):  # he breathes
    for k, (lo, hi, g) in enumerate(((500, 1600, .016), (260, 900, .024))): m.put(m.band(1.5, lo, hi) * np.hanning(round(1.5 * SR)) ** 1.5, at('asleep', -.15) + 3.4 * i + 1.7 * k, g, -.2)
m.finish(sys.argv[1], True)
