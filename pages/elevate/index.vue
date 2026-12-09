<script setup lang="ts">
import {
  ELEVATE_VIDEOS,
  MIND_GLITCH_VIDEOS,
  SKEETCH_EXPLAINS_VIDEOS,
  ELEVATE_ORIGINALS_VIDEOS,
  getElevateVideo
} from '~/content/elevate-videos'

const route = useRoute()

function initialSlug(): string {
  const s = String(route.query.series || '')
  if (s === 'mind-glitch' && MIND_GLITCH_VIDEOS[0]) return MIND_GLITCH_VIDEOS[0].slug
  if (s === 'elevate-originals' && ELEVATE_ORIGINALS_VIDEOS[0]) return ELEVATE_ORIGINALS_VIDEOS[0].slug
  if (s === 'skeetch-explains' && SKEETCH_EXPLAINS_VIDEOS[0]) return SKEETCH_EXPLAINS_VIDEOS[0].slug
  return ELEVATE_VIDEOS[0]!.slug
}

const activeSlug = ref(initialSlug())
const playingSkeetchIntro = ref(false)
const autoPlayOnSwitch = ref(false)
const featured = computed(() => getElevateVideo(activeSlug.value))
const playerRef = ref<{ seekTo: (sec: number) => void } | null>(null)
const stageRef = ref<HTMLElement | null>(null)

watch(() => route.query.series, (s) => {
  const val = String(s || '')
  playingSkeetchIntro.value = false
  if (val === 'mind-glitch' && MIND_GLITCH_VIDEOS[0]) activeSlug.value = MIND_GLITCH_VIDEOS[0].slug
  else if (val === 'elevate-originals' && ELEVATE_ORIGINALS_VIDEOS[0]) activeSlug.value = ELEVATE_ORIGINALS_VIDEOS[0].slug
  else if (val === 'skeetch-explains' && SKEETCH_EXPLAINS_VIDEOS[0]) activeSlug.value = SKEETCH_EXPLAINS_VIDEOS[0].slug
})

const activeSeriesLabel = computed(() => {
  if (featured.value.series === 'mind-glitch') return 'MIND GLITCH'
  if (featured.value.series === 'skeetch-explains') return 'SKEETCH EXPLAINS'
  return 'ENTERTRAINER ORIGINALS'
})

const activeSeriesIndex = computed(() => {
  const list =
    featured.value.series === 'mind-glitch'
      ? MIND_GLITCH_VIDEOS
      : featured.value.series === 'skeetch-explains'
        ? SKEETCH_EXPLAINS_VIDEOS
        : ELEVATE_ORIGINALS_VIDEOS
  return Math.max(0, list.findIndex((v) => v.slug === featured.value.slug))
})

function selectEpisode(slug: string) {
  playingSkeetchIntro.value = false
  if (slug === activeSlug.value) {
    playerRef.value?.seekTo(0)
    return
  }
  activeSlug.value = slug
  autoPlayOnSwitch.value = true
  stageRef.value?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

function playSkeetchIntro() {
  playingSkeetchIntro.value = true
  stageRef.value?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}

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
  <div class="stream">
    <div class="stream__wrap">
      <section ref="stageRef" class="stream__stage" aria-label="Now playing">
        <div class="stream__player">
          <video
            v-if="playingSkeetchIntro"
            class="stream__intro-vid"
            src="/videos/elevate/skeetch-explains-intro.mp4"
            poster="/videos/elevate/skeetch-explains-intro-poster.jpg"
            controls
            autoplay
            playsinline
          />
          <EdElevateVideoPlayer
            v-else
            :key="featured.slug"
            ref="playerRef"
            :slug="featured.slug"
            :autoplay="autoPlayOnSwitch"
          />
        </div>

        <div class="stream__bar">
          <div class="stream__meta">
            <span class="stream__ep-tag">
              {{ playingSkeetchIntro ? 'SKEETCH EXPLAINS · UNIFIED INTRO' : `${activeSeriesLabel} · EP 0${activeSeriesIndex + 1}` }}
            </span>
            <h1 class="stream__title br-display">
              {{ playingSkeetchIntro ? 'Skeetch Explains — Unified Title Intro' : featured.title }}
            </h1>
          </div>
          <span class="stream__dur">
            {{ playingSkeetchIntro ? '0:04 · Repeatable Series Opener' : `${featured.tracks.en.duration} · ${featured.tracks.hi ? 'EN / हिन्दी' : 'EN'}` }}
          </span>
        </div>

        <div v-if="!playingSkeetchIntro" class="stream__chs" role="group" aria-label="Chapters">
          <button
            v-for="(ch, i) in featured.chapters"
            :key="ch.label"
            type="button"
            class="stream__ch"
            @click="playerRef?.seekTo(ch.time)"
          >
            <span class="stream__chn">0{{ i + 1 }}</span>
            <span class="stream__cht">{{ ch.label }}</span>
          </button>
        </div>
      </section>

      <section class="stream__shelf" aria-label="Mind Glitch series">
        <div class="stream__shelf-head">
          <h2 class="stream__shelf-title">Mind Glitch</h2>
          <span class="stream__shelf-count">{{ MIND_GLITCH_VIDEOS.length }} Episodes · 3D Psychology Shorts</span>
        </div>

        <div class="stream__grid" role="list">
          <button
            v-for="(v, idx) in MIND_GLITCH_VIDEOS"
            :key="v.slug"
            type="button"
            class="stream__card"
            :class="{ 'is-active': !playingSkeetchIntro && v.slug === activeSlug }"
            role="listitem"
            @click="selectEpisode(v.slug)"
          >
            <div class="stream__thumb">
              <img :src="v.poster" :alt="v.title" loading="lazy" />
              <div class="stream__scrim" />
              <span v-if="!playingSkeetchIntro && v.slug === activeSlug" class="stream__now">PLAYING</span>
              <span v-else class="stream__play" aria-hidden="true">▶</span>
              <span class="stream__badge">{{ v.tracks.en.duration }}</span>
            </div>
            <div class="stream__info">
              <span class="stream__card-num">EP 0{{ idx + 1 }} · MIND GLITCH</span>
              <span class="stream__card-title">{{ v.title }}</span>
            </div>
          </button>
        </div>
      </section>

      <section class="stream__shelf" aria-label="Entertrainer Originals">
        <div class="stream__shelf-head">
          <h2 class="stream__shelf-title">Entertrainer Originals</h2>
          <span class="stream__shelf-count">{{ ELEVATE_ORIGINALS_VIDEOS.length }} Episodes · EN / हिन्दी</span>
        </div>

        <div class="stream__grid" role="list">
          <button
            v-for="(v, idx) in ELEVATE_ORIGINALS_VIDEOS"
            :key="v.slug"
            type="button"
            class="stream__card"
            :class="{ 'is-active': !playingSkeetchIntro && v.slug === activeSlug }"
            role="listitem"
            @click="selectEpisode(v.slug)"
          >
            <div class="stream__thumb">
              <img :src="v.poster" :alt="v.title" loading="lazy" />
              <div class="stream__scrim" />
              <span v-if="!playingSkeetchIntro && v.slug === activeSlug" class="stream__now">PLAYING</span>
              <span v-else class="stream__play" aria-hidden="true">▶</span>
              <span class="stream__badge">{{ v.tracks.en.duration }}</span>
            </div>
            <div class="stream__info">
              <span class="stream__card-num">EP 0{{ idx + 1 }} · EN / हिन्दी</span>
              <span class="stream__card-title">{{ v.title }}</span>
            </div>
          </button>
        </div>
      </section>

      <section class="stream__shelf" aria-label="Skeetch Explains series">
        <div class="stream__shelf-head">
          <div class="stream__shelf-left">
            <h2 class="stream__shelf-title">Skeetch Explains</h2>
            <button type="button" class="stream__intro-btn" @click="playSkeetchIntro">
              ▶ Play Funny Intro
            </button>
          </div>
          <span class="stream__shelf-count">{{ SKEETCH_EXPLAINS_VIDEOS.length }} Episodes · Hand-Drawn Animated Series</span>
        </div>

        <div class="stream__grid" role="list">
          <button
            v-for="(v, idx) in SKEETCH_EXPLAINS_VIDEOS"
            :key="v.slug"
            type="button"
            class="stream__card"
            :class="{ 'is-active': !playingSkeetchIntro && v.slug === activeSlug }"
            role="listitem"
            @click="selectEpisode(v.slug)"
          >
            <div class="stream__thumb">
              <img :src="v.poster" :alt="v.title" loading="lazy" />
              <div class="stream__scrim" />
              <span v-if="!playingSkeetchIntro && v.slug === activeSlug" class="stream__now">PLAYING</span>
              <span v-else class="stream__play" aria-hidden="true">▶</span>
              <span class="stream__badge">{{ v.tracks.en.duration }}</span>
            </div>
            <div class="stream__info">
              <span class="stream__card-num">EP 0{{ idx + 1 }} · SKEETCH EXPLAINS</span>
              <span class="stream__card-title">{{ v.title }}</span>
            </div>
          </button>
        </div>
      </section>
    </div>
  </div>
</template>

<style scoped>
.stream { background: #0d0d0f; color: #f7f1e4; min-height: calc(100vh - 64px); padding: 16px var(--hub-gutter, 18px) 96px; }
.stream__wrap { max-width: 1180px; margin: 0 auto; display: grid; gap: 24px; }
.stream__stage { display: grid; gap: 12px; }
.stream__player { border-radius: 16px; overflow: hidden; box-shadow: 0 24px 60px rgba(0, 0, 0, 0.55); border: 1px solid rgba(255, 255, 255, 0.08); }
.stream__intro-vid { width: 100%; aspect-ratio: 16 / 9; display: block; background: #000; }
.stream__bar { display: flex; justify-content: space-between; align-items: baseline; gap: 16px; flex-wrap: wrap; }
.stream__meta { display: flex; align-items: baseline; gap: 10px; flex-wrap: wrap; }
.stream__ep-tag { font: 700 11px/1 var(--font-ui); letter-spacing: 0.08em; padding: 5px 8px; border-radius: 6px; background: #ffd43b; color: #121110; }
.stream__title { font-size: clamp(20px, 2.8vw, 32px); line-height: 1.1; margin: 0; color: #ffffff; }
.stream__dur { font: 600 12px/1 var(--font-ui); letter-spacing: 0.04em; color: rgba(247, 241, 228, 0.65); }
.stream__chs { display: flex; gap: 8px; overflow-x: auto; scrollbar-width: none; padding-bottom: 2px; }
.stream__chs::-webkit-scrollbar { display: none; }
.stream__ch { flex: none; display: inline-flex; align-items: baseline; gap: 7px; padding: 7px 12px; border-radius: 999px; cursor: pointer; background: rgba(255, 255, 255, 0.07); border: 1px solid rgba(255, 255, 255, 0.12); color: #f7f1e4; transition: background-color 0.15s ease, border-color 0.15s ease; }
.stream__ch:hover { background: rgba(255, 212, 59, 0.16); border-color: #ffd43b; }
.stream__chn { font: 700 11px/1 var(--font-ui); color: #ffd43b; }
.stream__cht { font: 500 12.5px/1 var(--font-ui); white-space: nowrap; }
.stream__shelf { display: grid; gap: 12px; padding-top: 8px; border-top: 1px solid rgba(255, 255, 255, 0.09); }
.stream__shelf-head { display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; }
.stream__shelf-left { display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }
.stream__shelf-title { margin: 0; font: 700 15px/1 var(--font-ui); letter-spacing: 0.06em; text-transform: uppercase; color: rgba(247, 241, 228, 0.88); }
.stream__intro-btn {
  padding: 6px 12px;
  border-radius: 999px;
  border: 1px solid rgba(255, 212, 59, 0.45);
  background: rgba(255, 212, 59, 0.12);
  color: #ffd43b;
  font: 700 11.5px/1 var(--font-ui);
  cursor: pointer;
  transition: background-color 0.15s ease;
}
.stream__intro-btn:hover { background: rgba(255, 212, 59, 0.25); }
.stream__shelf-count { font: 600 12px/1 var(--font-ui); color: rgba(247, 241, 228, 0.5); }
.stream__grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(215px, 1fr)); gap: 14px; }
.stream__card { display: grid; gap: 8px; padding: 0; background: transparent; border: none; color: inherit; text-align: left; cursor: pointer; transition: transform 0.18s ease; }
.stream__card:hover { transform: translateY(-3px); }
.stream__thumb { position: relative; aspect-ratio: 16 / 9; border-radius: 12px; overflow: hidden; background: #1a1918; border: 2px solid transparent; transition: border-color 0.18s ease, box-shadow 0.18s ease; }
.stream__card:hover .stream__thumb { border-color: rgba(255, 255, 255, 0.45); }
.stream__card.is-active .stream__thumb { border-color: #ffd43b; box-shadow: 0 0 0 3px rgba(255, 212, 59, 0.22); }
.stream__thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.stream__scrim { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0, 0, 0, 0.04) 40%, rgba(0, 0, 0, 0.65) 100%); }
.stream__play { position: absolute; inset: 0; margin: auto; width: 42px; height: 42px; border-radius: 999px; background: rgba(18, 17, 16, 0.78); border: 1.5px solid rgba(255, 255, 255, 0.8); color: #ffffff; display: grid; place-items: center; font-size: 14px; padding-left: 2px; opacity: 0; transform: scale(0.9); transition: opacity 0.16s ease, transform 0.16s ease; }
.stream__card:hover .stream__play { opacity: 1; transform: scale(1); }
.stream__now { position: absolute; top: 8px; left: 8px; padding: 4px 8px; border-radius: 6px; background: #ffd43b; color: #121110; font: 800 10px/1 var(--font-ui); letter-spacing: 0.08em; }
.stream__badge { position: absolute; right: 8px; bottom: 8px; padding: 4px 7px; border-radius: 6px; background: rgba(12, 12, 14, 0.84); color: #f7f1e4; font: 700 11px/1 var(--font-ui); }
.stream__info { display: grid; gap: 3px; padding: 0 2px; }
.stream__card-num { font: 700 11px/1 var(--font-ui); letter-spacing: 0.05em; color: rgba(247, 241, 228, 0.52); }
.stream__card.is-active .stream__card-num { color: #ffd43b; }
.stream__card-title { font: 700 13.5px/1.3 var(--font-ui); color: #f7f1e4; display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden; }
@media (max-width: 640px) { .stream__grid { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; } }
</style>
