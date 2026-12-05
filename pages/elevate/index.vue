<script setup lang="ts">
import { ELEVATE_VIDEOS } from '~/content/elevate-videos'

const activeIdx = ref(0)
const featured = computed(() => ELEVATE_VIDEOS[activeIdx.value] ?? ELEVATE_VIDEOS[0]!)
const playerRef = ref<{ seekTo: (sec: number) => void } | null>(null)

useSeoMeta({
  title: () => `${featured.value.title} · Elevate · Entertrainer`,
  description: () => featured.value.dek,
  ogTitle: () => featured.value.title,
  ogDescription: () => featured.value.dek,
  ogImage: () => `https://www.entertrainer.in${featured.value.poster}`,
  twitterCard: 'summary_large_image'
})
</script>

<template>
  <div class="el">
    <div class="el__wrap">
      <h1 class="el__title br-display">{{ featured.title }}</h1>

      <EdElevateVideoPlayer :key="featured.slug" ref="playerRef" :slug="featured.slug" />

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

      <div class="el__list" role="list" aria-label="Episodes">
        <button
          v-for="(v, idx) in ELEVATE_VIDEOS"
          :key="v.slug"
          type="button"
          class="el__ep"
          :class="{ 'is-active': idx === activeIdx }"
          @click="activeIdx = idx"
        >
          <span class="br-meta el__ep-n">EP 0{{ ELEVATE_VIDEOS.length - idx }}</span>
          <span class="el__ep-t">{{ v.title }}</span>
          <span class="br-meta el__ep-d">{{ v.tracks.en.duration }} · EN / हिन्दी</span>
        </button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.el { background: var(--paper); color: var(--ink); padding: 18px var(--hub-gutter, 16px) 92px; }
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

.el__list { display: grid; gap: 8px; margin-top: 6px; padding-top: 14px; border-top: 1px solid var(--line); }
.el__ep {
  display: grid; grid-template-columns: 54px 1fr auto; align-items: center; gap: 12px;
  padding: 12px 14px; border-radius: 12px;
  background: var(--paper-2); border: 1px solid var(--line); color: var(--ink);
  text-align: left; cursor: pointer; transition: border-color 0.16s ease, background-color 0.16s ease;
}
.el__ep:hover { border-color: var(--ink); }
.el__ep.is-active { background: var(--ink); color: var(--paper); border-color: var(--ink); }
.el__ep.is-active .el__ep-n { color: #FFD43B; }
.el__ep-n { color: var(--muted); }
.el__ep-t { font: 700 14.5px/1.25 var(--font-ui); }
.el__ep-d { opacity: 0.7; }
@media (max-width: 640px) {
  .el__ep { grid-template-columns: 48px 1fr; }
  .el__ep-d { display: none; }
}
</style>
