/* People-pleasing. Every feather she gives leaves a hole in her and turns up in somebody else's nest, so you can always see what each yes cost. */
film(() => {
  const FE = [[-34, -150], [2, -158], [38, -148], [-58, -118], [-20, -124], [20, -124], [58, -116], [-70, -86], [-34, -90], [2, -92], [38, -90], [72, -84], [-56, -54], [-18, -56], [20, -56], [56, -52], [-20, -26], [22, -26]]
  const GO = [9, 5, 13, 3, 10, 16, 7, 1, 14, 4, 11, 17, 2, 8, 15, 0] // the order they leave in. 6 and 12 stay.
  const quill = (c = C.orange, d = C.rust) => shape('M0 -32 C24 -18 20 18 0 34 C-20 18 -24 -18 0 -32Z', c) + line('M0 -18 V26', d, 5)
  const tint = (i) => i % 3 ? [C.orange, C.rust] : ['#FF6B42', C.rust]
  /** has(i): how much of feather i she still has. */
  const robin = (o = {}) => {
    const { has = () => 1, tilt = 0, sing = 0, shiver = 0, look = .3, lookY = 0, blink = blinkNow(6), smile = 0, puff = 0, brow, c = C.sand, lid = 0 } = o, j = shiver * Math.sin(NOW * 46) * 4
    return g(`translate(${j} 0) scale(${1 + breathe(puff, 6)} ${1 - breathe(0, 6) + puff * .5})`, line('M-16 -14 V0 h22 M-16 0 h-12 M20 -14 V0 h22 M20 0 h-12', C.ink, 8) + shape('M-62 -70 L-150 -30 L-136 -6 L-40 -30Z', C.rust) + `<ellipse cy="-92" rx="88" ry="84" fill="${c}"/>` +
      many(18, (i) => has(i) >= .5 ? '' : line(`M${FE[i][0] - 7} ${FE[i][1] + 2} q7 7 14 0`, '#B9AE97', 5)) + many(18, (i) => { const h = has(i); return h < .02 ? '' : put(FE[i][0], FE[i][1], h, quill(...tint(i)), FE[i][0] * -.22) }) +
      g(`translate(8 -196) rotate(${tilt})`, circ(0, 0, 54, C.rust) + `<ellipse cx="16" cy="10" rx="36" ry="32" fill="${C.cream}"/>` + shape(`M46 -12 L${92 - sing * 6} ${-2 - sing * 20} L48 ${8 - sing * 6}Z`, C.yellow) + (sing > .05 ? shape(`M46 2 L84 ${8 + sing * 14} L44 16Z`, C.gold) : '') + eye(18, -4, 13, { look, lookY, blink: smile > .5 ? 1 : blink, lid }, '#FFFFFF', C.ink) + (brow ? line(`M2 ${-28 + brow * 5} L34 ${-28 - brow * 5}`, C.ink, 7) : '') + (smile > .5 ? circ(-8, 20, 9, C.orange, 'opacity=".7"') : '')))
  }
  const chick = (c, d, o = {}) => circ(0, 0, 40, c) + shape('M-14 -36 Q-20 -62 -2 -58 Q4 -70 12 -36Z', c) + shape(`M30 -8 L66 ${2 - (o.say ?? 0) * 8} L30 12Z`, C.yellow) + ((o.say ?? 0) > .05 ? shape(`M30 6 L60 ${10 + o.say * 12} L28 16Z`, C.gold) : '') + circ(-20, 16, 15, d) + eye(12, -8, 12, { blink: blinkNow(o.seed ?? 1), ...o }, C.cream, C.ink)
  /** fill: how many of her feathers are in it. hole: the gap at the front. */
  const nest = (w, filled = 0, hole = 0, warm = 0) => (warm > 0 ? halo(0, -30, w * 1.7 * warm, C.yellow) : '') + shape(`M${-w} -34 C${-w * .9} 66 ${w * .9} 66 ${w} -34 Q0 -8 ${-w} -34Z`, '#6B3620') + many(9, (i) => line(`M${-w + 10 + i * w * .2} ${-22 + hash(i) * 14} q${w * .25} ${24 + hash(i + 4) * 20} ${w * .5} ${6 - hash(i + 2) * 18}`, i % 2 ? '#8A4B2C' : '#4E2615', 7)) + (hole > .02 ? put(w * .25, 8, hole, shape('M-30 -14 L-6 -24 L26 -12 L32 12 L4 24 L-26 14Z', C.ink)) : '') +
    many(Math.ceil(filled), (i) => { const q = cl(filled - i), n = i % 6, r = i / 6 | 0; return put(-w * .74 + n * w * .3 + r * 14, -20 - r * 18 + Math.abs(n - 2.5) * -3, .8 * q, quill(...tint(i)), (n - 2.5) * 20 + r * 12) })
  const N = [[470, 372, 105], [930, 352, 112], [452, 716, 100]], HER = [985, 790], WHO = [[C.blue, C.deep], [C.lilac, C.plum], [C.yellow, C.gold]]
  // When each feather leaves, and where it goes.
  const WHEN = [[during('one', .25), 0], [on('two', 1.3), 1], [on('two', 1.55), 1], [off('sure', -.35), 2], [off('sure', -.12), 2], [off('sure', .1), 2], ...Array.from({ length: 10 }, (_, i) => [on('loved', .2) + i * (off('quiet') - on('loved')) / 10.5, i % 3])], FLY = 1
  const HOME = Array.from({ length: 16 }, (_, i) => on('back', .25 + i * .14))
  const gave = (i) => NOW < WHEN[i][0] ? 0 : 1, came = (i) => NOW < HOME[i] + FLY ? 0 : 1
  const body = (t) => (i) => { const k = GO.indexOf(i); return k < 0 ? 1 : gave(k) ? came(k) * B(HOME[k] + FLY, .4) : 1 }
  const held = (n) => WHEN.reduce((s, [t, to], i) => s + (to === n && NOW > t + FLY && NOW < HOME[i] ? 1 : 0), 0)
  const flights = () => WHEN.map(([t, to], i) => { const back = NOW >= HOME[i], u = back ? P(HOME[i], FLY) : P(t, FLY); if (u <= 0 || u >= 1) return ''; const [fx, fy] = FE[GO[i]], A = [HER[0] - fx * 1.05, HER[1] + fy * 1.05], Z = [N[to][0], N[to][1] - 30], q = io(back ? 1 - u : u); return put(mix(A[0], Z[0], q), mix(A[1], Z[1], q) - Math.sin(q * Math.PI) * 130, 1.05, quill(...tint(GO[i])), 360 * q + sin(6, 20, i)) }).join('')
  const flake = (n, o = 1) => many(n, (i) => { const v = 120 + hash(i) * 160; return circ((hash(i + 7) * 1500 - NOW * (90 + hash(i + 2) * 120)) % 1400 + (((hash(i + 7) * 1500 - NOW * (90 + hash(i + 2) * 120)) % 1400) < -40 ? 1400 : 0), (hash(i + 3) * 1000 + NOW * v) % 1000, 4 + hash(i + 1) * 6, C.cream, `opacity="${o}"`) })
  const tree = (o = {}) => {
    const { cold = 0, dawn = 0, her = {}, who = {}, more = '', warm = 0 } = o, leaf = blend(C.orange, C.cream, cold)
    const day = (k) => cl(dawn * 3 - k), sky = blend(blend(blend(blend(C.lilac, C.night, cold), C.plum, day(0)), '#FF9E7A', day(1)), C.cream, day(2)) // dawn goes through violet and peach, never through grey
    return bg(sky) + fade(1 - Math.sin(Math.PI * dawn) ** 2, dots('tr', 0, 0, 1280, 960, dawn < .5 ? blend(C.plum, C.ink, cold) : C.sand, (u, v) => .62 - v * .7)) + (dawn > 0 ? sunny(1060, mix(620, 190, dawn), 84 * Math.min(1, dawn * 2), C.orange) : '') +
      (cold > .1 ? fade(cold * (1 - day(0)), moonShape(1130, 130, .9, C.cream)) : '') + shape('M-40 -40 H130 C120 200 170 300 150 480 C140 700 170 800 210 1000 H-40Z', C.ink) + line('M120 470 C420 430 760 470 1120 412', C.ink, 34) + line('M150 830 C480 790 860 850 1230 806', C.ink, 38) + line('M700 450 l70 -90 M980 424 l90 -70 M600 815 l-50 80 M1120 812 l80 -64', C.ink, 14) +
      (cold > .05 ? fade(cold * (1 - dawn), line('M140 454 C420 414 760 454 1110 396', C.cream, 12) + line('M170 812 C480 772 860 832 1220 788', C.cream, 13)) : '') +
      many(26, (i) => { const gone = cl(cold * 1.6 - hash(i) * .6), x = 180 + hash(i + 2) * 1060, y = (i % 2 ? 445 : 815) + (i % 4 < 2 ? 34 : -30) + hash(i + 5) * 24; return put(x - gone * 200, y + gone * 380, (1 - gone * .6) * (cl(1 - gone) + (gone < 1 ? .2 : 0)) * (.6 + hash(i) * .4), shape('M0 -24 C20 -10 18 12 0 26 C-18 12 -20 -10 0 -24Z', i % 3 ? C.yellow : C.blue), hash(i) * 360 + gone * 300) }) +
      N.map(([x, y, w], i) => { const h = held(i); return (warm ? halo(x, y - 30, w * 2 * warm, C.gold) : '') + put(x - 18, y - 52 + (who.up ?? 0) * -14, 1, chick(...WHO[i], { look: .6, seed: i + 2, ...who, ...(who[i] ?? {}) })) + put(x, y, 1, nest(w, h, i === 0 ? 1 - cl(h) : i === 2 ? .8 * (1 - cl(h)) : 0)) }).join('') +
      put(HER[0] + 6, HER[1] + 16, 1, nest(118)) + put(HER[0], HER[1], [-1.05, 1.05], cut(robin({ has: body(), ...her }))) + flights() + (cold > .3 ? flake(70, cold * (1 - dawn)) : '') + more
  }
  const pan = (z, x, y, s) => g(`translate(640 480) scale(${z}) translate(${-x} ${-y})`, s)
  const giving = () => {
    const z = key([0, 1.9], [on('one', -.1), 1.9], [on('one', 1), 1.45], [on('two', -.1), 1.45], [on('two', .9), 1]), x = key([0, 480], [on('one', -.1), 480], [on('one', 1), 760], [on('two', -.1), 760], [on('two', .9), 640]), y = key([0, 340], [on('one', -.1), 340], [on('one', 1), 560], [on('two', -.1), 560], [on('two', .9), 480])
    const plea = B(on('three', -.05), .4) * (1 - E(on('sure', .1), .3)), yes = B(on('sure', -.05), .35) * (1 - E(off('sure', .5), .3)), love = span(on('loved', .1), off('loved', .4), .4), n = span(0, on('two', .6), .2), singing = NOW > on('one', 1) && NOW < on('loved') ? 1 : 0
    return pan(z, x, y, tree({ her: { look: .6, tilt: sin(1.5, 4) + hit(during('one', .25), .2) * -12, smile: yes > .3 || love > .4 ? 1 : 0, sing: yes * Math.abs(sin(12)) * .7 + singing * .25 * Math.max(0, sin(5)), lid: .35 * E(on('quiet'), .5) },
      who: { 0: { look: cl(sin(1.2, 2), -1, 1), brow: 1, tilt: 8 }, 1: NOW > on('two') ? { look: .8 } : {}, 2: { say: plea * Math.abs(sin(12)), look: .9 } }, 
      more: bubble(480, 640, 220, 150, C.cream, plea, many(3, (i) => put(-58 + i * 58, 0, .95, quill())), 1) + bubble(900, 560, 180, 130, C.cream, yes, tick(0, 0, 1.1, C.orange, E(on('sure'), .3)), -1) +
        (love > 0 ? many(9, (i) => { const u = (NOW * .5 + i / 9) % 1, [nx, ny] = N[i % 3]; return fade(love * (1 - u), put(nx - 40 + hash(i) * 120, ny - 90 - u * 130, .5 + hash(i + 2) * .3, shape('M0 30 C-50 -6 -34 -44 -6 -30 L0 -24 L6 -30 C34 -44 50 -6 0 30Z', C.orange), sin(3, 12, i))) }) : '') +
        (NOW < on('loved') ? many(3, (i) => { const u = (NOW * .4 + i / 3) % 1; return NOW < on('one', .8) ? '' : fade(1 - u, put(900 - u * 90 + sin(3, 14, i), 540 - u * 130, .7, circ(0, 0, 12, C.blue) + line('M10 0 V-48 q20 6 24 24', C.blue, 8))) }) : '') }))
  }
  const winter = () => {
    const c = E(on('storm', -.2), 1.2), near = E(on('hers', -.3), 1.4), sl = B(on('liked', .2), .5)
    return pan(mix(1, 1.5, near), mix(640, 830, near), mix(480, 660, near), tree({ cold: c, warm: c * (.75 + .1 * sin(2)) * (1 - near * .3), her: { look: -.2, shiver: E(on('storm', 1), 1), lid: .3, tilt: 10, lookY: .4 }, who: { lid: .0, blink: NOW > on('storm', .8) && NOW < on('liked', -.2) ? .9 : undefined, look: .8, 2: sl > .2 ? { look: .9, say: span(on('liked'), off('liked'), .1) * .4 * Math.abs(sin(10)), blink: 0 } : {} },
      more: bubble(480, 640, 230, 150, C.cream, sl, g('translate(-46 0)', circ(0, 0, 24, C.orange) + many(8, (i) => `<path d="M0 -34 V-46" stroke="${C.orange}" stroke-width="7" stroke-linecap="round" transform="rotate(${i * 45})"/>`) + cross(0, 0, .9, C.ink)) + g('translate(56 0)', many(3, (i) => line('M0 -38 V38 M-10 -28 L0 -18 L10 -28 M-10 28 L0 18 L10 28', C.blue, 7, `transform="rotate(${i * 60})"`))), 1) }))
  }
  /* The sum nobody did. */
  const sums = () => {
    const at = (k) => on('small', HI ? [1.0, 1.9, 2.8][k] : [1.1, 1.8, 2.5][k]), all = E(on('count', .1), 1.6), gone = (i) => { const k = GO.indexOf(i); return k < 0 ? 1 : k < 6 ? 1 - E(k < 1 ? at(0) : k < 3 ? at(1) : at(2), .35) : 1 - E(on('count', .1) + (k - 6) * .14, .35) }
    const row = (k, n, y) => put(840, y, B(at(k), .5), num(-30, 44, 130, `${n}`, C.cream, 'end') + many(n, (i) => put(50 + i * 78, 0, 1.25, quill(C.yellow, C.gold), 12)))
    return bg(C.blue) + dots('su', 0, 0, 1280, 960, C.deep, (u, v) => .1 + v * .6) + row(0, 1, 240) + row(1, 2, 430) + row(2, 3, 620) + put(360, 850, 2.5, cut(robin({ has: gone, look: .5, lookY: mix(.1, .7, all), tilt: all * 14, smile: NOW < on('count') ? 1 : 0, brow: all > .5 ? -1 : undefined }))) + (all > .2 ? put(950, 820, B(on('count', 1.2), .6), line('M-190 -66 H190', C.cream, 8) + num(0, 56, 150, '?', C.orange)) : '')
  }
  /* A small no, as it sounds from the inside. */
  const loud = () => {
    const boom = off('why', .15), b = NOW > boom, q = O(boom, .5), sh = hit(boom, .5) * 26, no = say('no', 'ना')
    return g(`translate(${sin(61, sh)} ${sin(53, sh)})`, bg(b ? C.orange : C.lilac) + (b ? many(16, (i) => shape(`M640 430 L${640 + Math.cos((i * 22.5 + NOW * 14) * Math.PI / 180) * 1500} ${430 + Math.sin((i * 22.5 + NOW * 14) * Math.PI / 180) * 1500} L${640 + Math.cos((i * 22.5 + 11 + NOW * 14) * Math.PI / 180) * 1500} ${430 + Math.sin((i * 22.5 + 11 + NOW * 14) * Math.PI / 180) * 1500}Z`, C.rust)) + star(640, 420, 560 * q, C.yellow, 17, .74, NOW * 20) + star(640, 420, 450 * q, C.ink, 17, .78, -NOW * 16) + put(640, 420, q * (1 + .04 * sin(40)), word(0, HI ? 130 : 110, HI ? 400 : 430, say('NO', 'ना'), C.cream), -6) +
      many(14, (i) => { const u = P(boom, 1.6), a = i / 14 * 6.28; return put(640 + Math.cos(a) * 900 * out(u) * (.5 + hash(i) * .6), 420 + Math.sin(a) * 600 * out(u) + u * u * 500, 1.2, shape(i % 2 ? 'M0 30 C-50 -6 -34 -44 -6 -30 L2 -10 L-8 6Z' : 'M-26 -20 L24 -28 L10 26Z', i % 2 ? C.cream : C.blue), u * 500 * (hash(i) - .5)) }) : dots('lo', 0, 400, 1280, 560, C.plum, (u, v) => v * .8)) +
      put(360, 900, 1.75, cut(robin({ has: (i) => i % 3 ? 0 : 1, look: .7, lookY: b ? .2 : -.1, tilt: b ? 20 : sin(1.5, 4), blink: b ? 1 : undefined, shiver: b ? .8 : 0, brow: -1, sing: span(during('why', .72), boom, .15) * .25 }))) + (b ? '' : bubble(560, 600, 190, 140, C.cream, B(during('why', .7), .4), word(0, 24, 74, no, C.ink), 1)))
  }
  const study = () => {
    const yr = span(on('study', .1), during('study', .38), .45), a = E(during('study', .36), .8), back = E(during('study', .7), .9)
    return bg(C.yellow) + dots('fy', 0, 480, 1280, 480, C.gold, (u, v) => v * .9) + put(640, 420, yr, num(0, 60, 360, '2023', C.ink)) + g(`translate(0 ${(1 - a) * 700})`, put(290, 890, 1.5, cut(rat({ c: C.blue, d: C.deep, look: .8, arm: [120, -120], mouth: .3 - back * .15, brow: back > .5 ? -1 : undefined }))) + put(1000, 890, [-1.7, 1.7], cut(robin({ look: .7, tilt: -back * 8, smile: 0, sing: back * .2 }))) +
      put(mix(780, 560, back), 560 - Math.sin(back * Math.PI) * 80, 1, cut(rect(-120, -80, 240, 160, C.cream, 10) + line('M-116 -74 L0 16 L116 -74', C.orange, 9) + put(0, 30, .5, shape('M0 30 C-50 -6 -34 -44 -6 -30 L0 -24 L6 -30 C34 -44 50 -6 0 30Z', C.orange))), -6 + back * 10 + sin(3, 2)) + put(640, 760, back, line('M70 0 H-70 M-34 -32 L-72 0 L-34 32', C.ink, 15)))
  }
  const four = () => {
    const say_ = (i) => B(during('most', .22) + i * .12, .45), true_ = (i) => i === 3 ? 0 : B(during('most', .68) + i * .16, .5)
    return bg(C.lilac) + dots('fo', 0, 0, 1280, 960, C.plum, (u, v) => v * .7) + rect(-40, 850, 1400, 200, C.ink) + many(4, (i) => { const x = 180 + i * 306, t = true_(i), c = [C.orange, C.cream, C.blue, C.yellow][i], d = [C.rust, C.blue, C.deep, C.gold][i]; return put(x, 856, B(on('most', -.2) + i * .1, .6) * 1.12, cut(i % 2 ? pigeon({ c, d, look: .2, tilt: t * 10, brow: t > .5 ? -1 : undefined }) : rat({ c, d, look: .2, tilt: t * 8, brow: t > .5 ? -1 : undefined, mouth: say_(i) * .3 * (1 - t) }))) +
      bubble(x - 30, 500, 190, 130, C.cream, say_(i), word(0, 24, HI ? 70 : 74, say('yes', 'हाँ'), C.ink), 1) + (t > 0 ? put(x - 6, 742, t, `<ellipse rx="66" ry="54" fill="${C.ink}"/>` + word(0, 20, HI ? 60 : 64, say('no', 'ना'), C.orange)) : '') }) + put(1130, 190, B(during('most', .8), .6), num(0, 56, 170, '¾', C.ink))
  }
  const feared = () => {
    const big = (i) => B(on('less', -.1) + i * .55, .7), pop = (i) => E(during('less', .5) + i * .34, .55)
    return bg(C.ink) + dots('fe', 0, 0, 1280, 960, '#2A2D38', (u, v) => 1 - v) + many(3, (i) => { const x = 226 + i * 414, r = mix(178, 62, pop(i)) * big(i); return g(`translate(${x} 430)`, fade(pop(i), `<circle r="176" fill="none" stroke="${C.orange}" stroke-width="6" stroke-dasharray="3 18" stroke-linecap="round"/>`) + star(0, 0, r, blend(C.orange, C.blue, pop(i)), 13, mix(.72, .95, pop(i)), NOW * 20 * (1 - pop(i))) + put(0, 0, r / 178, eye(-44, -14, 30, { look: 0, lookY: .2, blink: pop(i) > .9 ? blinkNow(i) : 0 }) + eye(44, -14, 30, { look: 0, lookY: .2, blink: pop(i) > .9 ? blinkNow(i) : 0 }) + (pop(i) < .5 ? line('M-80 -66 L-22 -46 M80 -66 L22 -46', C.ink, 13) + shape('M-46 60 Q0 20 46 60 Q0 76 -46 60Z', C.ink) : line('M-34 42 q34 30 68 0', C.cream, 13)))) + put(x, 800, .62, cut(rat({ c: [C.cream, C.lilac, C.yellow][i], d: [C.sand, C.plum, C.gold][i], lookY: -.9, look: .3, tilt: -16, wide: (1 - pop(i)) * .8, blink: 0, squash: .06 * (1 - pop(i)) }))) })
  }
  const soft = () => { // a small no, as it sounds from the outside
    const pip = off('real', .25), q = B(pip, .5), ok = B(pip + .75, .45), no = say('no', 'ना')
    return bg(C.blue) + dots('sf', 0, 0, 1280, 960, C.deep, (u, v) => v * .6) + rect(-40, 840, 1400, 200, C.night) + rect(960, 120, 200, 220, C.yellow, 10) + rect(1052, 120, 16, 220, C.blue) + rect(960, 222, 200, 16, C.blue) + rect(330, 560, 620, 180, C.orange, 60) + rect(290, 660, 700, 170, C.rust, 50) + rect(350, 826, 40, 40, C.ink) + rect(890, 826, 40, 40, C.ink) +
      put(620, 716, 1.5, cut(rat({ c: C.cream, d: '#E4D6BA', look: NOW > pip ? -.6 : .6, lookY: NOW > pip ? -.1 : .5, tilt: NOW > pip ? -4 : 6, mouth: ok * .3 + (NOW < pip ? .3 * Math.abs(sin(7)) : 0), arm: [86, -130 - Math.max(0, sin(3)) * 30], hold: shape('M-34 -6 H34 L24 30 H-24Z', C.yellow) + circ(-12, -10, 10, C.cream) + circ(8, -12, 11, C.cream) + circ(22, -6, 8, C.cream) }))) +
      bubble(250, 560, 130, 92, C.cream, q, word(0, 16, 46, no, C.ink), 1) + (q > 0 && q < 1 ? '' : '') + many(5, (i) => { const u = P(pip, .4), a = (-150 + i * 28) * Math.PI / 180; return u <= 0 || u >= 1 ? '' : circ(310 + Math.cos(a) * 110 * u, 470 + Math.sin(a) * 90 * u, 6 * (1 - u), C.yellow) }) + bubble(830, 420, 240, 140, C.cream, ok, word(0, 24, HI ? 58 : 66, say('okay!', 'ठीक है!'), C.blue), 1)
  }
  /* What they could see, and what they could not. */
  const window_ = () => {
    const open = E(during('smile', HI ? .58 : .55), 1.1), h = mix(300, 860, open)
    return bg(C.cream) + dots('wi', 0, 0, 1280, 960, C.sand, (u, v) => .2 + v * .6) + clip('fr', rect(330, 110, 620, h, '#000', 30), bg(C.lilac) + put(640, 900, 3.1, robin({ has: (i) => i === 6 || i === 12 ? 1 : 0, look: 0, smile: 1, shiver: open * .7 }))) + `<rect x="330" y="110" width="620" height="${h}" rx="30" fill="none" stroke="${C.ink}" stroke-width="26"/>` + rect(300, 110 + h - 8, 680, 34, C.ink, 10) +
      many(4, (i) => put([110, 1170, 190, 1090][i], [330, 330, 640, 640][i] + sin(2, 6, i), [(i % 2 ? -1 : 1) * 1.5, 1.5], chick(...[WHO[0], WHO[1], WHO[2], [C.orange, C.rust]][i], { look: .8, lookY: i > 1 ? -.7 * (1 - open) : .2 * open, wide: open, blink: open > .5 ? 0 : undefined, seed: i }))) + (open < 1 ? fade(1 - open, many(4, (i) => put([180, 1110, 260, 1020][i], [230, 230, 540, 540][i], .5, shape('M0 30 C-50 -6 -34 -44 -6 -30 L0 -24 L6 -30 C34 -44 50 -6 0 30Z', C.orange), sin(3, 10, i)))) : '')
  }
  const phone = () => {
    const up = O(on('phone', -.1), .7), sent = B(during('wait', HI ? .7 : .66), .5), tick2 = E(on('check', -.1), .8), done = B(on('no', .05), .5), t = (x, y, w, c, k, s, ink, r) => put(x, y, r, rect(-w / 2, -50, w, 100, c, 44) + `<text class="logo" y="${HI ? 15 : 14}" font-size="${HI ? 40 : 38}" text-anchor="middle" fill="${ink}">${s}</text>`)
    return bg(blend(C.night, C.blue, done)) + dots('pn', 0, 0, 1280, 960, blend(C.ink, C.deep, done), (u, v) => v * .9) + halo(880, 460, 560 * up, C.deep) + put(300, 880, 2, cut(robin({ has: (i) => i === 6 || i === 12 ? 1 : 0, look: tick2 && !done ? .1 : .8, lookY: mix(-.2, .9, tick2 * (1 - cl(done))), tilt: 20 * tick2 * (1 - cl(done)) - 4, brow: done > .5 ? undefined : -1, shiver: .25 * (1 - cl(done)), sing: span(on('no'), off('no'), .1) * .4 * Math.abs(sin(11)) }))) +
      g(`translate(0 ${(1 - up) * 900}) rotate(4 900 480)`, cut(rect(620, 70, 540, 980, C.ink, 64)) + rect(648, 98, 484, 940, C.ground, 42) + t(850, 250, 380, C.cream, 0, say('one small favour…', 'एक छोटा-सा काम…'), C.ink, B(on('phone', .9), .5)) + t(930, 410, 360, C.orange, 1, say('tell you tomorrow?', 'कल बताऊँ?'), C.cream, sent) + t(950, 690, 310, C.orange, 1, say('not this time', 'इस बार नहीं'), C.cream, done) + (sent > .5 && done < .1 ? many(3, (i) => circ(740 + i * 34, 560 + Math.min(0, sin(6, 12, -i * .8)), 10, C.sand)) : '')) +
      put(330, 260, B(on('check', .5), .6) * (1 - cl(done)), many(2, (i) => put(-44 + i * 88, 0, 1.5, quill(C.yellow, C.gold), -10 + i * 20 + sin(3, 5, i))))
  }
  const sky = () => {
    const t0 = on('sky'), calm = E(off('sky', -.5), .5), leaf = P(on('sky', -.3), 2.2)
    return bg(C.blue) + dots('sk', 0, 0, 1280, 960, C.cream, (u, v) => (v - .45) * .8) + many(4, (i) => put(160 + i * 330 + sin(.5, 20, i), 150 + (i % 2) * 90, 1.1, shape('M-90 30 a44 44 0 0 1 14 -84 a62 62 0 0 1 116 -8 a44 44 0 0 1 50 92Z', C.cream))) + rect(-40, 830, 1400, 200, C.orange) + dots('sg', 0, 830, 1280, 130, C.rust, (u, v) => v) +
      put(640, 840, 1.9, cut(robin({ has: (i) => i === 6 || i === 12 ? 1 : 0, lookY: -.9 * (1 - calm), look: calm * .4, tilt: -14 * (1 - calm), blink: NOW < t0 + .4 ? 1 : undefined, puff: -.05 * (1 - calm), smile: calm > .9 ? 1 : 0 }))) + put(mix(760, 665, leaf) + sin(3.4, 60 * (1 - leaf)), mix(-60, 402, leaf), .9, shape('M0 -24 C20 -10 18 12 0 26 C-18 12 -20 -10 0 -24Z', C.yellow), 90 + sin(3.4, 40 * (1 - leaf)))
  }
  const asked = () => {
    const spoke = span(during('cold', .6), off('cold', .5), .3), up = E(off('cold', .1), .5), dawn = E(off('back', .3), 2), warm = 1 - dawn
    return tree({ cold: 1, dawn, warm: .6 * warm, her: { look: .5, shiver: 1 - E(on('back', .8), 1.2), tilt: -8 * spoke + sin(1.5, 3), sing: spoke * Math.abs(sin(11)) * .6, puff: E(off('back'), .8) * .06, smile: NOW > off('back', .6) && NOW < on('sing') ? 1 : 0 }, who: { up, wide: up * .7 * (1 - E(on('back'), .5)), blink: NOW < off('cold') ? .9 : undefined, look: .9, lookY: .2 }, more: bubble(900, 560, 210, 140, C.cream, spoke, many(3, (i) => line('M0 -38 V38 M-10 -28 L0 -18 L10 -28 M-10 28 L0 18 L10 28', C.blue, 8, `transform="rotate(${i * 60})"`)), -1) })
  }
  const song = () => {
    const beat = Math.max(0, sin(4.2)), k = on('sing', .2)
    return tree({ cold: 1, dawn: 1, her: { look: .5, lookY: -.3, tilt: -16 + sin(2.1, 5), sing: .35 + beat * .6, puff: .06 + beat * .03 }, who: { look: .9, lookY: .1, say: NOW > k + 1.6 ? .5 * Math.max(0, sin(4.2, 1, .4)) : 0, up: .5 * beat }, more: many(12, (i) => { const u = (NOW * .22 + i / 12) % 1, x = 880 - u * 900, y = 560 - Math.sin(u * 5 + i) * 60 - u * 300; return fade(E(k, .8) * (1 - u) * cl(u * 8), put(x, y, .9 + hash(i) * .4, circ(0, 0, 14, i % 2 ? C.orange : C.blue) + line('M12 0 V-56 q24 6 28 28', i % 2 ? C.orange : C.blue, 9), sin(3, 12, i))) }) })
  }
  return {
    scenes: [
      [0, giving], [on('storm', -.3), winter, [TURN.melt, .6]], [off('title', .9), sums, [TURN.cut, .1]], [on('why', -.3), loud, [TURN.iris(360, 420, C.orange), 1]],
      [on('study', -.3), study, [TURN.iris(640, 420, C.cream), .9]], [on('most', -.2), four, [TURN.wave(C.orange, C.cream, 1), 1]], [on('less', -.25), feared, [TURN.sheets(C.orange, C.yellow, 1), .9]], [on('real', -.3), soft, [TURN.iris(1054, 430, C.blue), .9]],
      [on('smile', -.3), window_, [TURN.wave(C.orange, C.lilac, 2), 1]], [on('phone', -.3), phone, [TURN.iris(640, 300, C.ink), .9]], [on('sky', -.4), sky, [TURN.wave(C.cream, C.lilac, -2), .9]], [on('cold', -.35), asked, [TURN.wave(C.ink, C.night, 1), 1]], [on('sing', -.2), song, [TURN.melt, .6]]
    ],
    over: () => titleCard(on('title', -.15), off('title', 1.35), say(['People-', 'pleasing'], ['पीपल', 'प्लीज़िंग']), C.rust, C.cream, C.yellow),
    sounds: () => [
      ['swing', .5, .3, -.3], ...WHEN.slice(0, 6).map(([t], i) => ['swish' + (i % 3 + 1), t, .6, .3]), ...WHEN.slice(0, 6).map(([t]) => ['tuck', t + FLY - .08, .35, -.3, 1.3]), ...WHEN.slice(6).map(([t], i) => ['swish' + (i % 3 + 1), t, .32, .3, 1.1]), ['bubbles', on('loved', .1), .25, 0, 1.3, 1],
      ...(NOW, [[1.0, 0], [1.25, 4], [1.5, 7], [2.1, 9], [2.35, 7]].map(([t, n]) => ['whistle', on('one', .9 + t), .16, .4, 2 ** ((n + 7) / 12), .22])),
      ['sheet', on('storm', -.3), .8], ['sheet', on('storm', .9), .4, .4, .8], ['tuck', on('liked', .2), .5, -.4], ['page3', on('title', -.1), .7], ['stroke', on('title', .65), .5], ['page3', off('title', 1.35), .6],
      ...[0, 1, 2].map((k) => ['knock', on('small', HI ? [1.0, 1.9, 2.8][k] : [1.1, 1.8, 2.5][k]), .6, .3, 1.2 - k * .1]), ...Array.from({ length: 10 }, (_, i) => ['swish1', on('count', .1 + i * .14), .18, -.3, 1.3]), ['tuck', during('why', .7), .4, 0, 1.3], ['knock', off('why', .15), 2.2, 0, .5], ['splash', off('why', .15), 1, 0, .7], ['bell', off('why', .16), .3, 0, .6],
      ['sheet', on('study', .1), .6], ['paper', during('study', .7), .6], ...[0, 1, 2, 3].map((i) => ['tuck', during('most', .22) + i * .12, .4, (i - 1.5) / 2, 1.2]), ...[0, 1, 2].map((i) => ['knock', during('most', .68) + i * .16, .5, (i - 1.5) / 2, .9]), ...[0, 1, 2].map((i) => ['pull', on('less', -.1) + i * .55, .3, i - 1 ? .4 * (i - 1) : 0]), ...[0, 1, 2].map((i) => ['light', during('less', .6) + i * .34, .5, (i - 1) * .4, .9 + i * .12]),
      ['light', off('real', .25), .6, -.4, 1.5], ['tuck', off('real', 1), .5, .3], ['slide', during('smile', .55), .7], ['lamp', on('phone', .2), .6], ['light', on('phone', .9), .6, .3, 1.3], ['tuck', during('wait', .68), .6, .3], ['tuck', on('no', .05), .8, .3, .9], ['swing', on('sky', .2), .3], ['light', on('sky', 1.85), .3, 0, .8], ['sheet', on('cold', -.3), .4], ['wings', off('cold', .1), .4, -.4], ...HOME.map((t, i) => ['swish' + (i % 3 + 1), t, .28, -.2 + i * .03, 1 + i * .02]), ...HOME.map((t, i) => ['light', t + FLY, .22, .3, 1 + i * .04]),
      ...[[0, 0], [.24, 4], [.48, 7], [.96, 12], [1.2, 9], [1.44, 7], [1.92, 9], [2.16, 7], [2.4, 4], [2.88, 7], [3.36, 12]].map(([t, n]) => ['whistle', off('sing', .1 + t), .34, .3 - t * .15, 2 ** ((n + 2) / 12), n === 12 ? .7 : .26])
    ]
  }
})
