/**
 * The Braincurd logo, cut from paper: letters made of brain, letters made of curd, and the pot your mind is churned in.
 * Single source for the series card (`components/ed/CardArt.vue`) and the intro on every film (`studio/risocut/films/braincurd.js`).
 * Laid out on the 800 by 500 of a card. Each letter is a fat line, so `bone` is the middle of it, in a box about 100 wide around 0,0.
 */
export interface LogoLetter { ch: string; x: number; y: number; r: number; s: number; bone: string; marks: string; drips?: number[][] }

export const LOGO_SUB = { en: '(dimag ka dahi)', hi: '(दिमाग का दही)' }
export const LOGO_FAT = 38
export const LOGO_EDGE = 60

const R = 'M-30 58 V-58 H4 a30 30 0 0 1 0 60 H-30 M2 4 L34 58'
/** `marks` are the folds of the brain. */
export const LOGO_BRAIN: LogoLetter[] = [
  { ch: 'B', x: 84, y: 128, r: -7, s: 1, bone: 'M-30 -58 V58 M-30 -58 H2 a28 28 0 0 1 0 56 H-30 M2 -2 H8 a30 30 0 0 1 0 60 H-30', marks: 'M-38 -34 q16 -4 16 14 q0 12 12 12 M-38 26 q16 0 14 18 M14 -66 q16 4 12 20 M30 14 q18 0 14 20 q-4 12 -18 12' },
  { ch: 'R', x: 197, y: 120, r: 3, s: 1, bone: R, marks: 'M-38 -36 q16 -2 16 14 q0 14 -12 18 M-38 32 q18 -2 14 20 M14 -66 q16 4 12 22 q-2 12 -14 10 M10 24 q16 -4 18 14' },
  { ch: 'A', x: 317, y: 113, r: -3, s: 1, bone: 'M-38 58 L0 -58 L38 58 M-22 24 H22', marks: 'M-8 -58 q18 0 14 20 M-24 -4 q16 2 12 20 M18 -10 q16 2 14 18 M-42 42 q16 -2 16 16 M-2 18 q14 0 14 12' },
  { ch: 'I', x: 402, y: 108, r: 4, s: 1, bone: 'M0 8 V58 M0 -52 h.1', marks: 'M-8 -56 q14 -2 15 10 M-8 18 q16 0 14 16 q-2 10 -14 12' },
  { ch: 'N', x: 485, y: 102, r: -2, s: 1, bone: 'M-34 58 V-58 L34 58 V-58', marks: 'M-42 -34 q18 -2 14 18 q-4 12 8 16 M-42 34 q16 0 14 18 M-4 -6 q16 0 14 18 M28 -42 q16 0 14 18 q-4 12 -14 14 M28 24 q16 2 12 20' }
]
/** `marks` are the shade on the curd. `drips` are where it runs: x, y, how far. */
export const LOGO_CURD: LogoLetter[] = [
  { ch: 'C', x: 192, y: 312, r: -5, s: 1.12, bone: 'M36 -38 C16 -70 -40 -66 -40 0 S16 70 36 38', marks: 'M-44 -18 q-4 20 2 34 M-14 -56 q10 -8 22 -6', drips: [[-22, 46, 34], [14, 58, 22]] },
  { ch: 'U', x: 325, y: 305, r: 3, s: 1.12, bone: 'M-35 -58 V12 C-35 74 35 74 35 12 V-58', marks: 'M-40 -44 V-14 M40 -50 V-22 M-20 50 q12 10 26 8', drips: [[2, 62, 36], [-30, 34, 20]] },
  { ch: 'R', x: 450, y: 299, r: -3, s: 1.12, bone: R, marks: 'M-36 -42 V-8 M34 -36 q4 12 -4 22 M18 26 l10 18', drips: [[-30, 62, 24], [34, 62, 38]] },
  { ch: 'D', x: 578, y: 292, r: 4, s: 1.12, bone: 'M-32 -58 V58 H-10 C60 58 60 -58 -10 -58 H-32', marks: 'M-38 -44 V-10 M44 -14 q4 18 -4 32', drips: [[-22, 62, 20], [22, 48, 44]] }
]

const turn = (n: number, f: (i: number) => string) => Array.from({ length: n }, (_, i) => f(i)).join('')
/** A lumpy round brain, about 104 across. */
const lumps = 9
const at = (i: number) => { const a = (i / lumps) * Math.PI * 2 - 1.2; return `${(Math.cos(a) * 47).toFixed(1)} ${(Math.sin(a) * 37).toFixed(1)}` }
/** An eye that has gone round and round. */
const spiral = `M0 0 ${turn(26, (i) => { const a = i * 0.55, r = 0.9 + i * 0.44; return `L${(Math.cos(a) * r).toFixed(1)} ${(Math.sin(a) * r).toFixed(1)} ` })}`

/** The pot stands with the middle of its belly at 0,0. Paint the churner first, then the brain, curd, and pot. */
export const LOGO_POT = {
  x: 678, y: 182, r: 8, s: 0.94,
  body: 'M-88 -44 C-108 22 -66 88 0 88 S108 22 88 -44Z', shade: 'M88 -44 C108 22 66 88 0 88 C-8 88 -16 87 -24 85 C36 70 62 20 58 -44Z',
  rim: 'M-94 -62 H94 a14 14 0 0 1 0 28 H-94 a14 14 0 0 1 0 -28Z', trim: 'M-88 4 l16 14 l16 -14 l16 14 l16 -14 l16 14 l16 -14 l16 14 l16 -14 l16 14 l16 -14 l16 14',
  curd: 'M-88 -56 C-84 -84 -58 -74 -44 -84 C-22 -98 2 -78 24 -86 C48 -96 82 -84 88 -56 V-40 C80 -36 78 -12 66 -12 S58 -36 46 -40 H-40 C-50 -38 -48 -20 -58 -20 S-66 -38 -76 -40 H-88Z',
  brain: `M${at(0)} ${turn(lumps, (i) => `A17.5 17.5 0 0 1 ${at(i + 1)} `)}Z`, folds: 'M0 -42 q-8 10 2 20 M-44 -18 q14 -6 18 6 M-30 -36 q4 12 16 8 M26 -36 q-10 4 -6 14 M46 -12 q-12 -6 -16 4',
  spiral, grin: 'M-16 14 Q0 20 16 12 Q16 36 2 36 Q-14 36 -16 14Z', stick: 'M0 0 V-128', grip: 'M0 -92 V-128'
}
export const LOGO_BOLT = 'M8 -40 L-20 6 H-2 L-10 40 L22 -8 H4Z'
/** Small things flung out of it: bolts (x, y, turn, size), twinkles (x, y, size) and drops (x, y, turn). */
export const LOGO_BITS = {
  bolts: [[42, 262, -28, 0.8], [752, 372, 24, 0.9], [572, 62, 12, 0.62]],
  twinkles: [[84, 400, 20], [770, 282, 18], [268, 30, 15]],
  drops: [[92, 334, 70], [110, 366, 50], [706, 26, 24], [772, 76, 50], [600, 26, -30], [700, 420, -50]]
}
