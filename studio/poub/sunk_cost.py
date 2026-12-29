"""The Sunk Cost Fallacy. The edit: every cut and gesture is timed to the narration. python3 sunk_cost.py SECOND OUT.png"""
from sunk_cost_world import *
from sunk_cost_world import G
from animals_part_rig_v6 import draw_animals_pigeon

END = 150.5
RED, GOLD, WOOD = (.42, .08, .10), (.95, .72, .30), (.30, .19, .13)

# (film time, take, from, to): the phrases of the narration as recorded, in each language
VOICE = {
    'hi': (
           (0.7, 'A', 24.92, 26.01), (2.2, 'A', 26.59, 27.08), (3.1, 'A', 27.49, 28.6), (5.1, 'A', 29.42, 30.66), (6.9, 'A', 31.23, 33.23), (9.3, 'A', 34.34, 34.88),
           (10.65, 'A', 35.95, 36.44), (11.75, 'A', 37.35, 37.75), (12.9, 'A', 38.44, 41.89), (17.4, 'A', 42.91, 44.79), (19.9, 'A', 45.62, 46.71), (21.6, 'A', 47.31, 49.11),
           (27.75, 'A', 50.0, 50.55), (28.75, 'A', 51.1, 51.85), (31.0, 'A', 52.76, 53.95), (32.9, 'A', 54.78, 56.95), (35.5, 'A', 57.43, 58.04), (36.9, 'A', 59.07, 60.13),
           (38.7, 'A', 60.8, 61.24), (43.1, 'A', 62.13, 64.3), (47.6, 'B', 27.39, 28.63), (49.2, 'B', 29.56, 31.79), (52.2, 'B', 32.68, 33.78), (53.9, 'B', 34.67, 35.87),
           (55.6, 'B', 36.38, 37.7), (57.6, 'B', 39.15, 39.96), (58.7, 'B', 40.86, 43.72), (62.2, 'B', 44.64, 45.99), (63.9, 'B', 46.53, 47.84), (65.8, 'B', 48.77, 52.49),
           (70.2, 'B', 53.86, 55.29), (72.1, 'B', 56.4, 57.71), (74.0, 'B', 58.47, 59.22), (75.2, 'B', 59.78, 60.11), (76.9, 'B', 61.36, 62.74), (78.8, 'B', 63.91, 66.31),
           (82.5, 'B', 67.39, 70.44), (86.1, 'B', 71.44, 74.55), (89.7, 'B', 75.36, 78.6), (93.9, 'C', 28.07, 34.64), (101.0, 'C', 35.28, 37.18), (103.6, 'C', 38.03, 39.24),
           (105.3, 'C', 39.83, 43.32), (109.3, 'C', 43.71, 46.8), (113.1, 'C', 47.59, 50.44), (116.3, 'C', 51.04, 53.36), (119.1, 'C', 53.97, 56.14), (122.6, 'C', 56.91, 58.55),
           (124.8, 'C', 59.24, 61.27), (127.3, 'C', 61.89, 63.21), (129.1, 'C', 63.79, 64.46), (131.9, 'C', 65.23, 67.27), (134.4, 'C', 67.76, 68.82), (135.9, 'C', 69.47, 72.95),
           (140.4, 'C', 73.47, 75.84), (143.6, 'C', 76.34, 78.62),
    ),
    'en': (
           (0.7, 'A', 6.61, 8.06), (2.35, 'A', 8.76, 9.51), (3.45, 'A', 10.43, 11.37), (5.1, 'A', 12.43, 13.71), (6.9, 'A', 14.47, 15.85), (9.3, 'A', 16.59, 17.26),
           (10.65, 'A', 17.81, 18.24), (11.75, 'A', 19.12, 19.41), (12.9, 'A', 20.40, 22.57), (17.4, 'A', 23.58, 25.79), (19.9, 'A', 27.06, 28.18), (21.6, 'A', 29.24, 30.71),
           (27.75, 'A', 32.38, 32.69), (28.75, 'A', 33.36, 34.13), (31.0, 'A', 35.34, 36.11), (32.9, 'A', 36.97, 38.29), (35.5, 'A', 39.44, 40.29), (36.9, 'A', 41.62, 42.27),
           (38.7, 'A', 43.73, 44.13), (43.1, 'A', 45.07, 46.93),
           (47.6, 'B', 6.77, 8.38), (49.35, 'B', 9.06, 11.17), (52.2, 'B', 12.46, 13.25), (53.9, 'B', 13.68, 14.88), (55.6, 'B', 15.57, 17.30), (57.6, 'B', 18.75, 19.72),
           (58.75, 'B', 20.04, 22.11), (62.2, 'B', 22.99, 24.40), (63.9, 'B', 25.22, 26.76), (65.8, 'B', 27.97, 31.28), (70.2, 'B', 32.25, 33.69), (72.05, 'B', 34.74, 36.81), (74.3, 'B', 37.61, 38.17), (75.2, 'B', 38.89, 39.23),
           (76.9, 'B', 40.36, 41.79), (78.8, 'B', 42.91, 45.53), (82.5, 'B', 46.54, 48.71), (86.1, 'B', 49.43, 52.87), (89.7, 'B', 53.74, 55.85),
           (93.9, 'C', 8.06, 11.94), (98.1, 'C', 12.65, 13.70), (100.0, 'C', 14.09, 14.94), (101.0, 'C', 15.84, 17.56), (103.6, 'C', 18.21, 19.60), (105.3, 'C', 20.09, 23.61), (109.3, 'C', 24.10, 27.08),
           (113.1, 'C', 28.05, 30.28), (116.3, 'C', 30.81, 32.38), (119.1, 'C', 32.94, 35.18), (122.6, 'C', 35.76, 37.64), (124.8, 'C', 38.37, 40.01), (127.3, 'C', 40.43, 41.83), (129.1, 'C', 42.49, 42.95),
           (131.7, 'C', 43.46, 46.16), (134.5, 'C', 46.84, 48.02), (135.9, 'C', 48.73, 51.94), (140.4, 'C', 52.69, 54.73), (143.6, 'C', 55.62, 57.78)),
}

# (from, to, English, Hindi): the captions, kept out of the picture
SUBS = (
    (0.7, 1.95, 'This crow wants to go home.', 'इस कौए को घर जाना है।'),
    (2.2, 4.5, 'And the bus… should be here any minute.', 'और बस… आती ही होगी।'),
    (5.1, 6.7, 'But waiting isn’t free.', 'पर इंतज़ार मुफ़्त नहीं होता।'),
    (6.9, 9.1, 'Every minute prints a receipt.', 'यहाँ हर मिनट की एक रसीद कटती है।'),
    (9.3, 10.4, 'Ten minutes.', 'दस मिनट।'),
    (10.6, 11.45, 'Twenty.', 'बीस।'),
    (11.7, 12.5, 'Thirty.', 'तीस।'),
    (12.9, 16.7, 'If he leaves now, all that waiting is wasted.', 'अब चला गया, तो इतना सारा इंतज़ार बेकार हो जाएगा।'),
    (17.4, 19.6, 'By now, even a snail has overtaken him.', 'इतनी देर में तो घोंघा भी आगे निकल गया।'),
    (19.9, 21.2, 'But he has one argument.', 'पर उसकी एक ही दलील है।'),
    (21.6, 23.8, '“I’ve already waited forty minutes.”', '“चालीस मिनट तो रुक ही चुका हूँ।”'),
    (27.75, 28.55, 'That…', 'ये…'),
    (28.75, 30.0, 'was not the bus.', 'बस नहीं थी।'),
    (31.0, 32.5, 'Then he looks down.', 'तब वो नीचे देखता है।'),
    (32.9, 35.3, 'The chain that’s been holding him…', 'जिस ज़ंजीर ने उसे रोक रखा है,'),
    (35.5, 36.5, 'is made of paper.', 'वो काग़ज़ की है।'),
    (36.9, 38.4, 'And he has…', 'और उसके पास…'),
    (38.7, 40.0, 'wings.', 'पंख हैं।'),
    (43.1, 46.2, 'This is called the sunk cost fallacy.', 'इसे कहते हैं, संक कॉस्ट फ़ैलेसी।'),
    (47.6, 49.0, 'Now, let’s go back a little.', 'अब ज़रा पीछे चलते हैं।'),
    (49.2, 51.8, 'To the exact moment he had to decide.', 'ठीक उस पल पर, जब फ़ैसला होना था।'),
    (52.2, 53.6, 'He has two futures.', 'उसके सामने दो रास्ते हैं।'),
    (53.9, 55.4, 'In one, he stays.', 'एक में वो रुकता है।'),
    (55.6, 57.2, 'In the other, he flies away.', 'दूसरे में वो उड़ जाता है।'),
    (57.6, 58.55, 'Now look closely.', 'अब ध्यान से देखिए।'),
    (58.7, 61.9, 'Those forty-one minutes are lying in both.', 'इकतालीस मिनट की रसीदें, दोनों तरफ़ पड़ी हैं।'),
    (62.2, 63.75, 'If he stays, they’re gone.', 'वो रुके, तो भी गईं।'),
    (63.9, 65.5, 'If he leaves, they’re gone.', 'वो उड़े, तो भी गईं।'),
    (65.8, 69.8, 'If it’s the same on both sides, how can it decide anything?', 'जो चीज़ दोनों तरफ़ बराबर है, वो फ़ैसला कैसे कर सकती है?'),
    (70.2, 71.9, 'So take it away from both.', 'तो उसे दोनों तरफ़ से हटा दीजिए।'),
    (72.1, 73.7, 'Now only what’s ahead is left.', 'अब सिर्फ़ आगे का सवाल बचता है।'),
    (74.0, 75.05, 'More waiting…', 'और इंतज़ार…'),
    (75.2, 76.4, 'or home.', 'या घर।'),
    (76.9, 78.5, 'So why does the mind get stuck?', 'तो फिर दिमाग़ फँसता क्यों है?'),
    (78.8, 81.8, 'Because losing hurts more than gaining feels good.', 'क्योंकि खोना, पाने से ज़्यादा चुभता है।'),
    (82.5, 85.9, 'Leaving means admitting those minutes are lost.', 'चले जाने का मतलब है, मान लेना कि वो मिनट डूब गए।'),
    (86.1, 89.4, 'So, to dodge that sting, we hand over one more minute.', 'उस चुभन से बचने के लिए, हम एक मिनट और दे देते हैं।'),
    (89.7, 93.2, 'And the chain grows one link longer.', 'और ज़ंजीर, एक कड़ी और लंबी हो जाती है।'),
    (93.9, 97.3, 'In a 1985 study, people bought season tickets to the theatre.', 'उन्नीस सौ पचासी की एक स्टडी में, थिएटर के सीज़न टिकट'),
    (97.4, 100.8, 'Some paid full price. Some got a discount.', 'कुछ लोगों को पूरे दाम पर मिले, और कुछ को छूट पर।'),
    (101.0, 103.2, 'Who got which was pure chance.', 'किसे क्या मिला, ये बस इत्तेफ़ाक़ था।'),
    (103.6, 105.1, 'The plays were the same for everyone.', 'नाटक सबके लिए वही थे।'),
    (105.3, 109.1, 'Yet in the first months, the full-price buyers came more often.', 'फिर भी शुरू के महीनों में, पूरा दाम देने वाले ज़्यादा बार आए।'),
    (109.3, 112.8, 'As if they’d come for their money’s worth, not for the play.', 'जैसे नाटक देखने नहीं, पैसा वसूल करने आए हों।'),
    (113.1, 116.0, 'It’s the same chain in the film you aren’t enjoying.', 'यही ज़ंजीर उस फ़िल्म में है, जो अच्छी नहीं लग रही।'),
    (116.3, 118.8, 'In the course you no longer want.', 'उस कोर्स में, जो अब करना ही नहीं है।'),
    (119.1, 121.9, 'In the relationship that ended long ago.', 'उस रिश्ते में, जो कब का ख़त्म हो चुका है।'),
    (122.6, 124.5, 'So ask yourself just one question.', 'तो ख़ुद से बस एक सवाल पूछिए।'),
    (124.8, 127.1, 'If I had only just arrived here,', 'अगर मैं अभी-अभी यहाँ पहुँचा होता,'),
    (127.3, 128.9, 'without losing a single minute,', 'एक भी मिनट गँवाए बिना,'),
    (129.1, 130.6, 'would I wait?', 'तो क्या मैं रुकता?'),
    (131.9, 134.2, 'If the answer is yes, then by all means wait.', 'अगर जवाब हाँ है, तो बेशक रुकिए।'),
    (134.4, 135.7, 'Waiting isn’t the mistake.', 'रुकना ग़लती नहीं है।'),
    (135.9, 139.8, 'Waiting only because you’ve already waited is.', 'सिर्फ़ इसलिए रुकना ग़लती है, कि आप पहले से रुके हुए हैं।'),
    (140.4, 143.1, 'The minute that’s gone belongs to no one now.', 'जो मिनट चला गया, वो अब किसी का नहीं।'),
    (143.6, 147.0, 'But the next minute… is still yours.', 'पर अगला मिनट… अब भी आपका है।'),
)


def bounce(u):
    return 0 if u <= 0 else 1 - math.exp(-5 * u) * math.cos(11 * u)


def pop(u):
    return clamp(bounce(u * 1.6), .02, 1.3)


# ------------------------------------------------------------------ the story, shot by shot

def s_open(T):
    face = -1 if T < 1.75 or 2.6 < T < 3.7 else 1
    turn = min(abs(T - q) for q in (1.75, 2.6, 3.7))
    pose = dict(face=face, squash=math.exp(-(turn / .07) ** 2) * .1, up=.35 * key(T, (2.7, 0), (3.0, 1), (3.5, 0)))
    return story(T, Shot(-98, key(T, (0, -222), (5, -200)), key(T, (0, 1.72), (5, 2.02)), 1.0, aperture=7), mins=1 + int(T / 2.4), night=.35, act=lambda c: perch(c, T, **pose), near=True)


def s_meter(T):
    d = T - 5.0
    fall = max(0, d - 2.55)
    drop = min(1, fall / .85)

    def slip(sh):
        def draw(c):
            n = 26 + 74 * clamp((d - .5) / 1.9)
            x, y = POLE - 18, -192
            c.translate(x + 18 + 26 * math.sin(drop * 5) * drop, y + 150 * drop ** 1.8)
            c.rotate(-1.35 * ease(drop) + .3 * math.sin(drop * 6) * (1 - drop))
            c.move_to(-18, 0); c.line_to(18, 0); c.curve_to(18, n * .4, 18 - 5 * drop, n * .7, 18, n)
            for k in range(6):
                c.line_to(18 - 6 * k - 3, n + 4); c.line_to(18 - 6 * k - 6, n)
            c.close_path(); c.set_source_rgb(*CREAM); c.fill_preserve(); set_ink(c, 1.6); c.stroke()
            c.set_source_rgba(.2, .2, .26, .75); c.set_line_width(1.6)
            for k in range(int(n / 9)):
                yy = 8 + k * 9
                if yy < n - 5:
                    c.move_to(-12, yy); c.line_to((10, 3, 7)[k % 3] - 6 * (k % 2), yy); c.stroke()
        sh.live(1.03, draw, soft=0)
    y = key(T, (5, -224), (7.4, -204), (8.0, -70), (9.2, -58))
    return story(5.0, Shot(POLE + 30, y, key(T, (5, 5.4), (7.4, 5.0), (8.1, 3.9)), 1.04, aperture=9), mins=3 if d < 2.5 else 4, night=.45, paper=None, clock=T, front=slip, act=lambda c: perch(c, T), near=False)


def s_count(T):
    n, z, x, y, a = ((10, 1.62, -20, -205, 9.2), (20, 2.25, -70, -140, 10.5), (30, 3.15, -40, -112, 11.6))[(T >= 10.5) + (T >= 11.6)]
    d = T - a
    return story(T, Shot(x, y, z * (1 + .035 * d), 1.0, aperture=7), mins=n, night=.4 + n / 60, clock=T * 1.6, act=lambda c: perch(c, T, face=-1 if n == 20 else 1, bored=n / 30, squash=.12 * math.exp(-d * 9), blink=1 if n == 30 and .35 < d < .8 else 0), near=n < 30)


def s_rat(T):
    d = T - 12.6
    x = -560 + d * 268
    near = clamp((x + 260) / 40)
    lift = key(T, (15.2, 0), (15.6, 1), (16.2, 0))
    return story(T, Shot(key(T, (12.6, -10), (16.9, 50)), -196, key(T, (12.6, 1.66), (16.9, 1.80)), 1.0, aperture=5), mins=33 + int(d * .9), night=.93, rat=x,
                 act=lambda c: perch(c, T, face=-1 if x < 30 and near else 1, x=10 * lift, crouch=-.3 * lift, squash=.1 * math.exp(-((x - 30) / 24) ** 2), look=.3 * key(T, (15.9, 0), (16.4, 1))), near=True)


def s_snail(T):
    return story(T, Shot(key(T, (16.9, -78), (21.1, -4)), -98, 2.7, 1.0, aperture=8), mins=38 + int((T - 16.9) / 2.2), night=.95, snail=-300 + (T - 16.9) * 122, act=lambda c: perch(c, T, face=-1 if T < 18.2 else 1, look=.45 * key(T, (17.4, 0), (18, 1), (20.0, 1), (20.6, 0)), squash=.1 * math.exp(-((T - 18.2) / .07) ** 2)), near=False)


def s_argue(T):
    d = T - 21.1
    talk = max(0, math.sin(d * 17)) * (.5 < d < 2.3)
    return story(T, Shot(26, -150, key(T, (21.1, 4.4), (24.2, 4.9)), 1.0, aperture=9), mins=40, night=.95, act=lambda c: perch(c, T, bored=1, hope=.42 * talk, up=.25 * key(T, (21.4, 0), (22, 1), (23.4, 1), (23.7, 0))), near=False)


def s_truck(T):
    t = T - 9.7
    if T < 28.2:
        return story(t)
    return story(t, Shot(key(T, (28.2, -34), (30.1, -14)), -138, key(T, (28.2, 2.6), (30.1, 2.75)), 1.0, aperture=8), mins=41, wet=1, act=lambda c: perch(c, T, soak=1, bored=1, blink=1 if T < 28.65 or 29.6 < T < 29.75 else 0), near=False)


def s_down(T):
    look = key(T, (30.7, 0), (31.3, 1))
    face = 1 if T < 30.8 else -1
    return story(20.5, Shot(-60, -96, key(T, (30.1, 3.0), (32.6, 3.2)), 1.0, aperture=9), mins=41, clock=T, wet=1, paper=None, act=lambda c: perch(c, T, face=face, look=look, soak=.6, squash=.1 * math.exp(-((T - 30.8) / .07) ** 2)), near=False)


def s_paper(T):
    """So close that the print shows, and the first tear."""
    rip = key(T, (35.4, 0), (35.9, 1))

    def slip(sh):
        def draw(c):
            for i in range(4):  # a drop runs down the paper
                u = (T * .7 + hsh(i)) % 1
                c.arc(-120 + 36 * i, -44 + 40 * u * u, 1.6, 0, math.tau); c.set_source_rgba(.8, .9, 1, .8 * (1 - u)); c.fill()
            c.save(); c.translate(-62, -37); c.rotate(-.12 - .22 * rip)
            for sgn in (-1, 1):
                c.save(); c.translate(sgn * 9 * rip, 0); c.rotate(sgn * .18 * rip)
                c.scale(1, .60); c.arc(0, 0, 25, *((math.pi / 2, math.pi * 1.5) if sgn < 0 else (-math.pi / 2, math.pi / 2))); c.identity_matrix()
                c.restore()
                for lw, col in ((15.5, INK), (12.5, (.80, .77, .69))):
                    c.save(); c.translate(sgn * 9 * rip, 0); c.rotate(sgn * .18 * rip); c.scale(1, .60)
                    c.new_path(); c.arc(0, 0, 25, *((math.pi / 2, math.pi * 1.5) if sgn < 0 else (-math.pi / 2, math.pi / 2)))
                    c.restore(); c.set_line_width(lw); c.set_source_rgb(*col); c.stroke()
                for k in range(-5, 6):
                    a = k * .25 + (math.pi if sgn < 0 else 0)
                    c.save(); c.translate(sgn * 9 * rip, 0); c.rotate(sgn * .18 * rip)
                    c.move_to(21 * math.cos(a), 12.6 * math.sin(a)); c.line_to((28 if k % 3 else 25) * math.cos(a), (16.8 if k % 3 else 15) * math.sin(a)); c.restore()
                    c.set_line_width(.9); c.set_source_rgba(.2, .2, .27, .8); c.stroke()
            c.restore()
        sh.live(.98, draw, soft=0, rim=(-3, 3, (.55, .8, 1), .5))
    return story(20.5, Shot(key(T, (32.6, -108), (36.6, -72)), -34, key(T, (32.6, 6.4), (36.6, 7.4)), 1.0, aperture=11), mins=41, clock=T, wet=1, paper=None, front=slip, act=lambda c: perch(c, T, face=-1, look=1), near=False)


def s_wings(T):
    t = T - 16.1
    if t >= T_FLY:
        return story(t)
    up = key(T, (37.0, 0), (37.6, 1))
    return story(t, Shot(-14, -132, key(T, (36.6, 3.0), (38.7, 2.75)), 1.0, aperture=9), mins=41, wet=1, act=lambda c: perch(c, T, up=up, crouch=key(T, (38.3, 0), (38.65, 1)), soak=.3 * (1 - up)), near=False)


def s_rewind(T):
    u = (T - 47.0) / 1.9
    sh = story(30.9 - 8.7 * ease(u) ** .8, mins=41, wet=1)
    p = pixels(sh.s)
    rng = np.random.default_rng(int(T * 24))
    q = p.copy()
    k = math.sin(math.pi * clamp(u)) ** .5
    for _ in range(9):
        y, h = rng.integers(0, H), rng.integers(12, 90)
        q[y:y + h] = np.roll(p[y:y + h], int(rng.normal(0, 55) * k), axis=1)
    q[..., 2] = np.roll(q[..., 2], int(9 * k), axis=1)
    q[::3] = (q[::3] * (1 - .16 * k)).astype(np.uint8)
    for _ in range(int(5 * k)):
        y = rng.integers(0, H - 5); q[y:y + 3, :, :3] = np.clip(q[y:y + 3, :, :3].astype(int) + 90, 0, 255)
    p[:] = q
    sh.s.mark_dirty()
    return sh


def s_frozen(T):
    """Time stops: the rain hangs in the air and only the camera moves."""
    return story(22.2, Shot(key(T, (48.9, -60), (52, -52)), -140, key(T, (48.9, 2.0), (52, 2.3)), 1.0, aperture=7), mins=41, wet=1, clock=22.2, paper=.5, act=lambda c: perch(c, 22.2, up=.8), near=False)


# ------------------------------------------------------------------ two futures, side by side

def panels(a, b, gap, la=1.0, lb=1.0):
    out = Shot(0, 0, 1, 1)
    c = out.c
    c.set_source_rgb(.02, .02, .03); c.paint()
    for s, x0, off, lit in ((a, 0, -W / 4, la), (b, W / 2 + gap, W / 4, lb)):
        c.save(); c.rectangle(x0, 0, W / 2 - gap, H); c.clip()
        c.set_source_surface(s.s, off, 0); c.paint()
        if lit < 1:
            c.set_source_rgba(.01, .02, .05, .74 * (1 - lit)); c.paint()
        c.restore()
    return out


def s_two(T):
    cam = lambda: Shot(-70, -166, 1.78, 1.0, aperture=7)
    run = max(0, T - 53.6)
    gone = key(T, (70.2, 0), (71.9, 1))
    base = dict(wet=1, near=False, lift=gone, wind=90, chain=1 - ease((gone - .55) / .45) if gone else 1)
    dim = key(T, (57.6, 0), (58.6, 1), (70.6, 1), (71.6, 0))
    beat = lambda *q: sum(math.exp(-((T - x) / .28) ** 2) for x in q)
    both = beat(66.2, 67.4, 68.6)
    la = key(T, (53.7, .55), (54, 1), (55.4, 1), (55.7, .35), (57.2, .35), (57.7, 1), (62.1, 1), (63.7, 1), (63.95, .5), (65.5, .5), (65.8, 1))
    lb = key(T, (53.7, .55), (54, .35), (55.4, .35), (55.7, 1), (62.1, 1), (62.35, .5), (63.6, .5), (63.9, 1))
    ga = clamp(.75 * dim + .45 * (beat(62.9) + both), 0, 1.3)
    gb = clamp(.75 * dim + .45 * (beat(64.6) + both), 0, 1.3)
    clock = 22.2 + run
    stay = story(22.2, cam(), mins=41, clock=clock, dim=dim, gold=ga, paper=None, act=lambda c: perch(c, 22.2 + run, up=.8 * key(T, (53.7, 1), (54.3, 0)), bored=1, look=.6 * key(T, (58.6, 0), (59.2, 1), (71, 1), (71.6, 0))), **base)

    def leave(c):
        d = T - 55.9
        if d < 0:
            perch(c, 22.2 + run, up=.8, crouch=key(T, (55.5, 0), (55.85, 1)))
        elif d < 2.2:
            fly(c, LEG + 5 + 190 * d ** 1.6, -88 - 250 * d ** 1.35, d * 20 + 1.2, -.34)
    go = story(22.2, cam(), mins=41, clock=clock, dim=dim, gold=gb, paper=None, act=leave, **base)
    return panels(stay, go, 7 * ease((T - 51.9) / .35), la, lb)


def s_ahead(T):
    """With the past gone from both sides, only the road ahead is left to compare."""
    a = story(20.5, Shot(-70, -166, key(T, (71.9, 1.78), (76.6, 1.70)), 1.0, aperture=7), mins=0, clock=T, wet=1, chain=0, paper=(T * .5) % 1, act=lambda c: perch(c, T, bored=1, look=.2), near=False)
    b = home(T - 71.9, zoom=1.8, land=1.0)
    return panels(a, b, 7, key(T, (73.7, .8), (74.0, 1), (75.0, 1), (75.2, .45)), key(T, (73.7, .8), (74.0, .45), (75.0, .45), (75.25, 1)))


def nest(c, front):
    for i in range(54):
        if (i % 2 == 0) == front:
            a = -.5 + hsh(i) * 1.0
            x, y = -96 + 192 * hsh(i, 2), -6 - 34 * hsh(i, 3) - (0 if front else 14)
            y -= 16 * (x / 96) ** 2
            c.move_to(x - 40 * math.cos(a), y - 14 * math.sin(a)); c.line_to(x + 40 * math.cos(a), y + 14 * math.sin(a))
            c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND); set_ink(c, 7.5); c.stroke_preserve()
            c.set_source_rgb(*mix((.42, .28, .17), (.60, .43, .26), hsh(i, 5))); c.set_line_width(4.4); c.stroke()


def roof(c):
    box(c, -700, 0, 1400, 300, (.42, .33, .29), 3)
    box(c, -700, -14, 1400, 18, (.55, .44, .37), 3)
    for i in range(18):
        c.rectangle(-680 + i * 80 + 24 * (i % 2), 40 + 50 * (i % 3), 54, 18); c.set_source_rgba(.25, .16, .14, .35); c.fill()
    for x in (212, 330):
        box(c, x, -74, 12, 62, (.30, .28, .28), 3)
    box(c, 196, -84, 162, 12, (.38, .35, .33), 3)
    c.move_to(204, -84); c.line_to(204, -196); c.curve_to(214, -222, 340, -222, 350, -196); c.line_to(350, -84); c.close_path()
    c.set_source_rgb(.17, .18, .21); c.fill_preserve(); set_ink(c, 3.4); c.stroke()
    box(c, 254, -232, 46, 16, (.24, .25, .28), 3)
    for y in (-172, -140, -108):
        c.move_to(204, y); c.line_to(350, y); set_ink(c, 2, .7); c.stroke()


ROOF = Plate(-720, -250, 720, 310, 2.2, roof)


def home(d, zoom=2.0, land=0.0):
    """His own roof, in low sun, with two small ones who heard him coming. He touches down at d = land."""
    sh = Shot(-10 - 6 * d, -96, zoom * (1 + .012 * d), 1.0, aperture=7)
    c = sh.c
    sky(sh, 1, 0)
    sunshine(sh, 27, 1)
    sh.plate(CITY, 9.0, 0, 340, tint=(.95, .60, .40, .62))
    sh.plate(STREET, 4.6, 300, 640, tint=(.62, .36, .30, .50))
    sh.plate(ROOF, 1.03, 0, 0, tint=(1, .60, .32, .16))
    warm = (1, .80, .48)
    x = -50
    cheer = key(d, (land - .7, .2), (land, 1), (land + 1.4, .35))

    def chick(q, i):
        s03.draw_pappu_kauwa(q, x + (48, 98)[i], -20 - 7 * abs(math.sin(d * 9 + i)) * cheer, scale=.62, facing=-1, mode='perched', brow_ang=-.2, mouth_open=.6 * cheer * (math.sin(d * 13 + i * 2) > -.2), blink=1 if (d + i) % 1.9 < .09 else 0)
    sh.live(1.0, lambda q: (q.translate(x + 6, 0), q.scale(1.3, 1.1), nest(q, False)), rim=(4, -3, warm, .6))
    if d >= land:
        e = d - land
        sh.live(1.0, lambda q: perch(q, d + 5, x=x - LEG - 46, y=-14, squash=.16 * math.exp(-e * 6) * math.cos(e * 14), look=.7 * ease((e - .3) / .4), hope=.25 * ease((e - .3) / .4)), rim=(4, -3, warm, 1))
    else:
        v = land - d
        sh.live(1.0, lambda q: fly(q, x - 41 - 250 * v, -96 - 190 * v ** 1.2, d * 19, -.12 + .1 * v), rim=(4, -3, warm, 1))
    for i in (0, 1):
        sh.live(1.0, lambda q: chick(q, i), rim=(4, -3, warm, .9))
    sh.live(.995, lambda q: (q.translate(x + 6, 0), q.scale(1.3, 1.1), nest(q, True)), rim=(4, -3, warm, .8))
    sh.wash((1, .68, .34), .05, cairo.OPERATOR_ADD)
    sh.vignette(.28)
    return sh


# ------------------------------------------------------------------ why the mind gets stuck

def s_why(T):
    tilt = key(T, (77.2, 0), (77.8, 1))
    return story(20.5, Shot(16, -146, key(T, (76.6, 3.6), (78.5, 3.9)), 1.0, aperture=9), mins=41, clock=T, wet=1, paper=None, act=lambda c: perch(c, T, bored=1 - tilt, up=.5 * tilt, face=-1 if T < 77.2 else 1, squash=.1 * math.exp(-((T - 77.2) / .07) ** 2)), near=False)


def coin(c, x, y, r=26.0, squash=1.0, hollow=0.0):
    c.save(); c.translate(x, y); c.scale(1, max(.05, abs(squash)))
    c.arc(0, 0, r, 0, math.tau)
    c.set_source_rgb(*mix(GOLD, (.16, .12, .16), hollow)); c.fill_preserve(); set_ink(c, 3); c.stroke()
    c.arc(0, 0, r * .7, 0, math.tau); c.set_source_rgb(*mix((.72, .48, .16), (.75, .24, .20), hollow)); c.set_line_width(2.4)
    if hollow > .5:
        c.set_dash([7, 5])
    c.stroke(); c.restore()


def s_scale(T):
    """The same coin twice: once lost, once gained. They do not weigh the same."""
    sh = Shot(0, -190, key(T, (78.5, 1.75), (82.3, 1.92)), 1.0, aperture=8)
    c = sh.c
    g = cairo.RadialGradient(W / 2, H * .42, 60, W / 2, H * .5, W * .72)
    g.add_color_stop_rgb(0, .22, .26, .36); g.add_color_stop_rgb(.55, .09, .11, .18); g.add_color_stop_rgb(1, .03, .04, .07)
    c.set_source(g); c.paint()
    ya = sh.at(0, 0, 1)[1]
    g = cairo.LinearGradient(0, ya - 90, 0, H); g.add_color_stop_rgb(0, .10, .11, .16); g.add_color_stop_rgb(1, .04, .045, .07)
    c.set_source(g); c.rectangle(0, ya - 60, W, H); c.fill()
    e = T - 80.45
    swing = .05 * math.sin((T - 78.5) * 2.2) * (e < 0)
    a = swing + .05 * math.exp(-max(0, T - 79.0) * 3) * (T > 79) - .30 * bounce(e)
    lost, won = pop(T - 78.95), T - 79.55

    def beam(q):
        box(q, -11, -262, 22, 262, (.55, .40, .20), 3.4); box(q, -78, -20, 156, 20, (.42, .29, .16), 3.4)
        q.save(); q.translate(0, -266); q.rotate(a)
        box(q, -250, -8, 500, 16, (.80, .60, .28), 3.4)
        q.arc(0, 0, 15, 0, math.tau); q.set_source_rgb(.92, .74, .38); q.fill_preserve(); set_ink(q, 3); q.stroke(); q.restore()
        for sgn in (-1, 1):
            hx, hy = sgn * 240 * math.cos(a), -266 + sgn * 240 * math.sin(a)
            sway = .10 * math.sin(T * 3 + sgn) * (e > 0)
            q.save(); q.translate(hx, hy); q.rotate(sway)
            for dx in (-58, 58):
                q.move_to(0, 0); q.line_to(dx, 126); set_ink(q, 2.6); q.stroke()
            if sgn < 0 and lost > 0:
                coin(q, 0, 126 - 28 * lost, 28, lost, clamp((T - 79.15) / .25))
            if sgn > 0 and won > 0:
                coin(q, 0, 126 - 28 - 260 * max(0, 1 - won / .3) ** 2, 28, 1, 0)
            q.move_to(-72, 126); q.curve_to(-52, 160, 52, 160, 72, 126); q.close_path(); q.set_source_rgb(.76, .56, .26); q.fill_preserve(); set_ink(q, 3.2); q.stroke()
            q.restore()
    sh.live(1.0, beam, rim=(-4, 4, (1, .86, .6), .6))
    hx, hy = -240 * math.cos(a), -266 - 240 * math.sin(a) + 98
    sh.glow(hx, hy, 1, 150, (1, .20, .14), .5 * clamp((T - 79.2) / .3))
    sh.glow(240 * math.cos(a), -266 + 240 * math.sin(a) + 98, 1, 130, (1, .8, .4), .45 * clamp((T - 79.8) / .2))
    slide = clamp(e / .8)

    def rider(q):
        if e < 0 or e > 1.0:
            x = 0 if e < 0 else -64
            q.save(); q.translate(x * math.cos(a), -274 + x * math.sin(a)); q.rotate(a * (.5 if e > 0 else 1))
            perch(q, T, x=-LEG, scale=.92, face=-1 if T < 79.5 or e > 0 else 1, look=.7 * (T < 79.5) + .8 * (e > 0)); q.restore()
        else:
            fly(q, -64 * slide * math.cos(a), -274 - 58 - 26 * math.sin(math.pi * slide) - 64 * slide * math.sin(a), e * 30, a * .4, face=-1, scale=.92, mouth=.6)
    sh.live(1.0, rider, rim=(-4, 4, (1, .86, .6), .9))
    sh.vignette(.5)
    return sh


def s_sting(T):
    """He starts to go. It stings. He pays one more minute instead."""
    go = key(T, (83.0, 0), (84.3, 1), (86.3, 1), (86.9, 0))
    tug = math.exp(-max(0, T - 84.3) * 2.5) * math.sin((T - 84.3) * 26) * 5 * (T > 84.3)
    x = 62 * go + tug
    face = 1 if T < 86.35 else -1
    paid = T > 87.95
    glow = lambda sh: sh.glow(LEG + x - 10, -10, 1.0, 120, (1, .18, .12), .8 * key(T, (84.2, 0), (84.45, 1), (86.4, .9), (87.0, 0)))
    return story(20.5, Shot(key(T, (82.3, -52), (86, -30), (88, -70)), -132, key(T, (82.3, 2.35), (89.4, 2.6)), 1.0, aperture=8), mins=42 if paid else 41, clock=T, wet=1, paper=clamp((T - 87.4) / 1.2) if T > 87.4 else None, pull=.72 * go, foot=(LEG - 6 + x, -7), front=glow,
                 act=lambda c: perch(c, T, x=x, face=face, crouch=-.35 * go * (T < 84.3), look=.55 * key(T, (84.5, 0), (84.9, 1), (89, .7)), soak=.4 * (84.3 < T < 86), squash=.1 * math.exp(-((T - 86.35) / .07) ** 2) - .05 * go, blink=1 if 84.3 < T < 84.7 else 0), near=False)


def s_link(T):
    """The new receipt curls into one more link and shuts."""
    d = T - 90.55
    u = ease(d / .7)
    shut = T > 91.35

    def new(sh):
        def draw(c):
            x, y = 26 + 24 * (1 - u), -13 - 95 * (1 - u) ** 1.4
            c.translate(x, y); c.rotate(.5 * (1 - u) + .12)
            gap = 2.6 * (1 - ease((T - 90.9) / .45))
            for lw, col in ((10.5, INK), (7.4, (.98, .93, .80))):
                c.save(); c.scale(1, .62); c.arc(0, 0, 17 * (1 + .1 * math.exp(-max(0, T - 91.35) * 7) * shut), gap - 1.2, math.tau - 1.2 - .001); c.restore()
                c.set_line_width(lw); c.set_source_rgb(*col); c.stroke()
        if d > 0:
            sh.live(.985, draw, soft=0, rim=(-3, 3, (1, .85, .55), .7))
        if shut:
            sh.glow(26, -13, .98, 90, (1, .74, .34), .8 * math.exp(-(T - 91.35) * 3))
    return story(20.5, Shot(key(T, (89.4, -46), (93.5, -14)), -40, key(T, (89.4, 5.0), (93.5, 5.7)), 1.0, aperture=10), mins=42, clock=T, wet=1, paper=None, front=new, act=lambda c: perch(c, T, face=-1, look=.9), near=False)


# ------------------------------------------------------------------ the theatre

def drapes(c):
    box(c, -900, -620, 1800, 700, (.09, .05, .07), 1)
    box(c, -560, 0, 1120, 26, (.46, .29, .17), 3)
    box(c, -560, 26, 1120, 70, (.20, .11, .09), 3)


def swag(c):
    for x in range(-600, 600, 150):
        c.move_to(x, -470); c.line_to(x + 150, -470); c.line_to(x + 150, -410); c.curve_to(x + 110, -350, x + 40, -350, x, -410); c.close_path()
        c.set_source_rgb(.50, .10, .12); c.fill_preserve(); set_ink(c, 3); c.stroke()
        c.move_to(x + 4, -398); c.curve_to(x + 44, -342, x + 106, -342, x + 146, -398); c.set_source_rgb(*GOLD); c.set_line_width(5); c.stroke()
    box(c, -640, -520, 1280, 62, (.60, .42, .18), 3.4)
    for x in range(-600, 620, 60):
        c.arc(x, -489, 9, 0, math.tau); c.set_source_rgb(1, .88, .60); c.fill()


DRAPES, SWAG = Plate(-910, -630, 910, 110, 1.4, drapes), Plate(-650, -530, 650, -330, 2.2, swag)


def curtain(c, side, u):
    """One half of the curtain, gathered by u."""
    w = 560 * (1 - .74 * u)
    n = 9
    for i in range(n):
        a, b = 560 - w * i / n, 560 - w * (i + 1) / n
        g = cairo.LinearGradient(side * a, 0, side * b, 0)
        g.add_color_stop_rgb(0, .24, .04, .06); g.add_color_stop_rgb(.5, .62, .13, .15); g.add_color_stop_rgb(1, .26, .04, .07)
        c.rectangle(side * a, -470, side * (b - a), 470); c.set_source(g); c.fill_preserve(); set_ink(c, 1.4, .6); c.stroke()


def player(c, T, n):
    """Whatever is on tonight."""
    x = -60 + 34 * math.sin(T * 1.5)
    if n % 2 == 0:
        draw_animals_pigeon(c, x, 0, scale=1.25, facing=1 if math.cos(T * 1.5) > 0 else -1, expr='smug', mouth_open=.5 * abs(math.sin(T * 9)), wing_flap=.4 * abs(math.sin(T * 3)), draw_shadow=False)
        draw_animals_rat(c, 130, 0, scale=.95, facing=-1, who='bully', mouth_open=.3 * abs(math.sin(T * 7 + 2)), t=T, draw_shadow=False)
    else:
        draw_animals_rat(c, x, 0, scale=1.0, facing=1, who='papa', expr='furious', mouth_open=.6 * abs(math.sin(T * 8)), t=T, hand_r_target=(48, -110), draw_shadow=False)
        draw_animals_pigeon(c, 140, 0, scale=1.15, facing=-1, draw_shadow=False)


def hall(sh, T, opened, n=0):
    c = sh.c
    c.set_source_rgb(.05, .03, .05); c.paint()
    sh.plate(DRAPES, 1.6)
    sh.glow(0, -170, 1.5, 420, (1, .72, .42), .75 * opened)
    if opened > .05:
        sh.live(1.42, lambda q: player(q, T, n), rim=(3, 4, (1, .85, .6), .7))
    for s in (-1, 1):
        sh.live(1.32, lambda q: curtain(q, s, opened))
    sh.plate(SWAG, 1.3)
    for i in range(-10, 11):
        sh.glow(i * 60, -489, 1.3, 26, (1, .85, .5), .5 + .3 * math.sin(T * 5 + i))
    for x in (-330, 330):  # two beams
        p, q = sh.at(x * 1.5, -620, 1.1), sh.at(x * .1, 0, 1.4)
        g = cairo.LinearGradient(*p, *q); g.add_color_stop_rgba(0, 1, .9, .7, .16 * opened); g.add_color_stop_rgba(1, 1, .9, .7, 0)
        c.move_to(p[0] - 12, p[1]); c.line_to(p[0] + 12, p[1]); c.line_to(q[0] + 170, q[1]); c.line_to(q[0] - 170, q[1]); c.close_path(); c.set_source(g); c.fill()


def seat(c, x, y, who, bob=0.0):
    """A seat from behind and, if someone came, the back of a head."""
    if who:
        c.save(); c.translate(x, y - 74 - bob)
        for q in (-19, 19):
            c.arc(q, -20, 13, 0, math.tau); c.set_source_rgb(.20, .16, .19); c.fill_preserve(); set_ink(c, 2.4); c.stroke()
        c.save(); c.scale(1, 1.05); c.arc(0, 0, 27, 0, math.tau); c.restore(); c.set_source_rgb(.23, .19, .22); c.fill_preserve(); set_ink(c, 2.6); c.stroke()
        c.restore()
    c.new_sub_path(); c.arc(x - 26, y - 46, 14, math.pi, 1.5 * math.pi); c.arc(x + 26, y - 46, 14, 1.5 * math.pi, 0); c.line_to(x + 40, y + 60); c.line_to(x - 40, y + 60); c.close_path()
    c.set_source_rgb(.36, .09, .11); c.fill_preserve(); set_ink(c, 2.8); c.stroke()


def money(c, x, y, n, fall=99.0):
    for i in range(n):
        d = fall - i * .055
        if d < 0:
            break
        yy = y - 7 * i - 200 * max(0, 1 - d / .22) ** 2
        c.save(); c.translate(x + 2 * math.sin(i * 2.3), yy); c.scale(1, .32); c.arc(0, 0, 25, 0, math.tau); c.restore(); c.set_source_rgb(.62, .42, .14); c.fill_preserve(); set_ink(c, 2.4); c.stroke()
        c.save(); c.translate(x + 2 * math.sin(i * 2.3), yy - 5); c.scale(1, .32); c.arc(0, 0, 25, 0, math.tau); c.restore(); c.set_source_rgb(*GOLD); c.fill_preserve(); set_ink(c, 1.8); c.stroke()


def ticket(c, x, y, a=0.0, k=1.0):
    c.save(); c.translate(x, y); c.rotate(a); c.scale(k, k)
    c.rectangle(-44, -23, 88, 46); c.set_source_rgb(*CREAM); c.fill_preserve(); set_ink(c, 2.6); c.stroke()
    c.set_source_rgb(.62, .16, .16); c.rectangle(-36, -15, 48, 30); c.fill()
    c.move_to(20, -21); c.line_to(20, 21); c.set_dash([4, 4]); set_ink(c, 1.8); c.stroke(); c.set_dash([])
    for i in range(3):
        c.rectangle(26, -14 + i * 10, 12, 4)
    c.set_source_rgba(.2, .2, .25, .8); c.fill(); c.restore()


def s_hall(T):
    sh = Shot(0, -215, key(T, (93.5, 1.55), (97.4, 1.80)), 1.4, aperture=6)
    hall(sh, T, key(T, (94.0, 0), (95.9, 1)))
    sh.live(.8, lambda q: [seat(q, -520 + i * 104, 20, hsh(i, 4) > .18, 2 * math.sin(T * 2 + i)) for i in range(11)], rim=(0, 5, (1, .7, .4), .7))
    sh.vignette(.55)
    return sh


def s_window(T):
    """The same ticket for both. A coin decides who pays what."""
    sh = Shot(0, -128, key(T, (97.4, 2.0), (103.3, 2.2)), 1.0, aperture=7)
    c = sh.c
    c.set_source_rgb(.10, .06, .08); c.paint()
    sh.plate(DRAPES, 2.0, 0, -120, tint=(.10, .05, .07, .4))
    for s in (-1, 1):
        sh.live(1.7, lambda q: curtain(q, s, .75), soft=7)
    sh.glow(0, -330, 1.3, 420, (1, .74, .42), .6)
    warm = (1, .82, .55)
    sh.live(1.05, lambda q: draw_animals_rat(q, -205, 0, scale=1.25, facing=1, who='chintu', expr='shock' if 98.6 < T < 100.0 else 'deadpan', head_tilt=.05 * math.sin(T * 2), t=T, draw_shadow=False), rim=(4, 4, warm, .8))
    sh.live(1.05, lambda q: draw_animals_pigeon(q, 215, 0, scale=1.4, facing=-1, expr='smug' if T > 100.2 else 'deadpan', head_bob=3 * math.sin(T * 2.4), draw_shadow=False), rim=(-4, 4, warm, .8))

    def counter(q):
        box(q, -420, -52, 840, 20, (.62, .42, .22), 3.4); box(q, -400, -32, 800, 160, WOOD, 3.4)
        for x in range(-360, 400, 120):
            box(q, x, -14, 84, 110, (.36, .23, .15), 2)
    sh.live(.97, counter, rim=(0, 4, warm, .4))
    sh.live(.95, lambda q: (money(q, -96, -56, 15, T - 98.05), money(q, 104, -56, 8, T - 100.05)))
    if T > 97.7:
        sh.live(.94, lambda q: (ticket(q, -96 - 78 * 0, -30 + 2, -.05, .9 * pop(T - 97.7)), ticket(q, 104, -30 + 2, .05, .9 * pop(T - 97.85))))
    e = T - 100.95
    if e > 0:  # pure chance
        u = clamp(e / 1.5)
        y = -170 - 210 * math.sin(math.pi * u) + 105 * u
        sh.live(.93, lambda q: coin(q, 4, y if u < 1 else -65, 25, math.cos(e * 21) if u < 1 else .3))
    sh.vignette(.5)
    return sh


SHOWS = ((8, 7), (8, 6), (8, 7), (9, 7), (8, 6))   # ten seats each side, five plays


def s_stubs(T):
    """The same five plays. The torn tickets pile up unevenly."""
    d = (T - 103.9) / .98
    n = int(clamp(d, 0, 4.999))
    u = d - n if d < 5 else 1
    opened = key(u, (0, .02), (.24, 1), (.80, 1), (1, .02 if n < 4 else 1)) if d > 0 else .02
    sh = Shot(0, -118, key(T, (103.3, 1.62), (109.1, 1.74)), 1.4, aperture=4)
    hall(sh, T, opened, n)
    came = lambda side, i, k: (i * 7 + k * 3 + side * 4) % 10 < SHOWS[k][side]

    def who(side, i):  # they sink out of sight and rise again while the curtain is shut
        now, last = came(side, i, n), came(side, i, max(0, n - 1))
        v = ease((u - .02) / .16) if d > 0 else 1
        return now * v + last * (1 - v)
    done = [sum(SHOWS[k][s] for k in range(n)) for s in (0, 1)]

    def rows(q, r):
        for s in (0, 1):
            for j in range(5):
                x = (-1 if s == 0 else 1) * (70 + 82 * (j + .25 * (r % 2)))
                p = who(s, j + 5 * r)
                seat(q, x, 62 + 62 * r, p > .02, 1.5 * math.sin(T * 3 + j) - 84 * (1 - p))
    sh.live(1.02, lambda q: rows(q, 0), rim=(0, 5, (1, .7, .4), .7), soft=0)
    sh.live(.90, lambda q: rows(q, 1), rim=(0, 5, (1, .7, .4), .5), soft=1)

    def piles(q):
        for s in (0, 1):
            x = (-1 if s == 0 else 1) * 372
            box(q, x - 62, -34, 124, 62, (.40, .27, .16), 3)
            money(q, x + (-1 if s == 0 else 1) * 92, 22, (15, 8)[s])
            got = done[s] + int(SHOWS[n][s] * ease((u - .35) / .45)) if d > 0 else 0
            for i in range(got):
                q.rectangle(x - 34 + 5 * math.sin(i * 1.7), -40 - 5.6 * i, 68, 6.4); q.set_source_rgb(*mix(CREAM, (.86, .74, .56), i % 2)); q.fill_preserve(); set_ink(q, 1.3); q.stroke()
    sh.live(1.12, piles, rim=(0, 4, (1, .82, .5), .5), soft=0)
    glow = key(T, (108.2, 0), (108.7, 1))
    sh.glow(-372, -150, 1.12, 210, (1, .76, .36), .5 * glow)
    sh.vignette(.45)
    return sh


# ------------------------------------------------------------------ the same chain, elsewhere

def links(c, x0, y0, x1, y1, n, sag=26.0, wet=0.0):
    for i in range(n):
        u = i / (n - 1)
        ring(c, x0 + (x1 - x0) * u, min(-5, y0 + (y1 - y0) * u + sag * math.sin(math.pi * u)) if y0 < -8 else -5 - 7 * (i % 3 == 1), .5 * math.sin(i * 1.9), i % 2, wet)


def chair(c, x, col=(.48, .11, .13)):
    c.new_sub_path(); c.arc(x - 58, -196, 24, math.pi, 1.5 * math.pi); c.arc(x + 58, -196, 24, 1.5 * math.pi, 0); c.line_to(x + 82, -30); c.line_to(x - 82, -30); c.close_path()
    c.set_source_rgb(*col); c.fill_preserve(); set_ink(c, 3.2); c.stroke()
    box(c, x - 92, -62, 184, 46, mix(col, (.7, .2, .2), .25), 3.2)
    for s in (-1, 1):
        box(c, x + s * 98 - 13, -108, 26, 100, mix(col, (0, 0, 0), .25), 3)


def seats(T, x0, zoom, light, who, floor=(.10, .06, .08)):
    sh = Shot(x0, -128, zoom, 1.0, aperture=7)
    c = sh.c
    c.set_source_rgb(*floor); c.paint()
    for r in (1, 2, 3):
        sh.live(1 + .32 * r, lambda q: [chair(q, -500 + 230 * i + 60 * (r % 2), mix((.30, .07, .09), floor, .2 * r)) for i in range(6)], soft=4 * r)
    a = sh.at(0, 0, 1)[1]
    c.rectangle(0, a - 24, W, H); c.set_source_rgba(.05, .03, .045, .9); c.fill()
    sh.live(1.0, lambda q: [chair(q, x) for x in (-230, 0, 230)], rim=(-4, 5, light, .55))
    return sh


def s_worth(T):
    """Not watching the play. Guarding what it cost."""
    d = T - 109.1
    warm = (1, .76, .46)
    sh = seats(T, 10, key(T, (109.1, 2.35), (112.9, 2.6)), warm, None)
    nod = .16 * ease(d / 1.2) + .05 * math.sin(d * 2.1)
    sh.live(.99, lambda q: (draw_animals_rat(q, -14, -60, scale=1.12, facing=1, who='chintu', expr='deadpan', blink=1 if d > .7 else .6, head_tilt=nod, breath=.5 + .5 * math.sin(d * 2.1), hand_r_target=(52, -62), t=T, draw_shadow=False), money(q, 58, -64, 15)), rim=(-4, 5, warm, .9))
    sh.live(.97, lambda q: links(q, 62, -60, -40, -58, 11, 46), rim=(-3, 3, warm, .4))
    sh.glow(-330, -330, .9, 420, warm, .30 + .05 * math.sin(T * 3))
    sh.vignette(.6)
    return sh


def s_film(T):
    d = T - 112.9
    fl = .55 + .25 * math.sin(T * 19) * math.sin(T * 7.3) + .2 * math.sin(T * 3)
    blue = (.55, .75, 1)
    sh = seats(T, 0, key(T, (112.9, 2.15), (116.1, 2.35)), blue, None, (.03, .04, .08))
    c = sh.c
    p = sh.at(190, -420, 3)
    g = cairo.LinearGradient(*p, -100, H * .5); g.add_color_stop_rgba(0, .8, .9, 1, .5 * fl); g.add_color_stop_rgba(1, .6, .8, 1, .04)
    c.move_to(*p); c.line_to(-60, H * .05); c.line_to(-60, H * .72); c.close_path(); c.set_source(g); c.fill()
    sh.live(.99, lambda q: draw_animals_rat(q, -6, -60, scale=1.12, facing=-1, who='vikram', expr='deadpan', mouth_open=.95 * key(d, (.5, 0), (1.1, 1), (1.7, 1), (2.2, 0)), blink=key(d, (.6, .45), (1.1, 1), (1.7, 1), (2.3, .55)), head_tilt=-.14 * key(d, (.5, 0), (1.1, 1), (1.7, 1), (2.2, 0)), t=T, draw_shadow=False), rim=(4, 4, blue, .5 + .8 * fl))
    sh.live(.97, lambda q: (ticket(q, 92, -112, .18, .62), links(q, 92, -96, 10, -58, 10, 34)), rim=(4, 3, blue, .6 * fl))
    sh.wash((.30, .45, .80), .10 * fl, cairo.OPERATOR_ADD)
    sh.vignette(.65)
    return sh


def s_course(T):
    d = T - 116.1
    sh = Shot(6, -138, key(T, (116.1, 2.3), (118.9, 2.5)), 1.0, aperture=7)
    c = sh.c
    warm = (1, .78, .45)
    c.set_source_rgb(.10, .11, .17); c.paint()

    def wall(q):
        box(q, 120, -420, 190, 190, (.13, .20, .34), 4)
        q.move_to(215, -420); q.line_to(215, -230); q.move_to(120, -325); q.line_to(310, -325); set_ink(q, 4); q.stroke()
        for r in range(2):
            box(q, -420, -390 + r * 110, 250, 10, WOOD, 3)
            for i in range(11):
                h = 50 + 26 * hsh(i, r + 2); box(q, -412 + i * 21, -390 + r * 110 - h, 18, h, mix((.45, .16, .16), (.18, .34, .40), hsh(i, r + 5)), 2)
    sh.live(1.7, wall, soft=6)
    sh.glow(120, -250, 1.02, 380, warm, .75)
    sh.live(1.02, lambda q: draw_animals_rat(q, -36, 0, scale=1.42, facing=1, who='ramesh', expr='deadpan', blink=.55 + .45 * (math.sin(d * 2.2) > .35), head_tilt=.10 + .10 * abs(math.sin(d * 1.1)), t=T, draw_shadow=False), rim=(4, 5, warm, .9))

    def desk(q):
        box(q, -230, -84, 520, 18, (.55, .36, .20), 3.4)
        for x in (-210, 256):
            box(q, x, -66, 16, 90, WOOD, 3)
        y = -84
        for i in range(8):
            h = 15 + 7 * hsh(i, 2); y -= h
            box(q, 128 + 10 * (hsh(i, 4) - .5), y, 118, h, ((.50, .17, .17), (.20, .38, .44), (.76, .60, .28), (.30, .30, .42))[i % 4], 2.6)
        q.move_to(20, -88); q.curve_to(40, -104, 66, -98, 74, -88); q.curve_to(84, -98, 108, -104, 124, -88); q.close_path(); q.set_source_rgb(*CREAM); q.fill_preserve(); set_ink(q, 2.6); q.stroke()
        q.move_to(74, -88); q.line_to(74, -95); set_ink(q, 2); q.stroke()
    sh.live(.97, desk, rim=(-3, 5, warm, .5))
    sh.live(.95, lambda q: links(q, 150, -92, -40, -14, 17, 46), rim=(3, 4, warm, .5))
    sh.vignette(.6)
    return sh


def s_tea(T):
    """Two glasses, one of them long cold."""
    d = T - 118.9
    sh = Shot(12, -122, key(T, (118.9, 2.05), (122.3, 1.85)), 1.0, aperture=7)
    c = sh.c
    cool = (.60, .80, 1)
    sky(sh, 0, .82)
    sh.plate(STREET, 4.6, 120, 0, tint=(.05, .08, .16, .5))
    ground(sh, T, .9, 1)
    sh.plate(SHOPS, 2.6, 640, 0, tint=(.04, .07, .15, .30), mirror=.22)
    for x, y, r, col in ((-220, -330, 300, (1, .66, .28)), (330, -300, 260, (1, .70, .34))):
        sh.glow(x, y, 2.55, r, col, .5)
    ripples(sh, T)
    sh.live(1.5, lambda q: draw_animals_pigeon(q, 235 + 34 * d, 0, scale=1.2, facing=1, walk_phase=T * 7, draw_shadow=False), tint=(.10, .16, .28, .55), mirror=.2, alpha=1 - ease((d - 1.4) / 1.6))

    def table(q):
        for x in (152,):
            box(q, x - 46, -62, 92, 12, (.46, .30, .18), 3)
            for s in (-34, 24):
                box(q, x + s, -50, 10, 50, WOOD, 2.6)
        box(q, -62, -92, 150, 12, (.52, .35, .20), 3)
        box(q, 6, -80, 14, 80, WOOD, 3)
        for x, full in ((-22, .35), (52, .92)):
            q.move_to(x - 13, -128); q.line_to(x + 13, -128); q.line_to(x + 10, -92); q.line_to(x - 10, -92); q.close_path(); q.set_source_rgba(.75, .85, .9, .35); q.fill_preserve(); set_ink(q, 2.4); q.stroke()
            h = 32 * full; q.rectangle(x - 10, -94 - h, 20, h); q.set_source_rgb(.62, .38, .20); q.fill()
    sh.live(1.03, table, mirror=.2, rim=(-3, 4, cool, .5))
    sh.live(1.0, lambda q: draw_animals_pigeon(q, -128, 0, scale=1.35, facing=1, expr='deadpan', blink=1 if d % 2 < .12 else .25, head_bob=2 * math.sin(d * 1.6) + 5, draw_shadow=False), mirror=.22, rim=(-4, 4, cool, .9))
    sh.live(.98, lambda q: links(q, -118, -5, 124, -5, 21), mirror=.2, rim=(-3, 3, cool, .4))
    rain(sh, T, .8)
    sh.vignette(.55)
    return sh


# ------------------------------------------------------------------ the one question

def s_ask(T):
    return story(20.5, Shot(key(T, (122.3, 10), (124.6, 18)), -148, key(T, (122.3, 3.3), (124.6, 3.7)), 1.0, aperture=9), mins=43, clock=T, wet=1, paper=None, act=lambda c: perch(c, T, up=.45 * key(T, (122.8, 0), (123.4, 1)), bored=.3), near=False)


def s_fresh(T):
    """He as he would be if he had only just come: dry, light, nothing on his foot."""
    x1 = 268
    d = T - 124.6
    fresh = (1, .80, .46)

    def other(sh):
        def draw(q):
            if d < 1.25:
                v = 1.25 - d
                fly(q, LEG + x1 + 330 * v ** 1.1, -92 - 250 * v ** 1.2, d * 21, -.05, face=-1)
            elif T < 130.0:
                face = -1 if T < 128.0 else 1
                perch(q, T + 1, x=x1, face=face, bored=0, squash=.16 * math.exp(-(d - 1.25) * 6) * math.cos((d - 1.25) * 14) + .1 * math.exp(-((T - 128.0) / .07) ** 2) + .14 * key(T, (129.75, 0), (129.98, 1)), up=.3 * key(T, (126.6, 0), (127.1, 1), (127.8, 0), (128.4, .5)), hope=.0)
            else:
                e = T - 130.0
                fly(q, LEG + x1 + 5 + 230 * e ** 1.5, -88 - 260 * e ** 1.3, e * 20 + 1.2, -.34)
        glow = key(T, (125.4, 0), (126.2, 1), (130.2, 1), (131.0, 0))
        sh.glow(LEG + x1, -90, 1.02, 260, fresh, .42 * glow)
        sh.live(1.0, draw, mirror=.22, rim=(4, 4, fresh, 1.2))
    watch = key(T, (130.1, 0), (130.7, 1))
    return story(20.5, Shot(key(T, (124.6, 64), (131.6, 78)), -172, key(T, (124.6, 1.80), (131.6, 1.90)), 1.0, aperture=6), mins=43, clock=T, wet=1, paper=None, behind=other, act=lambda c: perch(c, T, bored=.6, up=.35 * key(T, (125.2, 0), (125.6, 1), (126.3, 0)) + .8 * watch, look=0), near=False)


def bus(c, x, T):
    c.translate(x, 26)
    c.scale(.86, .86)
    w = 1150
    c.new_sub_path(); c.arc(-34, -372, 34, 1.5 * math.pi, 0); c.line_to(0, -46); c.line_to(-w, -46); c.line_to(-w, -406); c.close_path()
    c.set_source_rgb(.80, .33, .20); c.fill_preserve(); set_ink(c, 5); c.stroke()
    c.rectangle(-w, -196, w - 3, 26); c.set_source_rgb(.95, .88, .70); c.fill()
    for i in range(5):
        box(c, -330 - i * 170, -350, 140, 124, (.98, .84, .56), 4)
        c.move_to(-330 - i * 170, -290); c.line_to(-190 - i * 170, -290); set_ink(c, 2.6); c.stroke()
    box(c, -160, -350, 92, 292, (.24, .34, .38), 4); c.move_to(-114, -350); c.line_to(-114, -58); set_ink(c, 3); c.stroke()
    box(c, -46, -350, 42, 140, (.70, .86, .92), 4)
    c.arc(-14, -98, 17, 0, math.tau); c.set_source_rgb(1, .94, .74); c.fill_preserve(); set_ink(c, 3); c.stroke()
    for wx in (-250, -900):
        c.arc(wx, -48, 62, 0, math.tau); c.set_source_rgb(.10, .10, .12); c.fill_preserve(); set_ink(c, 4); c.stroke()
        c.arc(wx, -48, 30, 0, math.tau); c.set_source_rgb(.55, .57, .60); c.fill_preserve(); set_ink(c, 3); c.stroke()
        for k in range(5):
            a = x / 62 + k * math.tau / 5; c.arc(wx + 18 * math.cos(a), -48 + 18 * math.sin(a), 5, 0, math.tau); c.set_source_rgb(.15, .15, .18); c.fill()


def s_yes(T):
    """When waiting is right: a good road, a real bus, no chain."""
    x = key(T, (131.9, -1150), (134.6, -118))
    brake = .012 * math.exp(-max(0, T - 134.5) * 5) * math.sin((T - 134.5) * 16) * (T > 134.5)
    glad = key(T, (133.0, 0), (133.6, 1))

    def front(sh):
        sh.live(.80, lambda q: (q.rotate(brake), bus(q, x, T)), rim=(4, -4, (1, .85, .6), .7), soft=1.5)
        sh.glow(x - 6, -76, .78, 260, (1, .92, .70), .5)
    return story(20.5, Shot(key(T, (131.6, 30), (135.7, 18)), -176, key(T, (131.6, 1.85), (135.7, 1.95)), 1.0, aperture=6), mins=5, off=0, night=.05, rain=0, dawn=1, clock=T, wet=0, chain=0, paper=None, front=front,
                 act=lambda c: perch(c, T, x=95, face=-1, bored=0, hope=.55 * glad, up=.25 * glad), near=False)


def s_only(T):
    look = key(T, (137.0, 0), (137.6, 1))
    return story(20.5, Shot(key(T, (135.7, -30), (140, -62)), key(T, (135.7, -150), (140, -84)), key(T, (135.7, 2.3), (140, 3.1)), 1.0, aperture=8), mins=44, clock=T, wet=1, paper=(T * .45) % 1, act=lambda c: perch(c, T, bored=1, soak=.35, face=1 if T < 137.0 else -1, look=.9 * look, squash=.1 * math.exp(-((T - 137.0) / .07) ** 2)), near=False)


def s_blown(T):
    """Morning, nobody there. The minutes go with the wind."""
    u = clamp((T - 140.5) / 3.0)
    return story(20.5, Shot(key(T, (140, -70), (143.2, -20)), key(T, (140, -110), (143.2, -170)), key(T, (140, 2.3), (143.2, 1.9)), 1.0, aperture=7), mins=0, off=1, night=.12, rain=0, dawn=1, clock=T, wet=.3, lift=u if u > 0 else 0, wind=520, paper=None, act=lambda c: None, near=False)


def s_last(T):
    if T < 145.6:
        t = 27.6 + (T - 143.2)
        return story(t, mins=41, clock=t)
    return home(T - 145.6, zoom=1.9, land=1.1)


SHOTS = ((0, s_open), (5.0, s_meter), (9.2, s_count), (12.6, s_rat), (16.9, s_snail), (21.1, s_argue), (24.2, s_truck), (30.1, s_down), (32.6, s_paper), (36.6, s_wings), (47.0, s_rewind), (48.9, s_frozen), (51.9, s_two), (71.95, s_ahead),
         (76.6, s_why), (78.5, s_scale), (82.3, s_sting), (89.4, s_link), (93.5, s_hall), (97.4, s_window), (103.3, s_stubs), (109.1, s_worth), (112.9, s_film), (116.1, s_course), (118.9, s_tea), (122.3, s_ask), (124.6, s_fresh), (131.6, s_yes), (135.7, s_only), (140.0, s_blown), (143.2, s_last))
CUTS = [a for a, _ in SHOTS[1:]] + [10.5, 11.6, 28.2, 145.6]


def frame(T):
    T += 1e-6
    sh = [f for a, f in SHOTS if T >= a][-1](T)
    sh.title((('THE SUNK COST', 178, 9), ('FALLACY', 178, 9)), min(ease((T - 43.8) / .7), 1) if 43 < T < 47 else 0, 250)
    sh.wash((0, 0, 0), max(ease((T - END + 1.1) / 1.0), 1 - ease(T / .35)))
    return sh.s


def vtt(lang):
    stamp = lambda s: f'{int(s // 60):02d}:{s % 60:06.3f}'
    return 'WEBVTT\n\n' + '\n'.join(f'{stamp(a)} --> {stamp(b)}\n{en if lang == "en" else hi}\n' for a, b, en, hi in SUBS)


if __name__ == '__main__':  # SECOND OUT.png, or vtt LANG OUT.vtt
    if sys.argv[1] == 'vtt':
        open(sys.argv[3], 'w').write(vtt(sys.argv[2]))
    else:
        frame(float(sys.argv[1])).write_to_png(sys.argv[2])
