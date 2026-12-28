/**
 * Generates public/og-card-cream.png (1200x630) from utils/brandMark.ts.
 * Usage: node scripts/build-og-card.mjs
 */
import { readFileSync, writeFileSync } from 'node:fs'
import satori from 'satori'
import { Resvg } from '@resvg/resvg-js'
import { BRAND_NAME, BRAND_PALETTE, buildSnakeIconSvg } from '../utils/brandMark.ts'
import { brandCardTree } from '../utils/brandCard.ts'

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

const logo = `data:image/svg+xml;base64,${Buffer.from(buildSnakeIconSvg()).toString('base64')}`
const portrait = `data:image/jpeg;base64,${readFileSync('public/brand/naveen-jose.jpg').toString('base64')}`
const tree = brandCardTree({
  label: 'Naveen Jose',
  title: 'I make ideas stick.',
  description: 'Short psychology films, explainers, and animated shorts.',
  name: BRAND_NAME,
  logo,
  portrait,
  colors: BRAND_PALETTE
})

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
writeFileSync('public/og-card-cream.png', png)
console.log('wrote public/og-card-cream.png', png.length)
