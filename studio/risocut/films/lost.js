/* Pluralistic ignorance. One classroom, seen from the outside and then with every head open: the same question mark is in all of them. */
film(() => {
  const cam = (x, y, z, s) => g(`translate(640 480) scale(${z}) translate(${-x} ${-y})`, s)
  const qm = (x, y, size, c = C.orange, r = 0) => put(x, y, size / 100, word(0, 36, 110, '?', c), r)
  /** The top of a head, on its hinge. p opens it, q lifts out what is inside. */
  const lid = (x, y, w, c, p, q, flip) => p <= 0 ? '' : `<ellipse cx="${x}" cy="${y}" rx="${w}" ry="${w * .3}" fill="${C.ink}"/>` + (q > 0 ? `<g transform="translate(${x} ${y - 14 - q * 84}) scale(${(flip ? -1 : 1) * (.35 + q * .75)} ${.35 + q * .75}) rotate(${sin(2.2, 7, x)})">${word(0, 36, 168, '?', INK)}</g>` : '') + g(`translate(${x - w} ${y}) rotate(${-118 * p})`, shape(`M0 0 C${w * .2} ${-w * .9} ${w * 1.8} ${-w * .9} ${w * 2} 0Z`, c))
  let INK = C.yellow // the colour the question is printed in, whatever the wall
  const WHO = [ // the back row first, so the front sits before it. Number 7 is you.
    { k: 0, c: C.plum, d: '#7E66D0', x: 690, y: 520, s: .6 }, { k: 1, c: C.cream, d: C.lilac, x: 905, y: 520, s: .6 }, { k: 0, c: C.night, d: '#0A1C4F', x: 1125, y: 520, s: .6 },
    { k: 1, c: '#E4D9C0', d: C.orange, x: 565, y: 705, s: .74 }, { k: 0, c: C.cream, d: C.sand, x: 815, y: 705, s: .74 }, { k: 1, c: C.lilac, d: C.plum, x: 1060, y: 705, s: .74 }, { k: 0, c: C.lilac, d: C.plum, x: 1290, y: 705, s: .74 },
    { k: 0, c: C.orange, d: C.rust, x: 660, y: 915, s: .95 }, { k: 1, c: C.cream, d: C.lilac, x: 950, y: 915, s: .95 }, { k: 0, c: C.night, d: '#0A1C4F', x: 1220, y: 915, s: .95 }
  ]
  const YOU = 7
  /** f(i) gives each one a pose: nod, open, out (the question mark), hand, sigh, look. */
  const sit = (i, f) => {
    const w = WHO[i], o = f(i) ?? {}, { nod = 0, open = 0, out: q = 0, hand = 0, sigh = 0 } = o, tilt = nod + sin(.9, 1.5, i * 2)
    const hat = lid(w.k ? -4 : 40, w.k ? -66 : -50, w.k ? 46 : 32, w.c, open, q, 1), a = [110, mix(-90, -300, hand)]
    return put(w.x, w.y, [-w.s, w.s], cut(w.k ? pigeon({ c: w.c, d: w.d, tilt, hat, seed: i, squash: sigh * .1, flap: hand > .05 ? hand * .5 : 0, look: .5, ...o, nod: 0 }) : rat({ c: w.c, d: w.d, tilt, hat, seed: i, squash: sigh * .1, arm: hand > .02 ? a : undefined, look: .5, ...o }))) + put(w.x - 118 * w.s, w.y + 6, w.s, rect(-50, -84, 100, 16, C.ink, 5) + rect(-8, -84, 16, 100, C.ink) + put(0, -90, 1, shape('M-36 0 L-28 -12 H36 L40 0Z', C.cream)))
  }
  const scribble = (p) => draw('M-190 40 C-150 -90 -90 90 -50 -20 S20 -110 60 -10 S120 90 180 -60', C.cream, 9, p) + draw('M-150 -90 h70 M-150 -66 h40 M90 60 h84 M90 84 h50', C.yellow, 7, cl(p * 1.5 - .5)) + draw('M-20 84 l30 -52 l30 52Z M120 -110 a22 22 0 1 0 1 0', C.orange, 7, cl(p * 2 - 1))
  const room = (f, o = {}) => {
    const { warm = 0, book = 0, say = 0, via = (a, m, b) => warm < .5 ? blend(a, m, warm * 2) : blend(m, b, warm * 2 - 1), wall = via(C.blue, C.lilac, C.yellow), deep = via(C.deep, C.plum, C.gold), teach = {} } = o
    INK = warm > .3 ? C.ink : C.yellow
    return rect(-400, -400, 2200, 1900, wall) + dots('rm', -400, -400, 2200, 1900, deep, (u, v) => .15 + v * .5) + rect(470, 520, 1500, 1200, via('#1B3FC4', '#B7A4F6', '#F7BD27')) + sit(0, f) + sit(1, f) + sit(2, f) + rect(400, 700, 1600, 1100, deep) + [3, 4, 5, 6].map((i) => sit(i, f)).join('') + rect(-400, 912, 2400, 900, C.ink) +
      g('translate(250 330)', cut(rect(-240, -170, 480, 330, C.ink, 10)) + line('M-240 166 H240', C.orange, 14) + scribble(o.chalk ?? 1)) + put(150, 920, .98, cut(crow({ c: C.ink, d: C.orange, say, seed: 5, look: .6, ...teach })) + `<g>${line('M44 -268 a20 20 0 1 0 1 0 M92 -272 a20 20 0 1 0 1 0 M64 -262 h10', C.cream, 5)}</g>`) + [7, 8, 9].map((i) => sit(i, f)).join('') + (o.more ?? '')
  }
  const still = (i) => ({ look: cl(Math.sin(NOW * 1.9 + i * 2.1) * 2.2, -1, 1) })
  const first = () => { // one shot: the room, the silence, you, and the one behind you
    const u = on('understood', -.2), m = during('understood', HI ? .62 : .66), n = on('nod'), b = on('behind', -.25)
    const x = key([0, 560], [on('silent', -.1), 610], [on('silent', .9), 860], [u, 880], [u + 1, 760], [m, 760], [m + 1, 590], [b, 600], [b + 1.1, 880]), y = key([0, 500], [on('silent', -.1), 490], [on('silent', .9), 540], [m, 560], [m + 1, 690], [b, 690], [b + 1.1, 660]), z = key([0, 1.02], [on('silent', -.1), 1.04], [on('silent', .9), 1.35], [u, 1.38], [u + 1, 1.15], [m, 1.15], [m + 1, 1.95], [b, 2], [b + 1.1, 1.5])
    const nod = (t) => (NOW > t && NOW < t + 2.4 ? Math.sin((NOW - t) / 2.4 * Math.PI * 4) * 13 : 0)
    const f = (i) => i === YOU ? { look: NOW < u ? cl(sin(2.3, 2)) : NOW < n ? cl(sin(4, 2), -1, 1) : .5, lid: NOW > n ? .25 : 0, brow: NOW > m && NOW < n ? -1 : undefined, nod: nod(n + .1) } : i === 8 ? { look: NOW > b - .6 ? .9 : still(i).look, lookY: NOW > b - .6 ? .3 : 0, nod: nod(off('behind', .1)), wide: NOW > during('behind', .6) ? 1 : 0, brow: NOW > during('behind', .6) ? -1 : undefined } : NOW > u && NOW < b ? { look: .6, lid: .2, nod: nod(u + .1 + hash(i) * .5) } : still(i)
    const ticks = WHO.map((w, i) => i === YOU ? '' : put(w.x - 10, w.y - (w.k ? 350 : 330) * w.s, B(u + .35 + i * .09, .5) * (1 - E(b - .2, .4)) * w.s, circ(0, 0, 46, C.cream) + tick(0, 0, .74, C.blue))).join('')
    const th = during('behind', .42), sweat = NOW > m && NOW < b ? many(2, (i) => { const q = (NOW * .9 + i * .5) % 1; return shape('M0 -12 C9 0 8 10 0 10 C-8 10 -9 0 0 -12Z', C.cream, `transform="translate(${610 - i * 26} ${640 + q * 90})" opacity="${1 - q}"`) }) : ''
    return cam(x, y, z, room(f, { chalk: P(.1, 1.6), say: NOW < off('class', .1) ? Math.abs(sin(11)) * .9 : 0, more: ticks + sweat + bubble(940, 590, 190, 130, C.cream, B(th, .5), put(0, 46, .36, [`<g transform="scale(-1 1)">${rat({ c: C.orange, d: C.rust, lid: .25, look: .5 })}</g>`]) + tick(54, -28, .6, C.blue, E(th + .3, .4)), 1) }))
  }
  const opened = () => {
    const a = on('open', .9), o = (i) => a + .1 + [5, 2, 7, 4, 0, 6, 3, 8, 1, 9].indexOf(i) * .17, z = key([on('open', -.3), 1.02], [off('open', 2), 1.1], [off('same', .6), 1.02])
    const f = (i) => ({ open: B(o(i), .6), out: B(o(i) + .22, .7), look: .4, lookY: NOW > on('same', -.1) ? -.9 : 0, blink: NOW < o(i) ? 0 : undefined, wide: NOW > on('same') ? .6 : 0 })
    return cam(mix(760, 800, P(on('open'), 5)), 480, z, room(f, { teach: { look: .5 } }))
  }
  const book = () => { // a page out of a book, and the same room standing up from it
    const p = B(on('study', .5), 1), f = (i) => ({ open: 1, out: 1, look: .4 })
    const L = `<g transform="translate(640 800) scale(1 ${.34})">${cut(rect(-560, -250, 1120, 520, C.cream, 16))}${rect(-6, -250, 12, 520, C.sand)}</g>`
    return bg(C.orange) + dots('bo', 0, 0, 1280, 960, C.rust, (u, v) => v * .8) + put(640, 200, 1, fade(span(on('study', .1), off('none', 9), .5), num(0, 40, 190, '1987', C.cream))) + L + many(5, (i) => line(`M${170 + i * 20} ${770 + i * 20} h${260 + i * 8} M${770} ${770 + i * 20} h${280 + i * 10}`, C.sand, 6)) + (p > 0 ? `<g transform="translate(640 812) scale(.56 ${.56 * p}) translate(-700 -1000)">${cut(clip('bk', rect(60, 130, 1290, 870, '#000', 20), room(f)))}</g>` : '')
  }
  const RING = [[C.orange, C.rust, 0], [C.cream, C.sand, 1], [C.yellow, C.gold, 0], [C.lilac, C.plum, 1], [C.cream, C.sand, 0], [C.yellow, C.gold, 1]]
  const circle = () => { // each one holds a question, and sees a tick on everybody else
    const t1 = on('none', .1), t2 = during('none', HI ? .4 : .36), turn = (NOW - on('none')) * 5
    const pt = (i) => { const a = (i * 60 + turn - 90) * Math.PI / 180; return [640 + Math.cos(a) * 440, 500 + Math.sin(a) * 290] }
    const order = [0, 1, 2, 3, 4, 5].sort((a, b) => pt(a)[1] - pt(b)[1])
    const beams = many(6, (i) => { const p = E(t2 + i * .16, .6), [x, y] = pt(i), [X, Y] = pt((i + 1) % 6); return p <= 0 ? '' : line(`M${x} ${y - 90} Q640 400 ${mix(x, X, p)} ${mix(y, Y, p) - 90}`, C.cream, 7, 'stroke-dasharray="3 20" opacity=".7"') })
    return bg(C.night) + dots('ci', 0, 0, 1280, 960, C.ink, (u, v) => Math.hypot(u - .5, v - .5) * 1.5) + beams + order.map((i) => { const [x, y] = pt(i), [c, d, k] = RING[i], s = .62 + (y - 500) / 1400, side = pt((i + 1) % 6)[0] > x ? 1 : -1; return put(x, y + 70, [side * s, s], cut((k ? pigeon : rat)({ c, d, seed: i, look: .7, lid: NOW > t2 ? .25 : 0 }))) + put(x - side * 20, y - 210 * s - 30, B(t1 + i * .12, .5) * .8, circ(0, 0, 50, C.ink) + qm(0, 0, 76)) + put(x + side * 66, y - 210 * s - 64, B(t2 + .5 + i * .16, .5) * .8, circ(0, 0, 46, C.yellow) + tick(0, 0, .74, C.ink)) }).join('')
  }
  const rule = () => { // the same shut mouth, twice
    const h = during('rule', HI ? .5 : .48), p = E(h - .2, .8), face = (o) => cut(rat({ c: C.cream, d: C.sand, look: .6, seed: 4, ...o })) + line('M76 -160 l44 -8 M84 -170 l4 18 M98 -172 l4 18 M112 -176 l4 18', C.ink, 5)
    return bg(C.orange) + dots('rl', 0, 0, 1280, 960, C.rust, (u, v) => v * .9) + put(330 + sin(38, 3), 900, 1.9, face({ look: cl(sin(5, 2), -1, 1), brow: -1, wide: .4 })) + put(330, 770 - 190, 1, shape('M0 46 C-80 -12 -54 -72 -10 -48 L0 -38 L10 -48 C54 -72 80 -12 0 46Z', C.orange, `transform="translate(-26 90) scale(${1.1 + Math.max(0, sin(13)) * .3})"`)) +
      `<g transform="translate(${1320 * (1 - p)} 0)">${rect(640, -40, 700, 1040, C.blue)}${g('translate(640 0)', dots('rr', 0, 0, 660, 960, C.deep, (u, v) => v * .9))}${put(950, 900, 1.9, face({ look: .5, lid: .3 }))}${put(1120, 250, B(h + .6, .6) * 1.5, circ(0, 0, 76, C.yellow) + tick(0, 0, 1.2, C.ink, E(h + .8, .4)))}</g>`
  }
  const office = () => { // everybody round one table, and the arrow on the wall goes nowhere
    const loop = (NOW - on('office')) * .22, party = on('party', -.2), p = E(party, .9), G = [[250, C.orange, C.rust, 0], [480, C.cream, C.lilac, 1], [800, C.yellow, C.gold, 0], [1030, C.lilac, C.plum, 1]]
    const walls = blend(C.lilac, C.night, p), qs = G.map(([x], i) => put(x + 10, 262 + (i % 2) * 20, B(during('office', .5) + i * .15, .5) * (1 - E(party - .2, .3)), circ(0, 0, 50, C.cream) + circ(i < 2 ? 26 : -26, 66, 11, C.cream) + qm(0, 0, 78))).join('')
    const bed = (i) => put(0, 0, .9, rect(-40, 0, 80, 20, C.blue, 5) + rect(-44, -22, 12, 50, C.ink, 3) + rect(-32, -12, 28, 16, C.cream, 6))
    return bg(walls) + dots('of', 0, 0, 1280, 960, blend(C.plum, C.ink, p), (u, v) => v * .7) +
      fade(1 - p, put(640, 170, 1, cut(rect(-230, -130, 460, 210, C.cream, 10)) + line('M-180 20 C-60 -120 60 110 130 -20 S20 -110 -40 -30 S-90 60 -180 20', C.orange, 11, `pathLength="1" stroke-dasharray=".72 .28" stroke-dashoffset="${-loop}"`))) +
      (p > 0 ? many(14, (i) => { const x = i * 100 - 20, y = 90 + Math.sin(i * .9) * 24; return put(x, y, p, shape('M-26 0 H26 L0 50Z', [C.orange, C.yellow, C.blue, C.cream][i % 4]), sin(2, 6, i)) }) + put(1180, 330, p, cut(rect(-60, -130, 120, 380, C.rust, 6)) + circ(38, 70, 9, C.yellow) + rect(-60, -186, 120, 40, C.cream, 6) + word(0, -154, 32, 'EXIT', C.orange, 'middle', 'logo')) + put(640, 200, B(party + .5, .6) * .9, clock(0, 0, 84, 1.6 + P(party, 4) * .4, P(party, 4) * 60)) : '') +
      G.map(([x, c, d, k], i) => { const side = x < 640 ? 1 : -1, s = 1.12, dance = p * sin(7, 5, i); return put(x + (p > 0 ? 0 : 0), 830, [(p > .5 ? 1 : side) * s, s], cut((k ? pigeon : rat)({ c, d, seed: i, look: p > .5 ? 1 : .3, lid: p > .5 ? .35 : .1, tilt: dance, squash: p * Math.max(0, sin(7, .05, i)), hat: p > .1 ? put(k ? 0 : 14, k ? -74 : -48, p, shape('M-30 6 L4 -74 L34 6Z', [C.yellow, C.orange, C.blue, C.yellow][i]) + circ(4, -76, 11, C.cream)) : '' }))) }).join('') + qs +
      (p > 0 ? G.map(([x], i) => put(x + 20, 330 + (i % 2) * 24, B(during('party', .5) + i * .14, .5), circ(0, 0, 54, C.cream) + circ(-22, 68, 11, C.cream) + bed(i))).join('') : '') + (p < 1 ? g(`translate(0 ${p * 400})`, cut(`<ellipse cx="640" cy="880" rx="560" ry="96" fill="${C.ink}"/>`) + [330, 540, 760, 960].map((x) => put(x, 850, 1, shape('M-40 14 L-30 -6 H34 L44 14Z', C.cream))).join('')) : '') + rect(-40, 940, 1360, 60, C.ink)
  }
  const hand = () => { const p = O(during('hand', .2), 1.5), x = 640, y = mix(1060, 470, p); return bg(C.ink) + dots('hn', 0, 0, 1280, 960, '#2A2D38', (u, v) => 1 - v) + beam(640, -20, 640, 900, 250 * O(on('hand', -.1), .9), C.yellow) + line(`M640 1000 C${600 + sin(2, 14)} 820 ${660 + sin(2, 10)} 640 ${x} ${y}`, C.orange, 92) + put(x, y, 1, many(4, (i) => line(`M${-40 + i * 26} 0 L${-62 + i * 40 + sin(3, 3, i)} ${-100 - (i % 3 ? 26 : 0)}`, C.orange, 32)) + line('M40 30 L96 -10', C.orange, 32) + circ(0, 10, 60, C.orange)) + (HI ? '' : '') }
  const asked = () => { // one hand, one breath, then all of them
    const a = on('ask'), b = on('breath', -.1), w = E(during('breath', .45), 1.6), ex = span(during('breath', .5), off('breath', 1.2), .6, .9), o = on('others', -.1)
    const x = key([a - .5, 620], [b, 640], [b + 1.4, 720], [off('others', .3), 740]), y = key([a - .5, 650], [b, 650], [b + 1.4, 500]), z = key([a - .5, 1.75], [b, 1.7], [b + 1.4, 1.04])
    const order = [8, 3, 5, 9, 0, 4, 2, 6, 1]
    const f = (i) => { if (i === YOU) return { hand: 1, open: 1, out: 1 - E(a + .2, .6), look: .6, mouth: NOW > a && NOW < off('ask') ? Math.abs(sin(10)) * .8 : 0, smile: 1 }; const h = B(o + order.indexOf(i) * .2, .6); return { hand: h, sigh: ex, blink: ex > .5 ? 1 : 0, open: 1 - E(o - .5 + order.indexOf(i) * .2, .4) * 0, out: 1 - h * .0, look: NOW > a + .6 && NOW < b + 1 ? .9 : .4, wide: NOW < b + 1 && NOW > a + .5 ? 1 : 0 } }
    const puffs = ex > 0 ? WHO.map((v, i) => many(3, (k) => { const q = (P(during('breath', .5) + hash(i) * .5 + k * .16, 1.5)); return q <= 0 || q >= 1 ? '' : circ(v.x - 120 * v.s - q * 110, v.y - 190 * v.s - q * 30 + k * 10, (14 + q * 22) * v.s, C.cream, `opacity="${(1 - q) * .8}"`) })).join('') : ''
    return cam(x, y, z, room(f, { warm: w, teach: { look: .9, lookY: -.2, squash: ex * .05 }, more: puffs + bubble(600, 560, 220, 150, C.cream, B(a + .15, .5) * (1 - E(b + .3, .4)), qm(0, 0, 120), -1) }))
  }
  const teacher = () => {
    const a = on('teacher', -.2), t = during('teacher', HI ? .48 : .5), fl = E(t - .1, .9), f = (i) => ({ hand: 1 - E(a + .6 + hash(i) * .6, .6), open: 1 - B(a + .8 + hash(i) * .8, .5), out: 1 - E(a + .6 + hash(i) * .7, .4), look: .6, blink: NOW > t + .8 && Math.sin(NOW * 9 + i) > 0 ? .9 : undefined, squash: NOW > t + .8 ? Math.max(0, sin(9, .06, i)) : 0 })
    const z = key([a, 1.5], [t, 1.62], [off('teacher', .5), 1.6], [off('teacher', 3), 1.02]), x = key([a, 330], [off('teacher', .5), 350], [off('teacher', 3), 680]), y = key([a, 620], [off('teacher', .5), 620], [off('teacher', 3), 480])
    const bk = put(352, 690, .9, cut(rect(-96, -62, 192, 124, C.orange, 8)) + g(`rotate(${180 * fl})`, rect(-84, -52, 168, 104, C.cream, 4) + line('M0 -50 V50', C.sand, 5) + word(-42, 22, 62, 'A', C.ink) + line('M20 -26 h46 M20 -6 h46 M20 14 h30', C.sand, 6)), -8 + sin(2, 2))
    return cam(x, y, z, room(f, { warm: 1, say: NOW > on('teacher', .1) && NOW < off('teacher') ? Math.abs(sin(10)) * .8 : 0, teach: { look: NOW > t ? .2 : .8, lookY: NOW > t ? .7 : 0, tilt: NOW > t ? 8 : 0, lid: NOW > off('teacher', .2) ? .3 : 0 }, more: bk + (NOW > t ? many(7, (i) => { const q = P(t + .2 + i * .08, 2); return q <= 0 || q >= 1 ? '' : put(352 + (hash(i) - .4) * 560 * out(q), 640 - Math.sin(q * 3.14) * 320 * (.5 + hash(i + 3)) + q * q * 260, .7, rect(-32, -42, 64, 84, C.cream, 4) + line('M-20 -20 h40 M-20 0 h40 M-20 20 h24', C.sand, 5), q * 400 * (hash(i + 2) - .5)) }) : '') }))
  }
  return {
    scenes: [[0, first], [on('open', -.3), opened, [TURN.push(0, -.0), .01]], [on('study', -.35), book, [TURN.cut, .1]], [on('none', -.35), circle, [TURN.iris(640, 620, C.ink), .9]], [on('rule', -.3), rule, [TURN.wave(C.yellow, C.cream, 1), .9]], [on('office', -.3), office, [TURN.sheets(C.yellow, C.cream, 1), .9]], [on('hand', -.35), hand, [TURN.iris(1180, 330, C.ink), .9]], [on('ask', -.3), asked, [TURN.iris(640, 400, C.yellow), .8]], [on('teacher', -.25), teacher, [TURN.melt, .5]]],
    over: () => titleCard(on('title', -.15), off('title', 1.35), say(['Pluralistic', 'ignorance'], ['प्लूरलिस्टिक', 'इग्नोरेंस']), C.yellow, C.ink, C.orange),
    sounds: () => [
      ['write', .1, .5, -.5], ['slide2', on('silent', -.05), .4], ...list(6, (i) => ['knock', on('silent', .5) + i * .5, .14, .6, 1.8]), ...list(9, (i) => ['tuck', on('understood', .15) + i * .09, .25, i / 9 - .2, 1.2 + i * .05]), ['slide3', during('understood', .66), .4], ['tuck', on('nod', .4), .35, 0, .8], ['tuck', on('nod', 1), .35, 0, .75], ['slide2', on('behind', -.2), .4], ['bubbles', during('behind', .42), .35, .3, 1, .8], ['light', during('behind', .46), .4, .3],
      ...list(10, (i) => ['knock', on('open', 1) + i * .17, .55, (i - 5) / 7, 1.1 + (i % 4) * .12]), ...list(10, (i) => ['bubbles', on('open', 1.2) + i * .17, .16, (i - 5) / 7, 1.2 + (i % 3) * .1, .4]), ['lamp', on('same', -.05), .6], ['page3', on('title', -.1), .7], ['stroke', on('title', .65), .5], ['page3', off('title', 1.35), .6], ['page3', on('study', .1), .6], ['sheet', on('study', .5), .7], ...list(6, (i) => ['tuck', on('none', .1) + i * .12, .4, i / 3 - .8]), ...list(6, (i) => ['light', during('none', .38) + .5 + i * .16, .25, i / 3 - .8, 1 + i * .05]),
      ...list(5, (i) => ['knock', on('rule', .1) + i * .48, .5, -.5, .5]), ['slide', during('rule', .46), .6, .3], ['light', during('rule', .5) + .7, .6, .4], ['stroke', on('office', .1), .4], ...list(4, (i) => ['tuck', during('office', .5) + i * .15, .4, i * .4 - .6]), ['whistle', on('party', .1), .3, .2, 1.3], ...list(4, (i) => ['tuck', during('party', .5) + i * .14, .4, i * .4 - .6, .8]), ['lamp', on('hand', -.1), .9], ['pull', during('hand', .2), .6], ['light', during('hand', .2) + .9, .5],
      ['tuck', on('ask', .15), .6], ['swing', during('breath', .5), .7, 0, .7], ...list(9, (i) => ['swish1', on('others', -.05) + i * .2, .3, (i - 4) / 5, 1 + (i % 3) * .12]), ['paper', during('teacher', .5), .6, -.3], ['page3', during('teacher', .5) + .3, .6, -.2], ['bell', off('teacher', 1.6), .35, 0, 1.3]
    ].filter((s) => s.length)
  }
})
