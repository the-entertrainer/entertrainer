<script setup lang="ts">
import { useThemeStore } from '~/stores/theme'

const props = defineProps<{ error: { statusCode?: number; statusMessage?: string; message?: string } }>()

onMounted(() => useThemeStore().init())

const isNotFound = computed(() => props.error?.statusCode === 404)
const code = computed(() => String(props.error?.statusCode ?? 500))
const title = computed(() => isNotFound.value ? 'Nothing here' : 'Something went wrong')
const deck = computed(() => isNotFound.value
  ? 'That video does not exist. Head back to the library or search.'
  : 'That did not load right. Head back to the video library.'
)
const aboutOpen = useState<boolean>('dp-about-open', () => false)
const indexOpen = useState('dp-index-open', () => false)

useHead({ title: () => (isNotFound.value ? 'Not found · Entertrainer' : 'Error · Entertrainer') })
</script>

<template>
  <div id="app-root">
    <EdMasthead />
    <main id="main" tabindex="-1">
      <section class="err__body ts-wrap">
        <p class="err__eyebrow">Error {{ code }}</p>
        <h1 class="err__title">{{ title }}</h1>
        <p class="err__deck">{{ deck }}</p>

        <div class="err__actions">
          <NuxtLink to="/" class="err__btn err__btn--primary">Back to videos</NuxtLink>
          <button type="button" class="err__btn" @click="indexOpen = true">
            <EdSignalIcon name="search" />
            <span>Search</span>
          </button>
        </div>
      </section>
    </main>
    <EdFooter />
    <EdIndexPalette />
    <EdAboutModal :open="aboutOpen" @close="aboutOpen = false" />
  </div>
</template>

<style scoped>
#app-root { min-height: 100dvh; color: var(--ink); display: flex; flex-direction: column; }
#main { flex: 1; display: grid; align-items: center; }
.err__body { padding: 64px 0 96px; display: grid; gap: 14px; justify-items: start; }
.err__eyebrow {
  margin: 0;
  font: 500 11px/1.3 var(--font-mono);
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--muted);
}
.err__title {
  margin: 0;
  font: 700 clamp(36px, 6vw, 64px)/1 var(--font-display);
  letter-spacing: -0.03em;
  color: var(--ink);
}
.err__deck {
  margin: 0 0 10px;
  font: 400 16px/1.55 var(--font-ui);
  color: var(--ink-soft);
  max-width: 48ch;
}
.err__actions { display: flex; flex-wrap: wrap; gap: 10px; }
.err__btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  min-height: 44px;
  padding: 0 20px;
  border-radius: 999px;
  border: 1px solid var(--line-strong);
  background: transparent;
  color: var(--ink);
  font: 600 14px/1 var(--font-ui);
  text-decoration: none;
  cursor: pointer;
}
.err__btn :deep(.ps-icon) { width: 15px; height: 15px; }
.err__btn:hover { border-color: var(--ink); }
.err__btn--primary {
  background: var(--accent);
  border-color: var(--accent);
  color: var(--accent-ink);
}
</style>
