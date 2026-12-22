/**
 * Renders public/og-card.png / og-card-2026*.png — 1200×630 share cards.
 * Right: the spiral-e snake logo (art read from public/favicon.svg), ink on
 * cream with yellow scales, matching the light-theme wordmark.
 *   node scripts/build-og-card.mjs /path/to/ttf-dir
 */
import { Resvg } from '@resvg/resvg-js'
import { writeFileSync, readFileSync, existsSync } from 'node:fs'

const FONT_DIR = process.argv[2]
if (!FONT_DIR || !existsSync(FONT_DIR)) {
  console.error('Usage: node scripts/build-og-card.mjs <dir with Fraunces, Archivo, IBM Plex Mono TTFs>')
  process.exit(1)
}

const PAPER = '#F7F1E4'
const INK = '#15120F'
const YELLOW = '#FFD43B'
const W = 1200
const H = 630


/* Snake art verbatim from the favicon, recoloured ink/yellow for cream.
   Art bounds in the 240 box are roughly x 24–198, y 28–214 (centre ~111,121);
   scaled 1.9x and centred on (980, 315). */
const favicon = readFileSync('public/favicon.svg', 'utf8')
const snake = favicon.split('</style>')[1].replace('</svg>', '')
  .replace(/<rect[^/]*\/>/, '')
  .replaceAll('class="sn-body"', `fill="${INK}"`)
  .replaceAll('class="sn-scale"', `fill="${YELLOW}"`)
  .replaceAll('class="sn-eye"', `fill="${YELLOW}"`)
const logoMark = `<g transform="translate(769 85) scale(1.9)">${snake}</g>`

const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}">
  <rect width="${W}" height="${H}" fill="${PAPER}"/>
  ${logoMark}
  <rect x="68" y="52" width="72" height="6" fill="${YELLOW}"/>
  <text x="68" y="118" font-family="Fraunces" font-weight="700" font-size="48" fill="${INK}">entertrainer</text>
  <text x="68" y="250" font-family="Fraunces" font-weight="700" font-size="88" fill="${INK}">Elevate.</text>
  <rect x="68" y="262" width="110" height="4" fill="${YELLOW}"/>
  <text x="68" y="344" font-family="Fraunces" font-weight="700" font-size="88" fill="${INK}">Empower.</text>
  <text x="68" y="438" font-family="Fraunces" font-weight="700" font-size="88" fill="${INK}">Engage.</text>
  <text x="68" y="512" font-family="Archivo" font-weight="400" font-size="24" fill="${INK}">by Naveen Jose</text>
  <text x="68" y="576" font-family="IBM Plex Mono" font-weight="600" font-size="20" fill="${INK}">entertrainer.in</text>
</svg>`

const png = new Resvg(svg, {
  fitTo: { mode: 'width', value: W },
  font: { fontDirs: [FONT_DIR], loadSystemFonts: false, defaultFontFamily: 'Archivo' }
}).render().asPng()

for (const name of ['og-card.png', 'og-card-2026.png', 'og-card-2026b.png', 'og-card-2026c.png', 'og-card-2026d.png']) {
  writeFileSync(`public/${name}`, png)
}
console.log('wrote og cards', png.length)
