<script setup lang="ts">
/**
 * AstroClock. It grows out of its card like a film does, asks when and where you
 * were born the first time, and opens on your day after that.
 */
import { chart } from '~/utils/astro/engine'
import { forget, load, save, type Saved } from '~/utils/astro/saved'
import { playPress } from '~/utils/pressSound'

const router = useRouter()
const ready = ref(false)
const saved = ref<Saved | null>(null)
const editing = ref(false)
type Tab = 'clock' | 'crew' | 'read' | 'sky' | 'truth'
const tab = ref<Tab>('clock')
const TABS = [['clock', 'Clock'], ['crew', 'Crew'], ['read', 'Reading'], ['sky', 'My sky'], ['truth', 'Truth']] as const
const now = ref(new Date())
const mine = computed(() => saved.value && chart(saved.value.birth))

const screen = ref<HTMLElement | null>(null)
const top = () => screen.value?.scrollTo({ top: 0 })
function show(t: Tab) { if (tab.value !== t) { playPress('toggle'); tab.value = t; editing.value = false; top() } }
/** A sideways swipe moves to the next screen, unless it began on something you drag. */
let from: { x: number; y: number } | null = null
function grab(e: TouchEvent) {
  const t = e.touches[0]!
  from = !saved.value || editing.value || (e.target as Element).closest('[data-noswipe], input') ? null : { x: t.clientX, y: t.clientY }
}
function drop(e: TouchEvent) {
  if (!from) return
  const dx = e.changedTouches[0]!.clientX - from.x, dy = e.changedTouches[0]!.clientY - from.y
  from = null
  if (Math.abs(dx) < 70 || Math.abs(dx) < Math.abs(dy) * 1.5) return
  const next = TABS[TABS.findIndex(([id]) => id === tab.value) + (dx < 0 ? 1 : -1)]
  if (next) show(next[0])
}
function done(s: Saved) { saved.value = s; save(s); editing.value = false; tab.value = 'clock'; now.value = new Date(); top() }
function wish(v: string) {
  if (!saved.value) return
  const [date, ...text] = v.split('|')
  saved.value = { ...saved.value, wish: v ? { date: date!, text: text.join('|') } : undefined }
  save(saved.value)
}
function erase() {
  if (!window.confirm('Erase your birth details from this device?')) return
  forget(); saved.value = null; tab.value = 'clock'; top()
}
function close() { playPress('page'); top(); void router.push('/') }
function onKey(e: KeyboardEvent) { if (e.key === 'Escape') { e.preventDefault(); close() } }
let timer: ReturnType<typeof setInterval> | undefined
const wake = () => { now.value = new Date() }
onMounted(() => {
  saved.value = load()
  ready.value = true
  timer = setInterval(wake, 20000)
  document.addEventListener('visibilitychange', wake)
  window.addEventListener('keydown', onKey)
})
onBeforeUnmount(() => {
  clearInterval(timer)
  document.removeEventListener('visibilitychange', wake)
  window.removeEventListener('keydown', onKey)
})
</script>

<template>
  <div class="ep" @click.self="close">
    <article class="ep__sheet">
      <div class="ep__words">
        <header>
          <h1>AstroClock</h1>
          <button v-if="ready && (!saved || editing)" type="button" class="ep__why" @click="tab = tab === 'truth' ? 'clock' : 'truth'">{{ tab === 'truth' ? 'Back' : 'The truth' }}</button>
        </header>
        <div ref="screen" class="ep__screen" @touchstart.passive="grab" @touchend.passive="drop">
          <template v-if="ready">
            <EdAstroTruth v-if="tab === 'truth'" />
            <EdAstroSetup v-else-if="!saved || editing" :saved="saved" @done="done" />
            <EdAstroSky v-else-if="tab === 'sky'" :saved="saved" :chart="mine!" :now="now" @edit="editing = true; top()" @erase="erase" />
            <EdAstroToday v-else :key="tab" :saved="saved" :chart="mine!" :now="now" :view="tab" @wish="wish" @go="show" />
          </template>
          <p v-else class="ep__wait">Reading the sky.</p>
        </div>
        <nav v-if="ready && saved && !editing" aria-label="AstroClock" :style="{ '--i': TABS.findIndex(([id]) => id === tab) }">
          <button v-for="[id, label] in TABS" :key="id" type="button" :aria-pressed="tab === id" @click="show(id)">{{ label }}</button>
        </nav>
      </div>
      <div class="ep__art"><EdCardArt id="astroclock" /></div>
    </article>
    <a href="/" class="ep__close" aria-label="Close AstroClock and go back to the deck" @click.prevent="close"><EdSignalIcon name="close" /></a>
  </div>
</template>

<style scoped>
.ep { --sheet: min(100vw - 16px, 520px); --tall: min(100dvh - 16px - env(safe-area-inset-top, 0px) - env(safe-area-inset-bottom, 0px), 920px); position: fixed; inset: 0; display: grid; align-content: center; overflow: hidden; padding: env(safe-area-inset-top, 0px) 8px env(safe-area-inset-bottom, 0px); color: #17181b; }
.ep__sheet { position: relative; width: var(--sheet); height: var(--tall); margin: 0 auto; border-radius: 26px; overflow: hidden; background: #f4f1e8; box-shadow: 0 30px 80px -40px #17181b66; }
.ep__art { position: absolute; inset: 0 0 auto; aspect-ratio: 8 / 5; opacity: 0; pointer-events: none; }
.ep__words { display: flex; flex-direction: column; height: 100%; font: 400 16px/1.45 var(--font-ui); }
header { display: flex; flex: none; align-items: center; gap: 10px; padding: 14px 70px 8px 18px; min-height: 68px; }
h1 { flex: 1; margin: 0; font: 400 28px/1 var(--font-display); font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.03em; }
.ep__why { min-height: 44px; padding: 0; border: 0; background: none; color: #17181b; font: 500 14px/1 var(--font-ui); text-decoration: underline; text-underline-offset: 4px; cursor: pointer; }
/* One screen at a time. It only scrolls if a very small phone or an open keyboard leaves no room. */
.ep__screen { flex: 1; min-height: 0; overflow-y: auto; overflow-x: hidden; overscroll-behavior: contain; padding: 4px 14px 12px; }
.ep__screen > * { animation: arrive 0.4s cubic-bezier(0.2, 0.9, 0.3, 1); }
@keyframes arrive { from { opacity: 0; transform: translateY(8px); } }
nav { position: relative; display: flex; flex: none; padding: 6px; border-top: 1px solid #dcd7c9; background: #fdfbf5; }
nav::before { content: ''; position: absolute; top: 6px; bottom: 6px; left: 6px; width: calc((100% - 12px) / 5); border-radius: 999px; background: #17181b; transform: translateX(calc(var(--i) * 100%)); transition: transform 420ms cubic-bezier(0.3, 1.25, 0.4, 1); }
nav button { position: relative; flex: 1; min-width: 0; min-height: 48px; border: 0; border-radius: 999px; background: none; color: #17181b; font: 500 12.5px/1 var(--font-ui); cursor: pointer; }
nav button { transition: color 200ms; }
nav button[aria-pressed="true"] { color: #fdfbf5; }
@media (prefers-reduced-motion: reduce) { .ep__screen > * { animation: none; } nav::before { transition: none; } }
.ep__wait { margin: 0; padding: 20px 4px; }
.ep__close { position: fixed; z-index: 2; top: calc(50% - var(--tall) / 2 + 10px); right: calc(50vw - var(--sheet) / 2 + 12px); width: 48px; height: 48px; display: grid; place-items: center; border-radius: 50%; color: #fdfbf5; background: #17181b; }
.ep__close :deep(.ps-icon) { width: 16px; height: 16px; }
.ep :deep(:is(a, button, input, [tabindex]):focus-visible) { outline: 2.5px solid #17181b; outline-offset: 3px; }
@media (max-height: 660px) {
  header { min-height: 58px; padding-top: 8px; }
  h1 { font-size: 24px; }
  .ep__screen { padding-bottom: 8px; }
}
</style>
