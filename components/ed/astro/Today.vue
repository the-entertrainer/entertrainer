<script setup lang="ts">
import { VARAS, type Chart } from '~/utils/astro/engine'
import { reading } from '~/utils/astro/reading'
import type { Saved } from '~/utils/astro/saved'

const props = defineProps<{ saved: Saved; chart: Chart; now: Date }>()
const emit = defineEmits<{ wish: [string] }>()

/** The sky is worked out once a minute. */
const minute = computed(() => new Date(Math.floor(props.now.getTime() / 6e4) * 6e4))
const r = computed(() => reading(props.chart, props.saved.here, minute.value))
const p = computed(() => r.value.p)
const day = computed(() => r.value.day)
const checks = computed(() => r.value.checks)
const clock = (t: Date) => r.value.clock(t)
const range = (s: { from: Date; to: Date }) => r.value.range(s)
const heading = computed(() => minute.value.toLocaleDateString('en-IN', { weekday: 'long', day: 'numeric', month: 'long', timeZone: props.saved.here.zone }))
const open = ref(-1)
/** The one thing about the hour you are in, or the next one. */
const hourLine = computed(() => {
  const d = day.value
  if (!d) return 'No sunrise where you are today, so there are no hours to give.'
  const t = minute.value
  if (t >= d.rahu.from && t < d.rahu.to) return `Avoid starting anything new until ${clock(d.rahu.to)} (Rahu Kalam).`
  if (t < d.rahu.from) return `Avoid starting anything new from ${range(d.rahu)} (Rahu Kalam).`
  return 'The hours to avoid (Rahu Kalam) are over for today.'
})
const picture = computed(() => (day.value ? `A day clock. Sunrise ${clock(day.value.rise)}, sunset ${clock(day.value.set)}, Rahu Kalam ${range(day.value.rahu)}.` : 'A day clock with the Moon.'))

const todayKey = computed(() => r.value.dayKey)
const wish = computed(() => (props.saved.wish?.date === todayKey.value ? props.saved.wish.text : ''))
const draft = ref('')
function keep() { const t = draft.value.trim(); if (t) { emit('wish', `${todayKey.value}|${t}`); draft.value = '' } }
</script>

<template>
  <div class="td">
    <p class="td__date">{{ heading }}<template v-if="day">, {{ VARAS[day.weekday] }}{{ day.weekday === day.vara ? '' : ' until sunrise' }}</template></p>
    <EdAstroDial :now="minute" :zone="saved.here.zone" :rise="day?.rise" :set="day?.set" :rahu="day?.rahu" :abhijit="day?.abhijit" :elongation="p.elongation" :south="saved.here.lat < 0" :label="picture" />
    <p class="td__hour"><i class="r" />{{ hourLine }}</p>
    <p v-if="day" class="td__hour"><i class="g" />Good time to begin, {{ range(day.abhijit) }}{{ day.vara === 3 ? ', usually skipped on Wednesday' : '' }}.</p>

    <h2>{{ r.headline }}</h2>
    <p class="td__lead">{{ r.summary }}</p>

    <article class="read">
      <section v-for="x in r.areas" :key="x.name">
        <h3>{{ x.name }}</h3>
        <p>{{ x.text }}</p>
      </section>
      <p class="read__note">Read from your Moon sign and birth star by Vedic tradition. It is a mirror, not a promise.</p>
    </article>

    <p class="td__sub">Why? {{ r.score }} of 5 old checks are in your favour. Tap one.</p>
    <div class="five">
      <button v-for="(c, i) in checks" :key="c.key" type="button" :class="{ good: c.good }" :aria-expanded="open === i" :aria-label="`${c.key}, ${c.good ? 'in your favour' : 'go easy'}`" @click="open = open === i ? -1 : i">
        <EdAstroEmblem :name="c.icon" />
        <span>{{ c.key }}</span>
      </button>
    </div>
    <section v-if="checks[open]" class="one" aria-live="polite">
      <h3>{{ checks[open]!.good ? 'In your favour' : 'Go easy' }}</h3>
      <p>{{ checks[open]!.line }}</p>
      <p class="one__why">{{ checks[open]!.when }}. {{ checks[open]!.sa }}.</p>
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
h2 { margin-top: 18px; font-size: clamp(38px, 11vw, 60px); line-height: 1; text-wrap: balance; }
.td__lead { line-height: 1.45; text-wrap: balance; }
.read { display: grid; width: 100%; padding: 6px 20px 16px; border-radius: 26px; background: #fdfbf5; text-align: left; }
.read section { display: grid; gap: 4px; padding: 16px 0; border-bottom: 1px solid #ebe7dc; }
.read h3 { font-size: 25px; }
.read section p { line-height: 1.55; text-wrap: pretty; }
.read__note { padding-top: 14px; font-size: 13px; color: #55534d; line-height: 1.45; }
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
