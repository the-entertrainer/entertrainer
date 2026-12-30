<script setup lang="ts">
import { NAKSHATRAS, RASHIS, SIGNS, VARAS, against, daylight, offsetAt, panchanga, type Chart, type Span } from '~/utils/astro/engine'
import { HOUSE_LINES, TARA_LINES, VERDICTS } from '~/utils/astro/words'
import type { Saved } from '~/utils/astro/saved'

const props = defineProps<{ saved: Saved; chart: Chart; now: Date }>()
const emit = defineEmits<{ wish: [string] }>()

/** The sky is worked out once a minute, the hand on the day's bar likewise. */
const minute = computed(() => new Date(Math.floor(props.now.getTime() / 6e4) * 6e4))
const p = computed(() => panchanga(minute.value))
const a = computed(() => against(props.chart, minute.value))
const day = computed(() => daylight(minute.value, props.saved.here.lat, props.saved.here.lon, props.saved.here.zone))

const zone = computed(() => props.saved.here.zone)
const clock = (t: Date) => t.toLocaleTimeString('en-IN', { hour: 'numeric', minute: '2-digit', timeZone: zone.value })
const dayOf = (t: Date) => Math.floor((t.getTime() + offsetAt(t.getTime(), zone.value)) / 864e5)
/** "until 4:10 pm", with the day when it is not today. */
const ends = (t: Date) => `until ${clock(t)}${dayOf(t) === dayOf(minute.value) ? '' : `, ${t.toLocaleDateString('en-IN', { weekday: 'short', timeZone: zone.value })}`}`
const heading = computed(() => minute.value.toLocaleDateString('en-IN', { weekday: 'long', day: 'numeric', month: 'long', timeZone: zone.value }))

const checks = computed(() => [
  { icon: 'star' as const, key: 'Your star', sa: 'Tara bala', good: a.value.tara.good, big: TARA_LINES[a.value.tara.i]![0], line: TARA_LINES[a.value.tara.i]![1], why: `Moon in ${NAKSHATRAS[p.value.nakshatra.i]}, the ${a.value.tara.name} tara from your ${NAKSHATRAS[props.chart.nakshatra]}, ${ends(p.value.nakshatra.ends)}` },
  { icon: 'moon' as const, key: 'Your Moon', sa: 'Chandra bala', good: a.value.chandra.good, big: a.value.chandra.good ? 'Mood backs you.' : 'Mood needs care.', line: HOUSE_LINES[a.value.chandra.house - 1]!, why: `Moon in ${RASHIS[p.value.moonRashi.i]} (${SIGNS[p.value.moonRashi.i]}), number ${a.value.chandra.house} from yours, ${ends(p.value.moonRashi.ends)}` },
  { icon: 'day' as const, key: 'Lunar day', sa: 'Tithi', good: p.value.tithi.good, big: `${p.value.tithi.paksha} ${p.value.tithi.name}`, line: p.value.tithi.good ? 'An ordinary-to-good day for starting things.' : 'One of the days traditionally left for finishing, not starting.', why: ends(p.value.tithi.ends) },
  { icon: 'blend' as const, key: 'The blend', sa: 'Yoga', good: p.value.yoga.good, big: p.value.yoga.name, line: p.value.yoga.good ? 'Sun and Moon add up to a friendly yoga.' : 'One of the nine yogas the books call rough.', why: ends(p.value.yoga.ends) },
  { icon: 'half' as const, key: 'Half-day', sa: 'Karana', good: p.value.karana.good, big: p.value.karana.name, line: p.value.karana.good ? 'Nothing blocking the door.' : 'Vishti, also called Bhadra. Hold big beginnings until it passes.', why: ends(p.value.karana.ends) }
])
const score = computed(() => checks.value.filter((c) => c.good).length)
const open = ref(-1)
const range = (s: Span) => `${clock(s.from)} to ${clock(s.to)}`
/** The one thing about the hour you are in, or the next one. */
const hourLine = computed(() => {
  const d = day.value
  if (!d) return 'No sunrise where you are today, so there are no hours to give.'
  const t = minute.value
  if (t >= d.rahu.from && t < d.rahu.to) return `Rahu Kalam until ${clock(d.rahu.to)}. Hold new beginnings.`
  if (t < d.rahu.from) return `Rahu Kalam ${range(d.rahu)}.`
  return `Rahu Kalam is done for today.`
})
const picture = computed(() => (day.value ? `A day clock. Sunrise ${clock(day.value.rise)}, sunset ${clock(day.value.set)}, Rahu Kalam ${range(day.value.rahu)}.` : 'A day clock with the Moon.'))

const todayKey = computed(() => String(dayOf(minute.value)))
const wish = computed(() => (props.saved.wish?.date === todayKey.value ? props.saved.wish.text : ''))
const draft = ref('')
function keep() { const t = draft.value.trim(); if (t) { emit('wish', `${todayKey.value}|${t}`); draft.value = '' } }
</script>

<template>
  <div class="td">
    <p class="td__date">{{ heading }}<template v-if="day">, {{ VARAS[day.weekday] }}{{ day.weekday === day.vara ? '' : ' until sunrise' }}</template></p>
    <EdAstroDial :now="minute" :zone="saved.here.zone" :rise="day?.rise" :set="day?.set" :rahu="day?.rahu" :abhijit="day?.abhijit" :elongation="p.elongation" :south="saved.here.lat < 0" :label="picture" />
    <p class="td__hour"><i class="r" />{{ hourLine }}</p>
    <p v-if="day" class="td__hour"><i class="g" />Midday window {{ range(day.abhijit) }}{{ day.vara === 3 ? ', usually skipped on Wednesday' : '' }}.</p>

    <h2>{{ VERDICTS[score]![0] }}</h2>
    <p class="td__sub">{{ score }} of 5 old checks lean your way. Tap one.</p>
    <div class="five">
      <button v-for="(c, i) in checks" :key="c.key" type="button" :class="{ good: c.good }" :aria-expanded="open === i" :aria-label="`${c.key}, ${c.good ? 'with you' : 'go easy'}`" @click="open = open === i ? -1 : i">
        <EdAstroEmblem :name="c.icon" />
        <span>{{ c.key }}</span>
      </button>
    </div>
    <section v-if="checks[open]" class="one" aria-live="polite">
      <h3>{{ checks[open]!.big }}</h3>
      <p>{{ checks[open]!.line }}</p>
      <p class="one__why">{{ checks[open]!.sa }}. {{ checks[open]!.why }}</p>
    </section>
    <p v-if="chart.moonSure === false" class="td__sub">The Moon changed star on your birthday, so without a birth time this is a best guess.</p>

    <section class="wish">
      <template v-if="wish">
        <p class="wish__text">{{ wish }}</p>
        <button type="button" class="wish__again" @click="emit('wish', '')">Set. Now look for it. Change</button>
      </template>
      <form v-else @submit.prevent="keep">
        <label for="wish">What do you wish to see today?</label>
        <input id="wish" v-model="draft" type="text" maxlength="90" enterkeyhint="done" placeholder="I want to see...">
        <button type="submit">Set it</button>
      </form>
    </section>

    <details v-if="day">
      <summary>All of today's hours in {{ saved.here.name }}</summary>
      <dl>
        <div><dt>Sunrise to sunset</dt><dd>{{ clock(day.rise) }} to {{ clock(day.set) }}</dd></div>
        <div><dt><i class="r" />Rahu Kalam</dt><dd>{{ range(day.rahu) }}</dd></div>
        <div><dt><i class="g" />Abhijit</dt><dd>{{ range(day.abhijit) }}<template v-if="day.vara === 3">, usually skipped on Wednesday</template></dd></div>
        <div><dt>Yamaganda</dt><dd>{{ range(day.yama) }}</dd></div>
        <div><dt>Gulika</dt><dd>{{ range(day.gulika) }}</dd></div>
      </dl>
    </details>
  </div>
</template>

<style scoped>
.td { display: grid; grid-template-columns: minmax(0, 1fr); gap: 14px; justify-items: center; text-align: center; }
p, h2, h3, dl, dd { margin: 0; }
h2, h3, .wish__text { font-family: var(--font-display); font-weight: 400; font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.03em; }
.td__date { font-weight: 500; }
.td .dial { max-width: 420px; margin: 14px 0; padding: 0 14px; }
.td__hour { font-size: 14.5px; line-height: 1.45; }
.td__hour + .td__hour { margin-top: -10px; }
.td__hour i { display: inline-block; width: 11px; height: 11px; margin-right: 8px; border-radius: 50%; }
h2 { margin-top: 18px; font-size: clamp(52px, 15vw, 84px); line-height: 0.95; }
.td__sub { font-size: 14.5px; color: #55534d; }
.five { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 6px; width: 100%; }
.five button { display: grid; justify-items: center; gap: 8px; min-width: 0; padding: 14px 2px 10px; border: 2px solid #17181b; border-radius: 999px; background: none; color: #17181b; font: 500 11.5px/1.2 var(--font-ui); cursor: pointer; transition: transform 300ms cubic-bezier(0.3, 1.6, 0.4, 1); }
.five button.good { background: #ffcf33; border-color: #ffcf33; }
.five button[aria-expanded="true"] { background: #17181b; border-color: #17181b; color: #fdfbf5; transform: translateY(-5px); }
.five svg { width: 30px; height: 30px; }
.one { display: grid; gap: 8px; width: 100%; padding: 18px; border-radius: 24px; background: #fdfbf5; line-height: 1.45; }
h3 { font-size: 30px; line-height: 1.05; }
.one__why { font-size: 13px; color: #55534d; }
.wish { width: 100%; margin-top: 14px; padding: 26px 18px; border-radius: 28px; background: #c8b8ff; }
.wish form { display: grid; gap: 10px; }
.wish label { font: 400 26px/1.1 var(--font-display); letter-spacing: -0.02em; }
.wish input { min-height: 50px; min-width: 0; padding: 0 18px; border: 0; border-radius: 999px; background: #fdfbf5; color: #17181b; text-align: center; font: 400 16px/1 var(--font-ui); }
.wish button { min-height: 48px; border: 0; border-radius: 999px; background: #17181b; color: #fdfbf5; font: 500 15px/1 var(--font-ui); cursor: pointer; }
.wish__text { font-size: clamp(30px, 8vw, 44px); line-height: 1.08; overflow-wrap: anywhere; }
.wish .wish__again { min-height: 44px; margin-top: 8px; padding: 0; background: none; color: #17181b; font-weight: 400; text-decoration: underline; text-underline-offset: 4px; }
details { width: 100%; text-align: left; }
summary { min-height: 44px; display: flex; align-items: center; justify-content: center; cursor: pointer; font-weight: 500; font-size: 14.5px; text-decoration: underline; text-underline-offset: 4px; }
dl { display: grid; font-size: 14.5px; }
dl div { display: flex; justify-content: space-between; gap: 12px; padding: 10px 4px; border-bottom: 1px solid #dcd7c9; }
dt { display: flex; align-items: center; gap: 8px; font-weight: 500; }
dd { text-align: right; }
dt i { width: 11px; height: 11px; border-radius: 50%; }
.td .r, dt .r { background: #ff4a1c; } .td .g, dt .g { background: #ffcf33; }
</style>
