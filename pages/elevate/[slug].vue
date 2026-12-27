<script setup lang="ts">
import { ELEVATE_VIDEOS, getElevateVideo } from '~/content/elevate-videos'

const route = useRoute()
const found = computed(() => getElevateVideo(String(route.params.slug || '')))
if (!found.value) {
  throw createError({ statusCode: 404, statusMessage: 'Video not found', fatal: true })
}
const video = computed(() => found.value!)
const epNumber = computed(() => Math.max(1, ELEVATE_VIDEOS.findIndex((v) => v.slug === video.value.slug) + 1))
const others = computed(() => ELEVATE_VIDEOS.filter((v) => v.slug !== video.value.slug))

const playerRef = ref<{ seekTo: (sec: number) => void; currentTime: number } | null>(null)
const activeChapterIdx = computed(() => {
  const chs = video.value.chapters
  if (!chs || !chs.length) return -1
  const t = playerRef.value?.currentTime ?? 0
  let hit = 0
  for (let i = 0; i < chs.length; i++) {
    if (t >= chs[i]!.time - 0.15) hit = i
  }
  return hit
})

function fmtSec(s: number) {
  const m = Math.floor(s / 60)
  const r = Math.floor(s % 60)
  return `${m}:${String(r).padStart(2, '0')}`
}

function jumpChapter(time: number) {
  playerRef.value?.seekTo(time)
}

useSeoMeta({
  title: () => `${video.value.title} · Entertrainer`,
  description: () => video.value.dek,
  ogTitle: () => `${video.value.title} · Entertrainer`,
  ogDescription: () => video.value.dek,
  ogImage: () => video.value.poster
})

const shareMsg = ref('')
let shareTimer: ReturnType<typeof setTimeout> | undefined

async function shareThisVideo() {
  if (!import.meta.client) return
  const url = window.location.href
  try {
    if (navigator.share) {
      await navigator.share({
        title: `${video.value.title} · Entertrainer`,
        text: video.value.dek,
        url
      })
      playPress('success')
      return
    }
  } catch {
    // fallback to clipboard
  }
  try {
    await navigator.clipboard.writeText(url)
    shareMsg.value = 'Link copied'
    playPress('success')
    haptic([10, 40, 10])
    clearTimeout(shareTimer)
    shareTimer = setTimeout(() => { shareMsg.value = '' }, 2400)
  } catch {
    shareMsg.value = 'Copy failed'
  }
}

onBeforeUnmount(() => clearTimeout(shareTimer))
</script>

<template>
  <div class="ep" data-fx="off">
    <div class="ep__wrap">
      <div class="ep__top">
        <NuxtLink to="/" class="ep__back" @click="playPress('page')">
          <EdSignalIcon name="arrow-left" />
          <span>Back to 3D space</span>
        </NuxtLink>

        <button type="button" class="ep__share" @click="shareThisVideo">
          <EdSignalIcon name="share" />
          <span>{{ shareMsg || 'Share' }}</span>
        </button>
      </div>

      <EdElevateVideoPlayer ref="playerRef" :key="video.slug" :video="video" />

      <!-- Tappable Story Chapters -->
      <nav v-if="video.chapters?.length" class="ep__chapters" aria-label="Chapters">
        <button
          v-for="(ch, idx) in video.chapters"
          :key="ch.time"
          type="button"
          class="ep__ch"
          :class="{ 'is-active': idx === activeChapterIdx }"
          @click="jumpChapter(ch.time)"
        >
          <span class="ep__ch-t">{{ fmtSec(ch.time) }}</span>
          <span class="ep__ch-l">{{ ch.label }}</span>
        </button>
      </nav>

      <header class="ep__head">
        <span class="ep__tag">{{ video.seriesLabel }} · {{ String(epNumber).padStart(2, '0') }} · {{ video.tracks.en.duration }}{{ video.tracks.hi ? ' · EN / हिन्दी' : ' · EN' }}</span>
        <h1 class="ep__title">{{ video.title }}</h1>
        <p class="ep__dek">{{ video.dek }}</p>
      </header>

      <section v-if="others.length" class="ep__more" aria-label="Up next">
        <p class="ep__more-h">Up next</p>
        <div class="ep__more-list">
          <NuxtLink
            v-for="item in others"
            :key="item.slug"
            :to="`/elevate/${item.slug}`"
            class="ep__row"
            @click="playPress('page')"
          >
            <img :src="item.poster" :alt="item.title" width="128" height="72" loading="lazy" />
            <div class="ep__row-info">
              <span class="ep__row-t">{{ item.title }}</span>
              <span class="ep__row-d">{{ item.seriesLabel }} · {{ item.tracks.en.duration }}{{ item.tracks.hi ? ' · EN / हिन्दी' : '' }}</span>
            </div>
            <span class="ep__row-go" aria-hidden="true">
              <EdSignalIcon name="arrow" />
            </span>
          </NuxtLink>
        </div>
      </section>
    </div>
  </div>
</template>

<style scoped>
.ep {
  min-height: calc(100dvh - var(--ts-nav-h));
  background: var(--paper);
  color: var(--ink);
  padding: clamp(20px, 3vw, 40px) var(--ts-gut) 84px;
}
.ep__wrap {
  max-width: 960px;
  margin: 0 auto;
  display: grid;
  gap: 20px;
}
.ep__top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}
.ep__back {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  min-height: 44px;
  padding: 0 18px 0 14px;
  border-radius: 999px;
  border: 1px solid var(--line-strong);
  background: transparent;
  color: var(--ink);
  font: 500 13.5px/1 var(--font-ui);
  text-decoration: none;
  transition: border-color 150ms ease, background-color 150ms ease;
}
.ep__back :deep(.ps-icon) { width: 15px; height: 15px; }
.ep__back:hover {
  border-color: var(--ink);
  background: color-mix(in srgb, var(--ink) 6%, transparent);
}
.ep__share {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  min-height: 44px;
  padding: 0 20px;
  border-radius: 999px;
  border: 1px solid var(--accent);
  background: var(--accent);
  color: var(--accent-ink);
  font: 600 13.5px/1 var(--font-ui);
  cursor: pointer;
  transition: opacity 150ms ease;
}
.ep__share :deep(.ps-icon) { width: 15px; height: 15px; }
.ep__share:hover { opacity: 0.88; }

.ep__chapters {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
.ep__ch {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  min-height: 40px;
  padding: 0 14px;
  border-radius: 999px;
  border: 1px solid var(--line-strong);
  background: transparent;
  color: var(--ink-soft);
  font: 500 13px/1 var(--font-ui);
  cursor: pointer;
  transition: border-color 150ms ease, background-color 150ms ease, color 150ms ease;
}
.ep__ch:hover { border-color: var(--ink); color: var(--ink); }
.ep__ch.is-active {
  background: var(--accent);
  border-color: var(--accent);
  color: var(--accent-ink);
}
.ep__ch-t {
  font: 500 11px/1 var(--font-mono);
  opacity: 0.72;
}

.ep__head { display: grid; gap: 10px; }
.ep__tag {
  font: 500 11px/1.3 var(--font-mono);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--muted);
}
.ep__title {
  margin: 0;
  font: 700 clamp(28px, 4.8vw, 48px)/1.02 var(--font-display);
  letter-spacing: -0.03em;
  color: var(--ink);
}
.ep__dek {
  margin: 0;
  font: 400 16px/1.55 var(--font-ui);
  color: var(--ink-soft);
  max-width: 62ch;
}

.ep__more { margin-top: 12px; display: grid; }
.ep__more-h {
  margin: 0;
  font: 500 11px/1.3 var(--font-mono);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--muted);
  padding-bottom: 10px;
  border-bottom: 1px solid var(--line-strong);
}
.ep__more-list { display: grid; }
.ep__row {
  display: grid;
  grid-template-columns: 128px 1fr auto;
  align-items: center;
  gap: 14px;
  padding: 12px 6px;
  border-bottom: 1px solid var(--line);
  text-decoration: none;
  color: var(--ink);
  transition: background-color 150ms ease, padding-inline 180ms var(--ts-ease);
}
.ep__row:hover {
  background: color-mix(in srgb, var(--ink) 5%, transparent);
  padding-inline: 12px;
}
.ep__row img {
  width: 128px;
  aspect-ratio: 16 / 9;
  object-fit: cover;
  border-radius: 7px;
  border: 1px solid var(--line);
  background: #000;
}
.ep__row-info { display: grid; gap: 4px; min-width: 0; }
.ep__row-t {
  font: 700 clamp(16px, 2vw, 19px)/1.2 var(--font-display);
  color: var(--ink);
}
.ep__row-d {
  font: 500 10.5px/1.3 var(--font-mono);
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--muted);
}
.ep__row-go { color: var(--muted); display: grid; place-items: center; }
.ep__row-go :deep(.ps-icon) { width: 15px; height: 15px; }
.ep__row:hover .ep__row-go { color: var(--ink); }

@media (max-width: 520px) {
  .ep__row { grid-template-columns: 96px 1fr auto; gap: 10px; }
  .ep__row img { width: 96px; }
}
</style>
