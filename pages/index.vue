<script setup lang="ts">
import { useThemeStore } from '~/stores/theme'
import { ELEVATE_VIDEOS, MIND_GLITCH_VIDEOS, SHORT_EXPLAINER_VIDEOS, type ElevateSeriesId } from '~/content/elevate-videos'

useSeoMeta({
  title: 'Entertrainer · Videos',
  description: 'Short psychology films, explainers, and animated shorts by Naveen Jose.'
})

const theme = useThemeStore()

type FilterId = 'all' | ElevateSeriesId
const filter = ref<FilterId>('all')

const filters: Array<{ id: FilterId; label: string; count: number }> = [
  { id: 'all', label: 'All', count: ELEVATE_VIDEOS.length },
  { id: 'mind-glitch', label: 'Mind Glitch', count: MIND_GLITCH_VIDEOS.length },
  { id: 'shorts', label: 'Shorts', count: SHORT_EXPLAINER_VIDEOS.length }
]

const visibleVideos = computed(() => {
  if (filter.value === 'all') return ELEVATE_VIDEOS
  return ELEVATE_VIDEOS.filter((v) => v.series === filter.value)
})
</script>

<template>
  <div class="onepage" data-fx="off">
    <!-- Center stage: living real B&W coiled snake + contour quotes -->
    <section class="onepage__stage" aria-label="Entertrainer">
      <h1 class="dp-sr">Entertrainer Films and Explainers</h1>
      <EdSnakeQuoteHero :theme="theme.theme" />
    </section>

    <!-- Anchored single-screen bottom film dock -->
    <section class="onepage__dock" aria-label="Videos">
      <div class="ts-wrap onepage__dock-in">
        <div class="onepage__bar">
          <div class="onepage__pills" role="tablist" aria-label="Filter videos">
            <button
              v-for="f in filters"
              :key="f.id"
              type="button"
              role="tab"
              :aria-selected="filter === f.id"
              class="op-pill"
              :class="{ 'is-active': filter === f.id }"
              @click="filter = f.id"
            >
              <span>{{ f.label }}</span>
              <span class="op-pill__cnt">{{ f.count }}</span>
            </button>
          </div>
          <span class="onepage__meta">Select a film</span>
        </div>

        <div class="onepage__strip" :class="`cols-${visibleVideos.length}`">
          <NuxtLink
            v-for="video in visibleVideos"
            :key="video.slug"
            :to="`/elevate/${video.slug}`"
            class="op-tile"
            :title="`${video.title} (${video.tracks.en.duration})`"
          >
            <div class="op-tile__media">
              <img
                :src="video.poster"
                :alt="video.title"
                width="320"
                height="180"
                class="op-tile__img"
              />
              <span class="op-tile__play" aria-hidden="true">
                <svg viewBox="0 0 24 24" width="14" height="14"><path d="M8 5.5v13l10-6.5z" fill="currentColor" /></svg>
              </span>
              <span class="op-tile__dur">{{ video.tracks.en.duration }}</span>
            </div>
            <span class="op-tile__title">{{ video.title }}</span>
          </NuxtLink>
        </div>
      </div>
    </section>
  </div>
</template>

<style scoped>
/* Strict single-viewport home page — zero vertical scrolling */
.onepage {
  height: calc(100dvh - var(--ts-nav-h));
  overflow: hidden;
  display: flex;
  flex-direction: column;
  background: var(--paper);
  color: var(--ink);
}

.onepage__stage {
  flex: 1 1 auto;
  min-height: 0;
  display: grid;
  place-items: center;
  padding: 6px var(--ts-gut);
  overflow: hidden;
}

.onepage__dock {
  flex: 0 0 auto;
  border-top: 1px solid var(--line);
  background: color-mix(in srgb, var(--paper) 94%, var(--surface));
  padding: 10px 0 max(12px, env(safe-area-inset-bottom, 0px));
}

.onepage__dock-in {
  display: grid;
  gap: 10px;
}

.onepage__bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.onepage__pills {
  display: flex;
  align-items: center;
  gap: 6px;
}

.op-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 30px;
  padding: 0 12px;
  border-radius: 999px;
  border: 1px solid var(--line-strong);
  background: transparent;
  color: var(--ink-soft);
  font: 500 12px/1 var(--font-ui);
  cursor: pointer;
  white-space: nowrap;
  transition: background-color 150ms ease, color 150ms ease, border-color 150ms ease;
}
.op-pill:hover {
  border-color: var(--ink);
  color: var(--ink);
}
.op-pill.is-active {
  background: var(--accent);
  border-color: var(--accent);
  color: var(--accent-ink);
}
.op-pill__cnt {
  font: 500 10px/1 var(--font-mono);
  opacity: 0.72;
}

.onepage__meta {
  font: 500 10.5px/1 var(--font-mono);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--muted);
  white-space: nowrap;
}

/* Desktop: every single visible film fits side-by-side inside the viewport */
.onepage__strip {
  display: grid;
  grid-template-columns: repeat(8, minmax(0, 1fr));
  gap: 10px;
}
.onepage__strip.cols-5 {
  grid-template-columns: repeat(5, minmax(0, 1fr));
}
.onepage__strip.cols-3 {
  grid-template-columns: repeat(3, minmax(0, 1fr));
  max-width: 680px;
}

.op-tile {
  display: grid;
  gap: 6px;
  text-decoration: none;
  color: var(--ink);
  min-width: 0;
  transition: transform 180ms var(--ts-ease);
}
.op-tile:hover {
  transform: translateY(-2px);
}

.op-tile__media {
  position: relative;
  aspect-ratio: 16 / 9;
  border-radius: 8px;
  overflow: hidden;
  border: 1px solid var(--line-strong);
  background: #000;
  transition: border-color 160ms ease;
}
.op-tile:hover .op-tile__media {
  border-color: var(--ink);
}

.op-tile__img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 300ms var(--ts-ease);
}
.op-tile:hover .op-tile__img {
  transform: scale(1.06);
}

.op-tile__play {
  position: absolute;
  left: 50%;
  top: 50%;
  transform: translate(-50%, -50%) scale(0.88);
  width: 30px;
  height: 30px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.94);
  color: #000;
  display: grid;
  place-items: center;
  opacity: 0;
  transition: opacity 160ms ease, transform 160ms var(--ts-ease);
}
.op-tile:hover .op-tile__play {
  opacity: 1;
  transform: translate(-50%, -50%) scale(1);
}

.op-tile__dur {
  position: absolute;
  right: 5px;
  bottom: 5px;
  padding: 2px 5px;
  border-radius: 4px;
  background: rgba(0, 0, 0, 0.78);
  color: #FFFFFF;
  font: 500 9.5px/1 var(--font-mono);
}

.op-tile__title {
  font: 500 11.5px/1.22 var(--font-ui);
  color: var(--ink-soft);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  transition: color 150ms ease;
}
.op-tile:hover .op-tile__title {
  color: var(--ink);
}

@media (max-width: 1080px) {
  .onepage__strip,
  .onepage__strip.cols-5,
  .onepage__strip.cols-3 {
    display: flex;
    overflow-x: auto;
    gap: 10px;
    padding-bottom: 2px;
    max-width: none;
    scroll-snap-type: x proximity;
    scrollbar-width: none;
  }
  .onepage__strip::-webkit-scrollbar { display: none; }
  .op-tile {
    flex: 0 0 148px;
    scroll-snap-align: start;
  }
}

@media (max-width: 640px) {
  .onepage__meta { display: none; }
  .onepage__dock { padding: 8px 0 max(10px, env(safe-area-inset-bottom, 0px)); }
  .op-tile { flex: 0 0 132px; }
}
</style>
