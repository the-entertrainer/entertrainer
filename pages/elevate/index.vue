<script setup lang="ts">
import { ELEVATE_VIDEOS, type ElevateVideo } from '~/content/elevate-videos'

useSeoMeta({
  title: 'Elevate · Entertrainer',
  description: 'Watch short animated explainers on how the mind works, language, physics, and everyday illusions.',
  ogTitle: 'Elevate · Entertrainer',
  ogDescription: 'Short animated explainers on Mind and Universe.',
  ogUrl: 'https://entertrainer.in/elevate',
  ogImage: 'https://entertrainer.in/videos/elevate/you-are-not-lazy-you-are-helping-the-universe-extend-its-life-poster.jpg'
})

type FilterKey = 'All' | 'Mind' | 'Universe' | 'My List'
const LIST_KEY = 'et-elevate-mylist'
const PROG_KEY = 'et-elevate-progress'

const filter = ref<FilterKey>('All')
const featured = ref<ElevateVideo>(ELEVATE_VIDEOS[0]!)
const sheetEpisode = ref<ElevateVideo | null>(null)
const myList = ref<string[]>([])
const progressMap = ref<Record<string, number>>({})
const copiedSlug = ref<string | null>(null)

function hydrateState() {
  if (!import.meta.client) return
  try { myList.value = JSON.parse(localStorage.getItem(LIST_KEY) || '[]') } catch { myList.value = [] }
  try { progressMap.value = JSON.parse(localStorage.getItem(PROG_KEY) || '{}') } catch { progressMap.value = {} }
}

function isInList(slug: string) {
  return myList.value.includes(slug)
}

function toggleList(slug: string) {
  if (!import.meta.client) return
  const next = new Set(myList.value)
  if (next.has(slug)) next.delete(slug)
  else next.add(slug)
  myList.value = [...next]
  try { localStorage.setItem(LIST_KEY, JSON.stringify(myList.value)) } catch { /* ignore */ }
}

function onVideoProgress(slug: string, e: Event) {
  if (!import.meta.client) return
  const v = e.target as HTMLVideoElement
  if (!v.duration) return
  const pct = Math.min(1, Math.max(0.05, v.currentTime / v.duration))
  progressMap.value = { ...progressMap.value, [slug]: pct }
  try { localStorage.setItem(PROG_KEY, JSON.stringify(progressMap.value)) } catch { /* ignore */ }
}

async function shareEpisode(ep: ElevateVideo) {
  if (!import.meta.client) return
  const url = `${window.location.origin}/elevate/${ep.slug}`
  try {
    if (navigator.share) {
      await navigator.share({ title: ep.title, text: ep.dek, url })
      return
    }
    await navigator.clipboard.writeText(url)
    copiedSlug.value = ep.slug
    setTimeout(() => { copiedSlug.value = null }, 2000)
  } catch { /* ignore */ }
}

const continueWatching = computed(() =>
  ELEVATE_VIDEOS.filter((v) => (progressMap.value[v.slug] ?? 0) > 0 && (progressMap.value[v.slug] ?? 0) < 0.96)
)
const savedEpisodes = computed(() => ELEVATE_VIDEOS.filter((v) => myList.value.includes(v.slug)))
const mindEpisodes = computed(() => ELEVATE_VIDEOS.filter((v) => v.category === 'Mind'))
const universeEpisodes = computed(() => ELEVATE_VIDEOS.filter((v) => v.category === 'Universe'))

const filteredEpisodes = computed(() => {
  if (filter.value === 'Mind') return mindEpisodes.value
  if (filter.value === 'Universe') return universeEpisodes.value
  if (filter.value === 'My List') return savedEpisodes.value
  return ELEVATE_VIDEOS
})

const moreLikeSheet = computed(() =>
  sheetEpisode.value ? ELEVATE_VIDEOS.filter((v) => v.slug !== sheetEpisode.value!.slug).slice(0, 6) : []
)

function openSheet(ep: ElevateVideo) {
  sheetEpisode.value = ep
  featured.value = ep
}
function closeSheet() {
  sheetEpisode.value = null
}
function onKey(e: KeyboardEvent) {
  if (e.key === 'Escape' && sheetEpisode.value) closeSheet()
}

onMounted(() => {
  hydrateState()
  window.addEventListener('keydown', onKey)
})
onBeforeUnmount(() => window.removeEventListener('keydown', onKey))
</script>

<template>
  <div class="nfapp">
    <div class="nfapp__shell">
      <!-- Netflix Mobile Top Category Pill Strip -->
      <div class="nfapp__pills" role="tablist" aria-label="Filter videos">
        <button
          v-for="cat in (['All', 'Mind', 'Universe', 'My List'] as const)"
          :key="cat"
          type="button"
          role="tab"
          class="nfapp__pill br-meta"
          :aria-selected="filter === cat"
          :class="{ 'is-on': filter === cat }"
          @click="filter = cat"
        >
          {{ cat }}<template v-if="cat === 'My List' && savedEpisodes.length"> ({{ savedEpisodes.length }})</template>
        </button>
      </div>

      <!-- Netflix Mobile Signature Tall Rounded Featured Poster Card -->
      <section v-if="filter !== 'My List' || savedEpisodes.length" class="nfapp__billboard" aria-label="Featured video">
        <div class="nfapp__hero-card">
          <EdEditorialImage class="nfapp__hero-img" :src="featured.poster" :alt="featured.title" />
          <div class="nfapp__hero-scrim" aria-hidden="true" />
          <div class="nfapp__hero-content">
            <span class="nfapp__hero-kicker br-meta">
              <svg class="nfapp__mini-mark" viewBox="0 0 24 24" aria-hidden="true">
                <circle cx="12" cy="12" r="11" fill="#FFD43B" />
                <path d="M7.5 12.2 H16.5 c0 -2.7 -2 -4.9 -4.5 -4.9 s-4.7 2.2 -4.7 4.9 2.1 4.9 4.7 4.9 c1.6 0 2.9-.7 3.8-1.8" fill="none" stroke="#12110F" stroke-width="2.1" stroke-linecap="round" />
              </svg>
              <span>Elevate Original</span>
            </span>
            <h1 class="nfapp__hero-title br-display">{{ featured.title }}</h1>
            <p class="nfapp__hero-tags br-meta">
              <span>{{ featured.category }}</span>
              <span aria-hidden="true">&middot;</span>
              <span>Animated Explainer</span>
              <span aria-hidden="true">&middot;</span>
              <span>{{ featured.duration }}</span>
            </p>
            <p class="nfapp__hero-dek">{{ featured.dek }}</p>
            <div class="nfapp__hero-actions">
              <button type="button" class="nfapp__btn nfapp__btn--play" @click="openSheet(featured)">
                <svg class="nfapp__ico" viewBox="0 0 24 24" aria-hidden="true">
                  <polygon points="6,4 20,12 6,20" fill="currentColor" />
                </svg>
                <span>Play</span>
              </button>
              <button type="button" class="nfapp__btn nfapp__btn--list" :aria-pressed="isInList(featured.slug)" @click="toggleList(featured.slug)">
                <svg v-if="isInList(featured.slug)" class="nfapp__ico" viewBox="0 0 24 24" aria-hidden="true">
                  <path d="M20 6L9 17l-5-5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" />
                </svg>
                <svg v-else class="nfapp__ico" viewBox="0 0 24 24" aria-hidden="true">
                  <path d="M12 5v14M5 12h14" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" />
                </svg>
                <span>{{ isInList(featured.slug) ? 'My List' : 'My List' }}</span>
              </button>
            </div>
          </div>
        </div>
      </section>

      <!-- Filtered View (Mind / Universe / My List) -->
      <section v-if="filter !== 'All'" class="nfapp__section" :aria-label="filter">
        <h2 class="nfapp__row-title">{{ filter }}</h2>
        <div v-if="filteredEpisodes.length === 0" class="nfapp__empty">
          <p>Nothing saved in My List yet. Tap My List on any episode to keep it here.</p>
        </div>
        <div v-else class="nfapp__grid">
          <button
            v-for="ep in filteredEpisodes"
            :key="ep.slug"
            type="button"
            class="nfapp__tile"
            @mouseenter="featured = ep"
            @click="openSheet(ep)"
          >
            <div class="nfapp__thumb">
              <EdEditorialImage :src="ep.poster" :alt="ep.title" />
              <span class="nfapp__dur br-meta">{{ ep.duration }}</span>
              <span class="nfapp__play-ring" aria-hidden="true">
                <svg viewBox="0 0 24 24" width="20" height="20">
                  <polygon points="7,4 20,12 7,20" fill="currentColor" />
                </svg>
              </span>
            </div>
            <div class="nfapp__tile-meta">
              <span class="nfapp__tile-cat br-meta">{{ ep.category }}</span>
              <span class="nfapp__tile-title">{{ ep.title }}</span>
            </div>
          </button>
        </div>
      </section>

      <!-- Default Netflix Mobile Swimlanes -->
      <template v-else>
        <!-- Continue Watching (when user has watched part of any video) -->
        <section v-if="continueWatching.length" class="nfapp__section" aria-label="Continue Watching">
          <h2 class="nfapp__row-title">Continue Watching</h2>
          <div class="nfapp__rail">
            <button
              v-for="ep in continueWatching"
              :key="ep.slug"
              type="button"
              class="nfapp__tile nfapp__tile--cw"
              @click="openSheet(ep)"
            >
              <div class="nfapp__thumb">
                <EdEditorialImage :src="ep.poster" :alt="ep.title" />
                <span class="nfapp__play-ring is-visible" aria-hidden="true">
                  <svg viewBox="0 0 24 24" width="20" height="20">
                    <polygon points="7,4 20,12 7,20" fill="currentColor" />
                  </svg>
                </span>
                <span class="nfapp__prog-track" aria-hidden="true">
                  <span class="nfapp__prog-fill" :style="{ width: `${Math.round((progressMap[ep.slug] || 0.2) * 100)}%` }" />
                </span>
              </div>
              <div class="nfapp__tile-meta">
                <span class="nfapp__tile-title">{{ ep.title }}</span>
              </div>
            </button>
          </div>
        </section>

        <!-- Top 10 on Entertrainer (Netflix signature giant outlined numerals) -->
        <section class="nfapp__section" aria-label="Top 10 on Entertrainer">
          <h2 class="nfapp__row-title">Top 10 on Entertrainer</h2>
          <div class="nfapp__rail nfapp__rail--top10">
            <button
              v-for="(ep, idx) in ELEVATE_VIDEOS"
              :key="ep.slug"
              type="button"
              class="nfapp__top10-item"
              @mouseenter="featured = ep"
              @click="openSheet(ep)"
            >
              <span class="nfapp__rank br-display" aria-hidden="true">{{ idx + 1 }}</span>
              <span class="nfapp__top10-card">
                <EdEditorialImage :src="ep.poster" :alt="ep.title" />
                <span class="nfapp__dur br-meta">{{ ep.duration }}</span>
                <span class="nfapp__top10-title">{{ ep.title }}</span>
              </span>
            </button>
          </div>
        </section>

        <!-- Mind Row -->
        <section class="nfapp__section" aria-label="Mind — How we think">
          <h2 class="nfapp__row-title">Mind · How we think</h2>
          <div class="nfapp__rail">
            <button
              v-for="ep in mindEpisodes"
              :key="ep.slug"
              type="button"
              class="nfapp__tile"
              @mouseenter="featured = ep"
              @click="openSheet(ep)"
            >
              <div class="nfapp__thumb">
                <EdEditorialImage :src="ep.poster" :alt="ep.title" />
                <span class="nfapp__dur br-meta">{{ ep.duration }}</span>
                <span class="nfapp__play-ring" aria-hidden="true">
                  <svg viewBox="0 0 24 24" width="20" height="20">
                    <polygon points="7,4 20,12 7,20" fill="currentColor" />
                  </svg>
                </span>
              </div>
              <div class="nfapp__tile-meta">
                <span class="nfapp__tile-title">{{ ep.title }}</span>
              </div>
            </button>
          </div>
        </section>

        <!-- Universe Row -->
        <section class="nfapp__section" aria-label="Universe — Physics and logic">
          <h2 class="nfapp__row-title">Universe · Physics &amp; logic</h2>
          <div class="nfapp__rail">
            <button
              v-for="ep in universeEpisodes"
              :key="ep.slug"
              type="button"
              class="nfapp__tile"
              @mouseenter="featured = ep"
              @click="openSheet(ep)"
            >
              <div class="nfapp__thumb">
                <EdEditorialImage :src="ep.poster" :alt="ep.title" />
                <span class="nfapp__dur br-meta">{{ ep.duration }}</span>
                <span class="nfapp__play-ring" aria-hidden="true">
                  <svg viewBox="0 0 24 24" width="20" height="20">
                    <polygon points="7,4 20,12 7,20" fill="currentColor" />
                  </svg>
                </span>
              </div>
              <div class="nfapp__tile-meta">
                <span class="nfapp__tile-title">{{ ep.title }}</span>
              </div>
            </button>
          </div>
        </section>
      </template>
    </div>

    <!-- Netflix Mobile Bottom-Sheet / Theater Detail Modal -->
    <div v-if="sheetEpisode" class="nfsheet" role="dialog" aria-modal="true" :aria-label="sheetEpisode.title" @click.self="closeSheet">
      <div class="nfsheet__panel">
        <div class="nfsheet__grab" aria-hidden="true" />
        <button type="button" class="nfsheet__close" aria-label="Close player" @click="closeSheet">
          <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">
            <path d="M18 6L6 18M6 6l12 12" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" />
          </svg>
        </button>

        <div class="nfsheet__stage">
          <video
            :key="sheetEpisode.slug"
            class="nfsheet__video"
            :src="sheetEpisode.video"
            :poster="sheetEpisode.poster"
            controls
            autoplay
            playsinline
            @timeupdate="onVideoProgress(sheetEpisode.slug, $event)"
          />
        </div>

        <div class="nfsheet__body">
          <div class="nfsheet__meta br-meta">
            <span>{{ sheetEpisode.category }}</span>
            <span aria-hidden="true">&middot;</span>
            <span>{{ sheetEpisode.duration }}</span>
            <span aria-hidden="true">&middot;</span>
            <span>HD 16:9</span>
          </div>
          <h2 class="nfsheet__title br-display">{{ sheetEpisode.title }}</h2>
          <p class="nfsheet__dek">{{ sheetEpisode.dek }}</p>

          <div class="nfsheet__icons">
            <button type="button" class="nfsheet__icon-btn" :aria-pressed="isInList(sheetEpisode.slug)" @click="toggleList(sheetEpisode.slug)">
              <svg v-if="isInList(sheetEpisode.slug)" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">
                <path d="M20 6L9 17l-5-5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" />
              </svg>
              <svg v-else viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">
                <path d="M12 5v14M5 12h14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" />
              </svg>
              <span class="br-meta">{{ isInList(sheetEpisode.slug) ? 'Saved' : 'My List' }}</span>
            </button>

            <button type="button" class="nfsheet__icon-btn" @click="shareEpisode(sheetEpisode)">
              <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">
                <path d="M4 12v7a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7M16 6l-4-4-4 4M12 2v13" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
              </svg>
              <span class="br-meta">{{ copiedSlug === sheetEpisode.slug ? 'Copied' : 'Share' }}</span>
            </button>

            <NuxtLink :to="`/elevate/${sheetEpisode.slug}`" class="nfsheet__icon-btn" @click="closeSheet">
              <svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true">
                <path d="M15 3h6v6M9 21H3v-6M21 3l-7 7M3 21l7-7" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
              </svg>
              <span class="br-meta">Full Page</span>
            </NuxtLink>
          </div>

          <div class="nfsheet__more">
            <h3 class="nfsheet__more-head br-meta">More Like This</h3>
            <div class="nfsheet__more-grid">
              <button
                v-for="ep in moreLikeSheet"
                :key="ep.slug"
                type="button"
                class="nfsheet__mini"
                @click="openSheet(ep)"
              >
                <div class="nfsheet__mini-thumb">
                  <EdEditorialImage :src="ep.poster" :alt="ep.title" />
                  <span class="nfapp__dur br-meta">{{ ep.duration }}</span>
                </div>
                <span class="nfsheet__mini-title">{{ ep.title }}</span>
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.nfapp {
  background: var(--paper);
  color: var(--ink);
  min-height: calc(100dvh - var(--nav-h, 55px));
  padding-bottom: 84px;
}
.nfapp__shell {
  max-width: 1240px;
  margin: 0 auto;
  padding: 18px var(--hub-gutter, 21px) 0;
}

/* Netflix Mobile Category Pill Strip */
.nfapp__pills {
  display: flex;
  gap: 8px;
  overflow-x: auto;
  padding-bottom: 16px;
  scrollbar-width: none;
}
.nfapp__pills::-webkit-scrollbar { display: none; }
.nfapp__pill {
  flex: none;
  padding: 9px 16px;
  min-height: 36px;
  border-radius: 999px;
  border: 1px solid var(--line-strong);
  background: transparent;
  color: var(--ink);
  cursor: pointer;
  transition: background-color 0.16s ease, border-color 0.16s ease, color 0.16s ease;
}
.nfapp__pill.is-on {
  background: var(--ink);
  color: var(--paper);
  border-color: var(--ink);
}

/* Netflix Mobile Signature Rounded Hero Poster Card */
.nfapp__billboard { margin-bottom: 32px; }
.nfapp__hero-card {
  position: relative;
  border-radius: 18px;
  overflow: hidden;
  border: 1px solid var(--line-strong);
  background: var(--br-ink);
  min-height: clamp(430px, 60vh, 540px);
  display: flex;
  align-items: flex-end;
  box-shadow: 0 20px 44px -24px rgba(18, 17, 15, 0.45);
}
.nfapp__hero-img { object-fit: cover;
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
}
.nfapp__hero-scrim {
  position: absolute;
  inset: 0;
  background: linear-gradient(
    180deg,
    rgba(18, 17, 15, 0.12) 0%,
    rgba(18, 17, 15, 0.42) 48%,
    rgba(18, 17, 15, 0.94) 100%
  );
}
.nfapp__hero-content {
  position: relative;
  z-index: 2;
  width: 100%;
  padding: clamp(20px, 4vw, 40px);
  color: #F7F1E4;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
}
@media (min-width: 860px) {
  .nfapp__hero-content {
    align-items: flex-start;
    text-align: left;
    max-width: 640px;
  }
}
.nfapp__hero-kicker {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  color: #FFD43B;
  margin-bottom: 10px;
}
.nfapp__mini-mark { width: 18px; height: 18px; flex: none; display: block; }
.nfapp__hero-title {
  font-size: clamp(32px, 5vw, 56px);
  line-height: 0.98;
  margin: 0;
  color: #FFFFFF;
}
.nfapp__hero-tags {
  display: inline-flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 8px;
  margin: 12px 0 0;
  color: rgba(247, 241, 228, 0.8);
}
.nfapp__hero-dek {
  margin: 12px 0 22px;
  max-width: 48ch;
  font: 400 15px/1.55 var(--font-ui);
  color: rgba(247, 241, 228, 0.86);
}
.nfapp__hero-actions {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
  width: 100%;
  max-width: 340px;
}
.nfapp__btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  min-height: 44px;
  padding: 0 18px;
  border-radius: 8px;
  border: 0;
  font: 600 15px/1 var(--font-ui);
  cursor: pointer;
  transition: transform 0.14s ease, opacity 0.14s ease;
}
.nfapp__btn:active { transform: scale(0.97); }
.nfapp__btn--play { background: #FFD43B; color: #12110F; }
.nfapp__btn--list { background: rgba(247, 241, 228, 0.18); color: #F7F1E4; backdrop-filter: blur(8px); }
.nfapp__ico { width: 18px; height: 18px; flex: none; display: block; }

/* Swimlane Sections */
.nfapp__section { margin-bottom: 34px; }
.nfapp__row-title {
  font: 500 clamp(20px, 2.2vw, 24px)/1.2 var(--font-display);
  letter-spacing: -0.02em;
  color: var(--ink);
  margin: 0 0 14px;
}
.nfapp__empty {
  border: 1px dashed var(--line-strong);
  border-radius: 12px;
  padding: 28px;
  color: var(--muted);
  font-size: 15px;
}
.nfapp__rail {
  display: grid;
  grid-auto-flow: column;
  grid-auto-columns: minmax(216px, 256px);
  gap: 12px;
  overflow-x: auto;
  padding: 4px 0 10px;
  scroll-snap-type: x proximity;
  scrollbar-width: none;
}
.nfapp__rail::-webkit-scrollbar { display: none; }
.nfapp__grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
  gap: 14px;
}

.nfapp__tile {
  scroll-snap-align: start;
  display: block;
  width: 100%;
  padding: 0;
  border: 1px solid var(--line);
  border-radius: 10px;
  overflow: hidden;
  background: var(--paper-2);
  color: var(--ink);
  text-align: left;
  cursor: pointer;
  transition: transform 0.2s var(--br-ease), border-color 0.18s ease;
}
.nfapp__tile:hover { transform: translateY(-2px); border-color: var(--ink); }
.nfapp__thumb {
  position: relative;
  aspect-ratio: 16 / 9;
  overflow: hidden;
  background: var(--br-ink);
}
.nfapp__thumb :deep(.ed-editorial-image) { object-fit: cover; width: 100%; height: 100%; object-fit: cover; display: block; }
.nfapp__dur {
  position: absolute; right: 7px; bottom: 7px;
  background: rgba(18, 17, 15, 0.86); color: #F7F1E4;
  padding: 2px 6px; border-radius: 4px;
}
.nfapp__play-ring {
  position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%);
  width: 44px; height: 44px; border-radius: 50%;
  background: rgba(18, 17, 15, 0.72); border: 1.5px solid #FFD43B; color: #FFD43B;
  display: grid; place-items: center;
  opacity: 0; transition: opacity 0.16s ease;
}
.nfapp__tile:hover .nfapp__play-ring,
.nfapp__play-ring.is-visible { opacity: 1; }
.nfapp__prog-track {
  position: absolute; left: 0; right: 0; bottom: 0; height: 4px;
  background: rgba(255, 255, 255, 0.25);
}
.nfapp__prog-fill { display: block; height: 100%; background: #FFD43B; }
.nfapp__tile-meta { padding: 10px 12px; display: grid; gap: 4px; }
.nfapp__tile-cat { color: var(--accent-text); }
.nfapp__tile-title {
  font: 500 15px/1.25 var(--font-display);
  color: var(--ink);
  display: -webkit-box; -webkit-line-clamp: 2; -webkit-box-orient: vertical; overflow: hidden;
}

/* Netflix Top 10 Row with Giant Outlined Numerals */
.nfapp__rail--top10 { grid-auto-columns: minmax(220px, 260px); gap: 18px; }
.nfapp__top10-item {
  scroll-snap-align: start;
  display: grid;
  grid-template-columns: 42px 1fr;
  align-items: end;
  padding: 0;
  border: 0;
  background: transparent;
  cursor: pointer;
  text-align: left;
}
.nfapp__rank {
  font-size: 84px;
  line-height: 0.78;
  color: transparent;
  -webkit-text-stroke: 2px var(--ink);
  opacity: 0.65;
  transform: translateX(10px);
  z-index: 1;
  user-select: none;
}
.nfapp__top10-card {
  position: relative;
  display: block;
  aspect-ratio: 16 / 10;
  border-radius: 10px;
  overflow: hidden;
  border: 1px solid var(--line-strong);
  background: var(--br-ink);
  z-index: 2;
}
.nfapp__top10-card :deep(.ed-editorial-image) { object-fit: cover; width: 100%; height: 100%; object-fit: cover; display: block; }
.nfapp__top10-title {
  position: absolute; left: 0; right: 0; bottom: 0;
  padding: 22px 10px 8px;
  background: linear-gradient(0deg, rgba(18, 17, 15, 0.92), transparent);
  color: #F7F1E4;
  font: 500 13px/1.2 var(--font-ui);
}

/* Netflix Mobile Bottom Sheet / Modal */
.nfsheet {
  position: fixed;
  inset: 0;
  z-index: 9500;
  background: rgba(18, 17, 15, 0.76);
  backdrop-filter: blur(6px);
  display: flex;
  align-items: flex-end;
  justify-content: center;
}
@media (min-width: 820px) {
  .nfsheet { align-items: center; padding: 24px; }
}
.nfsheet__panel {
  position: relative;
  width: min(760px, 100%);
  max-height: 92dvh;
  overflow-y: auto;
  background: var(--paper);
  color: var(--ink);
  border-radius: 20px 20px 0 0;
  border: 1px solid var(--line-strong);
  box-shadow: 0 -18px 60px rgba(0, 0, 0, 0.45);
}
@media (min-width: 820px) {
  .nfsheet__panel { border-radius: 16px; }
}
.nfsheet__grab {
  width: 40px; height: 4px; border-radius: 99px;
  background: var(--line-strong); margin: 10px auto 6px;
}
@media (min-width: 820px) { .nfsheet__grab { display: none; } }
.nfsheet__close {
  position: absolute; top: 14px; right: 14px; z-index: 5;
  width: 34px; height: 34px; border-radius: 50%;
  border: 1px solid rgba(255, 255, 255, 0.25);
  background: rgba(18, 17, 15, 0.78); color: #F7F1E4;
  display: grid; place-items: center; cursor: pointer;
}
.nfsheet__stage { width: 100%; aspect-ratio: 16 / 9; background: #0A0E25; }
.nfsheet__video { width: 100%; height: 100%; display: block; object-fit: cover; }
.nfsheet__body { padding: 18px 20px 28px; }
.nfsheet__meta { display: flex; gap: 8px; color: var(--accent-text); }
.nfsheet__title { font-size: clamp(24px, 3.2vw, 34px); margin: 8px 0 0; line-height: 1.05; }
.nfsheet__dek { margin: 10px 0 0; font: 400 15px/1.55 var(--font-ui); color: var(--muted); }
.nfsheet__icons {
  display: flex;
  gap: 24px;
  padding: 18px 0;
  margin-top: 12px;
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
}
.nfsheet__icon-btn {
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  border: 0;
  background: transparent;
  color: var(--ink);
  text-decoration: none;
  cursor: pointer;
  padding: 4px 6px;
}
.nfsheet__icon-btn[aria-pressed="true"] { color: var(--accent-text); }
.nfsheet__more { margin-top: 20px; }
.nfsheet__more-head { color: var(--muted); margin: 0 0 12px; }
.nfsheet__more-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
}
@media (min-width: 640px) { .nfsheet__more-grid { grid-template-columns: repeat(3, minmax(0, 1fr)); } }
.nfsheet__mini {
  display: grid; gap: 6px; padding: 0; border: 0;
  background: transparent; color: var(--ink); text-align: left; cursor: pointer;
}
.nfsheet__mini-thumb {
  position: relative; aspect-ratio: 16 / 9; border-radius: 8px;
  overflow: hidden; border: 1px solid var(--line); background: var(--br-ink);
}
.nfsheet__mini-thumb :deep(.ed-editorial-image) { object-fit: cover; width: 100%; height: 100%; object-fit: cover; display: block; }
.nfsheet__mini-title { font: 500 13px/1.25 var(--font-ui); }
</style>
