<script setup lang="ts">
import { ELEVATE_VIDEOS } from '~/content/elevate-videos'

const featured = ELEVATE_VIDEOS[0]!
useSeoMeta({
  title: 'Elevate · Entertrainer',
  description: featured.dek,
  ogTitle: featured.title,
  ogDescription: featured.dek,
  ogImage: `https://entertrainer.in${featured.poster}`
})
</script>

<template>
  <div class="el">
    <div class="el__wrap">
      <header class="el__head">
        <span class="br-meta el__kicker">Elevate · Ep 01 · EN / हिन्दी · Real-time CC</span>
        <h1 class="el__title br-display">{{ featured.title }}</h1>
      </header>

      <EdElevateVideoPlayer :slug="featured.slug" />

      <p class="el__dek">{{ featured.dek }}</p>

      <ol class="el__chs" aria-label="Episode chapters">
        <li v-for="(ch, i) in featured.chapters" :key="ch.label" class="el__ch">
          <span class="br-meta el__chn">0{{ i + 1 }}</span>
          <span class="el__cht">{{ ch.label }}</span>
        </li>
      </ol>
    </div>
  </div>
</template>

<style scoped>
.el { background: var(--paper); color: var(--ink); padding: 16px var(--hub-gutter, 16px) 84px; }
.el__wrap { max-width: 980px; margin: 0 auto; display: grid; gap: 14px; }
.el__kicker { color: var(--accent-text); display: block; margin-bottom: 5px; }
.el__title { font-size: clamp(24px, 3.8vw, 42px); line-height: 1.04; margin: 0; }
.el__dek { margin: 0; font: 400 14.5px/1.5 var(--font-ui); color: var(--muted); max-width: 64ch; }
.el__chs {
  list-style: none; padding: 0; margin: 2px 0 0;
  display: flex; gap: 8px; overflow-x: auto; scrollbar-width: none;
}
.el__chs::-webkit-scrollbar { display: none; }
.el__ch {
  flex: none; display: inline-flex; align-items: baseline; gap: 7px;
  padding: 8px 12px; border-radius: 999px;
  background: var(--paper-2); border: 1px solid var(--line);
}
.el__chn { color: var(--accent-text); }
.el__cht { font: 500 13px/1 var(--font-ui); white-space: nowrap; }
</style>
