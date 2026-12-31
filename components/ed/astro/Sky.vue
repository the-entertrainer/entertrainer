<script setup lang="ts">
/** Your birth sky as a wheel: Mesha at the top, every planet where it really was. */
import { GRAHAS, NAKSHATRAS, RASHIS, against, dasha, nakshatraOf, padaOf, rashiOf, type Chart, type Graha } from '~/utils/astro/engine'
import { COLORS, DASHA_LINES, SHORT } from '~/utils/astro/words'
import { GRAHA_SAYS } from '~/utils/astro/cast'
import type { Saved } from '~/utils/astro/saved'

const props = defineProps<{ saved: Saved; chart: Chart; now: Date }>()
const d = computed(() => dasha(props.chart, props.now))
const a = computed(() => against(props.chart, props.now))
const month = (t: Date) => t.toLocaleDateString('en-IN', { month: 'short', year: 'numeric' })
defineEmits<{ edit: []; erase: [] }>()
const picked = ref<Graha>('Moon')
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
    <h2>Moon in {{ RASHIS[chart.rashi] }}, born under {{ NAKSHATRAS[chart.nakshatra] }}<template v-if="chart.lagna !== null">, {{ RASHIS[rashiOf(chart.lagna)] }} rising</template>.</h2>
    <svg viewBox="0 0 400 400" role="group" aria-label="Your birth chart wheel">
      <circle cx="200" cy="200" r="196" fill="#17181B" />
      <g v-for="(r, i) in RASHIS" :key="r">
        <path :d="wedge(i)" :fill="fills[i % 3]" stroke="#17181B" stroke-width="3" />
        <text v-bind="xy(i * 30 + 15, 171)" text-anchor="middle" dominant-baseline="central" :transform="`rotate(${i * 30 + 15 > 90 && i * 30 + 15 < 270 ? i * 30 + 195 : i * 30 + 15} ${xy(i * 30 + 15, 171).x} ${xy(i * 30 + 15, 171).y})`" class="sk__r">{{ r }}</text>
      </g>
      <g v-if="chart.lagna !== null">
        <path :d="`M200 200L${xy(chart.lagna, 152).x} ${xy(chart.lagna, 152).y}`" stroke="#FDFBF5" stroke-width="2.5" stroke-dasharray="2 6" stroke-linecap="round" />
        <text v-bind="xy(chart.lagna, 40)" text-anchor="middle" dominant-baseline="central" class="sk__asc">Asc</text>
      </g>
      <g v-for="g in dots" :key="g.id" class="sk__dot" role="button" tabindex="0" :aria-label="g.id" :aria-pressed="picked === g.id" @click="picked = g.id" @keydown.enter.prevent="picked = g.id" @keydown.space.prevent="picked = g.id">
        <circle :cx="g.x" :cy="g.y" r="16" :fill="COLORS[g.id]" :stroke="picked === g.id ? '#FDFBF5' : '#17181B'" :stroke-width="picked === g.id ? 4 : 2" />
        <text :x="g.x" :y="g.y" text-anchor="middle" dominant-baseline="central" :fill="['Saturn', 'Mars', 'Rahu'].includes(g.id) ? '#FDFBF5' : '#17181B'">{{ SHORT[g.id] }}</text>
      </g>
    </svg>

    <EdAstroStage kind="planet" :planet="one.id" :name="one.id" :say="`${GRAHA_SAYS[one.id]} ${here}`">
      <p class="sk__tap">Tap another planet on the wheel.</p>
    </EdAstroStage>

    <section class="sk__era">
      <p class="sk__big">{{ d.major.lord }} <span>/ {{ d.minor.lord }}</span></p>
      <p>Your life chapter right now. In these years {{ DASHA_LINES[d.major.lord] }}. Until {{ month(d.minor.to) }}, {{ DASHA_LINES[d.minor.lord] }}.</p>
      <p><b>Saturn:</b> {{ a.saturn.sadeSati ? 'You are in Sade Sati. Life may ask more patience of you for a few years. Steady effort carries you through.' : a.saturn.dhaiya ? 'This is a testing stretch. Go slow and finish what you start.' : a.saturn.good ? 'It is well placed for you. Hard work can pay off now.' : 'Nothing special to worry about right now.' }}</p>
      <p><b>Jupiter:</b> {{ a.jupiter.good ? 'It is well placed for you. A good period to learn and grow.' : 'Growth may feel slower for a while. Keep learning anyway.' }}</p>
    </section>

    <details>
    <summary>Every planet, to the minute</summary>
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
    </details>
    <p class="sk__how">Sidereal zodiac, Lahiri ayanamsha, whole-sign houses, mean Rahu. Positions agree with Swiss Ephemeris to within half an arc minute in our tests (1940 to 2040). A birth time that is a few minutes off can still change your rising sign.</p>
    <div class="sk__do">
      <button type="button" @click="$emit('edit')">Change my details</button>
      <button type="button" @click="$emit('erase')">Erase from this device</button>
    </div>
  </div>
</template>

<style scoped>
.sk { display: grid; gap: 14px; min-width: 0; }
p { margin: 0; }
h2 { margin: 6px 0; font: 400 clamp(32px, 8.6vw, 46px)/1.02 var(--font-display); font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.03em; text-align: center; text-wrap: balance; }
.sk__era { display: grid; gap: 10px; padding: 20px; border-radius: 24px; background: #ffcf33; line-height: 1.5; }
.sk__big { font: 400 clamp(36px, 10vw, 54px)/1 var(--font-display); letter-spacing: -0.03em; }
summary { min-height: 44px; display: flex; align-items: center; justify-content: center; cursor: pointer; font-weight: 500; font-size: 14.5px; text-decoration: underline; text-underline-offset: 4px; }
svg { width: 100%; max-width: 480px; justify-self: center; display: block; }
svg text { font: 500 12px var(--font-ui); pointer-events: none; }
.sk__r { font-size: 11.5px; fill: #17181b; }
.sk__asc { fill: #fdfbf5; }
.sk__dot { cursor: pointer; outline: none; }
.sk__dot:focus-visible circle { stroke: #fdfbf5; stroke-width: 5; }
.sk__tap { font-size: 13px; color: #55534d; }
table { width: 100%; border-collapse: collapse; background: #fdfbf5; border-radius: 18px; overflow: hidden; font-size: 13.5px; text-align: left; }
caption { padding: 4px 2px 10px; text-align: left; font-size: 14px; color: #55534d; }
th, td { padding: 10px 8px; border-bottom: 1px solid #ebe7dc; vertical-align: top; text-align: left; font-weight: 400; }
thead th, tbody th { font-weight: 500; }
small { color: #55534d; font-size: 12px; white-space: nowrap; }
.sk__how { font-size: 13.5px; line-height: 1.55; color: #55534d; }
.sk__do { display: flex; flex-wrap: wrap; gap: 8px; }
.sk__do button { min-height: 44px; padding: 0 18px; border: 2px solid #17181b; border-radius: 999px; background: none; color: #17181b; font: 500 14.5px/1 var(--font-ui); cursor: pointer; }
</style>
