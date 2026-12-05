<script setup lang="ts">
import { ELEVATE_VIDEOS } from '~/content/elevate-videos'

const featured = ELEVATE_VIDEOS[0]!
const playerRef = ref<{ seekTo: (sec: number) => void } | null>(null)

useSeoMeta({
  title: `${featured.title} · Elevate · Entertrainer`,
  description: featured.dek,
  ogTitle: featured.title,
  ogDescription: featured.dek,
  ogImage: `https://www.entertrainer.in${featured.poster}`,
  twitterCard: 'summary_large_image'
})
</script>

<template>
  <div class="el">
    <div class="el__wrap">
      <h1 class="el__title br-display">{{ featured.title }}</h1>

      <EdElevateVideoPlayer ref="playerRef" :slug="featured.slug" />

      <div class="el__chs" role="group" aria-label="Chapters">
        <button
          v-for="(ch, i) in featured.chapters"
          :key="ch.label"
          type="button"
          class="el__ch"
          @click="playerRef?.seekTo(ch.time)"
        >
          <span class="br-meta el__chn">0{{ i + 1 }}</span>
          <span class="el__cht">{{ ch.label }}</span>
        </button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.el { background: var(--paper); color: var(--ink); padding: 18px var(--hub-gutter, 16px) 84px; }
.el__wrap { max-width: 960px; margin: 0 auto; display: grid; gap: 14px; }
.el__title { font-size: clamp(22px, 3.4vw, 38px); line-height: 1.06; margin: 0; }
.el__chs { display: flex; gap: 8px; overflow-x: auto; scrollbar-width: none; padding-bottom: 4px; }
.el__chs::-webkit-scrollbar { display: none; }
.el__ch {
  flex: none; display: inline-flex; align-items: baseline; gap: 7px;
  padding: 8px 12px; border-radius: 999px; cursor: pointer;
  background: var(--paper-2); border: 1px solid var(--line); color: var(--ink);
}
.el__ch:hover { border-color: var(--ink); }
.el__chn { color: var(--accent-text); }
.el__cht { font: 500 13px/1 var(--font-ui); white-space: nowrap; }
</style>
