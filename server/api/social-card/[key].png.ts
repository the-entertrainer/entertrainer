import { getSocialPreviewByKey } from '~/content/social-previews'

/**
 * No `import ... from 'h3'` here, and no h3 request/response helpers
 * (getRequestURL, setResponseHeader) at all — on purpose. A stray dev
 * dependency (`@nuxt/devtools` -> `h3@2.0.1-rc.22`) gets hoisted to the
 * top-level node_modules/h3, shadowing the h3 1.x that Nitro's runtime
 * actually builds its event objects with. That mismatch isn't limited to
 * explicit imports: Nitro's *auto-import* for h3 utilities resolves the
 * same bare `h3` specifier, so `setResponseHeader` broke too even though
 * nothing here named it directly (every request 500'd, in dev and in the
 * production build, since it's the same node_modules resolution). The
 * fix is to route request/response access through the plain Node request
 * (`event.path`) and response (`event.node.res`) instead, which are the
 * same on every h3 major version this project could resolve to.
 */

const fontCache = new Map<string, ArrayBuffer>()

const LOGO_DATA_URI =
  'data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAyNDAgMjQwIiByb2xlPSJpbWciIGFyaWEtbGFiZWxsZWRieT0idCI+CiAgPHRpdGxlIGlkPSJ0Ij5FbnRlcnRyYWluZXI8L3RpdGxlPgogIDxzdHlsZT4KICAgIC5zbi1ib2R5IHsgZmlsbDogI0ZGRDQzQjsgfQogICAgLnNuLXNjYWxlIHsgZmlsbDogIzE2MTYxODsgb3BhY2l0eTogMC43ODsgfQogICAgLnNuLWV5ZSB7IGZpbGw6ICMxNjE2MTg7IH0KICA8L3N0eWxlPgogIDxyZWN0IHg9IjAiIHk9IjAiIHdpZHRoPSIyNDAiIGhlaWdodD0iMjQwIiByeD0iNTQiIGZpbGw9IiMxNjE2MTgiLz4KICA8cGF0aCBkPSJNIDEwNC4wMCAxMjguNTAgTCAxMDkuMzMgMTI4LjUzIEwgMTE0LjY3IDEyOC42MCBMIDEyMC4wMCAxMjguNzMgTCAxMjUuMzMgMTI4LjkwIEwgMTMwLjY3IDEyOS4xMSBMIDEzNi4wMCAxMjkuMzUgTCAxNDEuMzMgMTI5LjYxIEwgMTQ3LjkxIDEyOS43OCBMIDE1NS4xOSAxMjkuNDkgTCAxNjQuODMgMTI0LjQwIEwgMTY2LjYyIDExNy4zMSBMIDE2Ni4wMCAxMDguODQgTCAxNjQuNzMgMTA0LjU5IEwgMTYzLjA1IDEwMC40NyBMIDE2MC45OCA5Ni41NCBMIDE1OC41MyA5Mi44NCBMIDE1NS43MyA4OS40MCBMIDE1Mi42MCA4Ni4yNiBMIDE0OS4xOCA4My40NiBMIDE0NS41MSA4MS4wMSBMIDE0MS42MiA3OC45NCBMIDEzNy41NiA3Ny4yNiBMIDEzMy4zNSA3Ni4wMCBMIDEyOS4wMyA3NS4xNyBMIDEyNC42NiA3NC43OCBMIDEyMC4yOCA3NC44NCBMIDExNS45MiA3NS4zMyBMIDExMS42MyA3Ni4yNyBMIDEwNy40NSA3Ny42MyBMIDEwMy40MiA3OS40MCBMIDk5LjU4IDgxLjU3IEwgOTUuOTcgODQuMTAgTCA5Mi42MSA4Ni45OSBMIDg5LjU0IDkwLjE4IEwgODYuNzkgOTMuNjcgTCA4NC4zNiA5Ny40MCBMIDgyLjMwIDEwMS4zNSBMIDgwLjYwIDEwNS40OSBMIDc5LjI5IDEwOS43NiBMIDc4LjM4IDExNC4xNSBMIDc3Ljg3IDExOC42MCBMIDc3Ljc2IDEyMy4wOCBMIDc4LjA2IDEyNy41NSBMIDc4Ljc3IDEzMS45OCBMIDc5Ljg4IDEzNi4zMiBMIDgxLjM3IDE0MC41MyBMIDgzLjI1IDE0NC41OCBMIDg1LjQ5IDE0OC40MyBMIDg4LjA4IDE1Mi4wNSBMIDkwLjk5IDE1NS40MCBMIDk0LjIwIDE1OC40NSBMIDk3LjYwIDE2MS4xMCBMIDEwMS4wNyAxNjMuMzIgTCAxMDQuNTUgMTY1LjMwIEwgMTA4LjA0IDE2Ny4xOCBMIDExMS43NCAxNjguOTMgTCAxMTUuNzUgMTcwLjUzIEwgMTIwLjA1IDE3MS45MCBMIDEyNC42MSAxNzIuOTkgTCAxMjkuNDMgMTczLjczIEwgMTM0LjQ5IDE3NC4wOSBMIDEzOS43NiAxNzQuMDIgTCAxNDUuMjIgMTczLjQ4IEwgMTUwLjgxIDE3Mi40MyBMIDE1Ni41NiAxNzAuODMgTCAxNjIuNDAgMTY4LjYzIEwgMTY2LjgzIDE2Ni4xNCBMIDE3MS4xNSAxNjMuMjAgTCAxNzUuMDIgMTYwLjA3IEwgMTc4LjY4IDE1Ni41OSBMIDE4Mi4xMCAxNTIuODAgTCAxODUuMjUgMTQ4LjY5IEwgMTg4LjExIDE0NC4zMCBMIDE5MC42NCAxMzkuNjUgTCAxOTIuODQgMTM0Ljc1IEwgMTk0LjY3IDEyOS42NSBMIDE5Ni4xMiAxMjQuMzYgTCAxOTcuMTUgMTE4LjkyIEwgMTk3Ljc0IDExMy4zNiBMIDE5Ny45MSAxMDcuNzEgTCAxOTcuNjQgMTAyLjAyIEwgMTk2LjkyIDk2LjMyIEwgMTk1Ljc3IDkwLjYzIEwgMTk0LjE4IDg1LjAxIEwgMTkyLjE0IDc5LjQ4IEwgMTg5LjY4IDc0LjA4IEwgMTg2LjgwIDY4Ljg0IEwgMTgzLjUxIDYzLjc5IEwgMTc5LjgyIDU4Ljk4IEwgMTc1Ljc2IDU0LjQyIEwgMTcxLjM0IDUwLjE1IEwgMTY2LjU4IDQ2LjIwIEwgMTYxLjUyIDQyLjYwIEwgMTU2LjE3IDM5LjM2IEwgMTUwLjU2IDM2LjUxIEwgMTQ0LjczIDM0LjA4IEwgMTM4LjcwIDMyLjA3IEwgMTMyLjUyIDMwLjUwIEwgMTI2LjIwIDI5LjM5IEwgMTE5Ljc5IDI4Ljc1IEwgMTEzLjMzIDI4LjU4IEwgMTA2Ljg0IDI4Ljg5IEwgMTAwLjM4IDI5LjY4IEwgOTMuOTYgMzAuOTQgTCA4Ny42MyAzMi42OCBMIDgxLjQzIDM0Ljg4IEwgNzUuMzggMzcuNTQgTCA2OS41MyA0MC42NCBMIDYzLjkxIDQ0LjE3IEwgNTguNTUgNDguMTIgTCA1My40NyA1Mi40NSBMIDQ4LjcyIDU3LjE2IEwgNDQuMzEgNjIuMjAgTCA0MC4yOCA2Ny41NyBMIDM2LjY0IDczLjIyIEwgMzMuNDEgNzkuMTMgTCAzMC42MiA4NS4yNyBMIDI4LjI4IDkxLjYwIEwgMjYuNDEgOTguMDkgTCAyNS4wMCAxMDQuNzEgTCAyNC4wOCAxMTEuNDIgTCAyMy42NSAxMTguMTggTCAyMy43MSAxMjQuOTUgTCAyNC4yNiAxMzEuNzEgTCAyNS4zMCAxMzguNDEgTCAyNi44MiAxNDUuMDIgTCAyOC44MSAxNTEuNTAgTCAzMS4yNiAxNTcuODIgTCAzNC4xNiAxNjMuOTQgTCAzNy41MCAxNjkuODQgTCA0MS4yNCAxNzUuNDcgTCA0NS4zOSAxODAuODIgTCA0OS45MCAxODUuODUgTCA1NC43NSAxOTAuNTQgTCA1OS45MyAxOTQuODcgTCA2NS4zOSAxOTguODEgTCA3MS4xMiAyMDIuMzQgTCA3Ny4wNyAyMDUuNDUgTCA4My4yMyAyMDguMTIgTCA4OS41NSAyMTAuMzQgTCA5Ni4wMCAyMTIuMDkgTCAxMDIuNTEgMjEzLjM4IEwgMTA5LjEwIDIxNC4yMCBMIDEwOS40MSAyMTIuNTcgTCAxMDIuOTUgMjExLjQyIEwgOTYuNjAgMjA5LjgxIEwgOTAuNDIgMjA3Ljc4IEwgODQuNDEgMjA1LjMxIEwgNzguNjEgMjAyLjQzIEwgNzMuMDQgMTk5LjE1IEwgNjcuNzMgMTk1LjQ4IEwgNjIuNzEgMTkxLjQ2IEwgNTguMDAgMTg3LjEwIEwgNTMuNjMgMTgyLjQzIEwgNDkuNjIgMTc3LjQ3IEwgNDUuOTggMTcyLjI1IEwgNDIuNzMgMTY2Ljc5IEwgMzkuODkgMTYxLjE0IEwgMzcuNDggMTU1LjMxIEwgMzUuNDkgMTQ5LjM1IEwgMzMuOTUgMTQzLjI4IEwgMzIuODUgMTM3LjE0IEwgMzIuMjAgMTMwLjk2IEwgMzEuOTkgMTI0Ljc3IEwgMzIuMjMgMTE4LjYxIEwgMzIuOTEgMTEyLjUwIEwgMzQuMDMgMTA2LjQ5IEwgMzUuNTcgMTAwLjYwIEwgMzcuNTIgOTQuODYgTCAzOS44NyA4OS4zMSBMIDQyLjYwIDgzLjk2IEwgNDUuNjkgNzguODYgTCA0OS4xMyA3NC4wMSBMIDUyLjg5IDY5LjQ2IEwgNTYuOTUgNjUuMjEgTCA2MS4yOCA2MS4yOSBMIDY1Ljg1IDU3LjcyIEwgNzAuNjQgNTQuNTEgTCA3NS42MyA1MS42NyBMIDgwLjc3IDQ5LjIyIEwgODYuMDMgNDcuMTcgTCA5MS40MCA0NS41MSBMIDk2LjgzIDQ0LjI2IEwgMTAyLjMwIDQzLjQyIEwgMTA3Ljc4IDQyLjk4IEwgMTEzLjIyIDQyLjk0IEwgMTE4LjYyIDQzLjMwIEwgMTIzLjkyIDQ0LjA0IEwgMTI5LjEyIDQ1LjE3IEwgMTM0LjE3IDQ2LjY1IEwgMTM5LjA1IDQ4LjQ5IEwgMTQzLjc0IDUwLjY2IEwgMTQ4LjIyIDUzLjE1IEwgMTUyLjQ2IDU1LjkzIEwgMTU2LjQ0IDU4Ljk4IEwgMTYwLjE0IDYyLjI5IEwgMTYzLjU1IDY1LjgyIEwgMTY2LjY2IDY5LjU1IEwgMTY5LjQ1IDczLjQ1IEwgMTcxLjkxIDc3LjUxIEwgMTc0LjA0IDgxLjY4IEwgMTc1LjgyIDg1Ljk1IEwgMTc3LjI3IDkwLjI4IEwgMTc4LjM3IDk0LjY1IEwgMTc5LjE0IDk5LjAzIEwgMTc5LjU3IDEwMy40MCBMIDE3OS42NyAxMDcuNzEgTCAxNzkuNDUgMTExLjk3IEwgMTc4LjkyIDExNi4xMyBMIDE3OC4xMCAxMjAuMTcgTCAxNzcuMDMgMTI0LjA5IEwgMTc1LjY3IDEyNy44NSBMIDE3NC4wNiAxMzEuNDQgTCAxNzIuMjEgMTM0Ljg0IEwgMTcwLjE0IDEzOC4wMiBMIDE2Ny44NiAxNDAuOTggTCAxNjUuNDEgMTQzLjcwIEwgMTYyLjgxIDE0Ni4xNyBMIDE2MC4wNyAxNDguMzggTCAxNTcuNDkgMTUwLjE3IEwgMTU0Ljc5IDE1MS43NyBMIDE1MC42NSAxNTMuMzAgTCAxNDYuNTYgMTU0LjQzIEwgMTQyLjUzIDE1NS4xNyBMIDEzOC42NSAxNTUuNTUgTCAxMzQuOTQgMTU1LjU5IEwgMTMxLjQyIDE1NS4zNCBMIDEyOC4wOCAxNTQuODEgTCAxMjQuOTEgMTU0LjA2IEwgMTIxLjkxIDE1My4wOSBMIDExOS4wNCAxNTEuOTMgTCAxMTYuMjEgMTUwLjU4IEwgMTEzLjQ4IDE0OS4xMCBMIDExMC44OCAxNDcuNjQgTCAxMDguNDMgMTQ2LjExIEwgMTA2LjI3IDE0NC40MyBMIDEwNC4zNSAxNDIuNjEgTCAxMDIuNjAgMTQwLjU5IEwgMTAxLjAzIDEzOC4zOSBMIDk5LjY2IDEzNi4wMyBMIDk4LjUwIDEzMy41NCBMIDk3LjU3IDEzMC45MyBMIDk2Ljg5IDEyOC4yMyBMIDk2LjQ1IDEyNS40NyBMIDk2LjI2IDEyMi42OCBMIDk2LjMyIDExOS44NyBMIDk2LjY0IDExNy4wOSBMIDk3LjIxIDExNC4zNiBMIDk4LjAyIDExMS43MSBMIDk5LjA3IDEwOS4xNSBMIDEwMC4zNCAxMDYuNzMgTCAxMDEuODIgMTA0LjQ1IEwgMTAzLjQ5IDEwMi4zNCBMIDEwNS4zMyAxMDAuNDIgTCAxMDcuMzMgOTguNzEgTCAxMDkuNDYgOTcuMjEgTCAxMTEuNzEgOTUuOTQgTCAxMTQuMDUgOTQuOTEgTCAxMTYuNDcgOTQuMTIgTCAxMTguOTQgOTMuNTggTCAxMjEuNDQgOTMuMzAgTCAxMjMuOTUgOTMuMjcgTCAxMjYuNDYgOTMuNDkgTCAxMjguOTQgOTMuOTcgTCAxMzEuMzcgOTQuNzAgTCAxMzMuNzMgOTUuNjcgTCAxMzYuMDEgOTYuODggTCAxMzguMTcgOTguMzMgTCAxNDAuMjAgOTkuOTkgTCAxNDIuMTAgMTAxLjg1IEwgMTQzLjg0IDEwMy44OSBMIDE0NS40MyAxMDYuMTAgTCAxNDYuODMgMTA4LjQ2IEwgMTQ4LjA0IDExMC45NyBMIDE0OS4wNCAxMTMuNjAgTCAxNTAuMDYgMTEyLjIwIEwgMTUyLjg0IDExMi4zMiBMIDE0OC44MSAxMTQuNTEgTCAxNDUuNDMgMTE0LjIyIEwgMTQxLjMzIDExNC4zOSBMIDEzNi4wMCAxMTQuNjUgTCAxMzAuNjcgMTE0Ljg5IEwgMTI1LjMzIDExNS4xMCBMIDEyMC4wMCAxMTUuMjcgTCAxMTQuNjcgMTE1LjQwIEwgMTA5LjMzIDExNS40NyBMIDEwNC4wMCAxMTUuNTAgWiIgY2xhc3M9InNuLWJvZHkiLz4KICA8cG9seWdvbiBwb2ludHM9IjUuMjAsMCAwLDIuNTAgLTUuMjAsMCAwLC0yLjUwIiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgxNjUuNyw1Ni4yKSByb3RhdGUoLTEzNy4zKSIgY2xhc3M9InNuLXNjYWxlIi8+PHBvbHlnb24gcG9pbnRzPSI0LjcwLDAgMCwyLjI2IC00LjcwLDAgMCwtMi4yNiIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMTE5LjIsMzYuMCkgcm90YXRlKC0xNzUuNCkiIGNsYXNzPSJzbi1zY2FsZSIvPjxwb2x5Z29uIHBvaW50cz0iNC4yMCwwIDAsMi4wMiAtNC4yMCwwIDAsLTIuMDIiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDcyLjYsNDYuMikgcm90YXRlKDE1MS4xKSIgY2xhc3M9InNuLXNjYWxlIi8+PHBvbHlnb24gcG9pbnRzPSIzLjcwLDAgMCwxLjc4IC0zLjcwLDAgMCwtMS43OCIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMzguMCw4MS41KSByb3RhdGUoMTE3LjcpIiBjbGFzcz0ic24tc2NhbGUiLz48cG9seWdvbiBwb2ludHM9IjMuMjAsMCAwLDEuNTQgLTMuMjAsMCAwLC0xLjU0IiB0cmFuc2Zvcm09InRyYW5zbGF0ZSgyNy45LDEyNC45KSByb3RhdGUoODguNykiIGNsYXNzPSJzbi1zY2FsZSIvPjxwb2x5Z29uIHBvaW50cz0iMi43MCwwIDAsMS4zMCAtMi43MCwwIDAsLTEuMzAiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDQzLjYsMTczLjkpIHJvdGF0ZSg1NS43KSIgY2xhc3M9InNuLXNjYWxlIi8+CiAgPGcgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoMTA2LjAsMTIyLjApIHJvdGF0ZSgxODApIj4KICAgIDxwYXRoIGQ9Ik0gMTIgMCBMIDE3LjUgMCBNIDE3LjUgMCBMIDIxLjUgLTMuMCBNIDE3LjUgMCBMIDIxLjUgMy4wIiBmaWxsPSJub25lIiBzdHJva2U9IiNFODU0MkEiIHN0cm9rZS13aWR0aD0iMi40IiBzdHJva2UtbGluZWNhcD0icm91bmQiIHN0cm9rZS1saW5lam9pbj0icm91bmQiLz4KICAgIDxwYXRoIGQ9Ik0gLTUgLTYuNSBDIDIgLTExLjIsIDkuNSAtOS4wLCAxNS41IC0yLjIgQyAxNy40IC0wLjcsIDE3LjQgMC43LCAxNS41IDIuMiBDIDkuNSA5LjAsIDIgMTEuMiwgLTUgNi41IFoiIGNsYXNzPSJzbi1ib2R5Ii8+CiAgICA8Y2lyY2xlIGN4PSI3LjQiIGN5PSItMy40IiByPSIyLjMiIGNsYXNzPSJzbi1leWUiLz4KICA8L2c+Cjwvc3ZnPgo='

async function loadFont(family: 'Archivo' | 'Fraunces', weight: 400 | 700): Promise<ArrayBuffer> {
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

  const [{ default: satori }, { Resvg }, regular, bold, display] = await Promise.all([
    import('satori'),
    import('@resvg/resvg-js'),
    loadFont('Archivo', 400),
    loadFont('Archivo', 700),
    loadFont('Fraunces', 400)
  ])

  // Brand card: paper, ink, one sun. See DESIGN.md → Brand guide.
  const title = trim(preview.title, 90)
  const description = trim(preview.description, 150)
  const titleSize = title.length > 60 ? 60 : title.length > 36 ? 72 : 88
  const tree = element('div', {
    width: 1200,
    height: 630,
    padding: '52px 60px',
    backgroundColor: '#F7F1E4',
    color: '#12110F',
    fontFamily: 'Archivo',
    flexDirection: 'column',
    justifyContent: 'space-between',
    overflow: 'hidden',
    position: 'relative'
  },
    element('div', { position: 'absolute', right: -170, bottom: -230, width: 620, height: 620, borderRadius: 999, backgroundColor: '#FFD43B' }),
    element('div', { width: '100%', justifyContent: 'space-between', borderTop: '5px solid #12110F', paddingTop: 14, fontSize: 17, fontWeight: 700, letterSpacing: '0.14em', textTransform: 'uppercase' },
      element('div', {}, preview.label),
      element('div', { color: '#5E584D' }, 'Naveen Jose')
    ),
    element('div', { flexDirection: 'column', maxWidth: 900, gap: 22 },
      element('div', { fontFamily: 'Fraunces', fontSize: titleSize, fontWeight: 400, lineHeight: 0.98, letterSpacing: '-0.04em' }, title),
      element('div', { fontSize: 25, lineHeight: 1.35, color: '#3F3A33', maxWidth: 760 }, description)
    ),
    element('div', { width: '100%', alignItems: 'center', gap: 14 },
      // The spiral-e snake logo (public/favicon.svg, inlined — satori cannot
      // fetch it). Re-inline if the favicon art changes.
      { type: 'img', props: { src: LOGO_DATA_URI, width: 40, height: 40, style: { borderRadius: 9 } } },
      element('div', { fontFamily: 'Fraunces', fontSize: 34, letterSpacing: '-0.03em' }, 'entertrainer'),
      element('div', { fontSize: 16, fontWeight: 700, letterSpacing: '0.12em', color: '#12110F', marginLeft: 'auto' }, 'ENTERTRAINER.IN')
    )
  )

  const svg = await satori(tree, {
    width: 1200,
    height: 630,
    fonts: [
      { name: 'Archivo', data: regular, weight: 400, style: 'normal' },
      { name: 'Archivo', data: bold, weight: 700, style: 'normal' },
      { name: 'Fraunces', data: display, weight: 400, style: 'normal' }
    ]
  })
  const png = Buffer.from(new Resvg(svg).render().asPng())

  // event.node.res.setHeader (the raw Node response), not h3's
  // setResponseHeader — same mismatched-h3 crash as above, one function later.
  event.node.res.setHeader('Content-Type', 'image/png')
  event.node.res.setHeader('Cache-Control', 'public, max-age=0, s-maxage=86400, stale-while-revalidate=604800')
  return png
})
