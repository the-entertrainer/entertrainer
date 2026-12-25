/**
 * Generates public/og-card-2026d.png (1200x630) from utils/brandMark.ts.
 * Usage: node scripts/build-og-card.mjs
 */
import { writeFileSync } from 'node:fs'
import satori from 'satori'
import { Resvg } from '@resvg/resvg-js'
import { BRAND_NAME, BRAND_PALETTE, buildSnakeIconSvg } from '../utils/brandMark.ts'

async function loadFont(family, weight) {
  const css = await fetch(
    `https://fonts.googleapis.com/css2?family=${family}:wght@${weight}&display=swap`,
    { headers: { 'User-Agent': 'Mozilla/5.0 (compatible; EntertrainerOG/1.0)' } }
  ).then((r) => r.text())
  const url = [...css.matchAll(/url\((https:\/\/fonts\.gstatic\.com\/[^)]+)\)/g)].at(-1)?.[1]
  if (!url) throw new Error(`Font URL missing for ${family} ${weight}`)
  return fetch(url).then((r) => r.arrayBuffer())
}

const [regular, bold, extrabold, display] = await Promise.all([
  loadFont('Archivo', 400),
  loadFont('Archivo', 700),
  loadFont('Archivo', 800),
  loadFont('Fraunces', 700)
])

const logoUri = `data:image/svg+xml;base64,${Buffer.from(
  buildSnakeIconSvg({ bg: BRAND_PALETTE.ink, body: BRAND_PALETTE.solar, accent: BRAND_PALETTE.ink, ember: BRAND_PALETTE.ember })
).toString('base64')}`

const el = (tag, style, ...children) => {
  const content = children.filter(Boolean)
  return {
    type: tag,
    props: {
      style: { display: 'flex', ...style },
      children: content.length === 1 ? content[0] : content
    }
  }
}

const tree = el(
  'div',
  {
    width: 1200,
    height: 630,
    padding: '52px 60px',
    backgroundColor: BRAND_PALETTE.obsidian,
    color: BRAND_PALETTE.inkLight,
    fontFamily: 'Archivo',
    flexDirection: 'column',
    justifyContent: 'space-between',
    overflow: 'hidden',
    position: 'relative'
  },
  el('div', { position: 'absolute', right: -170, bottom: -230, width: 620, height: 620, borderRadius: 999, backgroundColor: BRAND_PALETTE.solar }),
  el(
    'div',
    {
      width: '100%',
      justifyContent: 'space-between',
      borderTop: `4px solid ${BRAND_PALETTE.solar}`,
      paddingTop: 14,
      fontSize: 17,
      fontWeight: 700,
      letterSpacing: '0.14em',
      textTransform: 'uppercase'
    },
    el('div', { color: BRAND_PALETTE.solar }, 'ENTERTRAINER'),
    el('div', { color: '#A1A1AA' }, 'Cognitive Science · Storyline 360')
  ),
  el(
    'div',
    { flexDirection: 'column', maxWidth: 880, gap: 20 },
    el('div', { fontFamily: 'Fraunces', fontSize: 78, fontWeight: 700, lineHeight: 0.96, letterSpacing: '-0.04em' }, 'Where learning science starts moving.'),
    el('div', { fontSize: 26, lineHeight: 1.38, color: '#D4D2CA', maxWidth: 740 }, 'Mind Glitch psychology shorts, Articulate Storyline 360 blueprints, AI skills, and one-minute labs.')
  ),
  el(
    'div',
    { width: '100%', alignItems: 'center', gap: 14 },
    { type: 'img', props: { src: logoUri, width: 44, height: 44, style: { borderRadius: 10 } } },
    el('div', { fontFamily: 'Archivo', fontWeight: 800, fontSize: 36, letterSpacing: '-0.055em', color: BRAND_PALETTE.inkLight }, BRAND_NAME),
    el('div', { fontSize: 16, fontWeight: 700, letterSpacing: '0.12em', color: BRAND_PALETTE.ink, marginLeft: 'auto' }, 'WWW.ENTERTRAINER.IN')
  )
)

const svg = await satori(tree, {
  width: 1200,
  height: 630,
  fonts: [
    { name: 'Archivo', data: regular, weight: 400, style: 'normal' },
    { name: 'Archivo', data: bold, weight: 700, style: 'normal' },
    { name: 'Archivo', data: extrabold, weight: 800, style: 'normal' },
    { name: 'Fraunces', data: display, weight: 700, style: 'normal' }
  ]
})

const png = new Resvg(svg).render().asPng()
writeFileSync('public/og-card-2026d.png', png)
console.log('wrote public/og-card-2026d.png', png.length)
