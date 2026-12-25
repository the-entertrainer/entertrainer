<script setup lang="ts">
import { useThemeStore } from '~/stores/theme'

const props = defineProps<{ error: { statusCode?: number; statusMessage?: string; message?: string } }>()

onMounted(() => useThemeStore().init())

const isNotFound = computed(() => props.error?.statusCode === 404)
const code = computed(() => String(props.error?.statusCode ?? 500))
const title = computed(() => isNotFound.value ? 'Nothing here' : 'Something went wrong')
const deck = computed(() => isNotFound.value
  ? 'That page does not exist. Try one of the sections below, or head back home.'
  : 'That did not load right. Head back home or try another page.'
)
const indexOpen = useState('dp-index-open', () => false)

const LINKS = [
  { label: 'Elevate: Mind Glitch shorts', href: '/elevate' },
  { label: 'Empower: AI skills', href: '/empower' },
  { label: 'Engage: One-minute games', href: '/engage' }
]

useHead({ title: () => (isNotFound.value ? 'Page not found · Entertrainer' : 'Error · Entertrainer') })
</script>

<template>
  <div id="app-root">
    <EdMasthead />
    <main id="main" tabindex="-1">
      <div class="err__art" aria-hidden="true">
        <span class="err__sun" />
        <span class="err__code">{{ code }}</span>
        <span class="err__horizon" />
      </div>

      <section class="err__body">
        <p class="br-meta err__eyebrow">Error {{ code }}</p>
        <h1 class="br-display err__title">{{ title }}</h1>
        <p class="err__deck">{{ deck }}</p>

        <ul class="err__list">
          <li v-for="it in LINKS" :key="it.href">
            <NuxtLink :to="it.href" class="err__row">
              <span class="err__t">{{ it.label }}</span>
              <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2"
                   stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 17 17 7M9 7h8v8" /></svg>
            </NuxtLink>
          </li>
        </ul>

        <div class="err__actions">
          <NuxtLink to="/" class="fx-btn err__home">Back home</NuxtLink>
          <button type="button" class="fx-btn fx-btn--ghost err__search" @click="indexOpen = true">
            <EdSignalIcon name="search" /> Search
          </button>
        </div>
      </section>
    </main>
    <EdFooter />
    <EdIndexPalette />
    <div class="u-grain" aria-hidden="true" />
  </div>
</template>

<style scoped>
#app-root { min-height: 100dvh; background: var(--paper); display: flex; flex-direction: column; }
#main { flex: 1; }

.err__art { position: relative; display: grid; place-items: end center; height: clamp(150px, 24vw, 280px); margin: clamp(20px, 4vw, 48px) auto 0; max-width: var(--shell-max); overflow: hidden; }
.err__code { position: relative; z-index: 1; font: 400 clamp(112px, 20vw, 260px)/.8 var(--font-display); font-variation-settings: "opsz" 144, "SOFT" 60, "WONK" 1; letter-spacing: -.05em; color: var(--ink); transform: translateY(6%); }
.err__sun { position: absolute; left: 50%; bottom: 0; width: clamp(140px, 24vw, 320px); aspect-ratio: 1; border-radius: 50%; background: var(--accent); transform: translate(-50%, 50%); animation: err-set 1.8s var(--br-ease, ease-out) both; }
.err__horizon { position: absolute; left: var(--shell-gutter); right: var(--shell-gutter); bottom: 0; z-index: 2; border-top: 3px solid var(--ink); }
@keyframes err-set { from { transform: translate(-50%, 10%); } to { transform: translate(-50%, 50%); } }

.err__body { max-width: 720px; margin: 0 auto; padding: clamp(28px, 4vw, 48px) var(--shell-gutter) 72px; }
.err__eyebrow { margin: 0 0 10px; color: var(--muted); }
.err__title { margin: 0; font-size: clamp(32px, 5vw, 52px); color: var(--ink); }
.err__deck { margin: 14px 0 28px; font: 400 17px/1.55 var(--font-ui); color: var(--muted); max-width: 52ch; }

.err__list { list-style: none; margin: 0 0 28px; padding: 0; border-top: 1px solid var(--line); }
.err__row {
  display: flex; align-items: center; justify-content: space-between; gap: 14px;
  min-height: 52px; padding: 12px 10px;
  border-bottom: 1px solid var(--line);
  color: var(--ink); text-decoration: none;
  transition: background-color 0.16s ease, color 0.16s ease;
}
@media (hover: hover) { .err__row:hover { background: var(--accent); color: var(--accent-ink); } }
.err__t { font: 600 16px/1.3 var(--font-ui); }
.err__actions { display: flex; flex-wrap: wrap; gap: 12px; }
.err__home, .err__search { text-decoration: none; }

@media (prefers-reduced-motion: reduce) { .err__sun { animation: none; } }
html[data-reduce-motion="on"] .err__sun { animation: none; }
</style>
