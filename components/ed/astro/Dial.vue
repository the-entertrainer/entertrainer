<script setup lang="ts">
/**
 * The clock: one turn is a day, noon at the top. Daylight is blue and night is ink, the Sun goes
 * round the rim, the Moon in the middle has tonight's true shape, and the coiled snake marks Rahu's hours.
 * Without a day (the card, the first visit, polar skies) it draws a plain equinox.
 */
import { offsetAt, type Span } from '~/utils/astro/engine'
import { SNAKE_MARK_PATH } from '~/utils/brandMark'

const props = defineProps<{ now?: Date; zone?: string; rise?: Date; set?: Date; rahu?: Span; abhijit?: Span; elongation?: number; south?: boolean; label?: string }>()

const hour = (t: Date) => { const d = new Date(t.getTime() + offsetAt(t.getTime(), props.zone!)); return d.getUTCHours() + d.getUTCMinutes() / 60 }
const xy = (h: number, r: number) => { const a = ((h - 12) / 24) * 2 * Math.PI; return { x: +(200 + r * Math.sin(a)).toFixed(2), y: +(200 - r * Math.cos(a)).toFixed(2) } }
const arc = (from: number, to: number, r: number) => { const a = xy(from, r), b = xy(to, r); return `M${a.x} ${a.y}A${r} ${r} 0 ${(to - from + 24) % 24 > 12 ? 1 : 0} 1 ${b.x} ${b.y}` }

const up = computed(() => (props.rise ? hour(props.rise) : 6))
const down = computed(() => (props.set ? hour(props.set) : 18))
const sky = computed(() => `M200 200L${xy(up.value, 178).x} ${xy(up.value, 178).y}${arc(up.value, down.value, 178).replace(/^M[^A]+/, '')}Z`)
const sun = computed(() => xy(props.now && props.zone ? hour(props.now) : 10, 178))
const bands = computed(() => {
  const [a, b] = props.rahu ? [hour(props.rahu.from), hour(props.rahu.to)] : [13.5, 15]
  const [c, d] = props.abhijit ? [hour(props.abhijit.from), hour(props.abhijit.to)] : [11.6, 12.4]
  return { rahu: arc(a, b, 163), abhijit: arc(c, d, 163), coil: xy((a + b) / 2, 122) }
})

/** The lit part of the Moon: half its edge, and the curve where light stops. */
const lit = computed(() => {
  const e = props.elongation ?? 60
  const R = 62, rx = (R * Math.abs(Math.cos((e * Math.PI) / 180))).toFixed(2)
  const waxing = e < 180
  const thin = e < 90 || e > 270
  return `M200 ${200 - R}A${R} ${R} 0 0 ${waxing ? 1 : 0} 200 ${200 + R}A${rx} ${R} 0 0 ${waxing === thin ? 0 : 1} 200 ${200 - R}Z`
})
const STARS = [[112, 272], [150, 318], [204, 292], [262, 326], [296, 262], [238, 344], [96, 238], [318, 232]]
</script>

<template>
  <svg class="dial" viewBox="0 0 400 400" :role="label ? 'img' : undefined" :aria-label="label" :aria-hidden="label ? undefined : true">
    <circle cx="200" cy="200" r="178" fill="#17181B" />
    <path :d="sky" fill="#2257F5" />
    <path v-for="([x, y], i) in STARS" :key="i" :d="`M${x} ${y! - 6}l1.8 4.2 4.2 1.8-4.2 1.8-1.8 4.2-1.8-4.2-4.2-1.8 4.2-1.8Z`" fill="#FDFBF5" />
    <g stroke="#FDFBF5" stroke-width="2.5" stroke-linecap="round" opacity="0.55">
      <line v-for="h in 24" :key="h" :x1="xy(h, 168).x" :y1="xy(h, 168).y" :x2="xy(h, h % 6 ? 163 : 156).x" :y2="xy(h, h % 6 ? 163 : 156).y" />
    </g>
    <circle cx="200" cy="200" r="178" fill="none" stroke="#17181B" stroke-width="6" />

    <!-- The midday window in yellow, Rahu's hours in orange, marked by the site's own coiled snake. -->
    <path :d="bands.abhijit" fill="none" stroke="#FFCF33" stroke-width="20" />
    <path :d="bands.rahu" fill="none" stroke="#FF4A1C" stroke-width="20" />
    <g :transform="`translate(${bands.coil.x} ${bands.coil.y})`">
      <circle r="24" fill="#FF4A1C" stroke="#17181B" stroke-width="3" />
      <path :d="SNAKE_MARK_PATH" transform="scale(0.155) translate(-120 -120)" fill="#FDFBF5" fill-rule="evenodd" />
    </g>

    <circle cx="200" cy="200" r="70" fill="#C8B8FF" />
    <circle cx="200" cy="200" r="62" fill="#3A3650" />
    <path :d="lit" fill="#FDFBF5" :transform="south ? 'matrix(-1 0 0 1 400 0)' : undefined" />

    <g :transform="`translate(${sun.x} ${sun.y})`">
      <g class="dial__rays" stroke="#FFCF33" stroke-width="6" stroke-linecap="round"><path v-for="i in 8" :key="i" d="M0 -26V-32" :transform="`rotate(${i * 45})`" /></g>
      <circle r="19" fill="#FFCF33" stroke="#17181B" stroke-width="4" />
    </g>
  </svg>
</template>

<style scoped>
.dial { display: block; width: 100%; overflow: visible; }
.dial__rays { animation: rays 24s linear infinite; animation-play-state: var(--play, running); }
@keyframes rays { to { transform: rotate(360deg); } }
@media (prefers-reduced-motion: reduce) { .dial__rays { animation: none; } }
html[data-reduce-motion="on"] .dial__rays { animation: none; }
</style>
