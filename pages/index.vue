<script setup lang="ts">
import { ELEVATE_VIDEOS, MIND_GLITCH_VIDEOS, SHORT_EXPLAINER_VIDEOS, type ElevateSeriesId } from '~/content/elevate-videos'

useSeoMeta({
  title: 'Entertrainer · Videos',
  description: 'Short psychology films, explainers, and animated shorts by Naveen Jose.'
})

type FilterId = 'all' | ElevateSeriesId
const filter = ref<FilterId>('all')

const filters: Array<{ id: FilterId; label: string; count: number }> = [
  { id: 'all', label: 'All', count: ELEVATE_VIDEOS.length },
  { id: 'mind-glitch', label: 'Mind Glitch', count: MIND_GLITCH_VIDEOS.length },
  { id: 'shorts', label: 'Explainers & Shorts', count: SHORT_EXPLAINER_VIDEOS.length }
]

const showMindGlitch = computed(() => filter.value === 'all' || filter.value === 'mind-glitch')
const showShorts = computed(() => filter.value === 'all' || filter.value === 'shorts')
const mgFeatured = computed(() => MIND_GLITCH_VIDEOS[0]!)
const mgRest = computed(() => MIND_GLITCH_VIDEOS.slice(1))
</script>

<template>
  <div class="vid-home" data-fx="off">
    <section class="vid-hero ts-wrap" aria-label="Entertrainer">
      <EdSnakeQuoteHero />

      <div class="vid-hero__foot">
        <h1 class="vid-hero__title">Films &amp; Explainers</h1>
        <p class="vid-meta">{{ ELEVATE_VIDEOS.length }} videos · EN &amp; हिन्दी</p>

        <div class="vid-filters" role="tablist" aria-label="Filter videos">
          <button
            v-for="f in filters"
            :key="f.id"
            type="button"
            role="tab"
            :aria-selected="filter === f.id"
            class="vid-pill"
            :class="{ 'is-active': filter === f.id }"
            @click="filter = f.id"
          >
            <span>{{ f.label }}</span>
            <span class="vid-pill__cnt">{{ f.count }}</span>
          </button>
        </div>

        <a href="#videos" class="vid-scroll-cue" aria-label="Scroll to videos">
          <svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M6 9l6 6 6-6" />
          </svg>
        </a>
      </div>
    </section>

    <div id="videos" class="vid-catalog">
      <section v-if="showMindGlitch" class="vid-section ts-wrap" aria-label="Mind Glitch">
        <div class="vid-sec-head">
          <h2 class="vid-sec-title">Mind Glitch</h2>
          <span class="vid-meta">5 shorts · EN / हिन्दी</span>
        </div>

        <NuxtLink :to="`/elevate/${mgFeatured.slug}`" class="vid-feat">
          <div class="vid-feat__media">
            <img
              :src="mgFeatured.poster"
              :alt="mgFeatured.title"
              width="1280"
              height="720"
              class="vid-feat__img"
            />
            <span class="vid-play" aria-hidden="true">
              <svg viewBox="0 0 24 24" width="22" height="22"><path d="M8 5.5v13l10-6.5z" fill="currentColor" /></svg>
            </span>
            <span class="vid-dur">{{ mgFeatured.tracks.en.duration }}</span>
          </div>

          <div class="vid-feat__info">
            <span class="vid-meta">{{ mgFeatured.seriesLabel }} · EN / हिन्दी</span>
            <h3 class="vid-feat__title">{{ mgFeatured.title }}</h3>
            <p class="vid-feat__dek">{{ mgFeatured.dek }}</p>
            <span class="vid-feat__cta">
              <span>Watch now</span>
              <EdSignalIcon name="arrow" class="vid-arr" />
            </span>
          </div>
        </NuxtLink>

        <div class="vid-grid vid-grid--2">
          <NuxtLink
            v-for="video in mgRest"
            :key="video.slug"
            :to="`/elevate/${video.slug}`"
            class="vid-card"
          >
            <div class="vid-card__media">
              <img
                :src="video.poster"
                :alt="video.title"
                width="640"
                height="360"
                loading="lazy"
                class="vid-card__img"
              />
              <span class="vid-play vid-play--sm" aria-hidden="true">
                <svg viewBox="0 0 24 24" width="18" height="18"><path d="M8 5.5v13l10-6.5z" fill="currentColor" /></svg>
              </span>
              <span class="vid-dur">{{ video.tracks.en.duration }}</span>
            </div>

            <div class="vid-card__body">
              <span class="vid-meta vid-card__k">{{ video.seriesLabel }} · EN / हिन्दी</span>
              <h3 class="vid-card__title">{{ video.title }}</h3>
              <p class="vid-card__dek">{{ video.dek }}</p>
            </div>
          </NuxtLink>
        </div>
      </section>

      <section v-if="showShorts" class="vid-section ts-wrap" aria-label="Explainers and Shorts">
        <div class="vid-sec-head">
          <h2 class="vid-sec-title">Explainers &amp; Shorts</h2>
          <span class="vid-meta">3 videos · EN</span>
        </div>

        <div class="vid-grid vid-grid--3">
          <NuxtLink
            v-for="video in SHORT_EXPLAINER_VIDEOS"
            :key="video.slug"
            :to="`/elevate/${video.slug}`"
            class="vid-card"
          >
            <div class="vid-card__media">
              <img
                :src="video.poster"
                :alt="video.title"
                width="640"
                height="360"
                loading="lazy"
                class="vid-card__img"
              />
              <span class="vid-play vid-play--sm" aria-hidden="true">
                <svg viewBox="0 0 24 24" width="18" height="18"><path d="M8 5.5v13l10-6.5z" fill="currentColor" /></svg>
              </span>
              <span class="vid-dur">{{ video.tracks.en.duration }}</span>
            </div>

            <div class="vid-card__body">
              <span class="vid-meta vid-card__k">{{ video.seriesLabel }} · EN</span>
              <h3 class="vid-card__title">{{ video.title }}</h3>
              <p class="vid-card__dek">{{ video.dek }}</p>
            </div>
          </NuxtLink>
        </div>
      </section>
    </div>
  </div>
</template>

<style scoped>
.vid-home {
  background: var(--paper);
  color: var(--ink);
  padding: 0 0 clamp(64px, 7vw, 96px);
}

.vid-meta {
  margin: 0;
  font: 500 11px/1.3 var(--font-mono);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--muted);
}

/* Full-focus centered snake hero */
.vid-hero {
  min-height: calc(100svh - var(--ts-nav-h));
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
  gap: clamp(10px, 1.8vw, 18px);
  padding-block: clamp(12px, 2.5vw, 28px) clamp(24px, 3.6vw, 40px);
  border-bottom: 1px solid var(--line);
}

.vid-hero__foot {
  display: grid;
  justify-items: center;
  gap: 10px;
  margin-top: clamp(-36px, -4vw, -20px);
  position: relative;
  z-index: 2;
}
.vid-hero__title {
  margin: 0;
  font: 700 clamp(28px, 3.6vw, 44px)/1.02 var(--font-display);
  letter-spacing: -0.03em;
  color: var(--ink);
}

.vid-filters {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 8px;
  margin-top: 6px;
}
.vid-pill {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  min-height: 40px;
  padding: 0 16px;
  border-radius: 999px;
  border: 1px solid var(--line-strong);
  background: var(--paper);
  color: var(--ink-soft);
  font: 500 13.5px/1 var(--font-ui);
  cursor: pointer;
  transition: background-color 160ms ease, color 160ms ease, border-color 160ms ease;
}
.vid-pill:hover {
  border-color: var(--ink);
  color: var(--ink);
}
.vid-pill.is-active {
  background: var(--accent);
  border-color: var(--accent);
  color: var(--accent-ink);
}
.vid-pill__cnt {
  font: 500 11px/1 var(--font-mono);
  opacity: 0.72;
}

.vid-scroll-cue {
  margin-top: 4px;
  width: 36px;
  height: 36px;
  border-radius: 50%;
  display: grid;
  place-items: center;
  color: var(--muted);
  text-decoration: none;
  animation: cue-float 2.8s ease-in-out infinite;
  transition: color 150ms ease;
}
.vid-scroll-cue:hover { color: var(--ink); }
@keyframes cue-float {
  0%, 100% { transform: translateY(0); }
  50% { transform: translateY(5px); }
}

.vid-catalog {
  scroll-margin-top: var(--ts-nav-h);
}

.vid-section {
  display: grid;
  gap: clamp(18px, 2.4vw, 24px);
  padding-top: clamp(36px, 4.5vw, 56px);
}
.vid-sec-head {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 8px 16px;
  padding-bottom: 12px;
  border-bottom: 1px solid var(--line);
}
.vid-sec-title {
  margin: 0;
  font: 700 clamp(22px, 2.4vw, 28px)/1.1 var(--font-display);
  letter-spacing: -0.025em;
  color: var(--ink);
}

/* Featured lead screening */
.vid-feat {
  display: grid;
  grid-template-columns: 1.45fr 1fr;
  gap: clamp(20px, 3vw, 40px);
  align-items: center;
  text-decoration: none;
  color: var(--ink);
  padding: clamp(12px, 1.4vw, 18px);
  border-radius: 18px;
  border: 1px solid var(--line);
  background: var(--surface-elevated);
  transition: border-color 200ms ease, transform 220ms var(--ts-ease), box-shadow 220ms ease;
}
.vid-feat:hover {
  border-color: var(--ink);
  transform: translateY(-2px);
  box-shadow: var(--shadow-card-hover);
}
.vid-feat__media {
  position: relative;
  aspect-ratio: 16 / 9;
  border-radius: 12px;
  overflow: hidden;
  background: #000;
}
.vid-feat__img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 380ms var(--ts-ease);
}
.vid-feat:hover .vid-feat__img { transform: scale(1.03); }

.vid-feat__info {
  display: grid;
  gap: 12px;
  padding: 6px 8px 6px 0;
  justify-items: start;
}
.vid-feat__title {
  margin: 0;
  font: 700 clamp(26px, 3.2vw, 40px)/1.04 var(--font-display);
  letter-spacing: -0.03em;
  color: var(--ink);
}
.vid-feat__dek {
  margin: 0;
  font: 400 15px/1.55 var(--font-ui);
  color: var(--ink-soft);
}
.vid-feat__cta {
  margin-top: 4px;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  min-height: 42px;
  padding: 0 20px;
  border-radius: 999px;
  background: var(--accent);
  color: var(--accent-ink);
  font: 600 13.5px/1 var(--font-ui);
}
.vid-arr {
  width: 14px;
  height: 14px;
  transition: transform 180ms var(--ts-ease);
}
.vid-feat:hover .vid-arr { transform: translateX(3px); }

/* Balanced Poster Grids */
.vid-grid {
  display: grid;
  gap: clamp(16px, 2vw, 24px);
}
.vid-grid--2 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.vid-grid--3 { grid-template-columns: repeat(3, minmax(0, 1fr)); }

.vid-card {
  display: grid;
  align-content: start;
  gap: 12px;
  text-decoration: none;
  color: var(--ink);
  padding: 10px;
  border-radius: 14px;
  border: 1px solid var(--line);
  background: var(--surface-elevated);
  transition: border-color 180ms ease, transform 200ms var(--ts-ease), box-shadow 200ms ease;
}
.vid-card:hover {
  border-color: var(--ink);
  transform: translateY(-2px);
  box-shadow: var(--shadow-card);
}
.vid-card__media {
  position: relative;
  aspect-ratio: 16 / 9;
  border-radius: 9px;
  overflow: hidden;
  background: #000;
}
.vid-card__img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 360ms var(--ts-ease);
}
.vid-card:hover .vid-card__img { transform: scale(1.04); }

.vid-card__body {
  display: grid;
  gap: 6px;
  padding: 0 4px 6px;
}
.vid-card__k { font-size: 10.5px; }
.vid-card__title {
  margin: 0;
  font: 700 clamp(17px, 1.5vw, 21px)/1.18 var(--font-display);
  letter-spacing: -0.02em;
  color: var(--ink);
}
.vid-card__dek {
  margin: 0;
  font: 400 13.5px/1.45 var(--font-ui);
  color: var(--ink-soft);
}

/* Shared play & duration overlays */
.vid-play {
  position: absolute;
  left: 50%;
  top: 50%;
  transform: translate(-50%, -50%) scale(0.94);
  width: 56px;
  height: 56px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.94);
  color: #000;
  display: grid;
  place-items: center;
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.45);
  opacity: 0.92;
  transition: transform 200ms var(--ts-ease), opacity 200ms ease;
}
.vid-play--sm {
  width: 46px;
  height: 46px;
  opacity: 0;
}
.vid-feat:hover .vid-play,
.vid-card:hover .vid-play--sm {
  opacity: 1;
  transform: translate(-50%, -50%) scale(1.04);
}
.vid-dur {
  position: absolute;
  right: 10px;
  bottom: 10px;
  padding: 4px 8px;
  border-radius: 6px;
  background: rgba(0, 0, 0, 0.78);
  color: #FFFFFF;
  font: 500 11px/1 var(--font-mono);
  letter-spacing: 0.04em;
}

@media (max-width: 980px) {
  .vid-feat { grid-template-columns: 1fr; }
  .vid-feat__info { padding: 4px 6px 6px; }
  .vid-grid--3 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 640px) {
  .vid-hero { min-height: auto; padding-block: 16px 32px; }
  .vid-hero__foot { margin-top: -12px; }
  .vid-grid--2,
  .vid-grid--3 { grid-template-columns: 1fr; }
}
@media (prefers-reduced-motion: reduce) {
  .vid-scroll-cue { animation: none; }
}
html[data-reduce-motion="on"] .vid-scroll-cue { animation: none; }
</style>
