<script setup lang="ts">
import { MIND_GLITCH_VIDEOS, getElevateVideo } from '~/content/elevate-videos'

const route = useRoute()

useSeoMeta({
  title: 'Mind Glitch · Elevate · Entertrainer',
  description: '3D psychology shorts in English and Hindi.',
  ogTitle: 'Mind Glitch · Entertrainer',
  ogDescription: '3D psychology shorts in English and Hindi.'
})

const activeSlug = ref<string>(
  typeof route.query.watch === 'string' && MIND_GLITCH_VIDEOS.some((v) => v.slug === route.query.watch)
    ? route.query.watch
    : MIND_GLITCH_VIDEOS[0]!.slug
)

const featured = computed(() => getElevateVideo(activeSlug.value) ?? MIND_GLITCH_VIDEOS[0]!)
const activeIndex = computed(() => Math.max(0, MIND_GLITCH_VIDEOS.findIndex((v) => v.slug === featured.value.slug)))

const shareMsg = ref('')
let shareTimer: ReturnType<typeof setTimeout> | undefined

function selectEpisode(slug: string) {
  activeSlug.value = slug
  if (import.meta.client) {
    window.scrollTo({ top: 0, behavior: 'smooth' })
  }
}

async function shareEpisode(slug: string, title: string) {
  if (!import.meta.client) return
  const url = `${window.location.origin}/elevate/${slug}`
  try {
    if (navigator.share) {
      await navigator.share({ title: `${title} · Mind Glitch`, url })
      return
    }
  } catch {
    // user cancelled or share unsupported, fall through to clipboard
  }
  try {
    await navigator.clipboard.writeText(url)
    shareMsg.value = 'Link copied'
    clearTimeout(shareTimer)
    shareTimer = setTimeout(() => { shareMsg.value = '' }, 2400)
  } catch {
    shareMsg.value = url
  }
}

onBeforeUnmount(() => clearTimeout(shareTimer))
</script>

<template>
  <div class="stream">
    <div class="stream__wrap">
      <!-- Featured Cinema Stage -->
      <section class="stream__stage" aria-label="Now playing">
        <div class="stream__head">
          <div class="stream__head-left">
            <span class="stream__series br-meta">MIND GLITCH</span>
            <span class="stream__ep br-meta">EP {{ String(activeIndex + 1).padStart(2, '0') }}</span>
          </div>
          <div class="stream__actions">
            <button
              type="button"
              class="stream__btn"
              @click="shareEpisode(featured.slug, featured.title)"
            >
              <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">
                <circle cx="18" cy="5" r="3" fill="none" stroke="currentColor" stroke-width="2" />
                <circle cx="6" cy="12" r="3" fill="none" stroke="currentColor" stroke-width="2" />
                <circle cx="18" cy="19" r="3" fill="none" stroke="currentColor" stroke-width="2" />
                <path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4" fill="none" stroke="currentColor" stroke-width="2" />
              </svg>
              <span>{{ shareMsg || 'Share' }}</span>
            </button>
            <NuxtLink :to="`/elevate/${featured.slug}`" class="stream__btn stream__btn--gold">
              <span>Episode Page</span>
              <svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true">
                <path d="M7 17L17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" />
              </svg>
            </NuxtLink>
          </div>
        </div>

        <EdElevateVideoPlayer :key="featured.slug" :video="featured" />

        <div class="stream__meta">
          <h1 class="stream__title">{{ featured.title }}</h1>
          <p class="stream__dek">{{ featured.dek }}</p>
        </div>
      </section>

      <!-- Mind Glitch Episode Shelf -->
      <section class="stream__shelf" aria-label="Mind Glitch episodes">
        <div class="stream__shelf-head">
          <h2 class="stream__shelf-title">Mind Glitch</h2>
          <span class="br-meta stream__shelf-count">{{ MIND_GLITCH_VIDEOS.length }} Episodes · EN / हिन्दी</span>
        </div>

        <div class="stream__grid">
          <article
            v-for="(v, idx) in MIND_GLITCH_VIDEOS"
            :key="v.slug"
            class="stream__card"
            :class="{ 'is-active': v.slug === featured.slug }"
          >
            <button
              type="button"
              class="stream__card-hit"
              @click="selectEpisode(v.slug)"
            >
              <div class="stream__thumb">
                <img :src="v.poster" :alt="v.title" loading="lazy" />
                <span class="stream__dur br-meta">{{ v.tracks.en.duration }}</span>
                <span class="stream__badge br-meta">EP {{ String(idx + 1).padStart(2, '0') }}</span>
              </div>
              <div class="stream__card-body">
                <h3 class="stream__card-title">{{ v.title }}</h3>
                <p class="stream__card-dek">{{ v.dek }}</p>
              </div>
            </button>
            <div class="stream__card-foot">
              <NuxtLink :to="`/elevate/${v.slug}`" class="stream__card-link br-meta">Open page <EdSignalIcon name="arrow" /></NuxtLink>
              <button
                type="button"
                class="stream__card-share br-meta"
                @click="shareEpisode(v.slug, v.title)"
              >
                Share
              </button>
            </div>
          </article>
        </div>
      </section>
    </div>
  </div>
</template>

<style scoped>
.stream {
  min-height: calc(100dvh - 58px);
  background: var(--paper);
  color: var(--ink);
  padding: clamp(20px, 3vw, 36px) var(--shell-gutter) 84px;
}

.stream__wrap {
  max-width: var(--shell-max);
  margin: 0 auto;
  display: grid;
  gap: 32px;
}

.stream__stage {
  display: grid;
  gap: 14px;
}

.stream__head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}

.stream__head-left {
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.stream__series {
  color: var(--accent-text);
  letter-spacing: 0.14em;
  font-size: 11px;
}

.stream__ep {
  padding: 4px 10px;
  border-radius: var(--r-pill);
  background: var(--surface);
  border: 1px solid var(--line);
  color: var(--ink-soft);
  font-size: 10.5px;
}

.stream__actions {
  display: inline-flex;
  align-items: center;
  gap: 8px;
}

.stream__btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: var(--btn-h);
  padding: 0 15px;
  border-radius: var(--r-pill);
  border: 1px solid var(--line-strong);
  background: var(--surface-elevated);
  color: var(--ink);
  font: 700 13px/1 var(--font-ui);
  text-decoration: none;
  cursor: pointer;
  transition: border-color 0.16s ease, background-color 0.16s ease, color 0.16s ease;
}
.stream__btn:hover {
  border-color: var(--ink);
  background: var(--surface);
}
.stream__btn--gold {
  background: var(--accent);
  color: var(--accent-ink);
  border-color: var(--accent);
}
.stream__btn--gold:hover {
  background: var(--accent-strong);
  border-color: var(--accent-strong);
  color: var(--accent-ink);
}

.stream__meta {
  display: grid;
  gap: 6px;
  padding-top: 2px;
}

.stream__title {
  margin: 0;
  font-family: var(--font-display);
  font-variation-settings: "opsz" 144, "SOFT" 30, "WONK" 1;
  font-weight: 700;
  font-size: clamp(28px, 4.2vw, 44px);
  line-height: 1.04;
  letter-spacing: -0.03em;
  color: var(--ink);
}

.stream__dek {
  margin: 0;
  font: 400 15.5px/1.5 var(--font-ui);
  color: var(--ink-soft);
  max-width: 64ch;
}

.stream__shelf {
  display: grid;
  gap: 16px;
}

.stream__shelf-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 12px;
  border-bottom: 1px solid var(--line);
  padding-bottom: 10px;
}

.stream__shelf-title {
  margin: 0;
  font: 700 19px/1.1 var(--font-display);
  color: var(--ink);
}

.stream__shelf-count {
  color: var(--muted);
  font-size: 11px;
}

.stream__grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}
@media (max-width: 780px) {
  .stream__grid { grid-template-columns: 1fr; }
}

.stream__card {
  display: grid;
  align-content: space-between;
  border-radius: var(--r-card);
  overflow: hidden;
  background: var(--surface-elevated);
  border: 1px solid var(--line);
  box-shadow: var(--shadow-card);
  transition: border-color 0.2s ease, transform 0.2s ease, box-shadow 0.22s ease;
}
.stream__card:hover {
  border-color: var(--accent);
  box-shadow: var(--shadow-card-hover);
  transform: translateY(-2px);
}
.stream__card.is-active {
  border-color: var(--accent);
  box-shadow: var(--shadow-card-hover), 0 0 0 1px color-mix(in srgb, var(--accent) 45%, transparent);
}

.stream__card-hit {
  border: 0;
  background: transparent;
  color: inherit;
  padding: 0;
  text-align: left;
  cursor: pointer;
  display: grid;
}

.stream__thumb {
  position: relative;
  aspect-ratio: 16 / 9;
  background: var(--surface-sunken);
  overflow: hidden;
}
.stream__thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}
.stream__badge {
  position: absolute;
  top: 10px;
  left: 10px;
  padding: 4px 8px;
  border-radius: var(--r-pill);
  background: rgba(22, 22, 24, 0.86);
  color: #FFD43B;
  font-size: 10px;
}
.stream__dur {
  position: absolute;
  right: 10px;
  bottom: 10px;
  padding: 4px 8px;
  border-radius: 6px;
  background: rgba(22, 22, 24, 0.86);
  color: #FFFFFF;
  font-size: 10px;
}

.stream__card-body {
  padding: 14px 16px 8px;
  display: grid;
  gap: 5px;
}
.stream__card-title {
  margin: 0;
  font: 700 17px/1.2 var(--font-display);
  letter-spacing: -0.02em;
  color: var(--ink);
}
.stream__card-dek {
  margin: 0;
  font: 400 13.5px/1.45 var(--font-ui);
  color: var(--ink-soft);
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.stream__card-foot {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 4px 16px 8px;
  border-top: 1px solid var(--line);
}
.stream__card-link {
  display: inline-flex; align-items: center; gap: 6px; min-height: 44px;
  color: var(--accent-text);
  text-decoration: none;
  font-size: 11px;
}
.stream__card-link:hover { text-decoration: underline; }
.stream__card-share {
  border: 0;
  background: transparent;
  color: var(--muted);
  cursor: pointer;
  padding: 2px 4px; min-height: 44px; min-width: 44px;
  font-size: 11px;
}
.stream__card-share:hover { color: var(--ink); }
</style>
