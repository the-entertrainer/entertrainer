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
// Set when you pressed play in the world, so the film starts at once.
const playNow = useState<boolean>('et-play-now', () => false)
const autoplay = playNow.value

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
  playNow.value = false
  window.addEventListener('keydown', onKey)
})
onBeforeUnmount(() => window.removeEventListener('keydown', onKey))
</script>

<template>
  <div class="ep" data-fx="off" data-theme="light">
    <NuxtLink to="/" class="ep__close" aria-label="Close the film and return to the journey" @click="playPress('page')">
      <EdSignalIcon name="close" />
    </NuxtLink>
    <article class="ep__film">
      <EdElevateVideoPlayer :key="video.slug" :video="video" :autoplay="autoplay" />
      <h1 class="ep__title">{{ video.title }}</h1>
      <p class="ep__dek">{{ video.dek }}</p>
    </article>
  </div>
</template>

<style scoped>
/* The world stays behind the film, lost in its own mist. */
.ep {
  --ink: #17181b;
  --ink-soft: #33383d;
  --muted: #3f474d;
  --surface: transparent;
  --line-strong: #17181b4d;
  --accent: #17181b;
  --accent-ink: #f2ecdd;
  position: fixed;
  inset: 0;
  overflow-y: auto;
  display: grid;
  padding: max(68px, env(safe-area-inset-top, 0px)) 20px max(28px, env(safe-area-inset-bottom, 0px));
  background: #b4c1c9f0;
  color: var(--ink);
}
.ep__close {
  position: fixed;
  z-index: 1;
  top: max(16px, env(safe-area-inset-top, 0px));
  right: 16px;
  width: 48px;
  height: 48px;
  display: grid;
  place-items: center;
  border-radius: 50%;
  border: 1px solid var(--line-strong);
  color: var(--ink);
  background: #b4c1c9;
  transition: background-color 400ms ease, color 400ms ease;
}
.ep__close:hover { background: var(--ink); color: #f2ecdd; }
.ep__close :deep(.ps-icon) { width: 16px; height: 16px; }
.ep__film {
  margin: auto;
  /* As wide as fits with the title still on screen. */
  width: min(100%, 1080px, max(320px, (100svh - 300px) * 16 / 9));
  display: grid;
  gap: 14px;
  animation: ep-arrive 1s cubic-bezier(0.22, 1, 0.36, 1) both;
}
.ep__film :deep(.evp__stage) { border: 0; }
.ep__title {
  margin: 6px 0 0;
  font: 400 clamp(28px, 3.4vw, 46px)/1.02 var(--font-display);
  font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0;
  letter-spacing: -0.03em;
}
.ep__dek { margin: 0; font: 400 16.5px/1.6 var(--font-ui); color: var(--ink-soft); max-width: 60ch; text-wrap: pretty; }
@keyframes ep-arrive { from { opacity: 0; transform: translateY(20px) scale(0.98); } }
@media (prefers-reduced-motion: reduce) { .ep__film { animation: none; } }
html[data-reduce-motion="on"] .ep__film { animation: none; }
</style>
