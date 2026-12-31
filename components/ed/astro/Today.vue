<script setup lang="ts">
/** Today, as three screens: the clock you can turn, the crew, and the reading. */
import { VARAS, type Chart, type Span } from '~/utils/astro/engine'
import { hangsAt } from './Mobile.vue'
import { reading } from '~/utils/astro/reading'
import type { Saved } from '~/utils/astro/saved'
import { playPress } from '~/utils/pressSound'

const props = defineProps<{ saved: Saved; chart: Chart; now: Date; view: 'clock' | 'crew' | 'read' }>()
const emit = defineEmits<{ wish: [string]; go: ['crew'] }>()

/** The sky is worked out once a minute. */
const minute = computed(() => new Date(Math.floor(props.now.getTime() / 6e4) * 6e4))
const r = computed(() => reading(props.chart, props.saved.here, minute.value))
const p = computed(() => r.value.p)
const day = computed(() => r.value.day)
const clock = (t: Date) => r.value.clock(t)
const range = (s: Span) => r.value.range(s)
const heading = computed(() => minute.value.toLocaleDateString('en-IN', { weekday: 'long', day: 'numeric', month: 'long', timeZone: props.saved.here.zone }))

/** The hour you have turned the clock to, or null for now. */
const turned = ref<number | null>(null)
const moon = ref(false)
const hourOf = (t: Date) => { const [h, m] = t.toLocaleTimeString('en-GB', { timeZone: props.saved.here.zone }).split(':').map(Number); return h! + m! / 60 }
const shown = computed(() => (turned.value === null ? minute.value : new Date(minute.value.getTime() + (turned.value - hourOf(minute.value)) * 36e5)))
function turn(h: number) { moon.value = false; turned.value = h }
function jump(s: Span | null) {
  playPress('toggle')
  moon.value = false
  turned.value = s ? hourOf(new Date((s.from.getTime() + s.to.getTime()) / 2)) : null
}
const inside = (s: Span) => shown.value >= s.from && shown.value < s.to

/** What the clock is pointing at, in words. */
const told = computed<{ title: string; text: string; fill: string; light?: boolean }>(() => {
  if (moon.value) {
    const lit = Math.round(((1 - Math.cos((p.value.elongation * Math.PI) / 180)) / 2) * 100)
    return { title: 'Tonight\'s Moon', text: `About ${lit}% lit and ${p.value.elongation < 180 ? 'growing' : 'shrinking'}, just as it looks in the sky.`, fill: '#C8B8FF' }
  }
  const d = day.value
  if (!d) return { title: clock(shown.value), text: 'No sunrise where you are today, so there are no hours to give.', fill: '#17181B', light: true }
  const at = turned.value === null ? 'Now' : clock(shown.value)
  if (inside(d.rahu)) return { title: `${at}: Rahu Kalam`, text: `${range(d.rahu)}. Tradition says avoid starting anything new.`, fill: '#FF4A1C' }
  if (inside(d.abhijit)) return { title: `${at}: midday window`, text: `${range(d.abhijit)}. A good time to begin${d.vara === 3 ? ', though usually skipped on Wednesday' : ''}.`, fill: '#FFCF33' }
  if (inside(d.yama)) return { title: `${at}: Yamaganda`, text: `${range(d.yama)}. Also usually avoided for new starts.`, fill: '#FF9A3D' }
  if (inside(d.gulika)) return { title: `${at}: Gulika`, text: `${range(d.gulika)}. Tradition says what begins now tends to repeat.`, fill: '#8FCBA8' }
  if (shown.value >= d.rise && shown.value < d.set) return { title: `${at}: open daylight`, text: `Sunrise ${clock(d.rise)}, sunset ${clock(d.set)}. Nothing special to mind.`, fill: '#2257F5', light: true }
  return { title: `${at}: night`, text: `Sunrise ${clock(d.rise)}, sunset ${clock(d.set)}. The hour rules are for daylight.`, fill: '#17181B', light: true }
})
const chips = computed(() => {
  const d = day.value
  return d ? [['Rahu', d.rahu, '#ff4a1c'], ['Midday', d.abhijit, '#ffcf33'], ['Yama', d.yama, '#ff9a3d'], ['Gulika', d.gulika, '#8fcba8']] as const : []
})

const AREA = ref('General')
const area = computed(() => r.value.areas.find((x) => x.name === AREA.value))
const FILLS: Record<string, string> = { General: '#FDFBF5', Love: '#F7A8C4', Career: '#FF9A3D', Money: '#FFCF33', Health: '#8FCBA8', Wish: '#C8B8FF' }
const topics = computed(() => [...r.value.areas.map((a) => a.name), 'Wish'].map((name) => ({ key: name, label: name, shape: name })))
const chosen = computed(() => topics.value.findIndex((t) => t.key === AREA.value))
const todayKey = computed(() => r.value.dayKey)
const wish = computed(() => (props.saved.wish?.date === todayKey.value ? props.saved.wish.text : ''))
const draft = ref('')
function keep() { const t = draft.value.trim(); if (t) { emit('wish', `${todayKey.value}|${t}`); draft.value = '' } }
function pick(name: string) { if (AREA.value !== name) { playPress('toggle'); AREA.value = name } }
const rahuSays = computed(() => {
  const d = day.value
  if (!d) return 'No sunrise where you are today, so I am off duty.'
  if (minute.value >= d.rahu.from && minute.value < d.rahu.to) return `That is right now, until ${clock(d.rahu.to)}.`
  if (minute.value < d.rahu.from) return `Today it is ${range(d.rahu)}.`
  return 'I am done for today.'
})
</script>

<template>
  <div class="td">
    <template v-if="view === 'clock'">
      <p class="td__date">{{ heading }}<template v-if="day">, {{ VARAS[day.weekday] }}{{ day.weekday === day.vara ? '' : ' until sunrise' }}</template></p>
      <button type="button" class="td__verdict" @click="emit('go', 'crew')"><b>{{ r.headline }}</b><span>Meet your crew</span></button>
      <div class="td__dial">
        <EdAstroDial live :now="shown" :zone="saved.here.zone" :rise="day?.rise" :set="day?.set" :rahu="day?.rahu" :abhijit="day?.abhijit" :elongation="p.elongation" :south="saved.here.lat < 0" label="A day clock. Drag round it to move through the day." @turn="turn" @moon="moon = !moon" />
      </div>
      <EdAstroSay class="td__told" :title="told.title" :fill="told.fill" :light="told.light">
        <p>{{ told.text }}</p>
      </EdAstroSay>
      <div class="td__chips">
        <button type="button" :aria-pressed="turned === null" @click="jump(null)">Now</button>
        <button v-for="[name, span, colour] in chips" :key="name" type="button" :style="{ '--c': colour }" :aria-pressed="turned !== null && inside(span)" @click="jump(span)">{{ name }}</button>
      </div>
    </template>

    <template v-else-if="view === 'crew'">
      <EdAstroCrew :headline="r.headline" :checks="r.checks" :score="r.score" :rahu="rahuSays" />
      <p v-if="chart.moonSure === false" class="td__note">The Moon changed star on your birthday, so without a birth time this is a best guess.</p>
    </template>

    <template v-else>
      <EdAstroMobile class="td__areas" :items="topics" :active="chosen" @pick="pick(topics[$event]!.key)" />
      <EdAstroSay class="td__say" :title="area ? area.name : 'Your wish'" :fill="FILLS[AREA]!" :at="hangsAt(chosen)">
        <template v-if="area">
          <p>{{ area.text }}</p>
          <p class="td__mirror">Read from your Moon sign and birth star by Vedic tradition. It is a mirror, not a promise.</p>
        </template>
        <template v-else-if="wish">
          <p class="wish__text">{{ wish }}</p>
          <button type="button" class="wish__again" @click="emit('wish', '')">Set. Now look for it. Change</button>
        </template>
        <form v-else class="wish" @submit.prevent="keep">
          <label for="wish">What do you wish to see today?</label>
          <div><input id="wish" v-model="draft" type="text" maxlength="90" enterkeyhint="done" placeholder="I want to see..."><button type="submit">Set it</button></div>
        </form>
      </EdAstroSay>
    </template>
  </div>
</template>

<style scoped>
.td { display: flex; flex-direction: column; gap: 12px; min-height: 100%; text-align: center; }
p { margin: 0; }
.wish__text, .td__verdict b { font-family: var(--font-display); font-weight: 400; font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.03em; }
.td__date { font-size: 14px; font-weight: 500; }
.td__verdict { display: flex; align-items: center; justify-content: space-between; gap: 12px; min-height: 44px; padding: 0 4px; border: 0; background: none; color: #17181b; text-align: left; cursor: pointer; }
.td__verdict b { font-size: clamp(32px, 6dvh, 46px); line-height: 1; }
.td__verdict span { flex: none; font: 500 14px/1.3 var(--font-ui); text-decoration: underline; text-underline-offset: 4px; }
.td__dial { position: relative; flex: 1 1 0; min-height: 150px; }
.td__dial .dial { position: absolute; inset: 0; height: 100%; }
.td__told { min-height: 112px; }
.td__chips { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 5px; }
.td__chips button { min-width: 0; min-height: 44px; padding: 0 2px; border: 2.5px solid #17181b; border-radius: 999px; background: var(--c, #fdfbf5); color: #17181b; font: 500 13px/1 var(--font-ui); cursor: pointer; }
.td__chips button[aria-pressed="true"] { background: #17181b; color: #fdfbf5; }
.td__note { font-size: 13px; color: #55534d; line-height: 1.45; }
.td__areas { flex: 1 1 0; }
.td__say { min-height: clamp(168px, 27dvh, 212px); font-size: clamp(16px, 2.3dvh, 18px); }
.td__mirror { font-size: 13px; line-height: 1.4; }
.wish, .wish div { display: grid; gap: 10px; }
.wish div { grid-template-columns: minmax(0, 1fr) auto; }
.wish input { min-height: 48px; min-width: 0; padding: 0 16px; border: 2.5px solid #17181b; border-radius: 999px; background: #fdfbf5; color: #17181b; font: 400 16px/1 var(--font-ui); }
.wish button { min-height: 48px; padding: 0 20px; border: 0; border-radius: 999px; background: #17181b; color: #fdfbf5; font: 500 15px/1 var(--font-ui); cursor: pointer; }
.wish__text { font-size: clamp(24px, 6.4vw, 32px); line-height: 1.08; overflow-wrap: anywhere; }
.wish__again { min-height: 44px; padding: 0; border: 0; background: none; color: #17181b; font: 400 15px/1 var(--font-ui); text-align: left; text-decoration: underline; text-underline-offset: 4px; cursor: pointer; }
@media (max-height: 660px) {
  .td { gap: 7px; }
  .td__date { font-size: 12.5px; text-align: left; padding-left: 4px; }
  .td__verdict b { font-size: 28px; }
  .td__told { min-height: 86px; }
  .td__say { min-height: 160px; font-size: 14.5px; }
  .td__mirror { font-size: 12px; }
}
@media (max-width: 340px) { .td__chips button { font-size: 11.5px; } }
</style>
