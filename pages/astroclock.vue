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
const tab = ref<'today' | 'sky' | 'truth'>('today')
const TABS = [['today', 'Today'], ['sky', 'My sky'], ['truth', 'The truth']] as const
const now = ref(new Date())
const mine = computed(() => saved.value && chart(saved.value.birth))

const page = ref<HTMLElement | null>(null)
const top = () => page.value?.scrollTo({ top: 0 })
function show(t: typeof tab.value) { if (tab.value !== t) { playPress('toggle'); tab.value = t; editing.value = false; top() } }
function done(s: Saved) { saved.value = s; save(s); editing.value = false; tab.value = 'today'; now.value = new Date(); top() }
function wish(v: string) {
  if (!saved.value) return
  const [date, ...text] = v.split('|')
  saved.value = { ...saved.value, wish: v ? { date: date!, text: text.join('|') } : undefined }
  save(saved.value)
}
function erase() {
  if (!window.confirm('Erase your birth details from this device?')) return
  forget(); saved.value = null; tab.value = 'today'; top()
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
  <div ref="page" class="ep" @click.self="close">
    <article class="ep__sheet">
      <div class="ep__words">
        <h1>AstroClock</h1>
        <nav v-if="ready" aria-label="AstroClock">
          <button v-for="[id, label] in TABS" :key="id" type="button" :aria-pressed="tab === id" @click="show(id)">{{ label }}</button>
        </nav>
        <template v-if="ready">
          <EdAstroTruth v-if="tab === 'truth'" />
          <EdAstroSetup v-else-if="!saved || editing" :saved="saved" @done="done" />
          <EdAstroSky v-else-if="tab === 'sky'" :saved="saved" :chart="mine!" :now="now" @edit="editing = true; top()" @erase="erase" />
          <EdAstroToday v-else :saved="saved" :chart="mine!" :now="now" @wish="wish" />
        </template>
        <p v-else class="ep__wait">Reading the sky.</p>
        <p class="ep__credit">Sky maths by astronomy-engine. Places from GeoNames (CC BY 4.0).</p>
      </div>
      <div class="ep__art"><EdCardArt id="astroclock" /></div>
    </article>
    <a href="/" class="ep__close" aria-label="Close AstroClock and go back to the deck" @click.prevent="close"><EdSignalIcon name="close" /></a>
  </div>
</template>

<style scoped>
.ep { --sheet: min(100vw - 20px, 620px); position: fixed; inset: 0; overflow-y: auto; overflow-x: hidden; padding: max(10px, env(safe-area-inset-top, 0px)) 10px 30px; color: #17181b; touch-action: pan-y; }
.ep__sheet { position: relative; width: var(--sheet); min-height: calc(100svh - 40px); margin: 0 auto; border-radius: 26px; overflow: hidden; background: #f4f1e8; box-shadow: 0 30px 80px -40px #17181b66; }
.ep__art { position: absolute; inset: 0 0 auto; aspect-ratio: 8 / 5; opacity: 0; pointer-events: none; }
.ep__words { display: grid; grid-template-columns: minmax(0, 1fr); gap: 14px; padding: 18px 14px 34px; font: 400 16px/1.45 var(--font-ui); }
h1 { margin: 0; padding: 8px 56px 0 4px; font: 400 34px/1 var(--font-display); font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.03em; }
nav { display: flex; gap: 4px; padding: 4px; border-radius: 999px; background: #dcd7c9; }
nav button { flex: 1; min-height: 44px; border: 0; border-radius: 999px; background: none; color: #17181b; font: 500 15px/1 var(--font-ui); cursor: pointer; }
nav button[aria-pressed="true"] { background: #fdfbf5; }
.ep__wait { min-height: 50vh; margin: 0; padding: 20px 4px; }
.ep__credit { margin: 8px 0 0; font-size: 12.5px; color: #55534d; text-align: center; }
.ep__close { position: fixed; z-index: 2; top: calc(max(10px, env(safe-area-inset-top, 0px)) + 12px); right: calc(50vw - var(--sheet) / 2 + 12px); width: 48px; height: 48px; display: grid; place-items: center; border-radius: 50%; color: #fdfbf5; background: #17181b; }
.ep__close :deep(.ps-icon) { width: 16px; height: 16px; }
.ep :deep(:is(a, button, input, [tabindex]):focus-visible) { outline: 2.5px solid #17181b; outline-offset: 3px; }
</style>
