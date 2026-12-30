"""The soundtrack for spotlight.py. SFX=dir python3 spotlight_sound.py OUT.wav LANG"""
from sound import *
from spotlight import F, GUESS, SAW, SWITCH

at, past, END = F.at, F.past, F.end
m = Mix(F, sys.argv[2], tonic=116.5)
turn, share = past('glare', -1.35), past('off', .28)
on = past('foot', .62)

# the lane at night; it goes quiet inside his head, and it comes back
m.bed('crowd-chatter.m4a', m.line((0, .5), (at('light'), .5), (at('light', 1), .16), (at('seen'), .7), (at('tonight'), .35), (at('asks', .5), .10), (at('foot'), .05), (at('title'), .05), (at('above', 1), .6), (at('glare'), .5), (at('glare', .5), .12), (turn, .10), (turn + .4, .02), (at('shirt', 1), .02),
                                  (at('shirt', 5.4), .7), (at('wait'), .6), (at('wait', .4), .06), (at('yesterday'), .06), (at('yesterday', 1), .3), (at('yours', 1), .08), (share, .1), (share + 1, .7), (END, .5)), .016)
m.score('open', .0, on + .1, .050, fade=(.3, .25))
m.score('main', at('above', -.6), at('glare', .3), .046, fade=(1.0, .6))
m.score('main', at('shirt', -.2), at('yours', .2), .044, a=22, fade=(1.2, 1.5))
m.score('end', at('yours', .4), END, .060, fade=(1.4, 1.0))

# the accident
for t, g in ((.42, .10), (.85, .16), (1.25, .20)):
    m.put(wood(420, .12) + .6 * m.band(.12, 900, 5000) * np.exp(-age(.12) * 40), t, g)
m.fx('paper-tear.mp3', 1.26, .10, 0, .35, rate=.8); m.put(thump(70, .4), 2.2, .16); m.coo(2.55, .05, .1, 330)
for i in range(3): m.put(wood(300 + 20 * i, .08), 3.02 + .3 * i, .015)

# a light comes on: clank, and a hum that stays as long as it does
def lamp(t, g=1.0, pan=0.0, until=None):
    m.fx('trailer-hit-chains-wood.m4a', t, .16 * g, 0, 1.3, pan, fade=(.002, .9), rate=1.25); m.click(t, .10 * g, pan); m.put(thump(58, .6), t, .16 * g)
    if until:
        x = age(until - t); m.put((np.sin(2 * np.pi * 100 * x) + .5 * np.sin(2 * np.pi * 200 * x) + .3 * m.band(until - t, 1900, 5200)) * np.minimum(1, np.minimum(x / .2, (until - t - x) / .1)), t, .0055 * g)
lamp(at('light', .15), 1.0, 0, at('foot'))
m.steps(at('light', .3), at('seen'), .42, .034, (-.2, .1)); m.steps(at('asks'), at('asks', 1.6), .36, .034, (-.4, -.1))
for i in range(9): m.swish(at('seen', .3 + .42 * i), .22, 1800, 6000, .014, (-.6, .6)[i % 2])
for i in range(11): m.coo(at('tonight', .25 + .22 * i), .012 + .002 * i, -.8 + .16 * i, 280 + 14 * i)
m.coo(at('did', .1), .035, -.2, 330); m.coo(at('what', .0), .035, .3, 270)
lamp(on, 1.15, .2, at('title', 2.4))

# all of them
for i, t in enumerate(SWITCH): lamp(t, .42, -.6 + .13 * i)
m.fx('whoosh-thunder.m4a', at('glare', -.2), .09, 0, 1.6, fade=(.5, .8)); x = age(turn - at('glare')); m.put(np.sin(2 * np.pi * 2300 * x) * np.minimum(1, x / .8), at('glare'), .0042)
m.click(turn, .15); m.put(thump(50, .9, 1, 5), turn, .16)

# the shirt
door = at('shirt') + (past('shirt') - at('shirt')) * .62
m.swish(at('shirt', 1.0), .5, 500, 4000, .06); m.swish(at('shirt', 1.35), .3, 700, 5000, .05)
m.fx('low-impact-thunder-short.m4a', door, .10, 0, .7, fade=(.004, .5), rate=1.4); lamp(door + .3, .7)
q0, q1 = at('half') + (past('half') - at('half')) * .48, at('quarter') + .75
for n, i in enumerate(GUESS): m.put(pluck(m.hz(('S', 'G', 'm', 'P')[n % 4] + "'"), .5), q0 + .09 * n, .035, (-1) ** n * .4)
for n, i in enumerate([i for i in GUESS if i not in SAW]): m.put(wood(620 - 30 * n, .1), q1 + .10 * n, .06, (-1) ** n * .4)
a, b = at('wait') + 2.0, past('used')
for i, t in enumerate(np.arange(at('wait', .3), at('same'), .5)): m.put(wood((1500, 1250)[i % 2], .05), t, .018, .25)
x = age(b - at('wait')); m.put(np.sin(2 * np.pi * 100 * x) * np.linspace(1, .1, len(x)), at('wait'), .006)
m.swish(at('same', -.05), .25, 300, 3000, .07)

# yesterday, and the lamp
w = at('yesterday') + (past('yesterday') - at('yesterday')) * .52
for t in np.arange(w, at('neither', .1), .42): m.swish(t - .04, .14, 800, 6000, .035, .3); m.put(bell(1240, .25, 14), t, .016, .3)
m.coo(at('neither', 1.6), .03, .3, 260); m.coo(at('neither', 1.1), .03, -.2, 320)
m.fx('whoosh-paper.m4a', at('yours', .5), .10, 0, 1.6, fade=(.4, .7), rate=.7)
x = age(past('off', -.55) - at('yours', 1.6)); m.put((np.sin(2 * np.pi * 100 * x) + .5 * np.sin(2 * np.pi * 200 * x)) * np.minimum(1, x / .8), at('yours', 1.6), .009)
m.click(past('off', -.55), .26); m.put(thump(62, .5), past('off', -.55), .10)
for t in (.75, 1.1): m.put(wood(480, .1), share + t, .05, .2)
m.fx('paper-tear.mp3', share + 1.12, .06, 0, .3, .1, rate=.9)
for t in (2.2, 2.75, 3.1, 3.4): m.put(wood(380, .09), share + t, .035, .2)
m.coo(share + 1.9, .035, .2, 290); m.coo(share + 3.9, .035, -.2, 330)
m.finish(sys.argv[1], True)
