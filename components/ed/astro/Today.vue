<script setup lang="ts">
import { NAKSHATRAS, RASHIS, SIGNS, VARAS, against, dasha, daylight, offsetAt, panchanga, type Chart, type Span } from '~/utils/astro/engine'
import { DASHA_LINES, HOUSE_LINES, TARA_LINES, VERDICTS } from '~/utils/astro/words'
import type { Saved } from '~/utils/astro/saved'

const props = defineProps<{ saved: Saved; chart: Chart; now: Date }>()
const emit = defineEmits<{ wish: [string] }>()

/** The sky is worked out once a minute, the hand on the day's bar likewise. */
const minute = computed(() => new Date(Math.floor(props.now.getTime() / 6e4) * 6e4))
const p = computed(() => panchanga(minute.value))
const a = computed(() => against(props.chart, minute.value))
const d = computed(() => dasha(props.chart, minute.value))
const day = computed(() => daylight(minute.value, props.saved.here.lat, props.saved.here.lon, props.saved.here.zone))

const zone = computed(() => props.saved.here.zone)
const clock = (t: Date) => t.toLocaleTimeString('en-IN', { hour: 'numeric', minute: '2-digit', timeZone: zone.value })
const dayOf = (t: Date) => Math.floor((t.getTime() + offsetAt(t.getTime(), zone.value)) / 864e5)
/** "until 4:10 pm", with the day when it is not today. */
const ends = (t: Date) => `until ${clock(t)}${dayOf(t) === dayOf(minute.value) ? '' : `, ${t.toLocaleDateString('en-IN', { weekday: 'short', timeZone: zone.value })}`}`
const month = (t: Date) => t.toLocaleDateString('en-IN', { month: 'short', year: 'numeric', timeZone: zone.value })
const heading = computed(() => minute.value.toLocaleDateString('en-IN', { weekday: 'long', day: 'numeric', month: 'long', timeZone: zone.value }))

const checks = computed(() => [
  { key: 'Your star', sa: 'Tara bala', good: a.value.tara.good, big: TARA_LINES[a.value.tara.i]![0], line: TARA_LINES[a.value.tara.i]![1], why: `Moon in ${NAKSHATRAS[p.value.nakshatra.i]}, the ${a.value.tara.name} tara from your ${NAKSHATRAS[props.chart.nakshatra]}, ${ends(p.value.nakshatra.ends)}`, tone: 'yellow' },
  { key: 'Your Moon', sa: 'Chandra bala', good: a.value.chandra.good, big: a.value.chandra.good ? 'Mood backs you.' : 'Mood needs care.', line: HOUSE_LINES[a.value.chandra.house - 1]!, why: `Moon in ${RASHIS[p.value.moonRashi.i]} (${SIGNS[p.value.moonRashi.i]}), number ${a.value.chandra.house} from yours, ${ends(p.value.moonRashi.ends)}`, tone: 'blue' },
  { key: 'Lunar day', sa: 'Tithi', good: p.value.tithi.good, big: `${p.value.tithi.paksha} ${p.value.tithi.name}`, line: p.value.tithi.good ? 'An ordinary-to-good day for starting things.' : 'One of the days traditionally left for finishing, not starting.', why: ends(p.value.tithi.ends), tone: 'lilac' },
  { key: 'The blend', sa: 'Yoga', good: p.value.yoga.good, big: p.value.yoga.name, line: p.value.yoga.good ? 'Sun and Moon add up to a friendly yoga.' : 'One of the nine yogas the books call rough.', why: ends(p.value.yoga.ends), tone: 'orange' },
  { key: 'Half-day', sa: 'Karana', good: p.value.karana.good, big: p.value.karana.name, line: p.value.karana.good ? 'Nothing blocking the door.' : 'Vishti, also called Bhadra. Hold big beginnings until it passes.', why: ends(p.value.karana.ends), tone: 'sheet' }
])
const score = computed(() => checks.value.filter((c) => c.good).length)
/** Where an instant falls between sunrise and sunset, as a share of the bar. */
const at = (t: Date) => day.value ? Math.max(0, Math.min(100, ((t.getTime() - day.value.rise.getTime()) / (day.value.set.getTime() - day.value.rise.getTime())) * 100)) : 0
const span = (s: Span) => ({ left: `${at(s.from)}%`, width: `${at(s.to) - at(s.from)}%` })
const range = (s: Span) => `${clock(s.from)} to ${clock(s.to)}`
const inRahu = computed(() => !!day.value && minute.value >= day.value.rahu.from && minute.value < day.value.rahu.to)

const ticker = computed(() => [
  `Moon in ${NAKSHATRAS[p.value.nakshatra.i]} ${p.value.nakshatra.pada}`,
  `${p.value.tithi.paksha} ${p.value.tithi.name}`,
  ...a.value.planets.filter((g) => g.retro && g.id !== 'Rahu' && g.id !== 'Ketu').map((g) => `${g.id} retrograde`),
  `Sun in ${RASHIS[Math.floor(a.value.planets[0]!.lon / 30)]}`,
  `Saturn in ${RASHIS[Math.floor(a.value.planets[6]!.lon / 30)]}`
])
const share = computed(() => (minute.value.getTime() - d.value.minor.from.getTime()) / (d.value.minor.to.getTime() - d.value.minor.from.getTime()) * 100)

const todayKey = computed(() => String(dayOf(minute.value)))
const wish = computed(() => (props.saved.wish?.date === todayKey.value ? props.saved.wish.text : ''))
const draft = ref('')
function keep() { const t = draft.value.trim(); if (t) { emit('wish', `${todayKey.value}|${t}`); draft.value = '' } }
</script>

<template>
  <div class="td">
    <section class="hero">
      <p class="hero__day">{{ heading }} <span v-if="day">{{ VARAS[day.weekday] }}{{ day.weekday === day.vara ? '' : ' until sunrise' }}</span></p>
      <p class="hero__n" :aria-label="`${score} of 5 checks lean your way`"><b>{{ score }}</b><span>of 5</span></p>
      <p class="hero__dots" aria-hidden="true"><i v-for="(c, i) in checks" :key="c.key" :class="{ on: c.good }" :style="{ '--i': i }" /></p>
      <h2>{{ VERDICTS[score]![0] }}</h2>
      <p>{{ VERDICTS[score]![1] }}</p>
      <p v-if="chart.moonSure === false" class="hero__warn">The Moon changed star on your birthday, so without a birth time these are a best guess.</p>
    </section>

    <div class="tick" aria-label="In the sky now"><div><span v-for="(t, i) in [...ticker, ...ticker]" :key="i" :aria-hidden="i >= ticker.length || undefined">{{ t }}</span></div></div>

    <section class="wish">
      <h3>What do you wish to see today?</h3>
      <template v-if="wish">
        <p class="wish__text">{{ wish }}</p>
        <p class="wish__ok">Set. Now go and look for it.</p>
        <button type="button" class="wish__again" @click="emit('wish', '')">Change it</button>
      </template>
      <form v-else @submit.prevent="keep">
        <input v-model="draft" type="text" maxlength="90" aria-label="Your wish for today" placeholder="I want to see...">
        <button type="submit">Set it</button>
      </form>
    </section>

    <section v-if="day" class="arc">
      <h3>Your daylight in {{ saved.here.name }}</h3>
      <div class="arc__bar" aria-hidden="true">
        <i class="rahu" :style="span(day.rahu)" /><i class="good" :style="span(day.abhijit)" />
        <i v-if="now >= day.rise && now <= day.set" class="now" :style="{ left: `${at(minute)}%` }" />
      </div>
      <p class="arc__ends"><span>Sunrise {{ clock(day.rise) }}</span><span>Sunset {{ clock(day.set) }}</span></p>
      <dl>
        <div><dt><i class="rahu" />Rahu Kalam<b v-if="inRahu">now</b></dt><dd>{{ range(day.rahu) }}. Traditionally, don't begin anything new.</dd></div>
        <div><dt><i class="good" />Abhijit</dt><dd>{{ range(day.abhijit) }}. The midday window.<template v-if="day.vara === 3"> Usually skipped on a Wednesday.</template></dd></div>
        <div><dt><i />Yamaganda</dt><dd>{{ range(day.yama) }}</dd></div>
        <div><dt><i />Gulika</dt><dd>{{ range(day.gulika) }}</dd></div>
      </dl>
    </section>

    <h3 class="td__h">The five checks</h3>
    <section v-for="c in checks" :key="c.key" class="chk" :class="`is-${c.tone}`">
      <p class="chk__top"><span>{{ c.key }} <em>{{ c.sa }}</em></span><span class="chk__flag" :class="{ no: !c.good }">{{ c.good ? 'with you' : 'go easy' }}</span></p>
      <h4>{{ c.big }}</h4>
      <p>{{ c.line }}</p>
      <p class="chk__why">{{ c.why }}</p>
    </section>

    <section class="era">
      <h3>Your chapter</h3>
      <p class="era__big">{{ d.major.lord }} <span>/ {{ d.minor.lord }}</span></p>
      <p>Traditionally a stretch about {{ DASHA_LINES[d.major.lord] }}, with a side of {{ DASHA_LINES[d.minor.lord] }}.</p>
      <div class="era__bar" aria-hidden="true"><i :style="{ width: `${share}%` }" /></div>
      <p class="chk__why">{{ d.minor.lord }} part ends {{ month(d.minor.to) }}. {{ d.major.lord }} chapter runs {{ month(d.major.from) }} to {{ month(d.major.to) }}.</p>
    </section>

    <section class="slow">
      <h3>The slow movers</h3>
      <p><b>Saturn</b> is number {{ a.saturn.house }} from your Moon. {{ a.saturn.sadeSati ? 'That is Sade Sati: seven and a half years the tradition treats as a long exam. Exams can be passed.' : a.saturn.dhaiya ? 'That is a Dhaiya, a shorter testing stretch.' : a.saturn.good ? 'One of its helpful seats.' : 'No special alarm.' }}</p>
      <p><b>Jupiter</b> is number {{ a.jupiter.house }} from your Moon. {{ a.jupiter.good ? 'One of its helpful seats. Grow something.' : 'Quieter for Jupiter. Keep learning anyway.' }}</p>
    </section>
  </div>
</template>

<style scoped>
.td { display: grid; gap: 14px; min-width: 0; }
.td > * { min-width: 0; }
section { border-radius: 24px; padding: 22px; }
p, h2, h3, h4, dl, dd { margin: 0; }
h2, h4, .hero__n b, .era__big, .wish__text { font-family: var(--font-display); font-weight: 400; font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.03em; }
h3 { font: 500 14px/1.3 var(--font-ui); }
.td__h { margin-top: 10px; font-size: 16px; }

.hero { display: grid; justify-items: center; gap: 8px; text-align: center; background: #c8b8ff; overflow: hidden; }
.hero__day { font-weight: 500; }
.hero__day span { display: block; font-weight: 400; font-size: 14px; }
.hero__n { display: flex; align-items: baseline; gap: 8px; line-height: 0.8; margin: 8px 0 2px; }
.hero__n b { font-size: clamp(150px, 46vw, 220px); line-height: 0.82; animation: pop 700ms cubic-bezier(0.3, 1.6, 0.4, 1) both; }
.hero__n span { font: 500 20px/1 var(--font-ui); }
.hero__dots { display: flex; gap: 9px; }
.hero__dots i { width: 18px; height: 18px; border-radius: 50%; border: 2.5px solid #17181b; animation: pop 500ms calc(var(--i) * 90ms + 200ms) cubic-bezier(0.3, 1.6, 0.4, 1) both; }
.hero__dots i.on { background: #17181b; }
.hero h2 { font-size: clamp(36px, 10vw, 54px); line-height: 1; }
.hero p { line-height: 1.45; text-wrap: balance; }
.hero__warn { margin-top: 6px; font-size: 13.5px; }
@keyframes pop { from { transform: scale(0.3) rotate(-14deg); opacity: 0; } }

.tick { overflow: hidden; border-radius: 999px; background: #17181b; color: #f4eedf; padding: 11px 0; white-space: nowrap; }
.tick div { display: inline-flex; animation: run 30s linear infinite; }
.tick span { display: inline-flex; align-items: center; font: 500 15px/1.3 var(--font-ui); }
.tick span::after { content: ""; width: 9px; height: 9px; margin: 0 18px; background: #ffcf33; transform: rotate(45deg); }
@keyframes run { to { transform: translateX(-50%); } }

.wish { background: #17181b; color: #f4eedf; display: grid; gap: 12px; }
.wish h3 { font-size: 16px; }
.wish form { display: grid; grid-template-columns: minmax(0, 1fr) auto; gap: 8px; }
.wish input { min-height: 48px; min-width: 0; padding: 0 16px; border: 0; border-radius: 999px; background: #fdfbf5; color: #17181b; font: 400 16px/1 var(--font-ui); }
.wish button { min-height: 48px; padding: 0 20px; border: 0; border-radius: 999px; background: #ffcf33; color: #17181b; font: 500 15px/1 var(--font-ui); cursor: pointer; }
.wish__text { font-size: clamp(28px, 7.5vw, 40px); line-height: 1.08; overflow-wrap: anywhere; }
.wish__ok { font-size: 14px; color: #c9c4b8; }
.wish .wish__again { justify-self: start; min-height: 44px; padding: 0; background: none; color: #f4eedf; text-decoration: underline; text-underline-offset: 4px; }

.arc { background: #ffcf33; display: grid; gap: 12px; }
.arc__bar { position: relative; height: 34px; border-radius: 999px; background: #fdfbf5; }
.arc__bar i { position: absolute; top: 0; bottom: 0; }
.rahu { background: #ff4a1c; }
.good { background: #2257f5; }
.arc__bar .now { width: 4px; margin-left: -2px; top: -6px; bottom: -6px; border-radius: 4px; background: #17181b; }
.arc__ends { display: flex; justify-content: space-between; gap: 10px; font-size: 13.5px; }
dl { display: grid; gap: 10px; }
dt { display: flex; align-items: center; gap: 8px; font-weight: 500; }
dt i { width: 12px; height: 12px; border-radius: 50%; border: 1.5px solid #17181b; }
dt b { padding: 2px 9px; border-radius: 999px; background: #17181b; color: #fdfbf5; font: 500 12px/1.4 var(--font-ui); }
dd { padding-left: 20px; font-size: 14.5px; line-height: 1.45; }

.chk { display: grid; gap: 8px; line-height: 1.45; }
.chk.is-yellow { background: #ffcf33; }
.chk.is-blue { background: #2257f5; color: #fdfbf5; }
.chk.is-lilac { background: #c8b8ff; }
.chk.is-orange { background: #ff4a1c; }
.chk.is-sheet, .era, .slow { background: #fdfbf5; }
.chk__top { display: flex; justify-content: space-between; align-items: center; gap: 10px; font-weight: 500; font-size: 14px; }
.chk__top em { font-style: normal; font-weight: 400; margin-left: 6px; }
.chk__flag { flex: none; padding: 5px 12px; border-radius: 999px; background: #17181b; color: #fdfbf5; transform: rotate(3deg); }
.chk__flag.no { background: #fdfbf5; color: #17181b; border: 2px solid #17181b; transform: rotate(-3deg); }
.chk h4 { font-size: clamp(30px, 8vw, 42px); line-height: 1.02; }
.chk__why { font-size: 13px; }

.era, .slow { display: grid; gap: 10px; line-height: 1.5; }
.era__big { font-size: clamp(40px, 11vw, 62px); line-height: 1; }
.era__big span { color: #2257f5; }
.era__bar { height: 12px; border-radius: 999px; background: #ebe7dc; overflow: hidden; }
.era__bar i { display: block; height: 100%; background: #17181b; }
@media (prefers-reduced-motion: reduce) { .tick div, .hero__n b, .hero__dots i { animation: none; } .tick div { flex-wrap: wrap; justify-content: center; white-space: normal; } .tick span[aria-hidden] { display: none; } }
</style>
