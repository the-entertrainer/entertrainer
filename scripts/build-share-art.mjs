/**
 * Draws the link previews (public/share/*.jpg, 1200x630) from the art on the site itself.
 *
 *   npm run dev                                        in one terminal
 *   node scripts/build-share-art.mjs http://localhost:3000     in another
 *
 * Needs playwright.
 */
import { mkdirSync, readFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import { fileURLToPath } from 'node:url'

const { chromium } = createRequire(import.meta.url)('playwright')
const base = process.argv[2] ?? 'http://localhost:3000'
const out = fileURLToPath(new URL('../public/share/', import.meta.url))
const source = (p) => readFileSync(new URL(p, import.meta.url), 'utf8')
const mark = source('../utils/brandMark.ts').match(/SNAKE_MARK_PATH\s*=\s*['"`]([^'"`]+)/)[1]
const slugs = [...source('../content/films.ts').matchAll(/slug: '([^']+)'/g)].map((m) => m[1])
mkdirSync(out, { recursive: true })

const browser = await chromium.launch()
const page = await browser.newPage({ viewport: { width: 1200, height: 630 } })
await page.addInitScript(() => sessionStorage.setItem('entertrainer.preloader-done', '1'))

async function open(path) {
  await page.goto(base + path, { waitUntil: 'networkidle' })
  await page.evaluate(() => document.fonts.ready)
  await page.waitForTimeout(1500)
}

/** Lays copies of the card art over the page, so the site's own fonts and styles still apply. */
async function save(name, plan) {
  await page.evaluate(({ plan, mark }) => {
    const board = document.createElement('div')
    board.style.cssText = 'position:fixed;inset:0;z-index:99999;background:#ebe7dc;color:#17181b;overflow:hidden'
    const put = (html, css) => { const d = document.createElement('div'); d.style.cssText = 'position:absolute;' + css; d.innerHTML = html; board.append(d); return d }
    const snake = `<svg viewBox="0 0 240 240" width="100%" height="100%"><path d="${mark}" fill="#17181b" fill-rule="evenodd"/></svg>`
    for (const c of plan.cards) {
      const d = put('', `left:${c.x}px;top:${c.y}px;width:${c.w}px;height:${c.w * 0.625}px;border-radius:${c.w / 30}px;overflow:hidden;box-shadow:0 24px 50px -22px #17181b80`)
      const art = document.querySelector(c.from).cloneNode(true)
      art.classList.remove('is-live')
      d.append(art)
    }
    put(snake, `left:${plan.mark.x}px;top:${plan.mark.y}px;width:${plan.mark.s}px;height:${plan.mark.s}px`)
    for (const t of plan.text) put(t.html, t.css)
    document.body.append(board)
  }, { plan, mark })
  await page.screenshot({ path: `${out}${name}.jpg`, type: 'jpeg', quality: 88 })
  console.log('wrote', `public/share/${name}.jpg`)
}

const display = 'font-family:var(--font-display);font-variation-settings:"opsz" 144,"SOFT" 40,"WONK" 0;letter-spacing:-0.03em'

await open('/')
const card = (id, x, y, w) => ({ from: `.art.is-${id}`, x, y, w })
await save('home', {
  mark: { x: 68, y: 62, s: 88 },
  cards: [card('hello', 660, 70, 420), card('naveen', 635, 135, 470), card('glitch', 610, 205, 520), card('poub', 585, 280, 570)],
  text: [
    { html: 'entertrainer', css: `left:72px;top:236px;${display};font-size:76px;line-height:1` },
    { html: 'Celebrating the complex human mind, through short films, learning design and a little philosophy.', css: 'left:72px;top:344px;width:430px;font:400 29px/1.4 var(--font-ui);color:#3b3a36' },
    { html: 'entertrainer.in', css: 'left:72px;top:540px;font:500 22px/1 var(--font-ui)' }
  ]
})

for (const slug of [...slugs, 'astroclock']) {
  await open('/' + slug)
  const title = await page.locator(`.ep__art .art`).evaluate(() => document.title.replace(' · Entertrainer', ''))
  await save(slug, {
    mark: { x: 571, y: 22, s: 58 },
    cards: [{ from: '.ep__art .art', x: 230, y: 96, w: 740 }],
    text: [{ html: title, css: 'left:0;right:0;top:578px;text-align:center;font:500 27px/1.2 var(--font-ui)' }]
  })
}
await browser.close()
