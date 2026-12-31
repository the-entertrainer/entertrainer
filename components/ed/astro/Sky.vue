<script setup lang="ts">
/** Your birth sky as a wheel: Mesha at the top, every planet where it really was. */
import { GRAHAS, NAKSHATRAS, RASHIS, SIGNS, against, dasha, nakshatraOf, padaOf, rashiOf, type Chart, type Graha } from '~/utils/astro/engine'
import { COLORS, DASHA_LINES, SHORT } from '~/utils/astro/words'
import { GRAHA_SAYS } from '~/utils/astro/cast'
import type { Saved } from '~/utils/astro/saved'

const props = defineProps<{ saved: Saved; chart: Chart; now: Date }>()
const d = computed(() => dasha(props.chart, props.now))
/** The planet or two running your chapter, each shown once. */
const lords = computed(() => [...new Set([d.value.major.lord, d.value.minor.lord])].map((id) => ({ key: id, kind: 'planet' as const, planet: id, label: id })))
const a = computed(() => against(props.chart, props.now))
const month = (t: Date) => t.toLocaleDateString('en-IN', { month: 'short', year: 'numeric' })
defineEmits<{ edit: []; erase: [] }>()
const picked = ref<Graha>('Moon')
const view = ref<'wheel' | 'chapter' | 'table'>('wheel')
const VIEWS = [['wheel', 'Wheel'], ['chapter', 'Chapter'], ['table', 'Details']] as const
/** A sign tapped on the outer ring, or null while a planet is picked. */
const sign = ref<number | null>(null)
const wheel = ref<SVGSVGElement>()
let held = false
/** Run a finger round the wheel: the outer ring names signs, inside picks the nearest planet. */
function at(e: PointerEvent) {
  const box = wheel.value!.getBoundingClientRect(), k = 400 / Math.min(box.width, box.height)
  const x = (e.clientX - box.x - box.width / 2) * k, y = (e.clientY - box.y - box.height / 2) * k
  const lon = ((Math.atan2(x, -y) * 180) / Math.PI + 360) % 360
  if (Math.hypot(x, y) > 150) { sign.value = Math.floor(lon / 30); return }
  const near = (l: number) => Math.abs(((l - lon + 540) % 360) - 180)
  sign.value = null
  picked.value = [...props.chart.planets].sort((a, b) => near(a.lon) - near(b.lon))[0]!.id
}
function down(e: PointerEvent) { held = true; wheel.value!.setPointerCapture(e.pointerId); at(e) }
const move = (e: PointerEvent) => { if (held) at(e) }
const lift = () => { held = false }
function pick(id: Graha) { sign.value = null; picked.value = id }
const inSign = computed(() => {
  if (sign.value === null) return ''
  const who = props.chart.planets.filter((g) => rashiOf(g.lon) === sign.value).map((g) => g.id)
  const guests = who.length ? `When you were born, ${who.length > 1 ? `${who.slice(0, -1).join(', ')} and ${who.at(-1)}` : who[0]} ${who.length > 1 ? 'were' : 'was'} visiting me.` : 'No planet was visiting me when you were born.'
  return `I am ${SIGNS[sign.value]} in the Vedic sky. ${guests}`
})
const xy = (lon: number, r: number) => { const a = (lon - 90) * Math.PI / 180; return { x: 200 + r * Math.cos(a), y: 200 + r * Math.sin(a) } }
/** Planets close together step inward so each can be tapped. */
const dots = computed(() => {
  const placed: Array<{ lon: number; ring: number }> = []
  return [...props.chart.planets].sort((a, b) => a.lon - b.lon).map((g) => {
    let ring = 0
    while (placed.some((q) => q.ring === ring && Math.abs(((q.lon - g.lon + 540) % 360) - 180) < 14)) ring++
    placed.push({ lon: g.lon, ring })
    return { ...g, ...xy(g.lon, 128 - ring * 33) }
  })
})
const wedge = (i: number) => { const a = xy(i * 30, 190), b = xy(i * 30 + 30, 190), c = xy(i * 30 + 30, 152), d = xy(i * 30, 152); return `M${a.x} ${a.y}A190 190 0 0 1 ${b.x} ${b.y}L${c.x} ${c.y}A152 152 0 0 0 ${d.x} ${d.y}Z` }
const fills = ['#FF4A1C', '#FFCF33', '#C8B8FF']
const deg = (lon: number) => { const x = lon % 30; return `${Math.floor(x)}° ${String(Math.floor((x % 1) * 60)).padStart(2, '0')}'` }
const house = (lon: number) => (props.chart.lagna === null ? null : ((rashiOf(lon) - rashiOf(props.chart.lagna) + 12) % 12) + 1)
const rows = computed(() => GRAHAS.map((id) => props.chart.planets.find((g) => g.id === id)!))
const one = computed(() => props.chart.planets.find((g) => g.id === picked.value)!)
/** Where the picked planet was when you were born, as it would say it. */
const here = computed(() => `When you were born I was in ${RASHIS[rashiOf(one.value.lon)]}, ${NAKSHATRAS[nakshatraOf(one.value.lon)]}${house(one.value.lon) ? `, in your house ${house(one.value.lon)}` : ''}${one.value.retro && one.value.id !== 'Rahu' && one.value.id !== 'Ketu' ? ', moving backwards' : ''}.`)
const born = computed(() => `${props.chart.at.toLocaleDateString('en-IN', { day: 'numeric', month: 'long', year: 'numeric', timeZone: props.saved.birth.place.zone })}${props.saved.birth.time ? `, ${props.saved.birth.time}` : ', time unknown'}, ${props.saved.birth.place.name}`)
</script>

<template>
  <div class="sk">
    <div class="sk__views">
      <button v-for="[id, name] in VIEWS" :key="id" type="button" :aria-pressed="view === id" @click="view = id">{{ name }}</button>
    </div>

    <template v-if="view === 'wheel'">
      <h2>Moon in {{ RASHIS[chart.rashi] }}, born under {{ NAKSHATRAS[chart.nakshatra] }}<template v-if="chart.lagna !== null">, {{ RASHIS[rashiOf(chart.lagna)] }} rising</template>.</h2>
      <div class="sk__wheel">
    <svg ref="wheel" viewBox="0 0 400 400" role="group" aria-label="Your birth chart wheel" data-noswipe @pointerdown="down" @pointermove="move" @pointerup="lift" @pointercancel="lift">
      <circle cx="200" cy="200" r="196" fill="#17181B" />
      <g v-for="(r, i) in RASHIS" :key="r">
        <path :d="wedge(i)" :fill="fills[i % 3]" :stroke="sign === i ? '#FDFBF5' : '#17181B'" :stroke-width="sign === i ? 6 : 3" />
        <text v-bind="xy(i * 30 + 15, 171)" text-anchor="middle" dominant-baseline="central" :transform="`rotate(${i * 30 + 15 > 90 && i * 30 + 15 < 270 ? i * 30 + 195 : i * 30 + 15} ${xy(i * 30 + 15, 171).x} ${xy(i * 30 + 15, 171).y})`" class="sk__r">{{ r }}</text>
      </g>
      <g v-if="chart.lagna !== null">
        <path :d="`M200 200L${xy(chart.lagna, 152).x} ${xy(chart.lagna, 152).y}`" stroke="#FDFBF5" stroke-width="2.5" stroke-dasharray="2 6" stroke-linecap="round" />
        <rect :x="xy(chart.lagna, 58).x - 24" :y="xy(chart.lagna, 58).y - 10" width="48" height="20" rx="4" fill="#17181B" stroke="#FDFBF5" stroke-width="1.5" />
        <text v-bind="xy(chart.lagna, 58)" text-anchor="middle" dominant-baseline="central" class="sk__asc">Rising</text>
      </g>
      <g v-for="g in dots" :key="g.id" class="sk__dot" role="button" tabindex="0" :aria-label="g.id" :aria-pressed="picked === g.id" @keydown.enter.prevent="pick(g.id)" @keydown.space.prevent="pick(g.id)">
        <circle :cx="g.x" :cy="g.y" :r="sign === null && picked === g.id ? 20 : 16" :fill="COLORS[g.id]" :stroke="picked === g.id ? '#FDFBF5' : '#17181B'" :stroke-width="picked === g.id ? 4 : 2" />
        <text :x="g.x" :y="g.y" text-anchor="middle" dominant-baseline="central" :fill="['Saturn', 'Mars'].includes(g.id) ? '#FDFBF5' : '#17181B'">{{ SHORT[g.id] }}</text>
      </g>
    </svg>
      </div>
      <EdAstroStage v-if="sign !== null" kind="half" :name="RASHIS[sign]!" :say="inSign" />
      <EdAstroStage v-else kind="planet" :planet="one.id" :name="one.id" :say="`${GRAHA_SAYS[one.id]} ${here}`" />
    </template>

    <template v-else-if="view === 'chapter'">
    <EdAstroMobile class="sk__hang" :items="lords" />
    <section class="sk__era">
      <p class="sk__big">{{ d.major.lord }} <span>/ {{ d.minor.lord }}</span></p>
      <p>Your life chapter right now. In these years {{ DASHA_LINES[d.major.lord] }}. Until {{ month(d.minor.to) }}, {{ DASHA_LINES[d.minor.lord] }}.</p>
      <p><b>Saturn:</b> {{ a.saturn.sadeSati ? 'You are in Sade Sati. Life may ask more patience of you for a few years. Steady effort carries you through.' : a.saturn.dhaiya ? 'This is a testing stretch. Go slow and finish what you start.' : a.saturn.good ? 'It is well placed for you. Hard work can pay off now.' : 'Nothing special to worry about right now.' }}</p>
      <p><b>Jupiter:</b> {{ a.jupiter.good ? 'It is well placed for you. A good period to learn and grow.' : 'Growth may feel slower for a while. Keep learning anyway.' }}</p>
    </section>

    </template>

    <template v-else>
    <table>
      <caption>Born {{ born }}</caption>
      <thead><tr><th scope="col">Planet</th><th scope="col">Sign</th><th scope="col">Star</th><th v-if="chart.lagna !== null" scope="col">House</th></tr></thead>
      <tbody>
        <tr v-for="g in rows" :key="g.id">
          <th scope="row">{{ g.id }}<small v-if="g.retro && g.id !== 'Rahu' && g.id !== 'Ketu'"> retro</small></th>
          <td>{{ RASHIS[rashiOf(g.lon)] }} <small>{{ deg(g.lon) }}</small></td>
          <td>{{ NAKSHATRAS[nakshatraOf(g.lon)] }} <small>{{ padaOf(g.lon) }}</small></td>
          <td v-if="chart.lagna !== null">{{ house(g.lon) }}</td>
        </tr>
      </tbody>
    </table>
    <details>
      <summary>How this is worked out</summary>
      <p class="sk__how">Sidereal zodiac, Lahiri ayanamsha, whole-sign houses, mean Rahu. Positions agree with Swiss Ephemeris to within half an arc minute in our tests (1940 to 2040). A birth time that is a few minutes off can still change your rising sign. Sky maths by astronomy-engine, places from GeoNames (CC BY 4.0).</p>
    </details>
    <div class="sk__do">
      <button type="button" @click="$emit('edit')">Change my details</button>
      <button type="button" @click="$emit('erase')">Erase from this device</button>
    </div>
    </template>
  </div>
</template>

<style scoped>
.sk { display: flex; flex-direction: column; gap: 10px; min-height: 100%; min-width: 0; }
p { margin: 0; }
h2 { margin: 0; font: 400 clamp(22px, 3.6dvh, 34px)/1.05 var(--font-display); font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.03em; text-align: center; text-wrap: balance; }
.sk__views { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 6px; }
.sk__views button { min-height: 44px; border: 2.5px solid #17181b; border-radius: 999px; background: none; color: #17181b; font: 500 13px/1 var(--font-ui); cursor: pointer; }
.sk__views button[aria-pressed="true"] { background: #17181b; color: #fdfbf5; }
.sk__hang { flex: 1 1 0; min-height: 100px; }
@media (max-height: 660px) { .sk__hang { display: none; } .sk__era { gap: 8px; padding: 14px 16px; font-size: 14.5px; line-height: 1.4; } }
.sk__era { display: grid; gap: 14px; margin: 0; border: 2.5px solid #17181b; padding: 22px; border-radius: 24px; background: #ffcf33; line-height: 1.5; }
.sk__big { font: 400 clamp(36px, 10vw, 54px)/1 var(--font-display); letter-spacing: -0.03em; }
.sk__wheel { position: relative; flex: 1 1 0; min-height: 170px; }
.sk__wheel svg { position: absolute; inset: 0; width: 100%; height: 100%; display: block; touch-action: none; cursor: grab; }
svg text { font: 500 12px var(--font-ui); pointer-events: none; }
.sk__r { font-size: 11.5px; fill: #17181b; }
.sk__asc { fill: #fdfbf5; }
.sk__dot { cursor: pointer; outline: none; }
.sk__dot circle { transition: r 250ms cubic-bezier(0.3, 1.8, 0.4, 1); }
.sk__dot:focus-visible circle { stroke: #fdfbf5; stroke-width: 5; }
table { width: 100%; border-collapse: collapse; background: #fdfbf5; border-radius: 18px; overflow: hidden; font-size: 12.5px; line-height: 1.3; text-align: left; }
caption { padding: 0 2px 6px; text-align: left; font-size: 14px; color: #55534d; }
th, td { padding: 6px 6px; border-bottom: 1px solid #ebe7dc; vertical-align: top; text-align: left; font-weight: 400; }
thead th, tbody th { font-weight: 500; }
small { color: #55534d; font-size: 11px; white-space: nowrap; }
.sk__do button { flex: 1; }
@media (max-height: 660px) { h2 { font-size: 19px; } th, td { padding: 4px 4px; } }
.sk__how { font-size: 13.5px; line-height: 1.55; color: #55534d; }
.sk__do { display: flex; flex-wrap: wrap; gap: 8px; }
.sk__do button { min-height: 44px; padding: 0 18px; border: 2px solid #17181b; border-radius: 999px; background: none; color: #17181b; font: 500 14.5px/1 var(--font-ui); cursor: pointer; }
</style>
