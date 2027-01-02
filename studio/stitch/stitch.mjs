/**
 * Puts the opening card on a film, joins its shots, and writes what the site
 * needs: one mp4 and its captions in public/videos.
 *
 *   node studio/stitch/stitch.mjs SHOTS_FOLDER [film ...]
 *
 * Needs ffmpeg and playwright. What goes into each film is in films.mjs.
 */
import { execFileSync, spawn } from 'node:child_process'
import { once } from 'node:events'
import { existsSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import { createRequire } from 'node:module'
import { tmpdir } from 'node:os'
import { dirname, join } from 'node:path'
import { fileURLToPath, pathToFileURL } from 'node:url'
import { FILMS } from './films.mjs'

const here = dirname(fileURLToPath(import.meta.url))
const out = join(here, '../../public/videos')
const [folder, ...asked] = process.argv.slice(2)
const names = asked.length ? asked : Object.keys(FILMS)
const mark = readFileSync(join(here, '../../utils/brandMark.ts'), 'utf8').match(/SNAKE_MARK_PATH\s*=\s*['"`]([^'"`]+)/)[1]
const run = (bin, args) => execFileSync(bin, args, { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'], maxBuffer: 1e8 })
const length = (file) => Number(run('ffprobe', ['-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=duration', '-of', 'csv=p=0', file]))

/** Draw the opening card, frame by frame. */
async function openingCard(browser, cards, file, FPS) {
  const page = await browser.newPage({ viewport: { width: 1280, height: 960 } })
  await page.goto(pathToFileURL(join(here, 'disclaimer.html')).href)
  if (!await page.evaluate(([c, m]) => window.deal(c, m), [cards, mark])) throw new Error('Words run off a card')
  const seconds = cards.reduce((n, c) => n + c.seconds, 0)
  const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', '-f', 'image2pipe', '-framerate', FPS, '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '12', '-pix_fmt', 'yuv420p', file], { stdio: ['pipe', 'inherit', 'inherit'] })
  for (let f = 0; f < seconds * FPS; f++) {
    await page.evaluate((t) => window.at(t), f / FPS)
    if (!ff.stdin.write(await page.screenshot({ type: 'jpeg', quality: 96 }))) await once(ff.stdin, 'drain')
  }
  ff.stdin.end()
  const [code] = await once(ff, 'close')
  await page.close()
  if (code) throw new Error('The opening card did not encode')
  return seconds
}

const clock = (s) => `${String(Math.floor(s / 60)).padStart(2, '0')}:${(s % 60).toFixed(3).padStart(6, '0')}`
/** Captions: a .vtt, or a .txt with "== shot" headings and "from to words" lines timed within each shot. */
function captions(file, opening, starts) {
  const text = readFileSync(existsSync(join(here, 'captions', file)) ? join(here, 'captions', file) : join(folder, file), 'utf8')
  if (file.endsWith('.vtt')) return text.replace(/(\d+):(\d+\.\d+)/g, (_, m, s) => clock(m * 60 + Number(s) + opening))
  let shot = -1
  const cues = []
  for (const line of text.split('\n')) {
    if (line.startsWith('==')) { shot++; continue }
    const [, a, b, words] = line.match(/^([\d.]+) ([\d.]+) (.+)$/) ?? []
    if (words) cues.push(`${clock(opening + starts[shot] + Number(a))} --> ${clock(opening + starts[shot] + Number(b))}\n${words.replaceAll(' / ', '\n')}\n`)
  }
  return `WEBVTT\n\n${cues.join('\n')}`
}

/** How loud a sound is, in LUFS. */
async function loudness(file) {
  const heard = spawn('ffmpeg', ['-i', file, '-af', 'ebur128', '-f', 'null', '-'])
  let log = ''
  heard.stderr.on('data', (d) => { log += d })
  await once(heard, 'close')
  return Number([...log.matchAll(/I:\s+(-?[\d.]+) LUFS/g)].at(-1)[1])
}

async function stitch(browser, name) {
  const film = FILMS[name]
  const FPS = film.fps ?? 24
  const tmp = mkdtempSync(join(tmpdir(), 'stitch-'))
  const shots = film.shots.map((s) => join(folder, s))
  const lengths = shots.map(length)
  const starts = lengths.map((_, i) => lengths.slice(0, i).reduce((a, b) => a + b, 0))
  const intro = film.intro && join(folder, film.intro), before = intro ? length(intro) : 0
  const opening = before + await openingCard(browser, film.open, join(tmp, 'open.mp4'), FPS)
  // Sound first, to measure it: every shot cut to the length of its picture, joins softened.
  const cut = lengths.map((l, i) => `[${i}:a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:${l},afade=t=in:d=0.02,afade=t=out:st=${l - 0.03}:d=0.03[a${i}]`)
  run('ffmpeg', ['-loglevel', 'error', '-y', ...shots.flatMap((s) => ['-i', s]), '-filter_complex', `${cut.join(';')};${shots.map((_, i) => `[a${i}]`).join('')}concat=n=${shots.length}:v=0:a=1,adelay=${opening * 1000}:all=1[a]`, '-map', '[a]', join(tmp, 'a.wav')])
  const gain = -14 - await loudness(join(tmp, 'a.wav'))
  // The intro is as loud as the film, and no louder.
  const lift = intro ? -14 - await loudness(intro) : 0
  const all = [...(intro ? [intro] : []), join(tmp, 'open.mp4'), ...shots]
  const fit = all.map((_, i) => `[${i}:v]fps=${FPS},scale=1280:960:flags=lanczos:force_original_aspect_ratio=decrease,pad=1280:960:-1:-1,setsar=1,format=yuv420p,setpts=PTS-STARTPTS[v${i}]`)
  const file = join(out, `${name}.mp4`)
  const ff = spawn('ffmpeg', ['-loglevel', 'error', '-y', ...all.flatMap((s) => ['-i', s]), '-i', join(tmp, 'a.wav'), '-filter_complex', `${fit.join(';')};${all.map((_, i) => `[v${i}]`).join('')}concat=n=${all.length}:v=1[v];[${all.length}:a]volume=${gain}dB[film];${intro ? `[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=${lift}dB[hello];[film][hello]amix=inputs=2:duration=first:normalize=0` : '[film]anull'},aresample=192000,alimiter=limit=0.8:level=false,aresample=48000[a]`,
    '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '25', '-preset', 'medium', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', file], { stdio: ['ignore', 'inherit', 'inherit'] })
  if ((await once(ff, 'close'))[0]) throw new Error(`${name} did not encode`)
  for (const [to, from] of Object.entries(film.captions)) writeFileSync(join(out, `${to}.vtt`), captions(from, opening, starts))
  rmSync(tmp, { recursive: true })
  const s = Math.round(length(file))
  console.log(`${name}: ${Math.floor(s / 60)}:${String(s % 60).padStart(2, '0')}, opening ${opening}s, gain ${gain.toFixed(1)} dB`)
}

const { chromium } = createRequire(import.meta.url)('playwright')
const browser = await chromium.launch()
try { await Promise.all(names.map((n) => stitch(browser, n))) } finally { await browser.close() }
