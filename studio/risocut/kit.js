/* The risocut kit: cut paper shapes in a few flat inks, printed slightly rough. Everything the five films share.
   Characters stand with their feet at 0,0 and face right. Flip them with a negative scale. */
const C = { ink: '#17181B', cream: '#FBF1DC', orange: '#FF4A1C', rust: '#D93A10', blue: '#2257F5', deep: '#173FBF', night: '#10296F', yellow: '#FFCF33', gold: '#EFAE12', lilac: '#C8B8FF', plum: '#A28CEB', ground: '#EBE7DC', sand: '#D8CFBB' }
let NOW = 0, HI = false
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), mix = (a, b, t) => a + (b - a) * t
const prog = (t, a, d) => cl((t - a) / d), out = (x) => 1 - (1 - x) ** 4, io = (x) => x < .5 ? 4 * x ** 3 : 1 - (-2 * x + 2) ** 3 / 2
/** Lands with a trace of weight. */
const land = (x) => x <= 0 ? 0 : x >= 1 ? 1 : 1 - Math.exp(-6.5 * x) * Math.cos(9 * x) * (1 - x)
const P = (a, d = .6) => prog(NOW, a, d), O = (a, d = .6) => out(P(a, d)), E = (a, d = .6) => io(P(a, d)), B = (a, d = .7) => land(P(a, d))
/** Up at a, down again at b. */
const span = (a, b, d = .4, e = d) => E(a, d) * (1 - E(b, e))
const hit = (a, w = .12) => NOW < a ? 0 : Math.exp(-(NOW - a) / w)
/** Through (time, value) pairs, easing between each. */
const key = (...k) => { if (NOW <= k[0][0]) return k[0][1]; for (let i = 1; i < k.length; i++) if (NOW < k[i][0]) return mix(k[i - 1][1], k[i][1], io((NOW - k[i - 1][0]) / (k[i][0] - k[i - 1][0]))); return k.at(-1)[1] }
const sin = (s, a = 1, o = 0) => Math.sin(NOW * s + o) * a, hash = (n) => { const s = Math.sin(n * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s) }
const many = (n, f) => Array.from({ length: n }, (_, i) => f(i)).join('')
/** The same, kept as a list: for sounds. */
const list = (n, f) => Array.from({ length: n }, (_, i) => f(i))
const blinkNow = (seed = 0) => { const k = (NOW + seed * 1.7) % (3.1 + hash(seed) * 1.6); return k < .14 ? Math.sin(k / .14 * Math.PI) : 0 }

/* ── Shapes ── */
const g = (t, s, more = '') => `<g transform="${t}" ${more}>${s}</g>`
const put = (x, y, s, inner, r = 0) => { const [a, b] = Array.isArray(s) ? s : [s, Math.abs(s)]; return Math.abs(a) < .002 || Math.abs(b) < .002 ? '' : `<g transform="translate(${x} ${y}) rotate(${r}) scale(${a} ${b})">${inner}</g>` }
const cut = (s) => `<g class="cut">${s}</g>`
const fade = (o, s) => o <= .004 ? '' : o >= .996 ? s : `<g opacity="${o}">${s}</g>`
const rect = (x, y, w, h, c, r = 0, more = '') => `<rect x="${x}" y="${y}" width="${Math.max(0, w)}" height="${Math.max(0, h)}" rx="${r}" fill="${c}" ${more}/>`
const circ = (x, y, r, c, more = '') => r > 0 ? `<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" ${more}/>` : ''
const ring = (x, y, r, c, w) => r > 0 ? `<circle cx="${x}" cy="${y}" r="${r}" fill="none" stroke="${c}" stroke-width="${w}"/>` : ''
const shape = (d, c, more = '') => `<path d="${d}" fill="${c}" ${more}/>`
const line = (d, c, w = 8, more = '') => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${more}/>`
/** A line that draws itself, p from 0 to 1. */
const draw = (d, c, w, p) => p <= 0 ? '' : line(d, c, w, p < 1 ? `pathLength="1" stroke-dasharray="1.03" stroke-dashoffset="${1.03 * (1 - p)}"` : '')
const bg = (c) => rect(-40, -40, 1360, 1040, c)
const clip = (id, d, s) => `<clipPath id="${id}">${d}</clipPath><g clip-path="url(#${id})">${s}</g>`
const say = (en, hi) => HI ? hi : en
const word = (x, y, size, s, c, anchor = 'middle', k = 'serif') => `<text class="${k}" x="${x}" y="${y}" font-size="${size}" fill="${c}" text-anchor="${anchor}">${s}</text>`
const num = (x, y, size, s, c, anchor = 'middle') => word(x, y, size, s, c, anchor, 'num')
const hex = (c) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16))
const blend = (a, b, p) => { const A = hex(a), B = hex(b); return `#${A.map((v, i) => Math.round(mix(v, B[i], cl(p))).toString(16).padStart(2, '0')).join('')}` }
/** Printed dots. size(u, v) is how fat a dot is, 0 to 1, across the box. Kept once drawn. */
const dotted = {}
const dots = (id, x, y, w, h, c, size, step = 20) => {
  if (!dotted[id]) { let d = ''; for (let j = 0; j * step * .5 <= h; j++) for (let i = 0; i * step <= w; i++) { const X = i * step + (j % 2) * step / 2, Y = j * step * .5, r = cl(size(X / w, Y / h)) * step * .5; if (r > .8) d += `M${(X - r).toFixed(1)} ${Y.toFixed(1)}a${r.toFixed(1)} ${r.toFixed(1)} 0 1 0 ${(2 * r).toFixed(1)} 0a${r.toFixed(1)} ${r.toFixed(1)} 0 1 0 ${(-2 * r).toFixed(1)} 0` } dotted[id] = d }
  return `<path d="${dotted[id]}" transform="translate(${x} ${y})" fill="${c}"/>`
}
/** A floor with its shadow printed in dots. */
const floor = (y, c, d, x = -40, w = 1360) => rect(x, y, w, 1000 - y, c) + dots(`fl${y}${w}`, x, y, w, 1000 - y, d, (u, v) => v * .75)
const halo = (x, y, r, c) => g(`translate(${x} ${y}) scale(${r / 300})`, dots('halo', -300, -300, 600, 600, c, (u, v) => 1.15 - Math.hypot(u - .5, v - .5) * 2.35))
const sunny = (x, y, r, c, rays = 14, rc = c) => circ(x, y, r, c) + many(rays, (i) => `<path d="M0 ${-r - 26} V${-r - 62 - (i % 2) * 20}" stroke="${rc}" stroke-width="13" stroke-linecap="round" transform="translate(${x} ${y}) rotate(${i * 360 / rays + NOW * 9})"/>`)
const star = (x, y, r, c, n = 12, k = .55, a = 0) => shape('M' + Array.from({ length: n * 2 }, (_, i) => { const q = i % 2 ? r * k : r, b = (i / n * 180 + a) * Math.PI / 180; return `${(x + Math.sin(b) * q).toFixed(1)} ${(y - Math.cos(b) * q).toFixed(1)}` }).join('L') + 'Z', c)
const tick = (x, y, s, c, p = 1) => draw(`M${x - 34 * s} ${y + 2 * s} L${x - 8 * s} ${y + 28 * s} L${x + 38 * s} ${y - 30 * s}`, c, 17 * s, p)
const cross = (x, y, s, c, p = 1) => draw(`M${x - 30 * s} ${y - 30 * s} L${x + 30 * s} ${y + 30 * s}`, c, 17 * s, cl(p * 2)) + draw(`M${x + 30 * s} ${y - 30 * s} L${x - 30 * s} ${y + 30 * s}`, c, 17 * s, cl(p * 2 - 1))
/** A speech bubble, its tail at x,y. side is which way it leans. */
const bubble = (x, y, w, h, c, s, inner = '', side = 1) => put(x, y, s, cut(shape(`M0 0 L${side * 22} ${-54} H${side * 74}Z`, c) + rect(side > 0 ? -50 : 50 - w, -40 - h, w, h, c, Math.min(h / 2, 54))) + g(`translate(${side > 0 ? w / 2 - 50 : 50 - w / 2} ${-40 - h / 2})`, inner))
const clock = (x, y, r, h, m, c = C.cream, k = C.ink, hand = C.orange) => circ(x, y, r, c) + ring(x, y, r, k, r * .12) + many(12, (i) => `<path d="M0 ${-r * .76} V${-r * .66}" stroke="${k}" stroke-width="${r * .06}" stroke-linecap="round" transform="translate(${x} ${y}) rotate(${i * 30})"/>`) + `<path d="M0 0 V${-r * .42}" stroke="${k}" stroke-width="${r * .12}" stroke-linecap="round" transform="translate(${x} ${y}) rotate(${h * 30})"/><path d="M0 0 V${-r * .62}" stroke="${hand}" stroke-width="${r * .08}" stroke-linecap="round" transform="translate(${x} ${y}) rotate(${m * 6})"/>` + circ(x, y, r * .09, k)
const rain = (c = C.cream, n = 46, slant = .18, v = 1) => { let d = ''; for (let i = 0; i < n; i++) { const y = (hash(i) * 1200 + NOW * (900 + hash(i + 50) * 500) * v) % 1200 - 120, x = hash(i + 9) * 1500 - y * slant; d += `M${x.toFixed(0)} ${y.toFixed(0)} l${(-38 * slant).toFixed(0)} 38` } return line(d, c, 5, 'opacity=".55"') }
const moonShape = (x, y, s, c) => put(x, y, s, shape('M10 -58 a58 58 0 1 0 44 92 a46 46 0 1 1 -44 -92Z', c))

/** Outlines that can melt into one another: how far the edge is from the middle, all the way round. */
const ROUND = { dot: () => 1, star: (a) => .78 + .22 * Math.cos(a * 9), square: (a) => .9 / Math.max(Math.abs(Math.cos(a)), Math.abs(Math.sin(a))), drop: (a) => .8 + .55 * Math.max(0, Math.cos(a)) ** 9, leaf: (a) => .42 + .75 * Math.abs(Math.cos(a)) ** 3, heart: (a) => 1.05 - .5 * Math.max(0, Math.cos(a)) ** 6 + .28 * Math.max(0, -Math.cos(a)) ** 5, wide: (a) => 1 / Math.hypot(Math.sin(a) / 1.9, Math.cos(a) / .75), flower: (a) => .8 + .2 * Math.cos(a * 5), blob: (a) => 1 + .07 * Math.sin(a * 3 + NOW * 2.1) + .05 * Math.sin(a * 2 - NOW * 1.6) }
const morph = (x, y, r, from, to, p, c, turn = 0) => r <= 0 ? '' : shape('M' + Array.from({ length: 90 }, (_, i) => { const a = i / 45 * Math.PI, q = r * mix(ROUND[from](a), ROUND[to](a), cl(p, -.2, 1.2)), b = a + turn * Math.PI / 180; return `${(x + Math.sin(b) * q).toFixed(1)} ${(y - Math.cos(b) * q).toFixed(1)}` }).join('L') + 'Z', c)
/** A cone of stage light: top, foot, half the width of the pool. */
const beam = (x0, y0, x, y, w, c = C.yellow, o = 1, top = 46) => w <= 0 ? '' : fade(o, shape(`M${x0 - top} ${y0} H${x0 + top} L${x + w} ${y} A${w} ${w * .2} 0 0 1 ${x - w} ${y}Z`, c, 'opacity=".34"') + `<ellipse cx="${x}" cy="${y}" rx="${w}" ry="${w * .2}" fill="${c}"/>`)

/* ── Faces ── */
const eye = (x, y, r, o = {}, white = C.cream, k = C.ink) => {
  const { look = 0, lookY = 0, blink = 0, lid = 0, wide = 0 } = o, R = r * (1 + wide * .3), id = `e${(eye.n = (eye.n || 0) + 1)}`
  if (blink > .7) return line(`M${x - R} ${y} q${R} ${R * .8} ${2 * R} 0`, k, r * .42)
  const open = 1 - Math.max(blink, lid)
  return (open < .98 ? `<clipPath id="${id}"><rect x="${x - R}" y="${y + R - 2 * R * open}" width="${2 * R}" height="${2 * R}"/></clipPath><g clip-path="url(#${id})">` : '<g>') + circ(x, y, R, white) + circ(x + look * R * .45, y + lookY * R * .45, R * .47, k) + '</g>' + (open < .8 ? line(`M${x - R} ${y + R - 2 * R * open} h${2 * R}`, k, r * .34) : '')
}
const limb = (a, b, c, w, bend = .22) => { const dx = b[0] - a[0], dy = b[1] - a[1]; return line(`M${a} Q${(a[0] + b[0]) / 2 - dy * bend} ${(a[1] + b[1]) / 2 + dx * bend} ${b}`, c, w) }

/** Nobody ever stands quite still. */
const breathe = (q, seed) => q + Math.sin(NOW * 2.3 + seed * 2) * .012
/** A rat. c body, d shade, k marks. look, lookY, blink, lid, tilt, squash, walk (steps so far), arm and arm2 (where the hands are), hold (drawn at the hand). */
function rat(o = {}) {
  const { c = C.lilac, d = C.plum, k = C.ink, tilt = 0, squash = 0, walk, arm, arm2, hold = '', behind = '', hat = '', wear = '', brow, mouth = 0, tail = 0, seed = 1, sit } = o
  const bl = o.blink ?? blinkNow(seed), w = walk === undefined ? 0 : walk, step = walk === undefined ? 0 : 1, bob = step * Math.abs(Math.sin(w)) * -9
  const foot = (x, q) => `<ellipse cx="${x + step * Math.cos(w + q) * 26}" cy="${-8 - step * Math.max(0, Math.sin(w + q)) * 16}" rx="32" ry="12" fill="${d}"/>`
  return `<g transform="scale(${1 + breathe(squash, seed) * .5} ${1 - breathe(squash, seed)})">` + line(`M-58 -22 C-120 ${-10 + tail} -130 ${-60 - tail} -178 ${-34 + Math.sin(NOW * 2 + seed) * 10}`, d, 13) + foot(-28, Math.PI) + foot(34, 0) + g(`translate(0 ${bob})`, behind +
    (arm2 ? limb([24, -112], arm2, d, 24) + circ(arm2[0], arm2[1], 15, d) : '') +
    shape('M-72 -10 C-104 -100 -74 -190 -22 -214 C40 -226 84 -150 86 -84 C88 -46 84 -24 70 -10 C40 0 -40 0 -72 -10Z', c) + wear +
    g(`translate(6 -196) rotate(${tilt})`, circ(30, -48, 32, d) + circ(30, -48, 16, k) + shape('M-64 10 C-60 -50 10 -66 66 -46 L142 2 C156 12 150 26 136 26 L52 48 C4 62 -58 62 -64 10Z', c) +
      (mouth > 0 ? shape(`M74 ${40} Q96 ${40 + mouth * 34} 116 30Z`, k) : line('M84 36 q14 8 26 -6', k, 5)) + circ(146, 12, 11, k) + circ(-26, -36, 43, c) + circ(-26, -36, 25, k) + eye(52, -12, 16, { ...o, blink: bl }, C.cream, k) + (brow ? line(`M32 ${-38 + brow * 7} L74 ${-38 - brow * 7}`, k, 8) : '') + line('M112 20 l34 14 M110 14 l40 0', k, 3, 'opacity=".55"') + hat) +
    (arm ? limb([34, -116], arm, d, 25) + circ(arm[0], arm[1], 16, d) + g(`translate(${arm[0]} ${arm[1]})`, hold) : '')) + '</g>'
}
/** A pigeon. bread, thread, say (beak open), flap (0 folded to 1). */
function pigeon(o = {}) {
  const { c = C.cream, d = C.blue, k = C.ink, leg = C.orange, tilt = 0, squash = 0, walk, bread = 0, thread = 0, say = 0, hat = '', flap = 0, seed = 2, nod = 0, wear = '', brow } = o
  const bl = o.blink ?? blinkNow(seed), w = walk ?? 0, step = walk === undefined ? 0 : 1, lift = (q) => step * Math.max(0, Math.sin(w + q)) * 18, go = (q) => step * Math.cos(w + q) * 22
  const legs = `<g stroke="${leg}" stroke-width="10" stroke-linecap="round" fill="none"><path d="M-14 -34 L${-16 + go(0)} ${-5 - lift(0)} l24 0 M-16 -34 m${go(0) - 0} ${29 - lift(0)} l-12 0"/><path d="M26 -34 L${24 + go(Math.PI)} ${-5 - lift(Math.PI)} h24 M24 -34 m${go(Math.PI)} ${29 - lift(Math.PI)} l-12 0"/></g>`
  const jut = step * Math.sin(w * 2) * 9
  return `<g transform="scale(${1 + breathe(squash, seed) * .5} ${1 - breathe(squash, seed)})">` + legs + (thread ? line(`M14 -14 q14 -14 26 0 t22 2 q30 10 ${70 * thread} -4 t${60 * thread} 6`, C.orange, 7) : '') + g('translate(0 -26)', shape('M-52 -30 L-152 12 L-124 38 L-10 -4Z', k) +
    shape('M-60 -20 C-104 -110 -62 -176 -44 -216 L72 -216 C84 -180 104 -92 46 -8 C10 4 -30 4 -60 -20Z', c) + wear + (bread > 0 ? slice(bread) : '') +
    g(`translate(${jut} ${nod * 12}) translate(14 -206) rotate(${tilt})`, shape('M-60 8 C-70 -98 44 -108 56 -30 L62 14 Q0 40 -60 8Z', c) + shape(`M52 -46 L106 ${-22 - say * 8} L54 ${-14 - say * 8}Z`, k) + (say > 0 ? shape(`M52 -16 L96 ${-6 + say * 12} L48 ${-2 + say * 6}Z`, k) : '') + eye(20, -40, 15, { ...o, blink: bl }, C.yellow, k) + (brow ? line(`M0 ${-63 + brow * 7} L42 ${-63 - brow * 7}`, k, 8) : '') + hat) +
    (flap > 0 ? g(`translate(-10 -120) rotate(${-30 - Math.sin(NOW * 17) * 48 * flap})`, shape('M0 30 C-40 -40 -150 -70 -200 -40 C-170 -10 -150 20 -96 40 C-60 56 -20 56 0 30Z', d)) : shape('M-48 -40 C-70 -110 -22 -158 26 -164 C46 -112 20 -56 -48 -40Z', d) + line('M-34 -62 q30 -16 44 -50 M-38 -86 q24 -12 34 -36', k, 5, 'opacity=".35"')) +
    '') + '</g>'
}
/** The slice of bread, worn. */
const slice = (s = 1) => put(4, -128, s, cut(shape('M-122 -36 C-152 -54 -132 -98 -96 -90 C-44 -106 56 -106 102 -90 C138 -98 158 -54 128 -36 L128 66 Q4 82 -122 66Z M-46 -34 V2 Q8 14 70 2 V-34 C62 -62 -36 -66 -46 -34Z', C.rust, 'fill-rule="evenodd"') + shape('M-104 -46 C-132 -60 -116 -80 -92 -72 C-40 -88 52 -88 98 -72 C122 -80 138 -60 110 -46 L110 50 Q4 64 -104 50Z M-58 -34 V12 Q8 26 82 12 V-34 C72 -74 -46 -78 -58 -34Z', C.yellow, 'fill-rule="evenodd"') + line('M-88 -18 h10 M-72 18 h10 M-34 34 h10 M14 40 h10 M58 30 h10 M84 0 h10 M82 -34 h10', C.rust, 8)))
/** The crow. fly above 0 puts him in the air. */
function crow(o = {}) {
  const { c = C.ink, d = C.blue, leg = C.orange, tilt = 0, squash = 0, walk, say = 0, fly = 0, seed = 3, lift = 0, slump = 0, wet = 0, k = C.cream } = o
  const bl = o.blink ?? blinkNow(seed), st = walk === undefined ? 0 : 1, w = walk ?? 0
  const head = g(`translate(74 ${-246 + slump * 26}) rotate(${tilt + slump * 12})`, shape('M-66 54 C-74 -40 -10 -86 52 -62 C88 -44 92 10 64 40 C30 66 -30 76 -66 54Z', c) + shape('M-46 -36 L-62 -96 L-12 -66 L-20 -112 L32 -66Z', c, wet ? 'transform="rotate(-24 -20 -50)"' : '') + shape(`M62 -46 L166 ${-12 - say * 16} L66 ${6 - say * 8}Z`, c) + shape(`M58 ${2 + say * 4} L142 ${say * 26 - 2} L54 26Z`, c) + eye(30, -22, 18, { ...o, blink: bl }, C.yellow, c))
  if (fly > 0) { // in the air, side on, two wings beating
    const f = Math.sin(NOW * (o.beat ?? 13)), wing = (s, col, m) => g(`translate(-8 -120) scale(1 ${s})`, shape('M-46 0 C-80 -120 -150 -230 -250 -290 C-236 -230 -260 -220 -250 -180 C-220 -160 -236 -140 -210 -110 C-170 -90 -180 -60 -130 -40 C-90 10 30 20 52 -6 C20 -30 -20 -20 -46 0Z', col, m))
    return g(`rotate(${o.pitch ?? 0})`, wing(.28 + f * .8, d) + shape('M-96 -112 L-290 -84 L-268 -52 L-296 -34 L-90 -72Z', c) + shape('M-120 -92 C-90 -160 40 -190 110 -158 C140 -110 90 -48 -10 -50 C-60 -52 -110 -66 -120 -92Z', c) + g('translate(44 74) rotate(8)', head) + wing(.12 + f, c) + line('M-50 -56 l-44 16 M-26 -52 l-44 18', leg, 9))
  }
  return `<g transform="scale(${1 + breathe(squash, seed) * .5} ${1 - breathe(squash, seed)})"><g stroke="${leg}" stroke-width="11" stroke-linecap="round" fill="none"><path d="M-14 -40 L${-14 + st * Math.cos(w) * 24} ${-6 - st * Math.max(0, Math.sin(w)) * 20} h28 m-28 0 h-14"/><path d="M30 -40 L${32 - st * Math.cos(w) * 24 + lift * 10} ${-6 - st * Math.max(0, -Math.sin(w)) * 20 - lift * 46} h28 m-28 0 h-14"/></g>` + g('translate(0 -16)', shape('M-60 -110 L-204 2 L-170 24 L-130 14 L-118 34 L0 -20Z', c) + shape(`M-84 -30 C-108 -150 -40 -214 26 -238 L130 -210 C142 -120 96 -20 6 -18 C-30 -14 -70 -16 -84 -30Z`, c) + head + g(`rotate(${o.wing ?? 0} 20 -166)`, shape('M-56 -46 C-76 -120 -22 -168 30 -176 C50 -120 20 -62 -56 -46Z', d) + line('M-40 -70 q34 -18 50 -54 M-44 -96 q26 -14 38 -38', k, 5, 'opacity=".4"')) + (wet ? many(5, (i) => { const q = (NOW * 1.3 + hash(i)) % 1; return shape(`M0 -16 C12 0 10 12 0 12 C-10 12 -12 0 0 -16Z`, C.lilac, `transform="translate(${-90 + i * 52} ${-40 + q * q * 60}) scale(${1 - q * .5})" opacity="${1 - q}"`) }) : '')) + '</g>'
}
/** One paper link, a minute already spent. */
const link = (x, y, r = 0, s = 1, c = C.cream, e = C.sand) => `<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><ellipse rx="30" ry="19" fill="none" stroke="${e}" stroke-width="15" transform="translate(4 5)"/><ellipse rx="30" ry="19" fill="none" stroke="${c}" stroke-width="15"/><path d="M-14 -19 h7 M4 -19 h12 M-10 19 h14" stroke="${C.ink}" stroke-width="3" opacity=".5"/></g>`
/** A heap of n links, seen from the side. */
const heap = (x, y, n, s = 1, c, e) => { let o = '', i = 0; for (let row = 0; i < n; row++) { const w = Math.max(1, 9 - row * 2); for (let k = 0; k < w && i < n; k++, i++) o += link((k - (w - 1) / 2) * 46 + (hash(i) - .5) * 20, -20 - row * 27 + (hash(i + 7) - .5) * 8, (hash(i + 3) - .5) * 70, 1, c, e) } return put(x, y, s, o) }
/** Links along a curve given by f(0..1) -> [x, y]. */
const chain = (f, n, s = 1, c, e) => many(n, (i) => { const u = (i + .5) / n, [x, y] = f(u), [X, Y] = f(u + .01), a = Math.atan2(Y - y, X - x) * 180 / Math.PI; return link(x, y, a + (i % 2 ? 18 : -18), s, c, e) })
/** Somebody in the crowd, all one colour. */
const shadow = (i, c, k = C.ink, o = {}) => (i % 2 ? pigeon : rat)({ c, d: c, k, leg: c, seed: i + 4, ...o }).replaceAll(C.yellow, C.cream)

/* ── How one scene becomes the next. Each takes p (0 to 1), the old picture and the new one. ── */
const TURN = {
  cut: (p, a, b) => b(),
  /** The next scene opens from a point. */
  iris: (x, y, c) => (p, a, b) => a() + (c ? circ(x, y, io(cl(p * 1.4)) * 1620, c) : '') + clip('tn', circ(x, y, io(cl((p - .1) / .9)) * 1620 + .1, '#000'), b()),
  /** Sheets of coloured paper sweep across. */
  sheets: (c1, c2, dir = 1) => (p, a, b) => {
    const q = (k) => io(cl((p - k) / .62)), X = (v) => dir > 0 ? mix(-120, 1420, v) : mix(1400, -140, v)
    const edge = (x) => { let d = ''; for (let i = 0; i <= 12; i++) d += `L${(x + (i % 2 ? 1 : -1) * 13 + hash(i) * 16).toFixed(0)} ${i * 80} `; return d }
    const side = (x) => dir > 0 ? `M-60 0 ${edge(x)} L-60 960Z` : `M1340 0 ${edge(x)} L1340 960Z`
    return a() + cut(shape(side(X(q(0))), c1)) + cut(shape(side(X(q(.19))), c2)) + `<clipPath id="tn"><path d="${side(X(q(.38)))}"/></clipPath><g clip-path="url(#tn)">${b()}</g>`
  },
  /** A tide of ink rolls over the old scene and leaves the new one behind it. dir: 1 from the left, -1 from the right, 2 up, -2 down. */
  wave: (c1, c2, dir = 1) => (p, a, b) => {
    const edge = (q, k) => { const up = Math.abs(dir) === 2, L = up ? 960 : 1280, S = up ? 1280 : 960, e = mix(-200, L + 200, q), pt = (u) => { const v = e + Math.sin(u * 5.2 + p * 7 + k) * 74 * Math.sin(Math.PI * cl(p)) + Math.sin(u * 11 - p * 9 + k * 2) * 26, w = dir > 0 ? v : L - v; return up ? `${(u * S).toFixed(0)} ${(960 - w).toFixed(0)}` : `${w.toFixed(0)} ${(u * S).toFixed(0)}` }
      const P = Array.from({ length: 33 }, (_, i) => pt(i / 32)).join('L'); return up ? (dir > 0 ? `M0 980 L${P}L1280 980Z` : `M0 -20 L${P}L1280 -20Z`) : (dir > 0 ? `M-20 0 L${P}L-20 960Z` : `M1300 0 L${P}L1300 960Z`) }
    const q = (k) => io(cl((p - k) / .7))
    return a() + cut(shape(edge(q(0), 0), c1)) + cut(shape(edge(q(.14), .8), c2)) + clip('tn', `<path d="${edge(q(.3), 1.6)}"/>`, b())
  },
  /** One picture melts into the next, in place. */
  melt: (p, a, b) => a() + fade(io(p), b()),
  /** The camera moves on. dx, dy is where the next scene lies. */
  push: (dx, dy) => (p, a, b) => { const q = io(p); return g(`translate(${-dx * 1280 * q} ${-dy * 960 * q})`, a()) + g(`translate(${dx * 1280 * (1 - q)} ${dy * 960 * (1 - q)})`, clip('tn', rect(-1, -1, 1282, 962, '#000'), b())) },
  /** The old scene becomes a card and is dealt away. */
  deal: (c = C.ground) => (p, a, b) => { const q = io(cl(p * 1.9)), r = io(cl(p * 1.7 - .7)); return b() + fade(1 - cl(r * 1.4 - .4), rect(-40, -40, 1360, 1040, c, 0, `opacity="${1 - r}"`)) + `<g class="cut" transform="translate(${-1500 * r} ${120 * r}) rotate(${-16 * r} 640 900) translate(640 480) scale(${1 - .28 * q}) translate(-640 -480)"><clipPath id="tn"><rect width="1280" height="960" rx="${54 * q}"/></clipPath><g clip-path="url(#tn)">${a()}</g></g>` },
  /** Torn down the middle. */
  tear: (p, a, b) => { const q = io(p), e = (s) => { let d = ''; for (let i = 0; i <= 16; i++) d += `L${640 + (i % 2 ? 1 : -1) * (14 + hash(i) * 20)} ${i * 60} `; return s < 0 ? `M-40 0 ${d} L-40 960Z` : `M1320 0 ${d} L1320 960Z` }; return b() + [-1, 1].map((s) => `<g class="cut" transform="translate(${s * 820 * q} ${60 * q}) rotate(${s * 9 * q} 640 960)"><clipPath id="tr${s}"><path d="${e(s)}"/></clipPath><g clip-path="url(#tr${s})">${a()}</g></g>`).join('') }
}

/* ── The film ── */
let FILM, TIME
/** When a line starts and ends, in this language. during(id, .5) is half way through it. */
const on = (id, more = 0) => TIME.lines[id][0] + more, off = (id, more = 0) => TIME.lines[id][1] + more, during = (id, k, more = 0) => mix(...TIME.lines[id], k) + more
/** scenes: [start, draw, [turn, seconds]]. A turn begins half its length before the start. */
window.film = (make) => { window.MAKE = make }
/** The name of the thing, on a card that drops in. */
function titleCard(a, z, lines, ground, ink, blob) {
  const p = O(a, .7), q = E(z, .6); if (p <= 0 || q >= 1) return ''
  const size = HI ? 150 : Math.min(186, 2050 / Math.max(...lines.map((l) => l.length))), y0 = 560 - (lines.length - 1) * size * .5
  return g(`translate(${90 * (1 - p)} ${1100 * (1 - p) - 1160 * q}) rotate(${7 * (1 - p) - 5 * q})`, cut(rect(-60, -60, 1400, 1090, ground, 60 * Math.max(1 - p, Math.min(1, q * 3)))) + circ(1090, 170, B(a + .25) * 230, blob) + dots('tc', 860, -60, 470, 470, ground, (u, v) => .9 - Math.hypot(u - .1, v - .95) * 1.1, 24) + lines.map((l, i) => { const k = O(a + .3 + i * .16, .55); return fade(k, word(96, y0 + i * size * (HI ? 1.25 : 1.02) + (1 - k) * 70, size, l, ink, 'start')) }).join('') + draw(`M100 ${y0 + (lines.length - 1) * size * 1.1 + 84} q180 -34 360 -6 t300 -14`, blob, 18, E(a + .8, .6)))
}
window.setup = async (time) => {
  TIME = time; HI = time.lang === 'hi'; if (HI) document.body.classList.add('hi')
  FILM = MAKE(); FILM.scenes.sort((a, b) => a[0] - b[0])
  // The print: specks where the ink did not take, and the tooth of the paper. Both stay with the page, not the picture.
  const s = document.getElementById('specks').getContext('2d'), t = document.getElementById('tooth').getContext('2d')
  s.fillStyle = C.cream; t.fillStyle = C.ink
  for (let i = 0; i < 5200; i++) { s.globalAlpha = .08 + hash(i) * .26; s.beginPath(); s.arc(hash(i + .1) * 1280, hash(i + .2) * 960, .5 + hash(i + .3) ** 5 * 1.9, 0, 7); s.fill() }
  for (let i = 0; i < 9000; i++) { t.globalAlpha = .03 + hash(i + .4) * .1; t.fillRect(hash(i + .5) * 1280, hash(i + .6) * 960, 1 + hash(i + .7) * 1.6, 1 + hash(i + .8) * 1.2) }
  await Promise.all(['100px Fraunces', '500 100px Fraunces', '100px Archivo', '100px Hand', '600 50px Deva', '800 50px Archivo'].map((f) => document.fonts.load(f, f.includes('Deva') ? 'यस्' : 'a')))
  return FILM.sounds?.() ?? []
}
window.at = (t) => {
  NOW = t; eye.n = 0
  const S = FILM.scenes, head = (i) => S[i]?.[2] ? S[i][0] - S[i][2][1] / 2 : S[i]?.[0] ?? 1e9
  let i = S.length - 1; while (i && t < head(i)) i--
  const turn = i ? S[i][2] : null, p = turn ? prog(t, head(i), turn[1]) : 1
  const close = FILM.bare ? 0 : prog(t, TIME.end - 1.1, 1), start = FILM.bare ? 0 : 1 - prog(t, 0, .3)
  document.getElementById('flat').innerHTML = (p < 1 ? turn[0](p, S[i - 1][1], S[i][1]) : S[i][1]()) + (FILM.over?.() ?? '') + (close + start > 0 ? `<rect width="1280" height="960" fill="${C.ink}" opacity="${Math.max(close, start)}"/>` : '')
}
