/* The Curse of Knowledge. A tap is a dot on a flat line. The tune is how high each dot stands, and that part never leaves his head. */
film(() => {
  // Twinkle Twinkle: how many steps up each note is, and the beat it falls on.
  const UP = [0, 0, 7, 7, 9, 9, 7, 5, 5, 4, 4, 2, 2, 0], ON = [0, 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 12, 13, 14], BT = .38
  const from = { guess: off('guess', .55), louder: off('louder', .35), head: off('head', .75), again: off('again', .5), whistles: off('whistles', .15), oh: off('oh', .55) }
  const at = (k, i) => from[k] + ON[i] * BT, LEN = { louder: 7, whistles: 7 }, notes = (k) => Array.from({ length: LEN[k] ?? 14 }, (_, i) => at(k, i))
  const peck = (...k) => Math.max(0, ...k.flatMap(notes).map((t) => { const d = (NOW - t) / (NOW < t ? .15 : .2); return Math.abs(d) < 1 ? Math.cos(d * Math.PI / 2) ** 2 : 0 }))
  const X = (i) => 128 + ON[i] * 73, Y = (i) => 610 - UP[i] * 36
  const spark = (x, y, s, c = C.yellow) => put(x, y, s, star(0, 0, 40, c, 5, .5, sin(1.3, 9, x)))
  /** The tune as a picture. lit(i) is how far each star has climbed, base(i) how much of its dot is there. */
  const hill = (lit, base, c = C.yellow, dot = C.orange, y0 = 700) => many(14, (i) => { const q = lit(i), b = base(i), y = mix(y0, Y(i), q); return (q > .01 ? line(`M${X(i)} ${y0} V${y}`, dot, 5, 'stroke-dasharray="1 15"') : '') + circ(X(i), y0, 15 * b, dot) + (q > .01 ? spark(X(i), y, cl(q * 1.5) * (1 + .1 * sin(3, 1, i)), c) : '') })
  const mini = (s, c = C.orange, dot = C.blue) => g(`scale(${s}) translate(-640 -500)`, hill(() => 1, () => 1, c, dot))
  const tin = (s = 0) => rect(-62, 92, 124, 20, C.rust, 8) + rect(-46, 110, 16, 90, C.rust) + rect(30, 110, 16, 90, C.rust) + g(`translate(0 92) scale(${1 + s * .1} ${1 - s * .14}) translate(0 -92)`, rect(-48, -12, 96, 104, C.blue, 8) + rect(-48, 20, 96, 34, C.cream) + `<ellipse cy="-12" rx="48" ry="13" fill="${C.sand}"/>` + `<ellipse cy="-12" rx="36" ry="8" fill="${C.ink}" opacity=".25"/>`)
  const cloud = (k = 1) => shape('M-62 6 a30 30 0 0 1 12 -56 a42 42 0 0 1 78 -6 a30 30 0 0 1 34 62Z', C.blue) + many(4, (i) => line(`M${-42 + i * 28} ${24 + ((NOW * 60 + i * 17) % 26)} l-6 16`, C.blue, 8))
  const doorway = () => rect(-38, -66, 76, 128, C.rust, 6) + circ(20, 2, 6, C.yellow) + line('M-64 -30 l-16 -10 M-66 0 h-20 M-64 30 l-16 10', C.orange, 8)

  /* Two rooms and the wall between them. */
  const rooms = (o = {}) => {
    const k = peck(...(o.taps ?? [])), lo = o.loud ?? 0, gap = o.gap ?? 0, her = { c: C.cream, d: '#E4D6BA', look: .7, lookY: -.1, seed: 2, ...(o.her ?? {}) }, him = { tilt: 33 * k, squash: -.02 * k, look: .5, ...(o.him ?? {}) }
    let s = rect(-40, -40, 680, 1040, C.yellow) + rect(640, -40, 680, 1040, C.blue) + dots('rl', 0, 480, 640, 480, C.gold, (u, v) => v * .8) + dots('rr', 640, 480, 640, 480, C.deep, (u, v) => v * .8)
    s += rect(-40, 822, 680, 200, C.orange) + rect(640, 822, 680, 200, C.night) + rect(1076, 46, 156, 138, C.night, 10) + moonShape(1154, 116, .62, C.cream) + line('M420 -20 V112', C.ink, 7) + shape('M350 176 Q420 62 490 176Z', C.orange) + circ(420, 184, 22, C.cream) + `<ellipse cx="420" cy="824" rx="250" ry="14" fill="${C.rust}"/>` + rect(70, 96, 130, 160, C.cream, 6) + circ(135, 160, 30, C.orange) + line('M92 220 h86', C.blue, 12) + line('M1230 824 V560 h-90 M1140 560 h110', C.deep, 16) + rect(1150, 470, 22, 82, C.orange, 4) + rect(1178, 490, 26, 62, C.lilac, 4) + rect(1210, 462, 20, 90, C.cream, 4)
    s += put(178, 824, 1.18, cut(crow(him))) + put(484, 624, 1, cut(tin(k)))
    if (k > .4) s += many(5, (i) => { const a = (-150 + i * 30) * Math.PI / 180, r = 66 + 26 * k * (1 + lo); return line(`M${484 + Math.cos(a) * r} ${606 + Math.sin(a) * r * .8} l${Math.cos(a) * (22 + lo * 22)} ${Math.sin(a) * (22 + lo * 22)}`, C.orange, 9 + lo * 5) })
    // The wall, and the window that opens in it at the end.
    s += gap > 0 ? rect(616, -40, 48, 440 - 0, C.ink) + rect(616, mix(400, 690, gap), 48, 500, C.ink) + rect(600, mix(396, 690, gap), 80, 18, C.rust, 6) : rect(616, -40, 48, 1040, C.ink)
    s += put(990, 824, -1.25, cut(rat(her)))
    for (const key of o.taps ?? []) notes(key).forEach((t) => { const d = NOW - t; if (d < 0) return; const x = 520 + d * 300, big = (key === 'louder' ? 1.7 : 1) * O(t, .25), away = cl((1290 - x) / 120); if (x < 1290) s += circ(x, 470, 15 * big * away, x > 640 ? C.cream : C.orange) + (x > 616 && x < 664 ? circ(x, 470, 22, C.orange) : '') })
    return s + (o.more ?? '')
  }
  const zoom = (z, x, y, s) => g(`translate(${mix(x, 640, 0)} ${y}) scale(${z}) translate(${-x} ${-y})`, s)
  const guessing = () => {
    const open = E(on('no', .25), 1.3), huff = span(on('easiest', -.1), off('easiest', .2), .35), wet = span(on('rain', -.05), on('louder', .1), .35), knock = span(on('door', -.05), on('easiest', .1), .35), t = NOW
    const s = rooms({ taps: ['guess', 'louder'], loud: NOW > on('louder') ? 1 : 0,
      him: { tilt: 33 * peck('guess', 'louder') + huff * (-10 + sin(9, 7)) + span(on('rain'), on('louder'), .3) * -6, look: .5, lid: .5 * span(off('rain', -.1), on('louder', .2), .25), squash: huff * Math.abs(sin(8)) * .05, say: huff * Math.abs(sin(11)) * .8 },
      her: { tilt: -8 * (wet + knock) + sin(1.2, 3), look: .8, lookY: wet ? -.7 : -.1, mouth: (span(on('rain'), off('rain'), .1) + span(on('door'), off('door'), .1)) * Math.abs(sin(12)) * .7, brow: wet || knock ? 1 : undefined, wide: knock * .6 },
      more: bubble(905, 440, 230, 180, C.cream, wet, cloud(), 1) + bubble(905, 440, 230, 180, C.cream, knock, doorway(), 1) + (huff > 0 ? many(3, (i) => put(150 + i * 70, 300 - i % 2 * 40 + sin(6, 8, i), huff, line('M-18 -18 L18 18 M18 -18 L-18 18', C.orange, 12), i * 30)) : '') })
    return zoom(mix(1.75, 1, open), mix(330, 640, open), mix(700, 480, open), s)
  }
  /* Inside his head. */
  const inside = () => {
    const k = 'head', beat = peck(k), q = (i) => B(at(k, i) - .02, .5), b = (i) => B(at(k, i) - .06, .25)
    return bg(C.night) + dots('in', 0, 0, 1280, 960, C.ink, (u, v) => .75 - v * .8) + halo(1010, 250, 300, C.deep) + circ(1010, 230, 92, C.cream) + circ(975, 205, 16, C.sand) + circ(1035, 262, 24, C.sand) +
      many(34, (i) => put(hash(i) * 1280, hash(i + 40) * 600, .5 + .5 * Math.abs(sin(1.5, 1, i * 2)), circ(0, 0, 4 + hash(i + 3) * 4, C.lilac))) + `<ellipse cx="640" cy="1040" rx="900" ry="290" fill="${C.orange}"/>` + `<ellipse cx="640" cy="1075" rx="900" ry="290" fill="${C.rust}"/>` +
      g('translate(0 -40)', hill(q, b)) + put(640, 905 - beat * 22, [.62 + beat * .03, .62 - beat * .03], cut(crow({ c: C.cream, d: C.yellow, k: C.ink, leg: C.cream, tilt: -14 + sin(4.1, 9), say: .3 + beat * .5, look: .2, blink: beat > .3 ? 1 : 0 }))) +
      many(5, (i) => { const u = (NOW * .28 + i / 5) % 1; return fade(1 - u, put(560 - u * 190 + sin(2, 20, i), 860 - u * 130, .55, circ(0, 0, 13, C.yellow) + line('M11 0 V-52 q22 6 26 26', C.yellow, 8), sin(3, 12, i))) })
  }
  /* What gets through the wall. */
  const wall = () => {
    const show = B(on('whole', .1), .7), t0 = on('whole', .2), cross_ = on('flat', HI ? .5 : .4), k = Math.max(0, ...Array.from({ length: 30 }, (_, i) => 1 - Math.abs(NOW - t0 - i * .5) / .15)), fall = (i) => P(cross_ + 1.5 + i * .09, .9)
    const pass = Array.from({ length: 30 }, (_, i) => { const d = NOW - t0 - i * .5, x = 520 + d * 300; return d < 0 || x > 1280 ? '' : circ(x, 560, 15 * cl((1290 - x) / 120), x > 640 ? C.cream : C.orange) }).join('')
    const go = E(cross_, 1), s = .30, hx = 365, hy = 232
    const stars = many(14, (i) => { const u = io(P(cross_ + i * .05, 1)), f = fall(i), x0 = hx + (X(i) - 640) * s, y0 = hy + (Y(i) - 430) * s, x = mix(x0, 590, u) - f * (30 + hash(i) * 120), y = y0 - Math.sin(u * Math.PI) * 30 + f * f * (800 - y0) ; return put(x, Math.min(y, 806 - hash(i) * 14), .5 * show, star(0, 0, 40, i % 2 ? C.orange : C.rust, 5, .5), f * 260 * (hash(i) - .5)) })
    return rooms({ him: { tilt: 33 * cl(k), blink: NOW < cross_ ? .9 : undefined, look: .6, lookY: span(cross_ + 1.2, 99) * .8, lid: 0 }, her: { look: .8, lookY: -.1, tilt: sin(1.4, 5), brow: 1 },
      more: fade(1, put(300, 412, show * (1 - E(cross_ + 1.1, .4)), rect(-170, -292, 470, 236, C.cream, 90) + circ(10, -34, 20, C.cream) + circ(-6, -4, 11, C.cream))) + stars + pass + bubble(905, 440, 300, 130, C.cream, B(on('flat', 1.1), .6), many(5, (i) => circ(-88 + i * 44, 0, 11, C.ink)), 1) })
  }
  /* The study. */
  const study = () => {
    const yr = span(on('study', .2), during('study', .42), .5), act = E(during('study', .4), .8), k = Math.max(0, ...Array.from({ length: 24 }, (_, i) => 1 - Math.abs(NOW - during('study', .5) - ON[i % 14] * .3 - (i / 14 | 0) * 4.6) / .12)), y = 720
    return bg(C.lilac) + dots('st', 0, 520, 1280, 440, C.plum, (u, v) => v * .75) + put(640, 400, yr, num(0, 60, 380, '1990', C.ink)) +
      g(`translate(0 ${(1 - act) * 620})`, put(300, 900, 1.5, cut(rat({ c: C.orange, d: C.rust, look: .8, blink: .9 * (k > .3 ? 1 : 0), arm: [150, -96 - (1 - k) * 44], tilt: -4 + k * 5, mouth: .2 }))) + put(985, 900, -1.5, cut(pigeon({ c: C.cream, d: C.blue, look: .7, lookY: .5, tilt: 12 + sin(1.5, 4), brow: 1 }))) +
        cut(rect(400, y, 480, 34, C.ink, 14) + rect(450, y + 30, 28, 220, C.ink) + rect(800, y + 30, 28, 220, C.ink)) + many(7, (i) => { const d = NOW - during('study', .5) - i * .3, x = 560 + d * 190; return d < 0 || x > 900 ? '' : circ(x, 660, 12, C.ink) })) +
      put(250, 330, B(during('study', .62), .6), rect(-170, -120, 340, 210, C.cream, 80) + circ(20, 112, 18, C.cream) + g('translate(0 -14)', mini(.26))) + put(1020, 360, B(during('study', .8), .6), num(0, 60, 230, '?', C.ink), sin(2, 6))
  }
  const PICK = new Set(Array.from({ length: 120 }, (_, i) => i).sort((a, b) => hash(a + .7) - hash(b + .7)).slice(0, 60)), HIT3 = [37, 68, 101], songs = () => {
    const real = E(during('three', .68), .5), n = Math.round(60 * E(on('half', .5), 1.3)), fin = B(during('three', .78), .6)
    return bg(blend(C.blue, C.ink, real)) + dots('so', 0, 0, 1280, 960, C.deep, (u, v) => (1 - v) * .6) + many(120, (i) => {
      const col = i % 15, row = i / 15 | 0, x = 94 + col * 78, y = 92 + row * 78, a = B(on('half', -.5) + (col + row) * .022, .5), pick = PICK.has(i), lit = pick ? E(on('half', .5) + ((i * 37) % 60) * .02, .25) * (1 - E(during('three', .3) + ((i * 53) % 60) * .018, .25)) : 0, top = HIT3.includes(i) ? B(during('three', .72) + HIT3.indexOf(i) * .16, .6) : 0
      return put(x, y, a * (1 + top * .45), circ(0, 0, 32, blend(C.ink, '#2A2D38', real)) + ring(0, 0, 23, '#3A3E4C', 2) + circ(0, 0, 12, top > .2 ? C.orange : blend(blend('#565B6E', C.yellow, lit), '#3A3E4C', real * (1 - top))) + (lit > .05 ? ring(0, 0, 32, C.yellow, 6 * lit) : '') + (top > 0 ? ring(0, 0, 34, C.orange, 9 * top) : ''), NOW * 60)
    }) + put(640, 830, E(on('half', .4), .3) * (1 - E(during('three', .3), .4)), num(0, 60, 210, `${n}`, C.yellow)) + put(640, 830, fin, num(0, 64, 240, '3', C.orange)) + put(880, 850, cl(fin) + 0, num(0, 40, 90, '/ 120', C.cream))
  }
  /* The taps again, and nothing else. */
  const bare = () => {
    const k = 'again', seen = (i) => B(on('heard', .25) + i * .07, .6), beat = peck(k), run = NOW - from[k]
    return bg(C.ink) + dots('ba', 0, 560, 1280, 400, '#2A2D38', (u, v) => v * .9) + halo(640, 700, 560 * (.7 + .3 * beat), '#2A2D38') + line('M90 700 H1190', '#3A3E4C', 6) +
      many(14, (i) => { const p = hit(at(k, i), .16); return NOW < at(k, i) ? circ(X(i), 700, 7 * E(on(k, .3) + i * .05, .3), '#565B6E') : circ(X(i), 700, 15 + 26 * p, p > .15 ? C.cream : C.orange) + ring(X(i), 700, 20 + (NOW - at(k, i)) * 190, C.orange, Math.max(0, 7 - (NOW - at(k, i)) * 15)) }) +
      (NOW > on('heard') ? hill((i) => seen(i), () => 1) : '') + put(640, 300, span(on(k, .1), from[k] - .1, .4), shape('M-34 60 C-70 20 -64 -66 4 -72 C64 -70 74 -2 42 28 C22 48 30 84 -4 88 C-22 88 -30 76 -34 60Z', C.cream) + line('M-20 -14 C-10 -46 34 -44 34 -10 C34 14 8 12 12 38', C.ink, 9))
  }
  /* You walk through a door, and then there is no door. */
  const door = () => {
    const walk = key([on('curse', .7), 0], [during('curse', .52), 1]), shut = E(during('curse', .56), 1.1), back = E(during('curse', .74), .5), x = mix(230, 800, walk), edge = mix(560, -60, shut), moving = walk > 0 && walk < 1
    return bg(C.yellow) + dots('do', 0, 480, 1280, 480, C.gold, (u, v) => v * .9) + sunny(1010, 220, 80, C.orange) + `<clipPath id="dk"><rect x="-40" y="-40" width="${Math.max(0, edge + 40)}" height="1040"/></clipPath><g clip-path="url(#dk)">${bg(C.ink) + many(6, (i) => put(90 + (i % 3) * 170, 210 + (i / 3 | 0) * 190 + sin(1.6, 10, i), 1, num(0, 50, 150, '?', i % 2 ? C.blue : C.plum), sin(1.1, 9, i)))}</g>` +
      rect(-40, 856, 1400, 200, C.orange) + (shut < 1 ? put(edge, 858, [1 - shut * .9, 1], rect(-90, -560, 180, 560, C.rust, 12) + rect(-66, -536, 132, 536, walk > .5 ? C.ink : C.yellow, 6)) : '') +
      put(x, 858, [1.3 * (Math.cos(back * Math.PI) < 0 ? -1 : 1) * Math.max(.12, Math.abs(Math.cos(back * Math.PI))), 1.3], cut(crow({ c: blend(C.lilac, C.ink, cl((walk - .2) / .3)), d: C.blue, leg: blend(C.orange, C.ink, cl((walk - .2) / .3)), k: C.cream, walk: moving ? NOW * 8 : undefined, look: .6, tilt: back * sin(3, 9), wide: back * .4 }))) +
      put(430, 470, B(during('curse', .8), .6), line('M-70 -130 V130 H70 V-130Z', C.rust, 7, 'stroke-dasharray="4 20"') + num(0, 50, 140, '?', C.orange))
  }
  /* A cinema that only he can see. */
  const cinema = () => {
    const ghost = E(during('cinema', .5), 1.1), lost = B(during('cinema', .62), .6), name = say('CINEMA', 'सिनेमा')
    const hall = (c, w) => `<g stroke-dasharray="3 19">${line('M-210 0 V-330 H-160 V-430 H160 V-330 H210 V0', c, w) + line('M-150 -210 H150 V-130 H-150Z', c, w) + line('M-60 0 V-100 H60 V0', c, w)}</g>`
    return bg(C.ground) + sunny(190, 170, 62, C.orange) + many(5, (i) => { const x = [-60, 120, 980, 1130, 1260][i], h = 300 + hash(i + 3) * 170; return rect(x, 720 - h, 170, h + 20, [C.lilac, C.blue, C.blue, C.lilac, C.blue][i], 8) + many(6, (k) => rect(x + 28 + (k % 2) * 66, 750 - h + (k >> 1) * 84, 46, 46, C.cream, 5)) }) +
      rect(-40, 720, 1400, 300, C.yellow) + dots('ci', 0, 720, 1280, 240, C.gold, (u, v) => v * .9) + shape('M330 740 H940 L1000 800 H270Z', C.gold) + many(7, (i) => put(390 + i * 84, 752 + (i % 2) * 22, 1, line('M0 0 q-6 -20 -14 -26 M0 0 q0 -24 2 -34 M0 0 q8 -16 16 -20', C.rust, 6))) +
      put(640, 738, 1, fade(ghost, hall(C.orange, 9) + `<text class="logo" y="-152" font-size="58" text-anchor="middle" fill="${C.orange}">${name}</text>`)) +
      put(120, 900, 1.05, cut(crow({ tilt: -6 + sin(3, 4), say: span(on('cinema'), off('cinema'), .1) * Math.abs(sin(11)), look: .7 }))) + bubble(250, 560, 240, 150, C.cream, span(on('cinema', .2), during('cinema', .5), .35), line('M70 26 V-6 H-56 M-24 -42 L-62 -6 L-24 30', C.ink, 17), 1) +
      put(1120, 900, -1.15, cut(pigeon({ c: C.cream, d: C.blue, look: sin(2.6, .9), lookY: -.2, tilt: sin(1.5, 9), brow: 1 }))) + put(1120, 490, lost, num(0, 50, 170, '?', C.ink), sin(2, 7))
  }
  /* The same message, bigger. */
  const phone = () => {
    const text = say('just like last time', 'पिछली बार जैसा'), w = HI ? 470 : 500, up = O(on('message', -.1), .8), t2 = on('wrong'), msg = (y, s, k) => put(700, y, [k * s, k * s], rect(-w / 2, -52, w, 104, C.orange, 46) + shape(`M${w / 2 - 50} 30 L${w / 2 + 16} 70 L${w / 2 - 92} 50Z`, C.orange) + `<text class="logo" y="17" font-size="50" text-anchor="middle" fill="${C.cream}">${text}</text>`)
    const grow = [0, 1, 2].map((i) => B(during('wrong', .58) + i * .42, .5)), all = E(off('wrong', .15), .6)
    return bg(C.lilac) + dots('ph', 0, 0, 1280, 960, C.plum, (u, v) => Math.abs(u - .5) * 1.3) + g(`translate(0 ${(1 - up) * 900}) rotate(${sin(1, 1.2) - 3} 640 480)`, cut(rect(300, -60, 680, 1100, C.ink, 70)) + rect(332, -60, 616, 1040, C.ground, 30)) +
      msg(240, 1, B(on('message', .9), .6)) + put(480, 420, B(off('message', .1), .5), rect(-110, -56, 220, 112, C.cream, 50) + num(0, 40, 120, '?', C.blue)) +
      put(520, 620, B(t2 + .7, .5), rect(-170, -100, 340, 200, C.cream, 50) + put(0, 30, .62, shape('M-120 -20 H120 L90 60 H-90Z', C.blue) + line('M-60 -40 L20 -110 M0 -40 L90 -90', C.rust, 16)) + cross(110, -50, .8, C.orange)) +
      many(3, (i) => grow[i] > 0 ? put(640, [470, 610, 480][i], grow[i] * [1.15, 1.6, 2.35][i] * (i === 2 ? 1 + all * 5 : 1) * (1 + .03 * sin(30) * cl(1 - (NOW - during('wrong', .58) - i * .42) * 2)), rect(-w / 2, -58, w, 116, [C.orange, C.rust, C.orange][i], 46) + `<text class="logo" y="18" font-size="50" text-anchor="middle" fill="${C.cream}" opacity="${i === 2 ? 1 - cl(all * 1.6) : 1}">${text}</text>`, [-3, 4, -2][i]) : '')
  }
  /* Not louder. Higher. */
  const lift = () => {
    const swell = E(on('tune', .1), .9), up = (i) => B(during('tune', HI ? .62 : .6) + i * .07, .7), calm = E(during('tune', .5), .6), R = mix(15 + swell * 22, 15, calm)
    return bg(blend(C.orange, C.blue, calm)) + dots('li', 0, 0, 1280, 960, C.deep, (u, v) => calm * (1 - v) * .7) + many(14, (i) => circ(X(i), 700, R * (1 + (1 - calm) * .2 * Math.abs(sin(12, 1, i))), calm > .5 ? C.orange : C.cream)) + (calm > .3 ? hill(up, () => 0) : '') +
      put(640, 955, .72, cut(rat({ c: C.cream, d: '#E4D6BA', lookY: -.9, look: .2, tilt: mix(6, -24, calm), squash: (1 - calm) * .1 + hit(during('tune', .6), .3) * -.08, wide: calm * .5, lid: (1 - calm) * .5, brow: 1 - calm })))
  }
  /* The window in the wall. */
  const window_ = () => {
    const gap = E(on('ask', .4), 1.1), q = B(during('ask', .6), .6) * (1 - E(off('ask', .5), .4)), a = B(off('ask', .25), .6) * (1 - E(on('whistles', .3), .4)), sing = NOW > from.whistles - .1 && NOW < from.whistles + 3.4, got = E(on('oh', -.35), .3)
    const fly = many(7, (i) => { const d = (NOW - at('whistles', i)) / 2.1; if (d < 0 || d > 1.35) return ''; const u = Math.min(d, 1), x = mix(470, 930, u), y = 545 - Math.sin(u * Math.PI) * (70 + UP[i] * 17) - u * 60; return fade(1 - E(at('whistles', i) + 2.1, .6), spark(x, y, .9 * O(at('whistles', i), .3), x > 640 ? C.yellow : C.orange)) })
    return rooms({ gap, him: { look: .7, tilt: sing ? -12 + sin(5, 4) : -4, say: sing ? .35 : span(during('ask', .6), off('ask'), .1) * Math.abs(sin(11)) }, her: { look: .8, lookY: -.1 - got * .3, tilt: got * -10 + sin(1.3, 3), wide: got * .9, mouth: got * .8 * (NOW < off('oh') ? .5 + .5 * Math.abs(sin(9)) : .6), squash: -hit(on('oh', -.1), .25) * .1, brow: got ? undefined : 1, blink: got ? 0 : undefined },
      more: bubble(330, 430, 200, 160, C.cream, q, num(0, 46, 140, '?', C.orange), 1) + bubble(905, 440, 230, 180, C.cream, a, cloud(), 1) + fly + bubble(905, 440, 340, 200, C.cream, B(on('oh', -.25), .6), g('translate(0 26)', mini(.25)), 1) })
  }
  const roof = () => { // the two of them, and the song as a piece of sky
    const k = 'oh', beat = peck(k)
    return bg(C.night) + dots('ro', 0, 0, 1280, 960, C.ink, (u, v) => .7 - v * .7) + many(40, (i) => put(hash(i) * 1280, hash(i + 40) * 700, .5 + .5 * Math.abs(sin(1.5, 1, i * 2)), circ(0, 0, 3 + hash(i + 3) * 4, C.lilac))) + circ(1120, 130, 62, C.cream) +
      g('translate(0 -60)', hill((i) => B(at(k, i) - .03, .5), () => 0)) + shape('M-40 830 L640 760 L1320 830 V1000 H-40Z', C.orange) + shape('M-40 880 L640 810 L1320 880 V1000 H-40Z', C.rust) +
      put(500, 800 - beat * 10, .95, cut(crow({ c: C.cream, d: C.yellow, leg: C.cream, k: C.ink, tilt: -24 + sin(2, 4), lookY: -.6, say: .2 + beat * .3 }))) + put(800, 800 - beat * 10, [-1, 1], cut(rat({ c: C.lilac, d: C.plum, tilt: -22 + sin(2, 4, 1), lookY: -.7, mouth: .2 + beat * .3 })))
  }
  return {
    scenes: [
      [0, guessing],
      [on('head', .9), inside, [TURN.iris(345, 520, C.ink), 1.2]],
      [off('title', .9), wall, [TURN.cut, .1]],
      [on('study', -.35), study, [TURN.wave(C.cream, C.orange, 2), 1.2]],
      [on('half', -.3), songs, [TURN.iris(640, 720, C.ink), .9]],
      [on('again', -.35), bare, [TURN.melt, .7]],
      [on('curse', -.3), door, [TURN.iris(230, 480, C.yellow), 1]],
      [on('cinema', -.3), cinema, [TURN.wave(C.cream, C.orange, 1), 1.1]],
      [on('message', -.25), phone, [TURN.push(1, 0), .8]],
      [off('wrong', .7), lift, [TURN.melt, .2]],
      [on('ask', -.35), window_, [TURN.wave(C.yellow, C.cream, -2), 1.1]],
      [off('oh', .2), roof, [TURN.iris(1060, 290, C.cream), 1]]
    ],
    over: () => titleCard(on('title', -.15), off('title', 1.35), [say('The Curse', 'कर्स ऑफ़'), say('of Knowledge', 'नॉलेज')], C.orange, C.cream, C.yellow),
    sounds: () => [
      ...notes('guess').map((t) => ['knock', t, 1, -.3, 1.2]), ...notes('louder').map((t) => ['knock', t, 1.7, -.3, 1.05]), ...notes('again').map((t) => ['knock', t, 1.15, 0, 1.2]),
      ...notes('head').map((t, i) => ['note', t, 1.2, (i - 7) / 16, 2 ** (UP[i] / 12)]), ...notes('whistles').map((t, i) => ['whistle', t, .55, -.3 + i * .08, 2 ** (UP[i] / 12), i === 6 ? .88 : .44]),
      ...notes('oh').map((t, i) => ['note', t, 1.1, (i - 7) / 16, 2 ** (UP[i] / 12)]), ...notes('oh').map((t, i) => ['note', t, .5, 0, 2 ** ((UP[i] - 12 + [0, 0, -3, 0, -4, 0, -3, 0, 0, 0, 0, 0, 0, 0][i]) / 12)]),
      ['swing', on('no', .2), .4], ['bubbles', on('rain', -.05), .3, .4, 1.3, .9], ['tuck', on('door', -.05), .5, .4], ['pull', on('head', .35), .5], ['page3', on('title', -.1), .7], ['stroke', on('title', .65), .5], ['page3', off('title', 1.35), .6],
      ...Array.from({ length: 9 }, (_, i) => ['knock', on('whole', .2) + i * .5, .22, -.2, 1.2]), ['fly', on('flat', .4), .5, -.3], ...[0, 1, 2, 3, 4, 5].map((i) => ['light', on('flat', 2.3 + i * .17), .25, -.4, .8 + hash(i) * .4]),
      ['sheet', on('study', .1), .6], ['slide', during('study', .4), .5], ...[0, 1, 2, 3, 4, 5, 6].map((i) => ['knock', during('study', .5) + i * .3, .3, -.3, 1.3]), ['fly', on('half', -.6), .4], ...Array.from({ length: 12 }, (_, i) => ['light', on('half', .5 + i * .1), .22, (i % 5 - 2) / 3, 1.2 + i * .03]), ...[0, 1, 2].map((i) => ['knock', during('three', .72) + i * .16, .6, (i - 1) * .4, 1.3]), ['bell', during('three', .78), .12, 0, 2],
      ['swish2', on('again', -.3), .4], ...Array.from({ length: 7 }, (_, i) => ['light', on('heard', .25 + i * .14), .3, (i - 3) / 5, 1 + i * .06]), ['pull', on('curse', -.5), .4], ['slide2', during('curse', .56), .7], ['tuck', during('curse', .64), .6], ['fly', on('cinema', -.6), .4], ['write', during('cinema', .5), .4, 0, 1, 1.2], ['slide', on('message', -.4), .5], ['tuck', on('message', .9), .6], ['tuck', off('message', .1), .4, -.3, 1.3],
      ['tuck', on('wrong', .7), .5, -.2], ...[0, 1, 2].map((i) => ['knock', during('wrong', .58) + i * .42, .7 + i * .35, 0, 1.1 - i * .15]), ['splash', off('wrong', .2), .3], ...Array.from({ length: 7 }, (_, i) => ['light', during('tune', .6) + i * .14, .35, (i - 3) / 5, 1 + i * .06]), ['fly', on('ask', -.6), .4], ['slide3', on('ask', .4), .7], ['tuck', off('ask', .25), .4, .4], ['swing', on('oh', -.25), .5, .3], ['pull', off('oh', -.2), .4]
    ]
  }
})
