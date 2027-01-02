/* The intro on every Braincurd film. Your mind sits happily in the pot, somebody churns it faster and faster, and the name is what is left. Cut to the beats of braincurd.m4a. */
window.film(() => {
  const L = window.LOGO, HIT = 1.86, BEAT = .4925, beat = (n, more = 0) => HIT + n * BEAT + more
  /** Every edge is laid down before any paper, so neighbours share one outline. */
  const letter = (l, k, c, mark, run, edge) => {
    const drip = (l.drips ?? []).map(([x, y, len]) => `M${x} ${y} v${Math.max(.1, len * run)}`).join('')
    return put(l.x, l.y, [k * l.s, k * l.s], edge ? line(l.bone, C.ink, L.LOGO_EDGE) + (run > .02 ? line(drip, C.ink, 34) : '') : (run > .02 ? line(drip, c, 15) : '') + line(l.bone, c, L.LOGO_FAT) + line(l.marks, mark, 6))
  }
  /** round is how far the churner has gone, dizzy is 0 to 1, slosh is how high the curd jumps. */
  const pot = (round, dizzy, slosh, pop = 0) => {
    const p = L.LOGO_POT, a = Math.sin(round), face = (x) => dizzy < .5 ? eye(x, -6, 11, { look: a * .9, lookY: -.3, blink: blinkNow(4) }) : circ(x, -6, 14, C.cream) + g(`translate(${x} -6) rotate(${round * 70})`, line(p.spiral, C.ink, 3.4))
    return g(`translate(${46 + a * 15} ${-66}) rotate(${30 + a * 15})`, line(p.stick, C.ink, 25) + line(p.stick, C.gold, 13) + line(p.grip, C.rust, 13)) +
      g(`translate(${-12 + a * 7} ${-136 - slosh * 14 - pop}) rotate(${a * 9 * (.4 + dizzy)})`, `<path d="${p.brain}" fill="${C.ink}" stroke="${C.ink}" stroke-width="20" stroke-linejoin="round"/>` + shape(p.brain, C.lilac) + line(p.folds, C.plum, 5) + face(-18) + face(18) + shape(p.grin, C.ink) + circ(2, 31, 6, C.orange)) +
      `<g stroke="${C.ink}" stroke-width="20" stroke-linejoin="round">${shape(p.body, C.ink)}${shape(p.rim, C.ink)}<g transform="translate(0 -46) scale(1 ${1 + slosh * .22}) translate(0 46)">${shape(p.curd, C.ink)}</g></g>` +
      shape(p.body, C.orange) + shape(p.shade, C.rust) + line(p.trim, C.yellow, 6) + shape(p.rim, C.rust) + g(`translate(0 -46) scale(1 ${1 + slosh * .22}) translate(0 46)`, shape(p.curd, C.cream)) + line('M-66 -62 q20 -12 40 -6 M30 -70 q18 -4 30 4', C.sand, 5)
  }
  const drop = (x, y, r, s = 1) => put(x, y, s, `<path d="M0 -22 C16 2 14 18 0 18 S-16 2 0 -22Z" fill="${C.cream}" stroke="${C.ink}" stroke-width="6" stroke-linejoin="round"/>`, r)
  const rays = (turn, x, y) => bg(C.blue) + g(`translate(${x} ${y}) rotate(${turn})`, many(12, (i) => shape('M0 0 L-118 -1100 H118Z', C.deep, `transform="rotate(${i * 30})"`))) + dots('bc', 0, 0, 1280, 960, C.night, (u, v) => Math.hypot(u - .5, v - .5) * 1.15 - .22)
  // Every turn of the churner is quicker than the one before.
  const churn = (t) => 5 * t + 7.2 * t ** 2.6
  const churning = () => {
    const t = NOW, rush = E(.5, 1.3), round = churn(t), up = B(0, .6), zoom = 1 + rush * .22 + E(HIT - .2, .25) * .5, slosh = Math.abs(Math.sin(round)) * rush
    return rays(t * 14 + rush * 60, 640, 520) + g(`translate(640 640) scale(${zoom}) translate(-640 -640)`,
      many(18, (i) => { const at = .55 + i * .068, q = P(at, .62), a = (hash(i) - .5) * 2.3, far = 330 + hash(i + 5) * 340; return q <= 0 || q >= 1 ? '' : drop(640 + Math.sin(a) * far * q, 470 - Math.cos(a) * far * q + 520 * q * q, a * 57 + q * 120 * Math.sign(a), 1.5 + hash(i + 2)) }) +
      put(640 + Math.sin(round * 1.3) * 7 * rush, 690 + (1 - up) * 620, [2.8 * (1 + Math.sin(round * 2) * .03 * rush), 2.8 * (1 - Math.sin(round * 2) * .03 * rush)], cut(pot(round, E(.95, .3), slosh)), Math.sin(round) * 3.5 * rush))
  }
  const splat = (r, c) => r <= 0 ? '' : shape('M' + Array.from({ length: 120 }, (_, i) => { const a = i / 60 * Math.PI, q = r * (1 + .2 * Math.sin(a * 7 + 1) * Math.sin(a * 3) + .07 * Math.sin(a * 13)); return `${(640 + Math.cos(a) * q).toFixed(1)} ${(470 + Math.sin(a) * q).toFixed(1)}` }).join('L') + 'Z', c)
  const named = () => {
    const t = NOW, last = beat(4), kick = hit(last, .13), round = churn(HIT) + (t - HIT) * 7, sub = L.LOGO_SUB[HI ? 'hi' : 'en'], open = O(beat(3, -.04), .45)
    const jig = (i) => sin(4.4, 1.6, i * 1.3), [px, py, pr, ps] = ['x', 'y', 'r', 's'].map((k) => L.LOGO_POT[k]), flung = B(last, .5)
    const on = (edge) => (l, a, i, c, mark, from) => { const k = B(a, .5), q = O(a, .34); return t < a ? '' : g(`translate(0 ${from * (1 - q) + jig(i)}) rotate(${l.r + (1 - q) * (i % 2 ? 24 : -24) + sin(3.1, .8, i)} ${l.x} ${l.y})`, letter(l, k, c, mark, E(a + .22, 1.5) * (1 + sin(2.6, .05, i)), edge)) }
    return rays(HIT * 14 + 60 + (t - HIT) * 9, 640, 480) + g(`translate(640 480) scale(${1.5 * (1 + kick * .045 + (t - HIT) * .006)}) translate(-410 -238)`,
      many(3, (i) => { const [x, y, r, s] = L.LOGO_BITS.bolts[i]; return put(mix(400, x, flung), mix(250, y, flung), s * flung, `<path d="${L.LOGO_BOLT}" fill="${C.yellow}" stroke="${C.ink}" stroke-width="7" stroke-linejoin="round"/>`, r + sin(9, 5, i)) }) +
      many(3, (i) => { const [x, y, r] = L.LOGO_BITS.twinkles[i]; return put(x, y, flung * (1 + sin(7, .22, i * 2)), star(0, 0, r, C.yellow, 4, .28)) }) +
      many(6, (i) => { const [x, y, r] = L.LOGO_BITS.drops[i], q = B(HIT + .12 + i * .03, .6); return drop(mix(400, x, q), mix(250, y, q) + sin(3, 3, i), r, .82 * q) }) +
      put(px, py + sin(2.2, 2), ps * B(HIT + .1, .6) * (1 + kick * .06), cut(pot(round, 1, Math.abs(Math.sin(round)) * .5, kick * 16)), pr + sin(3.4, 2)) +
      cut([true, false].map((e) => L.LOGO_BRAIN.map((l, i) => on(e)(l, HIT + .08 + i * .075, i, C.lilac, C.plum, 90)).join('')).join('')) + cut([true, false].map((e) => L.LOGO_CURD.map((l, i) => on(e)(l, beat(1, i * BEAT / 4 - .03), i + 5, C.cream, C.sand, -190)).join('')).join('')) +
      (open > 0 ? put(404, 446 + sin(2.4, 1.5), [open, 1], cut(`<g stroke="${C.ink}" stroke-width="9" stroke-linejoin="round">${shape('M-226 -18 L-276 -10 L-252 16 L-280 44 L-206 36Z M226 -18 L276 -10 L252 16 L280 44 L206 36Z', C.gold)}${shape('M-232 -30 Q0 -42 232 -30 V30 Q0 18 -232 30Z', C.yellow)}</g>`) + `<text class="logo" y="${HI ? 12 : 10}" font-size="${HI ? 46 : 47}" text-anchor="middle" fill="${C.ink}" opacity="${E(beat(3, .12), .2)}">${sub}</text>`, -2) : '')) +
      (t < HIT + .65 ? splat(1500 * (1 - O(HIT + .02, .6)), C.cream) : '')
  }
  const burst = (p, a, b) => p >= 1 ? b() : a() + splat(1500 * p ** 2.4, C.cream)
  return {
    bare: true, // it opens and closes on its own, with no fade
    scenes: [[0, churning], [HIT - .1, named, [burst, .2]], [5.2, () => bg(C.ground), [TURN.wave(C.cream, C.yellow, -2), .8]]],
    sounds: () => [['swing', .1, .25], ['bubbles', .5, .35, 0, 1.2, 1.3], ['splash', HIT - .06, .9], ...L.LOGO_BRAIN.map((_, i) => ['tuck', HIT + .08 + i * .075, .22, i * .2 - .4, 1 + i * .08]), ...L.LOGO_CURD.map((_, i) => ['knock', beat(1, i * BEAT / 4), .3, i * .2 - .3, .8 + i * .1]), ['paper', beat(3, -.04), .5, 0, 1.3], ['splash', 4.86, .3, 0, .8]]
  }
})
