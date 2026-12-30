/** Holds AstroClock's positions against Swiss Ephemeris (scripts/astro-reference.json). */
import { readFileSync, writeFileSync, rmSync } from 'node:fs'
import { createRequire } from 'node:module'
import { fileURLToPath, pathToFileURL } from 'node:url'

const require = createRequire(import.meta.url)
const path = (p) => fileURLToPath(new URL(p, import.meta.url))
const built = path('../node_modules/.astro-engine.mjs')
const { code } = await require('esbuild').transform(readFileSync(path('../utils/astro/engine.ts'), 'utf8'), { loader: 'ts', format: 'esm' })
writeFileSync(built, code)
const e = await import(pathToFileURL(built).href)

/** Arc minutes allowed. */
const LIMIT = { Sun: 1, Moon: 1.5, Mars: 1.5, Mercury: 1.5, Jupiter: 1.5, Venus: 1.5, Saturn: 1.5, Rahu: 1, Ascendant: 2 }
const worst = {}
const wrong = { sign: 0, nakshatra: 0, retrograde: 0, tested: 0 }
const gap = (a, b) => Math.abs(((a - b + 540) % 360) - 180) * 60
for (const row of JSON.parse(readFileSync(path('./astro-reference.json'), 'utf8'))) {
  const at = new Date(row.at)
  const mine = e.sky(at)
  for (const [id, [lon, retro]] of Object.entries(row.p)) {
    const m = mine.find((x) => x.id === id)
    worst[id] = Math.max(worst[id] ?? 0, gap(m.lon, lon))
    wrong.tested++
    if (e.rashiOf(m.lon) !== e.rashiOf(lon)) wrong.sign++
    if (e.nakshatraOf(m.lon) !== e.nakshatraOf(lon)) wrong.nakshatra++
    if (id !== 'Sun' && id !== 'Moon' && id !== 'Rahu' && m.retro !== !!retro) wrong.retrograde++
  }
  worst.Ascendant = Math.max(worst.Ascendant ?? 0, gap(e.ascendant(at, row.lat, row.lon), row.asc))
}
rmSync(built)

/* Clock readings keep each place's history: India ran an hour ahead during the war. */
const clocks = [['1990-01-01', '17:30', 'Asia/Kolkata', '1990-01-01T12:00:00.000Z'], ['1943-06-01', '12:00', 'Asia/Kolkata', '1943-06-01T05:30:00.000Z'], ['2000-07-01', '12:00', 'Europe/London', '2000-07-01T11:00:00.000Z']]
const clockFails = clocks.filter(([d, t, z, utc]) => e.toInstant(d, t, z).toISOString() !== utc)

console.table(Object.fromEntries(Object.entries(worst).map(([k, v]) => [k, { 'worst gap, arc minutes': +v.toFixed(2), allowed: LIMIT[k] }])))
console.log(`${wrong.tested} positions: ${wrong.sign} in another sign, ${wrong.nakshatra} in another nakshatra, ${wrong.retrograde} retrograde mismatches`)
const bad = Object.entries(worst).filter(([k, v]) => v > LIMIT[k])
if (bad.length || clockFails.length) { console.error('Astro check failed', bad, clockFails); process.exit(1) }
console.log('Astro check passed.')
