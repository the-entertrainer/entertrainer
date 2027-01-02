/* The Spotlight Effect. One light runs through the whole film: it follows him, it multiplies, it blinds him, and at the end it turns out to be in his own hand. */
film(() => {
  const X = (t) => 250 + (t - on('past')) * 62 // how far along the street he is
  const LOOK = { bread: 1 }
  const folk = (c, k, cam, o = {}) => many(11, (i) => put(260 + i * 250 - cam * .8 + 40 * hash(i), 752, (i % 3 ? 1 : -1) * (.82 + hash(i) * .16), shadow(i, c, k, { look: (i % 3 ? 1 : -1) * (o.stare ? cl((X(NOW) - cam - (260 + i * 250 - cam * .8)) / 200, -1, 1) : 0), ...(o.each?.(i) ?? {}) })))
  const houses = (cam, c, w, lit = () => 0, n = 9) => many(n, (i) => { const h = 300 + hash(i + 2) * 240, x = i * 290 - cam * .45 - 60; return rect(x, 620 - h, 262, h + 60, c, 8) + many(6, (k) => rect(x + 40 + (k % 2) * 104, 660 - h + (k >> 1) * 104, 72, 62, blend(w, C.yellow, lit(i * 6 + k)), 6)) })
  const loaf = (s = 1) => put(0, 0, s, shape('M-46 34 V-10 C-70 -20 -60 -50 -34 -46 C-10 -54 14 -54 34 -46 C60 -50 70 -20 46 -10 V34Z', C.orange) + line('M-18 -14 h8 M6 2 h8 M-12 16 h8', C.cream, 7))
  // The street at night, seen from the kerb. The camera walks with him.
  const street = (o = {}) => {
    const t = NOW, cam = Math.max(0, X(Math.min(t, on('asks', .6))) - 520) * (o.still ?? 1), x = X(Math.min(t, on('asks', .6))) - cam, lamp = B(on('light', .15), .6), dark = E(on('light', -.2), .9), seen = span(on('seen', .15), on('asks', -.2), .5)
    const sky = blend(C.blue, C.ink, dark), h = blend(C.deep, '#23252C', dark), walking = t > on('past') && t < on('asks', .6)
    const gossip = (k) => B(on('tonight', .1 + k * .045), .5)
    let s = bg(sky) + houses(cam, h, blend(C.night, '#34363F', dark), (k) => cl(gossip(hash(k) * 30)) * (1 - E(on('asks'), .8))) + floor(700, blend(C.night, '#101114', dark), blend(C.ink, '#000000', dark))
    s += folk(blend(C.lilac, C.blue, dark), C.ink, cam, { stare: seen > .1 })
    if (lamp > 0) s += beam(x + sin(1.1, 60), -40, x, 790, 210 * lamp)
    s += put(x, 790 - (o.up ?? 0), 1.18, cut(pigeon({ ...LOOK, walk: walking ? t * 8.5 : undefined, look: seen > 0 ? Math.sign(sin(4)) * .7 * seen : .3, lookY: .1, brow: seen ? 1 : undefined, squash: hit(on('light', .15), .25) * .12, tilt: -6 * seen })))
    // All of them, looking. All of them, talking about bread.
    if (seen > 0) s += many(26, (i) => { const q = B(on('seen', .2 + i * .075), .5) * (1 - E(on('asks', -.6 + hash(i) * .4), .4)), a = (1.12 + i / 25 * .76) * Math.PI, R = 370 + ((i * 7) % 5) * 62, ex = x + Math.cos(a) * R * 1.15, ey = 690 + Math.sin(a) * R * .95, dx = x - ex, dy = 560 - ey, l = Math.hypot(dx, dy); return put(ex, ey, q * (.8 + hash(i) * .8), eye(0, 0, 32, { look: dx / l, lookY: dy / l, blink: blinkNow(i) })) })
    return s
  }
  const pair = (o = {}) => { // he asks one of them
    const T = E(on('foot', .7), .6), sw = B(on('foot', .75), .7), shrug = span(on('what', -.1), off('what', .25), .25)
    return bg(C.ink) + dots('pr', -20, 0, 1320, 760, '#2A2D38', (u, v) => 1 - v * 1.2) + floor(790, '#0E0F12', '#000000') +
      beam(mix(380, 400, T), -40, 380, 850, 260 * (1 - .18 * T)) + (sw > 0 ? beam(900, -40, 900, 850, 230 * sw, C.orange) : '') +
      put(380, 850, 1.7, cut(pigeon({ ...LOOK, look: .6, lookY: -.1 + T * .7, say: span(on('did'), off('did', -.1), .12) * Math.abs(sin(13)), brow: 1 - T, tilt: span(on('did', -.1), off('did'), .2) * 7 + T * 8 }))) +
      put(900, 850, -1.7, cut(pigeon({ c: blend(C.blue, C.cream, sw), d: blend(C.deep, C.lilac, sw), leg: C.orange, thread: E(on('foot', -.3), .5), look: mix(.5, .2, T), lookY: span(on('foot', -.1), 99, .3) * .95, tilt: shrug * -14 + span(on('foot', -.1), 99, .3) * 16, say: (span(on('what'), off('what'), .1) + span(on('foot'), off('foot'), .1)) * Math.abs(sin(12)), squash: shrug * .05, blink: 0, wide: shrug }))) +
      bubble(470, 360, 250, 170, C.cream, span(on('did', .05), on('what', .1), .35, .3) , eye(-46, 0, 34, { look: sin(5, .8) }) + put(54, 8, .9, loaf()), 1) + bubble(810, 350, 190, 170, C.cream, span(on('what', .05), on('foot'), .3), num(0, 46, 140, '?', C.blue), -1) + bubble(810, 350, 240, 170, C.cream, span(on('foot', .1), on('title', -.4), .35), line('M-70 10 q20 -50 40 0 t40 0 t40 0 t24 -14', C.orange, 15), -1)
  }
  // From above: the pool of light turns into a circle, and there is one round everybody.
  const SPOT = [[640, 480], [250, 230], [1010, 220], [1060, 690], [230, 720], [640, 150], [640, 830], [420, 430], [880, 450], [60, 470], [1230, 440], [420, 60], [850, 930], [60, 60], [1230, 930], [90, 950], [1190, 40], [400, 900], [850, 40]]
  const topper = (i, me) => { const c = me ? C.cream : [C.blue, C.lilac, C.orange][i % 3], k = C.ink, a = sin(.9, 16, i * 2) + i * 47; return g(`rotate(${a})`, (i % 2 === 0 ? shape('M0 40 L-20 104 H20Z', k) : line(`M0 40 Q${sin(3, 20, i)} 80 10 112`, c, 9)) + `<ellipse rx="37" ry="50" fill="${c}"/>` + (i % 2 === 0 ? shape('M-10 -66 L0 -98 L10 -66Z', k) : shape('M-20 -50 L0 -100 L20 -50Z', c) + circ(0, -98, 7, k) + circ(-25, -46, 17, k) + circ(25, -46, 17, k)) + circ(0, -48, 27, c) + circ(-13, -60, 5, k) + circ(13, -60, 5, k) + (me ? shape('M-58 -24 Q0 -52 58 -24 V12 Q0 -16 -58 12Z', C.rust) + shape('M-50 -18 Q0 -42 50 -18 V4 Q0 -20 -50 4Z', C.yellow) + circ(0, -48, 25, c) + shape('M-9 -66 L0 -96 L9 -66Z', k) + circ(-12, -58, 5, k) + circ(12, -58, 5, k) : '')) }
  const above = () => {
    const tip = E(off('title', 1.45), 1.5), z = key([on('limp', -.5), 1], [on('limp', .5), 2.5], [off('said', .1), 2.5], [on('sure', .7), 1.02], [on('glare'), 1.12]), cx = key([on('limp', -.5), 640], [on('limp', .5), 250], [on('said', -.5), 250], [on('said', .4), 1010], [off('said', .1), 1010], [on('sure', .7), 640]), cy = key([on('limp', -.5), 480], [on('limp', .5), 250], [on('said', -.5), 250], [on('said', .4), 180], [off('said', .1), 180], [on('sure', .7), 480])
    const zz = z * mix(1.9, 1, tip), paving = many(15, (i) => line(`M-200 ${i * 90 - 120} H1480`, '#262933', 4)) + many(20, (i) => line(`M${i * 90 - 220} -200 V1160`, '#262933', 4))
    let s = bg(C.ink) + `<g transform="translate(640 480) scale(${zz}) translate(${-cx} ${-cy})">` + fade(tip, paving)
    let late = ''
    SPOT.forEach(([x, y], i) => {
      const q = i ? B(on('everyone', (HI ? .9 : 1.5) + i * .085), .7) : 1, ry = i ? 1 : mix(.2, 1, tip), R = (i ? 108 : 118) * q
      s += `<ellipse cx="${x}" cy="${y}" rx="${R}" ry="${R * ry}" fill="${C.yellow}"/>` + `<ellipse cx="${x}" cy="${y}" rx="${R * 1.16}" ry="${R * 1.16 * ry}" fill="none" stroke="${C.yellow}" stroke-width="5" stroke-dasharray="2 15" stroke-linecap="round"/>`
      const away = i ? .35 + .65 * cl(q) : 1
      if (i === 1) { const w = NOW * 2.4; s += many(7, (k) => { const a = (k * 30 - 200) * Math.PI / 180, o = cl(1 - Math.abs(((NOW * 1.6) % 7) - k) / 2.4); return fade(o * E(on('limp', -.2), .5), put(x + Math.cos(a) * 78, y + Math.sin(a) * 78, .8, `<ellipse rx="${k % 2 ? 5 : 12}" ry="${k % 2 ? 8 : 16}" fill="${C.orange}"/>`, k * 30 - 110)) }) }
      s += put(x, y, (i ? .8 : 1) * (i ? away : mix(.001, 1, E(off('title', 1.9), .7))) * (fadeIn(i, q)), topper(i, !i), i === 1 ? sin(4.8, 11) : 0)
      if (i === 2) { const b = span(on('said', -.1), off('said', .4), .5); late += put(x + 20, y - 62, b * .56, bubble(0, 0, 250, 150, C.cream, 1, line('M-80 -10 q20 -40 40 0 t40 0 t40 0 t30 -10', C.ink, 9) + draw('M-84 6 L84 -22', C.orange, 15, (NOW * .7) % 1.3))) }
      const sure = E(on('sure', .5 + i * .06), .5)
      if (sure > 0) s += many(6, (k) => { const a = k * 60 * Math.PI / 180 + NOW * .25 + i, r = 122; return put(x + Math.cos(a) * r, y + Math.sin(a) * r, sure, eye(0, 0, 13, { look: -Math.cos(a), lookY: -Math.sin(a), blink: blinkNow(i * 6 + k) })) })
    })
    return s + late + '</g>'
  }
  const fadeIn = (i, q) => i ? cl(q * 1.4) : 1
  // A light in your eyes. Who is out there?
  const glare = () => {
    const q = E(on('glare', -.1), 1), blind = key([on('glare', .6), 0], [during('glare', .55), 1], [off('glare', .5), 1]), R = 300 + blind * 900
    return bg(C.ink) + many(7, (i) => put(130 + i * 172, 900 + (i % 2) * 40, (i < 3 ? 1 : -1) * 1.25, shadow(i, blend(C.blue, C.yellow, blind), blend(C.ink, C.yellow, blind * .96), { look: cl((3 - i) * .4, -1, 1), blink: 0 }))) +
      many(18, (i) => shape(`M640 300 L${640 + Math.cos((i * 20 + NOW * 7) * Math.PI / 180) * 1500} ${300 + Math.sin((i * 20 + NOW * 7) * Math.PI / 180) * 1500} L${640 + Math.cos((i * 20 + 9 + NOW * 7) * Math.PI / 180) * 1500} ${300 + Math.sin((i * 20 + 9 + NOW * 7) * Math.PI / 180) * 1500}Z`, C.yellow, `opacity="${.25 + blind * .5}"`)) + halo(640, 300, R * q, C.yellow) + circ(640, 300, (150 + blind * 260) * q, C.cream) + many(3, (i) => ring(640, 300, (230 + i * 100 + blind * 260 + sin(3, 12, i)) * q, C.cream, 6)) +
      fade(E(during('glare', .6), .5), put(480, 560, 2.3, num(0, 0, 130, '?', C.orange), sin(2, 6)) + put(820, 620, 1.7, num(0, 0, 130, '?', C.blue), sin(2.3, 8)) + put(660, 830, 1.5, num(0, 0, 130, '?', C.ink), sin(1.9, 8)))
  }
  // The T-shirt.
  const tee = (s = 1, c = C.orange) => put(0, 0, s, shape('M-50 -66 L-128 -26 L-102 34 L-70 20 V92 H70 V20 L102 34 L128 -26 L50 -66 Q0 -34 -50 -66Z', c) + circ(0, 24, 37, C.yellow) + circ(-13, 14, 5, C.ink) + circ(13, 14, 5, C.ink) + line('M-19 30 q19 22 38 0', C.ink, 6))
  const WEAR = shape('M-76 -66 C-90 -130 -66 -176 -28 -196 L66 -190 C84 -160 92 -110 88 -58 Q8 -40 -76 -66Z', C.orange) + circ(26, -112, 32, C.yellow) + circ(16, -120, 4.5, C.ink) + circ(37, -120, 4.5, C.ink) + line('M10 -106 q17 18 32 0', C.ink, 6)
  const student = (o = {}) => rat({ c: C.cream, d: '#E4D6BA', wear: WEAR, ...o })
  const shirt = () => {
    const dress = E(on('shirt', 3.0), .6), door = E(during('shirt', .62), .8), go = E(during('shirt', .66), 1.5), yr = span(on('shirt', .3), on('shirt', 2.9), .5), inA = O(on('shirt', .1), .8)
    return bg(C.lilac) + dots('sh', 0, 500, 1280, 460, C.plum, (u, v) => v * .7) + put(640, 330 - 60 * inA, yr, num(0, 60, 330, '2000', C.ink)) +
      (door > 0 ? rect(1280 - 420 * door, 120, 600, 760, C.ink, 20) + many(9, (i) => put(930 + (i % 3) * 150 + (1 - door) * 420, 520 + (i / 3 | 0) * 130, .001 + .9 * door, eye(-20, 0, 20, { look: -.8 }) + eye(26, 0, 20, { look: -.8, blink: blinkNow(i) }))) : '') +
      put(mix(520, 560, go), 860, 1.75, cut((dress > .5 ? student : rat)({ c: C.cream, d: '#E4D6BA', look: mix(-.1, .9, door), lookY: mix(.5, 0, door), tilt: dress > .5 ? -4 : 6, brow: 1, walk: go > 0 && go < 1 ? NOW * 8 : undefined, squash: hit(on('shirt', 3.3), .2) * .14, mouth: span(on('shirt', 3.2), on('shirt', 4.2), .2) * .6 }))) +
      (dress < .98 ? put(mix(1500, 860, inA) - dress * 265, mix(430, 420, inA) + dress * 245 + sin(2, 12), (1.5 + .2 * sin(3)) * (1 - dress * .1), cut(tee(1)), sin(2.2, 7) * (1 - dress)) : '')
  }
  // The room, head by head. He guesses twelve of twenty-four. It was five.
  const SAW = [4, 9, 14, 17, 22], GUESS = [0, 2, 4, 5, 7, 9, 11, 14, 16, 17, 20, 22], crowd = () => {
    const real = NOW > on('quarter', -.1), n = real ? SAW.length : GUESS.length
    return bg(C.blue) + dots('cr', 0, 0, 1280, 960, C.deep, (u, v) => v * .6) + put(190, 900, 1.5, cut(student({ look: .7, lookY: -.3, brow: real ? 0 : 1, mouth: real ? .4 * span(on('quarter', .8), 99) : 0 }))) +
      many(24, (i) => {
        const x = 480 + (i % 6) * 136, y = 200 + (i / 6 | 0) * 190, a = B(on('half', -.5 + i * .025), .5), k = GUESS.indexOf(i), j = SAW.indexOf(i)
        const think = k < 0 ? 0 : B(during('half', .5) + k * .09, .45), lose = j < 0 ? E(on('quarter', .1 + k * .1), .4) : 0, lit = think * (1 - lose), sure = j < 0 ? 0 : B(during('quarter', .55) + j * .1, .6)
        return put(x, y, a * (1 + .1 * sure), circ(0, 0, 62, blend(blend(C.deep, C.yellow, lit), C.orange, sure)) + put(0, 0, 1, circ(-20, -42 + 6, 15, C.ink) + circ(24, -36, 15, C.ink) + eye(-15, 2, 15, { look: lit > .5 ? -.9 : Math.cos(i * 2.4 + NOW * .6), lookY: lit > .5 ? .1 : .6, blink: lit > .5 ? 0 : blinkNow(i) }) + eye(19, 2, 15, { look: lit > .5 ? -.9 : Math.cos(i * 2.4 + NOW * .6), lookY: lit > .5 ? .1 : .6, blink: lit > .5 ? 0 : blinkNow(i) }) + (sure > .2 ? circ(2, 32, 9, C.ink) : line('M-8 30 h20', C.ink, 5))))
      }) + put(190, 300, span(during('half', .62), on('quarter', .1), .5, .35), num(0, 60, 250, '½', C.yellow)) + put(190, 300, B(during('quarter', .5), .6), num(0, 60, 200, '&lt;¼', C.orange)+'')
  }
  // Wear it a while, and the light in your own head goes down.
  const waiting = () => {
    const calm = key([on('wait', 1.5), 0], [off('used'), 1]), fast = key([on('wait', .8), 0], [off('used'), 9]), lamp = 1 - calm * .72
    return bg(blend(C.ink, C.lilac, calm)) + dots('wt', 0, 600, 1280, 360, C.ink, (u, v) => v * .5) + beam(560, -40, 560, 800, 330 * lamp, C.yellow, 1) + rect(330, 786, 470, 26, C.rust, 10) + rect(370, 806, 26, 90, C.rust) + rect(734, 806, 26, 90, C.rust) +
      put(560, 788, 1.55, cut(student({ lookY: mix(.95, 0, calm), look: mix(.1, .6, calm), tilt: mix(20, -2, calm), brow: 1 - calm, lid: calm * .35, tail: sin(3, 8) }))) + put(1010, 270, B(on('wait', .3)), cut(clock(0, 0, 132, fast, fast * 60 % 60))) +
      // how many he thinks will look
      many(8, (i) => { const gone = E(during('used', .35 + i * .07), .5), a = B(on('used', -.9 + i * .08), .5) * (1 - gone * (i < 6 ? 1 : 0)); return put(110 + (i % 2) * 110, 250 + (i >> 1) * 140, a, eye(0, 0, 42, { look: .9, lookY: .3, blink: blinkNow(i) })) })
  }
  const same = () => { // two of him, one shirt. Only his own stare is different.
    const half = (side, stare) => { const x = side < 0 ? 320 : 960; return rect(side < 0 ? -40 : 640, -40, 680, 1040, side < 0 ? C.ink : C.yellow) + (side < 0 ? beam(x, -40, x, 840, 260 + sin(3, 8)) : '') + put(x, 840, 1.6, cut(student({ lookY: side < 0 ? .95 : 0, look: side < 0 ? 0 : .5, tilt: side < 0 ? 22 : -3, brow: side < 0 ? 1 : undefined, seed: 5 + side }))) }
    const sl = O(on('same', -.1), .8), tees = span(on('same', .2), during('same', .45), .5), st = E(during('same', .5), .7)
    return g(`translate(${-700 * (1 - sl)} 0)`, half(-1)) + g(`translate(${700 * (1 - sl)} 0)`, half(1)) + rect(634, 0, 12, 960, C.cream) + put(320, 250, tees * 1.1, tee()) + put(960, 250, tees * 1.1, tee()) + put(640, 250, B(on('same', .5)) * tees, circ(0, 0, 66, C.cream) + line('M-28 -14 h56 M-28 14 h56', C.ink, 15)) +
      put(320, 220, st, eye(0, 0, 118 + sin(4, 7), { lookY: .8 })) + put(960, 220, st, eye(0, 0, 40, { lookY: .2, look: .6, lid: .45 }))
  }
  // What was the person next to you wearing yesterday?
  const yday = () => {
    const t = NOW, w0 = during('yesterday', .5), k = Math.floor(Math.max(0, t - w0) / .42), blank = E(on('neither', -.3), .5), both = E(on('neither', HI ? 1.2 : 1.05), .5), flick = Math.exp(-(((t - w0) % .42 + .42) % .42) * 9) * (t > w0 && blank < 1 ? 1 : 0)
    const HATS = ['', shape('M-60 -86 H64 L40 -100 C40 -170 -36 -170 -36 -100Z', C.blue), line('M-60 10 Q0 44 62 12 M30 22 V90', C.orange, 24), shape('M-50 -90 L0 -200 L50 -90Z', C.ink) + circ(0, -200, 16, C.cream), shape('M-76 -92 Q0 -120 80 -92 Q60 -108 44 -112 L36 -160 H-32 L-42 -112Z', C.rust), line('M-14 -40 h26 M34 -40 h26', C.ink, 30)]
    const c = [C.cream, C.blue, C.orange, C.cream, C.lilac, C.orange][k % 6]
    return bg(C.yellow) + dots('yd', 0, 480, 1280, 480, C.gold, (u, v) => v * .9) + beam(360, -60, 360, 850, 250 * span(on('yesterday', .3), on('neither'), .5), C.cream) +
      put(360, 850, 1.6, cut(pigeon({ bread: 1, look: .8 * (1 - both), lookY: blank * -.6 * (1 - both), tilt: -8 * both + 5 * sin(1.4) * blank, brow: blank }))) +
      (blank < 1 ? fade(1 - blank, put(900, 850, [-1.6, 1.6 + flick * .1], cut(pigeon({ c, d: C.deep, hat: HATS[k % 6], look: .5, squash: flick * .08 })))) : '') + 
      fade(blank, put(900, 850, -1.6, shadow(1, C.gold, C.ink, { look: .4 - both * .4, tilt: both * 12 }))) + put(900, 250, blank * (1 + .05 * sin(4)), num(0, 60, 260, '?', C.orange)) + put(360, 200, both * (1 + .05 * sin(4, 1, 2)), num(0, 60, 260, '?', C.blue))
  }
  // Follow the light up, and see who is holding it.
  const mine = () => {
    const up = key([on('yours', .2), 0], [during('yours', .62), 1]), click = off('off', -.5), dark = NOW > click, day = E(click + .25, 1.3), cam = up * 760
    return bg(blend(C.ink, C.ground, day)) + (day > 0 ? morph(640, 480, day * 1100, 'blob', 'dot', day, C.ground) : '') + `<g transform="translate(0 ${cam})">` + (dark ? '' : shape(`M${740} -250 L${800} -200 L${900} 860 H160Z`, C.yellow, 'opacity=".4"') + `<ellipse cx="530" cy="850" rx="370" ry="70" fill="${C.yellow}"/>`) +
      put(530, 850, 1.5, cut(pigeon({ bread: 1, lookY: -1, look: .4, tilt: -22 }))) +
      rect(820, -60, 620, 60, day > .5 ? C.ink : '#2B2E38', 0) + put(1010, -60, -1.55, cut(pigeon({ bread: 1, look: .6, lookY: dark ? -.3 : .8, tilt: dark ? 0 : 14, wide: dark ? .3 : 0 }))) +
      g(`translate(800 -210) rotate(${mix(28, 24, hit(click, .2))})`, line('M50 30 L120 120', C.orange, 18) + shape('M-70 60 L-40 -50 H40 L70 60Z', C.orange) + rect(-26, -84, 52, 40, C.orange, 12) + `<ellipse cy="60" rx="70" ry="18" fill="${dark ? C.sand : C.cream}"/>`) + '</g>'
  }
  const morning = () => { // no light. A street, and two who share some bread.
    const t0 = off('off', .9), t = NOW - t0, w = NOW * 7.5, x = -200 + t * 190, stop = cl(t / 3), px = mix(-160, 470, out(stop)), bite = E(t0 + 2.2, .5)
    return bg(C.ground) + sunny(1010, 240, 92, C.orange) + g('translate(0 40)', houses(0, C.lilac, C.cream, () => 0, 6)) + floor(740, C.yellow, C.gold) + many(4, (i) => put(150 + i * 330 + (i % 2 ? -1 : 1) * t * 34, 770, (i % 2 ? -1 : 1) * .85, shadow(i, C.blue, C.cream, { walk: w + i }))) +
      put(px, 870, 1.45, cut(pigeon({ bread: 1, walk: stop < .96 ? w : undefined, look: .7, tilt: -4, squash: hit(t0 + 2.9, .2) * .05 }))) + put(mix(1420, 830, out(stop)), 870, -1.45, cut(pigeon({ c: C.cream, d: C.orange, leg: C.ink, thread: 1, walk: stop < .96 ? w : undefined, look: .5, tilt: bite * 14 * Math.abs(sin(6)) }))) + put(mix(560, 690, bite), mix(700, 850, bite * bite), bite * .8, shape('M-30 20 L-26 -24 L8 -32 L34 -6 L22 24Z', C.yellow) + line('M-30 20 L-26 -24 L8 -32', C.rust, 11))
  }
  const fall = () => { // the accident
    const drop = P(on('accident', .2), 1.15) ** 2, land1 = on('accident', 1.35), on_ = NOW > land1, spin = B(land1, .9), up = E(on('bread', -.4), .6), wob = sin(9, 10) * hit(land1, .9)
    return bg(C.blue) + houses(0, C.deep, C.night) + floor(700, C.night, C.ink) + folk(C.lilac, C.ink, 0) +
      put(250, 790, 1.18, cut(pigeon({ bread: on_ ? mix(.5, 1, spin) : 0, lookY: on_ ? .9 * (1 - E(on('past', -.3), .4)) : -1 * P(.9, .4), look: on_ ? sin(6, .8) * hit(land1, 1.5) : .1, tilt: wob + (on_ ? 0 : -14 * P(.9, .4)), squash: hit(land1, .25) * .3, brow: on_ ? 1 : undefined, walk: undefined }))) +
      (on_ ? '' : put(mix(620, 250, drop), mix(-140, 560, drop), 1.18, slice(1), 520 * (1 - drop))) + (on_ ? many(9, (i) => { const q = P(land1, .8), a = i / 9 * Math.PI * 2; return q >= 1 ? '' : put(250 + Math.cos(a) * 330 * out(q), 600 + Math.sin(a) * 200 * out(q) + q * q * 200, 1 - q, rect(-9, -9, 18, 18, i % 2 ? C.yellow : C.orange, 4)) }) : '')
  }
  const zoomIn = (s, x, y, f) => g(`translate(${x} ${y}) scale(${s}) translate(${-x} ${-y})`, f)
  return {
    scenes: [
      [0, () => zoomIn(key([0, 1.7], [on('bread', .2), 1.7], [off('bread', .6), 1]), 130, 830, fall())],
      [on('past', -.1), () => street()],
      [on('asks', .9), pair, [TURN.wave(C.blue, C.yellow, 1), 1]],
      [off('title', .9), above, [TURN.cut, .1]],
      [on('glare'), glare, [TURN.iris(640, 480, C.yellow), 1]],
      [on('shirt', -.35), shirt, [TURN.wave(C.cream, C.orange, 2), 1.3]],
      [on('half', -.25), crowd, [TURN.iris(1100, 500, C.ink), .9]],
      [on('wait', -.3), waiting, [TURN.wave(C.orange, C.yellow, -1), 1.1]],
      [on('same', -.1), same, [TURN.melt, .5]],
      [on('yesterday', -.3), yday, [TURN.iris(960, 220, C.orange), 1]],
      [on('yours', -.1), mine, [TURN.wave(C.orange, C.blue, -2), 1.1]],
      [off('off', 1), morning, [TURN.melt, .8]]
    ],
    over: () => titleCard(on('title', -.15), off('title', 1.35), [say('The Spotlight', 'स्पॉटलाइट'), say('Effect', 'इफ़ेक्ट')], C.blue, C.cream, C.yellow),
    sounds: () => [
      ['swing', .7, .5], ['tuck', on('accident', 1.33), 1], ['knock', on('accident', 1.36), .8], ['lamp', on('light', .13), 1.2], ...[0, 1, 2, 3, 4, 5].map((i) => ['knock', on('seen', .25 + i * .32), .14, i % 2 ? .5 : -.5, 1.7]), ['wings', on('tonight', .2), .4, -.4], ['wings', on('tonight', 1), .35, .5],
      ['pull', on('asks', .35), .45], ['lamp', on('foot', .73), 1.2, .4], ['page3', on('title', -.1), .7], ['stroke', on('title', .65), .5], ['page3', off('title', 1.35), .6], ['fly', on('above', .1), .4], ...Array.from({ length: 9 }, (_, i) => ['light', on('everyone', (HI ? .9 : 1.5) + i * .17), .45, (i % 5 - 2) / 3, 1 + i * .04]),
      ['swish1', on('limp', -.3), .4], ['swish2', on('said', -.3), .4], ['swish3', on('sure', -.2), .4], ['pull', on('glare', -.3), .5], ['sheet', on('shirt', .1), .7], ['sheet', on('shirt', 3), .8], ['knock', during('shirt', .62), .9], ['fly', on('half', -.6), .4], ...GUESS.map((_, i) => ['light', during('half', .5) + i * .09, .28, 0, 1.3]), ...[0, 1, 2, 3, 4, 5, 6].map((i) => ['knock', on('quarter', .15 + i * .14), .3, 0, 1.6]), ['bell', during('quarter', .55), .12, 0, 2],
      ['pull', on('wait', -.7), .4], ...Array.from({ length: 16 }, (_, i) => ['light', on('wait', .8 + i * .5), .16, .4, 1.6]), ['slide', on('same', -.1), .6], ['swish2', during('same', .5), .5], ['fly', on('yesterday', -.6), .4], ...Array.from({ length: 6 }, (_, i) => ['page3', during('yesterday', .5) + i * .42, .3, .3, 1.5]), ['swing', on('neither', -.2), .5], ['pull', on('yours', -.4), .5], ['lamp', off('off', -.5), 1.5], ['light', off('off', -.48), 1], ['tuck', off('off', 3.2), .5]
    ]
  }
})
