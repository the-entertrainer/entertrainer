/**
 * Draws a risocut film.
 *
 *   node studio/risocut/render.mjs WORK FILM LANG            the picture and its list of sounds
 *   node studio/risocut/render.mjs WORK FILM LANG 3 20.5     only these moments, as one contact sheet
 *   node studio/risocut/render.mjs WORK FILM LANG every 2    a contact sheet with a picture every 2 seconds
 *   node studio/risocut/render.mjs WORK FILM LANG again 74 95   draw only this stretch again, after a small fix
 */
import { execFileSync, spawn } from 'node:child_process'
import { once } from 'node:events'
import { mkdirSync, writeFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import { cpus } from 'node:os'
import { dirname, join, resolve } from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'
import * as LOGO from '../../utils/braincurd.ts'

const here = dirname(fileURLToPath(import.meta.url)), [dir, film, lang, ...rest] = process.argv.slice(2)
const work = join(resolve(dir), `${film}-${lang}`); mkdirSync(work, { recursive: true })
const time = JSON.parse(execFileSync('python3', ['-B', join(here, 'times.py'), film, lang], { encoding: 'utf8' }))
const FPS = 24, frames = Math.round(time.end * FPS), hands = Math.min(4, cpus().length)
const { chromium } = createRequire(import.meta.url)('playwright')

async function open() {
  const browser = await chromium.launch(), page = await browser.newPage({ viewport: { width: 1280, height: 960 } })
  page.on('pageerror', (e) => { console.error(film, e); process.exit(1) })
  await page.goto(pathToFileURL(join(here, 'page.html')).href)
  await page.evaluate((l) => { window.LOGO = l }, { ...LOGO })
  await page.addScriptTag({ path: join(here, `films/${film}.js`) })
  const sounds = await page.evaluate((t) => window.setup(t), time)
  return { browser, page, sounds }
}
const shot = async (page, t) => { await page.evaluate((s) => window.at(s), t); return page.screenshot({ type: 'jpeg', quality: 95 }) }

if (rest.length && rest[0] !== 'again') {
  const at = rest[0] === 'every' ? Array.from({ length: Math.floor((Number(rest[3] ?? time.end) - Number(rest[2] ?? 0)) / rest[1]) }, (_, i) => Number(rest[2] ?? 0) + i * rest[1]) : rest.map(Number)
  const lot = at.length, pages = await Promise.all(Array.from({ length: Math.min(hands, lot) }, open)), got = []
  let n = 0
  await Promise.all(pages.map(async ({ page, browser }) => { for (let i = n++; i < lot; i = n++) got[i] = await shot(page, at[i]); await browser.close() }))
  const cols = lot < 5 ? 2 : lot < 13 ? 4 : 6, ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-c:v', 'mjpeg', '-i', '-', '-vf', `scale=${lot === 1 ? 1280 : cols === 2 ? 800 : cols === 4 ? 480 : 360}:-1,tile=${lot === 1 ? '1x1' : `${cols}x${Math.ceil(lot / cols)}`}`, '-frames:v', '1', join(work, 'sheet.jpg')], { stdio: ['pipe', 'inherit', 'inherit'] })
  for (const b of got) ff.stdin.write(b)
  ff.stdin.end(); await once(ff, 'close'); console.log(join(work, 'sheet.jpg'))
} else {
  const part = 48, parts = Math.ceil(frames / part), name = (i) => join(work, `part-${String(i).padStart(3, '0')}.mp4`)
  const [lo, hi] = rest.length ? [Math.floor(rest[1] * FPS / part), Math.min(parts, Math.ceil(rest[2] * FPS / part))] : [0, parts]
  let next = lo, sounds
  await Promise.all(Array.from({ length: hands }, async () => {
    const { browser, page, sounds: s } = await open(); sounds = s
    for (let i = next++; i < hi; i = next++) {
      const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', FPS, '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', name(i)], { stdio: ['pipe', 'inherit', 'inherit'] })
      for (let f = i * part; f < Math.min(frames, (i + 1) * part); f++) if (!ff.stdin.write(await shot(page, f / FPS))) await once(ff.stdin, 'drain')
      ff.stdin.end()
      if ((await once(ff, 'close'))[0]) throw new Error(`Part ${i} did not encode`)
    }
    await browser.close()
  }))
  writeFileSync(join(work, 'sounds.json'), JSON.stringify(sounds))
  writeFileSync(join(work, 'parts.txt'), Array.from({ length: parts }, (_, i) => `file '${name(i)}'`).join('\n'))
  execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', join(work, 'parts.txt'), '-c', 'copy', join(work, 'picture.mp4')])
}
