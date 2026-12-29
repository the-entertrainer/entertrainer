<script setup lang="ts">
import { ELEVATE_VIDEOS, getElevateVideo } from '~/content/elevate-videos'
import { SITE_URL } from '~/content/social-previews'
import { playPress } from '~/utils/pressSound'

const route = useRoute()
const router = useRouter()
// Read once: while this page folds away the route already names another place.
const found = getElevateVideo(String(route.params.slug || ''))
if (!found) {
  throw createError({ statusCode: 404, statusMessage: 'Video not found', fatal: true })
}
const video = found
/** Naveen's own film has a note from him in place of the usual words, and leads on to the films about your mind. */
const me = video.series === 'about'
const films = ELEVATE_VIDEOS.filter((v) => v.series !== 'about')
const next = me ? films.find((v) => v.series === 'mind-glitch') ?? films[0]! : films[(films.indexOf(video) + 1) % films.length]!
// Set when you opened the card yourself, so the film starts at once.
const playNow = useState<boolean>('et-play-now', () => false)
const autoplay = playNow.value

useSeoMeta({
  title: `${video.title} · Entertrainer`,
  description: video.dek,
  ogTitle: `${video.title} · Entertrainer`,
  ogDescription: video.dek,
  ogImage: `${SITE_URL}${video.poster}`
})

const page = ref<HTMLElement | null>(null)
function onKey(e: KeyboardEvent) {
  if (e.key !== 'Escape' || document.fullscreenElement) return
  e.preventDefault()
  close()
}
function close() {
  playPress('page')
  page.value?.querySelector('video')?.pause()
  page.value?.scrollTo({ top: 0 })
  void router.push('/')
}
onMounted(() => {
  playNow.value = false
  window.addEventListener('keydown', onKey)
})
onBeforeUnmount(() => window.removeEventListener('keydown', onKey))
</script>

<template>
  <div ref="page" class="ep" data-fx="off" data-theme="light" :style="video.shape ? { '--shape': video.shape } : undefined" @click.self="close">
    <article class="ep__sheet">
      <EdElevateVideoPlayer :video="video" :autoplay="autoplay" />
      <div class="ep__words">
        <EdNaveenNote v-if="me" />
        <template v-else>
          <h1 class="ep__title">{{ video.title }}</h1>
          <p class="ep__dek">{{ video.dek }}</p>
        </template>
        <NuxtLink v-if="next !== video" :to="`/elevate/${next.slug}`" class="ep__next" @click="playNow = true">
          <span class="ep__thumb"><EdCardArt :id="next.slug" /></span>
          <span>Up next<b>{{ next.title }}</b></span>
        </NuxtLink>
      </div>
      <div class="ep__art"><EdCardArt :id="video.slug" /></div>
    </article>
    <a href="/" class="ep__close" aria-label="Close the film and go back to the deck" @click.prevent="close">
      <EdSignalIcon name="close" />
    </a>
  </div>
</template>

<style scoped>
.ep {
  --ink: #17181b;
  --ink-soft: #3b3a36;
  --muted: #55534d;
  --surface: transparent;
  --line-strong: #17181b40;
  --accent: #17181b;
  --accent-ink: #f7f3e9;
  /* As wide as fits with the title still on screen. */
  --sheet: min(100vw - 44px, 1120px, max(320px, (100svh - 210px) * var(--shape, 1.7778)));
  position: fixed;
  inset: 0;
  overflow-y: auto;
  padding: max(22px, env(safe-area-inset-top, 0px)) 22px 40px;
  color: var(--ink);
}
.ep__sheet {
  position: relative;
  width: var(--sheet);
  max-width: 100%;
  min-height: calc(100svh - 62px);
  margin: 0 auto;
  border-radius: 26px;
  overflow: hidden;
  background: #fdfbf5;
  box-shadow: 0 30px 80px -40px #17181b66;
}
.ep__sheet :deep(.evp__stage) { border: 0; border-radius: 0; box-shadow: none; }
.ep__sheet :deep(.evp__bar) { padding: 4px 20px 0; }
.ep__art { position: absolute; inset: 0 0 auto; aspect-ratio: 8 / 5; opacity: 0; pointer-events: none; }
.ep__words { display: grid; justify-items: start; gap: 14px; max-width: 640px; margin: 0 auto; padding: clamp(18px, 4vh, 44px) 24px 48px; }
.ep__title {
  margin: 0;
  font: 400 clamp(32px, 4.4vw, 58px)/1 var(--font-display);
  font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0;
  letter-spacing: -0.032em;
  text-wrap: balance;
}
.ep__dek { margin: 0; font: 400 17px/1.6 var(--font-ui); color: var(--ink-soft); text-wrap: pretty; }
.ep__next { display: flex; align-items: center; gap: 16px; margin-top: 22px; color: var(--muted); text-decoration: none; font: 400 14.5px/1.35 var(--font-ui); }
.ep__next b { display: block; font-weight: 500; font-size: 16.5px; color: var(--ink); }
.ep__thumb { position: relative; flex: none; width: 116px; aspect-ratio: 8 / 5; border-radius: 10px; overflow: hidden; transition: transform 600ms cubic-bezier(0.22, 1, 0.36, 1); }
@media (hover: hover) { .ep__next:hover .ep__thumb { transform: translateY(-5px) rotate(-2deg); } }
.ep__close {
  position: fixed;
  z-index: 2;
  top: max(36px, env(safe-area-inset-top, 0px));
  right: calc(50vw - var(--sheet) / 2 + 14px);
  width: 48px;
  height: 48px;
  display: grid;
  place-items: center;
  border-radius: 50%;
  color: #17181b;
  background: #fdfbf5;
  transition: background-color 400ms ease, color 400ms ease;
}
.ep__close:hover { background: #17181b; color: #fdfbf5; }
.ep__close :deep(.ps-icon) { width: 16px; height: 16px; }
.ep :is(a):focus-visible { outline: 2px solid #17181b; outline-offset: 4px; border-radius: 12px; }
.ep .ep__close:focus-visible { border-radius: 50%; }
@media (max-width: 640px) { .ep { --sheet: calc(100vw - 20px); padding-inline: 10px; } }
</style>
