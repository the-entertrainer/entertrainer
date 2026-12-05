<script setup lang="ts">
import { ELEVATE_VIDEOS } from '~/content/elevate-videos'

const route = useRoute()
const slug = computed(() => String(route.params.slug || ''))
const video = computed(() => ELEVATE_VIDEOS.find((v) => v.slug === slug.value) ?? ELEVATE_VIDEOS[0])
const playerRef = ref<{ seekTo: (sec: number) => void } | null>(null)

useSeoMeta({
  title: () => `${video.value.title} — Elevate · Entertrainer`,
  description: () => video.value.summary,
  ogTitle: () => video.value.title,
  ogDescription: () => video.value.summary,
  ogImage: () => `https://www.entertrainer.in${video.value.poster}`,
  ogUrl: () => `https://www.entertrainer.in/elevate/${video.value.slug}`
})

function jumpTo(sec: number) {
  playerRef.value?.seekTo(sec)
}
</script>

<template>
  <FoldPressSheet folio="A2.1 Screening" :show-flag="false">
    <section class="band scr">
      <div class="scr__bar">
        <NuxtLink to="/elevate" class="scr__back">
          <svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /></svg>
          <span>All Elevate</span>
        </NuxtLink>
        <span class="scr__meta">{{ video.tracks.en.duration }} EN · {{ video.tracks.hi.duration }} हिन्दी · CC</span>
      </div>

      <h1 class="scr__title">{{ video.title }}</h1>

      <div class="scr__player">
        <EdElevateVideoPlayer ref="playerRef" :video="video" />
      </div>

      <div class="scr__chapters" role="group" aria-label="Jump to chapter">
        <button
          v-for="(ch, i) in video.chapters"
          :key="ch.label"
          type="button"
          class="scr__ch"
          @click="jumpTo(ch.time)"
        >
          <span>0{{ i + 1 }}</span>
          <span>{{ ch.label }}</span>
        </button>
      </div>
    </section>
  </FoldPressSheet>
</template>

<style scoped>
.scr { row-gap: 16px; padding-top: 16px; }
.scr__bar {
  grid-column: 1 / -1;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  padding-bottom: 10px;
  border-bottom: 1px solid var(--fold-rule);
}
.scr__back {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  text-decoration: none;
  color: var(--ink);
  font: 700 11px/1 var(--font-mono);
  letter-spacing: 0.08em;
  text-transform: uppercase;
}
.scr__meta {
  font: 600 11px/1 var(--font-mono);
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--muted);
}
.scr__title {
  grid-column: 1 / -1;
  margin: 0;
  font-family: var(--font-display);
  font-weight: 800;
  font-size: clamp(22px, 3vw, 38px);
  line-height: 1.02;
  letter-spacing: -0.04em;
}
.scr__player { grid-column: 1 / -1; }
.scr__chapters {
  grid-column: 1 / -1;
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
.scr__ch {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 7px 11px;
  border: 1px solid var(--fold-rule);
  border-radius: 3px;
  background: var(--fold-paper);
  color: var(--ink);
  font: 600 12px/1 var(--font-ui);
  cursor: pointer;
}
.scr__ch:hover { background: #FFD43B; color: #161618; border-color: #161618; }
</style>
