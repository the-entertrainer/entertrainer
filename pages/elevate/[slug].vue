<script setup lang="ts">
import { getElevateVideo } from '~/content/elevate-videos'
import { playPress } from '~/utils/pressSound'

const route = useRoute()
const router = useRouter()
const found = computed(() => getElevateVideo(String(route.params.slug || '')))
if (!found.value) {
  throw createError({ statusCode: 404, statusMessage: 'Video not found', fatal: true })
}
const video = computed(() => found.value!)

useSeoMeta({
  title: () => `${video.value.title} · Entertrainer`,
  description: () => video.value.dek,
  ogTitle: () => `${video.value.title} · Entertrainer`,
  ogDescription: () => video.value.dek,
  ogImage: () => video.value.poster
})

function onKey(e: KeyboardEvent) {
  if (e.key !== 'Escape' || document.fullscreenElement) return
  e.preventDefault()
  playPress('page')
  void router.push('/')
}
onMounted(() => {
  window.addEventListener('keydown', onKey)
})
onBeforeUnmount(() => window.removeEventListener('keydown', onKey))
</script>

<template>
  <div class="ep" data-fx="off">
    <NuxtLink to="/" class="ep__close" aria-label="Close the film and return to the studio" @click="playPress('page')">
      <EdSignalIcon name="close" />
    </NuxtLink>
    <article class="ep__film">
      <EdElevateVideoPlayer :key="video.slug" :video="video" />
      <h1 class="ep__title">{{ video.title }}</h1>
      <p class="ep__dek">{{ video.dek }}</p>
    </article>
  </div>
</template>

<style scoped>
/* The film floats in the studio: the snake keeps moving behind a veil of paper. */
.ep {
  position: fixed;
  inset: 0;
  overflow-y: auto;
  display: grid;
  padding: max(68px, env(safe-area-inset-top, 0px)) 16px max(24px, env(safe-area-inset-bottom, 0px));
  background: color-mix(in srgb, var(--paper) 52%, transparent);
  color: var(--ink);
}
.ep__close {
  position: fixed;
  top: max(14px, env(safe-area-inset-top, 0px));
  right: 14px;
  width: 44px;
  height: 44px;
  display: grid;
  place-items: center;
  border-radius: 50%;
  border: 1px solid var(--line-strong);
  background: var(--surface-elevated);
  color: var(--ink);
}
.ep__close:hover { border-color: var(--ink); }
.ep__close :deep(.ps-icon) { width: 15px; height: 15px; }
.ep__film {
  margin: auto;
  /* As wide as fits with the title still on screen. */
  width: min(100%, 1040px, max(320px, (100svh - 290px) * 16 / 9));
  display: grid;
  gap: 12px;
  animation: ep-arrive 560ms var(--ts-ease-enter) both;
}
.ep__title {
  margin: 4px 0 0;
  font: 700 clamp(26px, 4vw, 40px)/1.05 var(--font-display);
  letter-spacing: -0.03em;
}
.ep__dek { margin: 0; font: 400 16px/1.55 var(--font-ui); color: var(--ink-soft); max-width: 62ch; }
@keyframes ep-arrive { from { opacity: 0; transform: translateY(18px) scale(0.9); } }
@media (prefers-reduced-motion: reduce) { .ep__film { animation: none; } }
html[data-reduce-motion="on"] .ep__film { animation: none; }
</style>
