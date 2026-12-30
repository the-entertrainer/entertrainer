/** Your day, worked out and put into words. The page and the card's widget both read this. */
import { against, daylight, offsetAt, panchanga, type Chart, type Place, type Span } from './engine'
import { AREAS, HOUSES, TARAS_PLAIN, VERDICTS } from './words'

export function reading(chart: Chart, here: Place, now: Date) {
  const p = panchanga(now)
  const a = against(chart, now)
  const day = daylight(now, here.lat, here.lon, here.zone)
  const clock = (t: Date) => t.toLocaleTimeString('en-IN', { hour: 'numeric', minute: '2-digit', timeZone: here.zone })
  const dayOf = (t: Date) => Math.floor((t.getTime() + offsetAt(t.getTime(), here.zone)) / 864e5)
  const range = (s: Span) => `${clock(s.from)} to ${clock(s.to)}`
  const till = (t: Date) => `${clock(t)}${dayOf(t) === dayOf(now) ? '' : ` on ${t.toLocaleDateString('en-IN', { weekday: 'long', timeZone: here.zone })}`}`

  const house = a.chandra.house
  const lines = HOUSES[house - 1]!
  // "But" or "Still" when your star disagrees with the Moon, so the two never just contradict.
  const join = a.tara.good === a.chandra.good ? '' : a.chandra.good ? 'But ' : 'Still, '
  const tara = TARAS_PLAIN[a.tara.i]!
  const second = join ? join + tara[0]!.toLowerCase() + tara.slice(1) : tara
  const areas = AREAS.map((name, i) => ({ name, text: i === 0 ? `${lines[0]} ${second}` : lines[i]! }))

  const checks = [
    { icon: 'star' as const, key: 'Luck', sa: 'Tara bala', good: a.tara.good, line: tara, until: p.nakshatra.ends },
    { icon: 'moon' as const, key: 'Mood', sa: 'Chandra bala', good: a.chandra.good, line: a.chandra.good ? 'Your mind is likely to feel settled and willing.' : 'You may feel moody or easily bothered.', until: p.moonRashi.ends },
    { icon: 'day' as const, key: 'New starts', sa: `Tithi, ${p.tithi.paksha} ${p.tithi.name}`, good: p.tithi.good, line: p.tithi.good ? 'A fine lunar day to begin something.' : 'Better for finishing old work than starting new work.', until: p.tithi.ends },
    { icon: 'blend' as const, key: 'Flow', sa: `Yoga, ${p.yoga.name}`, good: p.yoga.good, line: p.yoga.good ? 'Things may fall into place without much pushing.' : 'Small snags are possible. Allow extra time.', until: p.yoga.ends },
    { icon: 'half' as const, key: 'Right now', sa: `Karana, ${p.karana.name}`, good: p.karana.good, line: p.karana.good ? 'Nothing against getting started in these hours.' : 'Wait before starting anything important.', until: p.karana.ends }
  ].map((c) => ({ ...c, when: `Until ${till(c.until)}` }))

  // The Moon and your star matter most, so the headline cannot cheer over a hard Moon.
  const weight = checks.reduce((n, c, i) => n + (c.good ? (i < 2 ? 2 : 1) : 0), 0)
  const level = house === 8 || weight <= 2 ? 'easy' : weight === 7 ? 'great' : weight >= 5 && a.chandra.good ? 'good' : 'mixed'
  const [headline, summary] = VERDICTS[level]

  const rahu = !day ? '' : now >= day.rahu.from && now < day.rahu.to ? `Rahu Kalam now, until ${clock(day.rahu.to)}` : `Rahu Kalam ${range(day.rahu)}`
  return { p, a, day, areas, checks, score: checks.filter((c) => c.good).length, headline, summary, rahu, clock, range, dayKey: String(dayOf(now)) }
}
