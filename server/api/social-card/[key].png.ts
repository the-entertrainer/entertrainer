import { getSocialPreviewByKey } from '~/content/social-previews'
import { BRAND_NAME, BRAND_PALETTE, buildSnakeIconSvg } from '~/utils/brandMark'

const fontCache = new Map<string, ArrayBuffer>()

const LOGO_DATA_URI = `data:image/svg+xml;base64,${Buffer.from(
  buildSnakeIconSvg({ bg: BRAND_PALETTE.ink, body: BRAND_PALETTE.solar, accent: BRAND_PALETTE.ink, ember: BRAND_PALETTE.ember })
).toString('base64')}`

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

type SocialElement = { type: string; props: Record<string, unknown> }
type SocialChild = SocialElement | string | undefined | false

function element(tag: string, style: Record<string, unknown>, ...children: SocialChild[]): SocialElement {
  const content = children.filter(Boolean)
  return {
    type: tag,
    props: {
      style: { display: 'flex', ...style },
      children: content.length === 1 ? content[0] : content
    }
  }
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
  const titleSize = title.length > 60 ? 58 : title.length > 36 ? 70 : 86
  const tree = element('div', {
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
    element('div', { position: 'absolute', right: -170, bottom: -230, width: 620, height: 620, borderRadius: 999, backgroundColor: BRAND_PALETTE.solar }),
    element('div', { width: '100%', justifyContent: 'space-between', borderTop: `4px solid ${BRAND_PALETTE.solar}`, paddingTop: 14, fontSize: 17, fontWeight: 700, letterSpacing: '0.14em', textTransform: 'uppercase' },
      element('div', { color: BRAND_PALETTE.solar }, preview.label),
      element('div', { color: '#A1A1AA' }, 'Instructional Design · Cognitive Science')
    ),
    element('div', { flexDirection: 'column', maxWidth: 880, gap: 20 },
      element('div', { fontFamily: 'Fraunces', fontSize: titleSize, fontWeight: 700, lineHeight: 0.98, letterSpacing: '-0.04em' }, title),
      element('div', { fontSize: 25, lineHeight: 1.38, color: '#D4D2CA', maxWidth: 740 }, description)
    ),
    element('div', { width: '100%', alignItems: 'center', gap: 14 },
      { type: 'img', props: { src: LOGO_DATA_URI, width: 42, height: 42, style: { borderRadius: 10 } } },
      element('div', { fontFamily: 'Archivo', fontWeight: 800, fontSize: 34, letterSpacing: '-0.055em', color: BRAND_PALETTE.inkLight }, BRAND_NAME),
      element('div', { fontSize: 16, fontWeight: 700, letterSpacing: '0.12em', color: BRAND_PALETTE.ink, marginLeft: 'auto' }, 'WWW.ENTERTRAINER.IN')
    )
  )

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
