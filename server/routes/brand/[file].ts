import { buildSnakeIconSvg } from '~/utils/brandMark'

export default defineEventHandler(async (event) => {
  const name = event.path.split('?')[0].split('/').pop() ?? ''
  const m = /^(icon|maskable)-(\d{2,4})\.png$/.exec(name)
  const size = m ? Number(m[2]) : 0
  if (!m || size < 16 || size > 1024) throw createError({ statusCode: 404 })
  const { Resvg } = await import('@resvg/resvg-js')
  const svg = buildSnakeIconSvg({ maskable: m[1] === 'maskable' })
  const png = Buffer.from(new Resvg(svg, { fitTo: { mode: 'width', value: size } }).render().asPng())
  event.node.res.setHeader('Content-Type', 'image/png')
  event.node.res.setHeader('Cache-Control', 'public, max-age=86400, s-maxage=31536000, immutable')
  return png
})
