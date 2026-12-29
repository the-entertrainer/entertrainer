/**
 * Draws the film about Naveen and writes the web files.
 *
 *   node studio/about/render.mjs WORK_FOLDER            the film
 *   node studio/about/render.mjs WORK_FOLDER 3 20.5     only these moments, as pictures
 *
 * WORK_FOLDER holds what wall.py (in art/) and sound.py wrote. Needs ffmpeg and playwright.
 */
import { execFileSync, spawn } from 'node:child_process'
import { once } from 'node:events'
import { createHash } from 'node:crypto'
import { copyFileSync, existsSync, readFileSync, writeFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import { cpus } from 'node:os'
import { dirname, join, resolve } from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'

const here = dirname(fileURLToPath(import.meta.url))
const work = resolve(process.argv[2]), stills = process.argv.slice(3).map(Number)
const web = join(here, '../../public/videos/elevate')
const mark = readFileSync(join(here, '../../utils/brandMark.ts'), 'utf8').match(/SNAKE_MARK_PATH\s*=\s*['"`]([^'"`]+)/)[1]
const timing = readFileSync(join(work, 'timing.js'), 'utf8')
const FPS = 24, frames = Math.round(JSON.parse(timing.slice(9)).end * FPS), hands = Math.min(4, cpus().length)
const { chromium } = createRequire(import.meta.url)('playwright')

async function open() {
  const browser = await chromium.launch()
  const page = await browser.newPage({ viewport: { width: 1280, height: 960 } })
  page.on('pageerror', (e) => { console.error(e); process.exit(1) })
  await page.goto(pathToFileURL(join(here, 'film.html')).href)
  await page.addScriptTag({ content: timing })
  await page.evaluate(([a, m]) => window.setup(a, m), [pathToFileURL(join(work, 'art')).href, mark])
  return { browser, page }
}
const shot = async (page, t) => { await page.evaluate((s) => window.at(s), t); return page.screenshot({ type: 'jpeg', quality: 95 }) }

if (stills.length) {
  const { browser, page } = await open()
  for (const t of stills) writeFileSync(join(work, `still-${t.toFixed(2).padStart(5, '0')}.jpg`), await shot(page, t))
  await browser.close()
} else {
  // Many short parts, so no hand is left with all the slow frames.
  const part = 48, parts = Math.ceil(frames / part), name = (i) => join(work, `part-${String(i).padStart(3, '0')}.mp4`)
  const drawn = createHash('sha256').update(timing).update(readFileSync(join(here, 'film.html'))).update(readFileSync(join(work, 'mouths.json'))).update(readFileSync(join(here, 'wall.py'))).digest('hex'), finished = join(work, 'parts.done')
  // Only the sound changed: the pictures from last time are still right.
  let next = existsSync(finished) && readFileSync(finished, 'utf8') === drawn ? parts : 0
  await Promise.all(Array.from({ length: next ? 0 : hands }, async () => {
    const { browser, page } = await open()
    for (let i = next++; i < parts; i = next++) {
      const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', FPS, '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', name(i)], { stdio: ['pipe', 'inherit', 'inherit'] })
      for (let f = i * part; f < Math.min(frames, (i + 1) * part); f++) if (!ff.stdin.write(await shot(page, f / FPS))) await once(ff.stdin, 'drain')
      ff.stdin.end()
      if ((await once(ff, 'close'))[0]) throw new Error(`Part ${i} did not encode`)
    }
    await browser.close()
  }))
  writeFileSync(finished, drawn)
  writeFileSync(join(work, 'parts.txt'), Array.from({ length: parts }, (_, i) => `file '${name(i)}'`).join('\n'))
  execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', join(work, 'parts.txt'), '-i', join(work, 'mix.wav'), '-af', 'acompressor=threshold=-20dB:ratio=2.5:attack=8:release=160:makeup=2,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,lowpass=f=16000,alimiter=limit=0.65:level=false:attack=2:release=60', '-ar', '48000',
    '-c:v', 'libx264', '-crf', '23', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', join(web, 'naveen.mp4')], { stdio: 'inherit' })
  copyFileSync(join(work, 'captions.vtt'), join(web, 'naveen-en.vtt'))
}
