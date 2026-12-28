import { getSocialPreviewByKey } from '~/content/social-previews'
import { BRAND_NAME, BRAND_PALETTE, buildSnakeIconSvg } from '~/utils/brandMark'
import { brandCardTree } from '~/utils/brandCard'

const fontCache = new Map<string, ArrayBuffer>()

const LOGO_DATA_URI = `data:image/svg+xml;base64,${Buffer.from(buildSnakeIconSvg()).toString('base64')}`

async function loadFont(family: 'Archivo' | 'Fraunces', weight: 400 | 700 | 800): Promise<ArrayBuffer> {
  const key = `${family}-${weight}`
  if (fontCache.has(key)) return fontCache.get(key)!

  const css = await fetch(
    `https://fonts.googleapis.com/css2?family=${family}:wght@${weight}&display=swap`,
    { headers: { 'User-Agent': 'Mozilla/5.0 (compatible; EntertrainerSocialCard/1.0)' } }
  ).then((response) => response.text())
  const url = [...css.matchAll(/url\((https:\/\/fonts\.gstatic\.com\/[^)]+)\)/g)].at(-1)?.[1]
  if (!url) throw new Error(`${family} ${weight} font URL not found`)

  const font = await fetch(url).then((response) => response.arrayBuffer())
  fontCache.set(key, font)
  return font
}

function trim(value: string, limit: number): string {
  return value.length > limit ? `${value.slice(0, limit - 1).trimEnd()}…` : value
}

export default defineEventHandler(async (event) => {
  const key = event.path.split('?')[0].split('/').pop()?.replace(/\.png$/, '') ?? ''
  const preview = getSocialPreviewByKey(key)
  if (!preview) throw createError({ statusCode: 404, statusMessage: 'Social preview not found' })

  const [{ default: satori }, { Resvg }, regular, bold, extrabold, display] = await Promise.all([
    import('satori'),
    import('@resvg/resvg-js'),
    loadFont('Archivo', 400),
    loadFont('Archivo', 700),
    loadFont('Archivo', 800),
    loadFont('Fraunces', 700)
  ])

  const title = trim(preview.title, 90)
  const description = trim(preview.description, 150)
  const tree = brandCardTree({
    label: preview.label,
    title,
    description,
    name: BRAND_NAME,
    logo: LOGO_DATA_URI,
    colors: BRAND_PALETTE
  })

  const svg = await satori(tree as any, {
    width: 1200,
    height: 630,
    fonts: [
      { name: 'Archivo', data: regular, weight: 400, style: 'normal' },
      { name: 'Archivo', data: bold, weight: 700, style: 'normal' },
      { name: 'Archivo', data: extrabold, weight: 800, style: 'normal' },
      { name: 'Fraunces', data: display, weight: 700, style: 'normal' }
    ]
  })
  const png = Buffer.from(new Resvg(svg).render().asPng())

  // event.node.res.setHeader (the raw Node response), not h3's
  // setResponseHeader — same mismatched-h3 crash as above, one function later.
  event.node.res.setHeader('Content-Type', 'image/png')
  event.node.res.setHeader('Cache-Control', 'public, max-age=0, s-maxage=86400, stale-while-revalidate=604800')
  return png
})
