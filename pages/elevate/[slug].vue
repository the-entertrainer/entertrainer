<script setup lang="ts">
import { getElevateVideo } from '~/content/elevate-videos'

const route = useRoute()
const episode = computed(() => getElevateVideo(String(route.params.slug || '')))
const playerRef = ref<{ seekTo: (sec: number) => void } | null>(null)

useSeoMeta({
  title: () => `${episode.value.title} · Elevate · Entertrainer`,
  description: () => episode.value.dek,
  ogTitle: () => episode.value.title,
  ogDescription: () => episode.value.dek,
  ogImage: () => `https://www.entertrainer.in${episode.value.poster}`,
  twitterCard: 'summary_large_image'
})
</script>

<template>
  <div class="el-sub">
    <div class="el-sub__wrap">
      <div class="el-sub__top">
        <NuxtLink to="/elevate" class="el-sub__back br-meta">
          <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">
            <path d="M15 18l-6-6 6-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
          <span>Elevate</span>
        </NuxtLink>
        <span class="br-meta el-sub__tag">EN / हिन्दी · CC</span>
      </div>

      <h1 class="el-sub__title br-display">{{ episode.title }}</h1>

      <EdElevateVideoPlayer ref="playerRef" :slug="episode.slug" />

      <p class="el-sub__dek">{{ episode.dek }}</p>

      <div class="el-sub__chs" role="group" aria-label="Jump to chapter">
        <button
          v-for="(ch, i) in episode.chapters"
          :key="ch.label"
          type="button"
          class="el-sub__ch"
          @click="playerRef?.seekTo(ch.time)"
        >
          <span class="br-meta el-sub__chn">0{{ i + 1 }}</span>
          <span class="el-sub__cht">{{ ch.label }}</span>
        </button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.el-sub { background: var(--paper); color: var(--ink); padding: 16px var(--hub-gutter, 16px) 84px; }
.el-sub__wrap { max-width: 960px; margin: 0 auto; display: grid; gap: 14px; }
.el-sub__top { display: flex; justify-content: space-between; align-items: center; }
.el-sub__back { display: inline-flex; align-items: center; gap: 6px; color: var(--ink); text-decoration: none; }
.el-sub__tag { color: var(--accent-text); }
.el-sub__title { font-size: clamp(24px, 3.8vw, 40px); line-height: 1.04; margin: 0; }
.el-sub__dek { margin: 0; font: 400 14.5px/1.5 var(--font-ui); color: var(--muted); max-width: 62ch; }
.el-sub__chs { display: flex; gap: 8px; overflow-x: auto; scrollbar-width: none; }
.el-sub__chs::-webkit-scrollbar { display: none; }
.el-sub__ch {
  flex: none; display: inline-flex; align-items: baseline; gap: 7px;
  padding: 8px 12px; border-radius: 999px; cursor: pointer;
  background: var(--paper-2); border: 1px solid var(--line); color: var(--ink);
}
.el-sub__chn { color: var(--accent-text); }
.el-sub__cht { font: 500 13px/1 var(--font-ui); white-space: nowrap; }
</style>
