/**
 * AstroClock's sky and its Vedic arithmetic. Everything runs on your device.
 *
 * Positions: astronomy-engine (apparent, geocentric), turned sidereal with the
 * Lahiri (Chitrapaksha) ayanamsha. Rahu is the mean node. Houses are whole signs.
 * scripts/check-astro.mjs holds these against Swiss Ephemeris.
 */
import * as A from 'astronomy-engine'

const RAD = Math.PI / 180
export const norm = (x: number) => ((x % 360) + 360) % 360
const DAY = 864e5

/* ── Time ─────────────────────────────────────────────── */
export function offsetAt(at: number, zone: string) {
  const p: Record<string, number> = {}
  for (const x of new Intl.DateTimeFormat('en-US', { timeZone: zone, hourCycle: 'h23', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', second: 'numeric' }).formatToParts(at)) p[x.type] = Number(x.value)
  return Date.UTC(p.year!, p.month! - 1, p.day, p.hour, p.minute, p.second) - Math.floor(at / 1000) * 1000
}
/** A clock reading in a place, as an instant. Follows that place's history of time zones. */
export function toInstant(date: string, time: string, zone: string) {
  const [y, m, d] = date.split('-').map(Number) as [number, number, number]
  const [h, mi] = time.split(':').map(Number) as [number, number]
  const wall = Date.UTC(y, m - 1, d, h, mi)
  const first = wall - offsetAt(wall, zone)
  return new Date(wall - offsetAt(first, zone))
}

/* ── Sky ──────────────────────────────────────────────── */
const centuries = (date: Date) => (A.MakeTime(date).tt) / 36525
/** Accumulated precession in longitude since J2000, in degrees (IAU 2006). */
const precession = (T: number) => (5028.796195 * T + 1.1054348 * T * T) / 3600
/** Mean Lahiri ayanamsha: 23.245524743 degrees on 21 March 1956, then precession. */
export function ayanamsha(date: Date) {
  return 23.245524743 + precession(centuries(date)) - precession((2435553.5 - 2451545) / 36525)
}
function nutation(T: number) {
  const om = (125.04452 - 1934.136261 * T) * RAD
  const l = (280.4665 + 36000.7698 * T) * RAD
  const lm = (218.3165 + 481267.8813 * T) * RAD
  return {
    lon: (-17.2 * Math.sin(om) - 1.32 * Math.sin(2 * l) - 0.23 * Math.sin(2 * lm) + 0.21 * Math.sin(2 * om)) / 3600,
    obl: (9.2 * Math.cos(om) + 0.57 * Math.cos(2 * l) + 0.1 * Math.cos(2 * lm) - 0.09 * Math.cos(2 * om)) / 3600
  }
}

export const GRAHAS = ['Sun', 'Moon', 'Mars', 'Mercury', 'Jupiter', 'Venus', 'Saturn', 'Rahu', 'Ketu'] as const
export type Graha = typeof GRAHAS[number]

export function longitude(g: Graha, date: Date): number {
  const T = centuries(date)
  if (g === 'Rahu' || g === 'Ketu') {
    const node = 125.0445479 - 1934.1362891 * T + 0.0020754 * T * T + (T * T * T) / 467441
    return norm(node - ayanamsha(date) + (g === 'Ketu' ? 180 : 0))
  }
  const tropical = A.Ecliptic(A.GeoVector(A.Body[g], date, true)).elon
  return norm(tropical - nutation(T).lon - ayanamsha(date))
}
export interface Placed { id: Graha; lon: number; retro: boolean }
export function sky(date: Date): Placed[] {
  const later = new Date(date.getTime() + 36e5)
  return GRAHAS.map((id) => {
    const lon = longitude(id, date)
    return { id, lon, retro: id !== 'Sun' && id !== 'Moon' && norm(longitude(id, later) - lon + 180) < 180 }
  })
}
/** The sign rising on the eastern horizon. */
export function ascendant(date: Date, lat: number, lon: number) {
  const T = centuries(date)
  const n = nutation(T)
  const eps = (23.4392911 - 0.0130042 * T + n.obl) * RAD
  const ramc = norm(A.SiderealTime(date) * 15 + lon) * RAD
  const asc = Math.atan2(Math.cos(ramc), -(Math.sin(ramc) * Math.cos(eps) + Math.tan(lat * RAD) * Math.sin(eps))) / RAD
  return norm(asc - n.lon - ayanamsha(date))
}

/* ── Names ────────────────────────────────────────────── */
export const RASHIS = ['Mesha', 'Vrishabha', 'Mithuna', 'Karka', 'Simha', 'Kanya', 'Tula', 'Vrishchika', 'Dhanu', 'Makara', 'Kumbha', 'Meena']
export const SIGNS = ['Aries', 'Taurus', 'Gemini', 'Cancer', 'Leo', 'Virgo', 'Libra', 'Scorpio', 'Sagittarius', 'Capricorn', 'Aquarius', 'Pisces']
export const NAKSHATRAS = ['Ashwini', 'Bharani', 'Krittika', 'Rohini', 'Mrigashira', 'Ardra', 'Punarvasu', 'Pushya', 'Ashlesha', 'Magha', 'Purva Phalguni', 'Uttara Phalguni', 'Hasta', 'Chitra', 'Swati', 'Vishakha', 'Anuradha', 'Jyeshtha', 'Mula', 'Purva Ashadha', 'Uttara Ashadha', 'Shravana', 'Dhanishta', 'Shatabhisha', 'Purva Bhadrapada', 'Uttara Bhadrapada', 'Revati']
const TITHIS = ['Pratipada', 'Dwitiya', 'Tritiya', 'Chaturthi', 'Panchami', 'Shashthi', 'Saptami', 'Ashtami', 'Navami', 'Dashami', 'Ekadashi', 'Dwadashi', 'Trayodashi', 'Chaturdashi']
export const YOGAS = ['Vishkambha', 'Priti', 'Ayushman', 'Saubhagya', 'Shobhana', 'Atiganda', 'Sukarma', 'Dhriti', 'Shula', 'Ganda', 'Vriddhi', 'Dhruva', 'Vyaghata', 'Harshana', 'Vajra', 'Siddhi', 'Vyatipata', 'Variyan', 'Parigha', 'Shiva', 'Siddha', 'Sadhya', 'Shubha', 'Shukla', 'Brahma', 'Indra', 'Vaidhriti']
const HARD_YOGAS = [0, 5, 8, 9, 12, 14, 16, 18, 26]
const MOVING_KARANAS = ['Bava', 'Balava', 'Kaulava', 'Taitila', 'Garaja', 'Vanija', 'Vishti']
export const VARAS = ['Ravivara', 'Somavara', 'Mangalavara', 'Budhavara', 'Guruvara', 'Shukravara', 'Shanivara']
export const TARAS = ['Janma', 'Sampat', 'Vipat', 'Kshema', 'Pratyari', 'Sadhaka', 'Vadha', 'Mitra', 'Parama Mitra']

export const rashiOf = (lon: number) => Math.floor(norm(lon) / 30)
export const nakshatraOf = (lon: number) => Math.floor(norm(lon) / (360 / 27))
export const padaOf = (lon: number) => Math.floor((norm(lon) % (360 / 27)) / (360 / 108)) + 1

/* ── Panchanga ────────────────────────────────────────── */
const elongation = (d: Date) => norm(longitude('Moon', d) - longitude('Sun', d))
const yogaAngle = (d: Date) => norm(longitude('Moon', d) + longitude('Sun', d))
/** When the step we are in ends. */
export function until(angle: (d: Date) => number, step: number, from: Date) {
  const now = Math.floor(angle(from) / step)
  let lo = from.getTime()
  let hi = lo
  do { lo = hi; hi += 2 * 36e5 } while (Math.floor(angle(new Date(hi)) / step) === now && hi - from.getTime() < 4 * DAY)
  while (hi - lo > 3e4) { const mid = (lo + hi) / 2; if (Math.floor(angle(new Date(mid)) / step) === now) lo = mid; else hi = mid }
  return new Date(hi)
}
export function panchanga(now: Date) {
  const e = elongation(now)
  const t = Math.floor(e / 12)
  const paksha = t < 15 ? 'Shukla' : 'Krishna'
  const name = t === 14 ? 'Purnima' : t === 29 ? 'Amavasya' : TITHIS[t % 15]!
  const k = Math.floor(e / 6)
  const karana = k === 0 ? 'Kimstughna' : k >= 57 ? ['Shakuni', 'Chatushpada', 'Naga'][k - 57]! : MOVING_KARANAS[(k - 1) % 7]!
  const y = Math.floor(yogaAngle(now) / (360 / 27))
  const moon = longitude('Moon', now)
  return {
    elongation: e,
    tithi: { n: t + 1, paksha, name, ends: until(elongation, 12, now), good: !(t === 29 || [3, 8, 13].includes(t % 15)) },
    karana: { name: karana, ends: until(elongation, 6, now), good: karana !== 'Vishti' },
    yoga: { name: YOGAS[y]!, ends: until(yogaAngle, 360 / 27, now), good: !HARD_YOGAS.includes(y) },
    nakshatra: { i: nakshatraOf(moon), pada: padaOf(moon), ends: until((d) => longitude('Moon', d), 360 / 27, now) },
    moonRashi: { i: rashiOf(moon), ends: until((d) => longitude('Moon', d), 30, now) }
  }
}

/* ── The day's clock ──────────────────────────────────── */
/** Which eighth of daylight each takes, Sunday first. */
const RAHU = [8, 2, 7, 5, 6, 4, 3]
const YAMA = [5, 4, 3, 2, 1, 7, 6]
const GULIKA = [7, 6, 5, 4, 3, 2, 1]
export interface Span { from: Date; to: Date }
export function daylight(now: Date, lat: number, lon: number, zone: string) {
  const local = new Date(now.getTime() + offsetAt(now.getTime(), zone))
  const date = local.toISOString().slice(0, 10)
  const midnight = toInstant(date, '00:00', zone)
  const here = new A.Observer(lat, lon, 0)
  const rise = A.SearchRiseSet(A.Body.Sun, here, 1, midnight, 1)?.date
  const set = rise && A.SearchRiseSet(A.Body.Sun, here, -1, rise, 1)?.date
  // Above the polar circles there may be no sunrise: no hours are given then.
  if (!rise || !set) return null
  const vara = local.getUTCDay()
  const eighth = (set.getTime() - rise.getTime()) / 8
  const part = (n: number): Span => ({ from: new Date(rise.getTime() + eighth * (n - 1)), to: new Date(rise.getTime() + eighth * n) })
  const muhurta = (set.getTime() - rise.getTime()) / 15
  return {
    date, vara, rise, set,
    rahu: part(RAHU[vara]!), yama: part(YAMA[vara]!), gulika: part(GULIKA[vara]!),
    abhijit: { from: new Date(rise.getTime() + muhurta * 7), to: new Date(rise.getTime() + muhurta * 8) },
    /** The weekday turns at sunrise, not at midnight. */
    weekday: now < rise ? (vara + 6) % 7 : vara
  }
}

/* ── Your chart ───────────────────────────────────────── */
export interface Place { name: string; region: string; lat: number; lon: number; zone: string }
export interface Birth { date: string; time: string | null; place: Place }
export function chart(birth: Birth) {
  const at = toInstant(birth.date, birth.time ?? '12:00', birth.place.zone)
  const planets = sky(at)
  const moon = planets[1]!.lon
  // Without a birth time the Moon may have changed star or sign that day.
  let moonSure = true
  if (!birth.time) {
    const ends = [longitude('Moon', toInstant(birth.date, '00:00', birth.place.zone)), longitude('Moon', toInstant(birth.date, '23:59', birth.place.zone))]
    moonSure = ends.every((x) => nakshatraOf(x) === nakshatraOf(moon) && rashiOf(x) === rashiOf(moon))
  }
  return {
    at, planets, moon, moonSure,
    lagna: birth.time ? ascendant(at, birth.place.lat, birth.place.lon) : null,
    rashi: rashiOf(moon), nakshatra: nakshatraOf(moon), pada: padaOf(moon)
  }
}
export type Chart = ReturnType<typeof chart>

/** Vimshottari: nine chapters, 120 years, started by the Moon's star at birth. Years of 365.25 days. */
const LORDS: Array<[Graha, number]> = [['Ketu', 7], ['Venus', 20], ['Sun', 6], ['Moon', 10], ['Mars', 7], ['Rahu', 18], ['Jupiter', 16], ['Saturn', 19], ['Mercury', 17]]
const YEAR = 365.25 * DAY
export function dasha(c: Chart, now: Date) {
  let i = c.nakshatra % 9
  let from = c.at.getTime() - ((c.moon % (360 / 27)) / (360 / 27)) * LORDS[i]![1] * YEAR
  while (from + LORDS[i % 9]![1] * YEAR <= now.getTime()) { from += LORDS[i % 9]![1] * YEAR; i++ }
  const [lord, years] = LORDS[i % 9]!
  let sub = from
  let j = i
  while (sub + (years * LORDS[j % 9]![1] / 120) * YEAR <= now.getTime()) { sub += (years * LORDS[j % 9]![1] / 120) * YEAR; j++ }
  return {
    major: { lord, from: new Date(from), to: new Date(from + years * YEAR) },
    minor: { lord: LORDS[j % 9]![0], from: new Date(sub), to: new Date(sub + (years * LORDS[j % 9]![1] / 120) * YEAR) }
  }
}

/** Today's sky against your Moon. `house` counts signs from your Moon sign, your own being 1. */
export function against(c: Chart, now: Date) {
  const planets = sky(now)
  const house = (lon: number) => ((rashiOf(lon) - c.rashi + 12) % 12) + 1
  const moon = planets[1]!.lon
  const tara = ((nakshatraOf(moon) - c.nakshatra + 27) % 9)
  const moonHouse = house(moon)
  const saturn = house(planets[6]!.lon)
  const jupiter = house(planets[4]!.lon)
  return {
    planets, house,
    tara: { i: tara, name: TARAS[tara]!, good: [1, 3, 5, 7, 8].includes(tara) },
    chandra: { house: moonHouse, good: [1, 3, 6, 7, 10, 11].includes(moonHouse) },
    saturn: { house: saturn, sadeSati: [12, 1, 2].includes(saturn), dhaiya: saturn === 4 || saturn === 8, good: [3, 6, 11].includes(saturn) },
    jupiter: { house: jupiter, good: [2, 5, 7, 9, 11].includes(jupiter) }
  }
}
