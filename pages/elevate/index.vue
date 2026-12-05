<script setup lang="ts">
import { ELEVATE_VIDEOS } from '~/content/elevate-videos'

const featured = ELEVATE_VIDEOS[0]!
const watching = ref(false)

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
        <span class="br-meta el__kicker">Elevate · Episode 01 · EN &amp; हिन्दी</span>
        <h1 class="el__title br-display">{{ featured.title }}</h1>
        <p class="el__dek">{{ featured.dek }}</p>
      </header>

      <section class="el__stage" aria-label="Video player">
        <EdElevateVideoPlayer :slug="featured.slug" :autoplay="watching" />
      </section>

      <section class="el__chapters" aria-label="Chapters">
        <p class="br-meta el__ch-label">Inside this episode</p>
        <ol class="el__ch-list">
          <li v-for="(ch, i) in featured.chapters" :key="ch.label" class="el__ch-item">
            <span class="br-meta el__ch-num">0{{ i + 1 }}</span>
            <span class="el__ch-name">{{ ch.label }}</span>
          </li>
        </ol>
      </section>
    </div>
  </div>
</template>

<style scoped>
.el {
  background: var(--paper);
  color: var(--ink);
  min-height: calc(100dvh - var(--nav-h, 55px));
  padding: clamp(24px, 4vw, 48px) var(--hub-gutter, 21px) 96px;
}
.el__wrap { max-width: 1080px; margin: 0 auto; }
.el__head { margin-bottom: 24px; }
.el__kicker { color: var(--accent-text); display: block; margin-bottom: 10px; }
.el__title { font-size: clamp(30px, 4.4vw, 56px); line-height: 1.0; margin: 0; max-width: 22ch; }
.el__dek { margin: 14px 0 0; max-width: 58ch; font: 400 17px/1.55 var(--font-ui); color: var(--muted); }
.el__stage { margin-top: 24px; }
.el__chapters { margin-top: 32px; padding-top: 24px; border-top: 1px solid var(--line); }
.el__ch-label { color: var(--muted); margin: 0 0 14px; }
.el__ch-list {
  list-style: none; padding: 0; margin: 0;
  display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr)); gap: 10px;
}
.el__ch-item {
  display: flex; align-items: baseline; gap: 10px;
  padding: 12px 14px; border-radius: 10px;
  background: var(--paper-2); border: 1px solid var(--line);
}
.el__ch-num { color: var(--accent-text); }
.el__ch-name { font: 500 15px/1.2 var(--font-ui); }
</style>
