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
  min-height: 100svh;
  background: #0D0D10;
  color: #F7F1E4;
  padding: clamp(16px, 2.6vw, 32px) var(--shell-gutter) 84px;
}

.stream__wrap {
  max-width: var(--shell-max);
  margin: 0 auto;
  display: grid;
  gap: 34px;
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
  color: #FFD43B;
  letter-spacing: 0.14em;
  font-size: 11px;
}

.stream__ep {
  padding: 3px 8px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.08);
  color: rgba(247, 241, 228, 0.8);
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
  min-height: 44px;
  padding: 0 13px;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.2);
  background: rgba(255, 255, 255, 0.06);
  color: #F7F1E4;
  font: 600 12.5px/1 var(--font-ui);
  text-decoration: none;
  cursor: pointer;
  transition: border-color 0.16s ease, background-color 0.16s ease, transform 0.14s ease;
}
.stream__btn:hover {
  border-color: #FFD43B;
  background: rgba(255, 212, 59, 0.12);
}
.stream__btn--gold {
  background: #FFD43B;
  color: #141416;
  border-color: #FFD43B;
}
.stream__btn--gold:hover {
  background: #FFE270;
  color: #141416;
}

.stream__meta {
  display: grid;
  gap: 6px;
  padding-top: 2px;
}

.stream__title {
  margin: 0;
  font: 800 clamp(24px, 3.6vw, 38px)/1.08 var(--font-ui);
  letter-spacing: -0.03em;
  color: #FFFFFF;
}

.stream__dek {
  margin: 0;
  font: 400 14.5px/1.5 var(--font-ui);
  color: rgba(247, 241, 228, 0.72);
  max-width: 64ch;
}

.stream__shelf {
  display: grid;
  gap: 14px;
}

.stream__shelf-head {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 12px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  padding-bottom: 10px;
}

.stream__shelf-title {
  margin: 0;
  font: 700 18px/1.1 var(--font-ui);
  color: #FFFFFF;
}

.stream__shelf-count {
  color: rgba(247, 241, 228, 0.56);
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
  border-radius: 14px;
  overflow: hidden;
  background: #16161B;
  border: 1px solid rgba(255, 255, 255, 0.1);
  transition: border-color 0.2s ease, transform 0.2s ease;
}
.stream__card:hover {
  border-color: rgba(255, 212, 59, 0.55);
  transform: translateY(-2px);
}
.stream__card.is-active {
  border-color: #FFD43B;
  box-shadow: 0 0 0 1px rgba(255, 212, 59, 0.35);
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
  background: #08080A;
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
  top: 8px;
  left: 8px;
  padding: 3px 7px;
  border-radius: 999px;
  background: rgba(13, 13, 16, 0.82);
  color: #FFD43B;
  font-size: 10px;
}
.stream__dur {
  position: absolute;
  right: 8px;
  bottom: 8px;
  padding: 3px 7px;
  border-radius: 6px;
  background: rgba(13, 13, 16, 0.84);
  color: #FFFFFF;
  font-size: 10px;
}

.stream__card-body {
  padding: 12px 14px 8px;
  display: grid;
  gap: 5px;
}
.stream__card-title {
  margin: 0;
  font: 700 15.5px/1.25 var(--font-ui);
  color: #FFFFFF;
}
.stream__card-dek {
  margin: 0;
  font: 400 12.5px/1.42 var(--font-ui);
  color: rgba(247, 241, 228, 0.68);
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.stream__card-foot {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 14px 12px;
  border-top: 1px solid rgba(255, 255, 255, 0.06);
}
.stream__card-link {
  display: inline-flex; align-items: center; gap: 6px; min-height: 44px;
  color: #FFD43B;
  text-decoration: none;
  font-size: 11px;
}
.stream__card-link:hover { text-decoration: underline; }
.stream__card-share {
  border: 0;
  background: transparent;
  color: rgba(247, 241, 228, 0.65);
  cursor: pointer;
  padding: 2px 4px; min-height: 44px; min-width: 44px;
  font-size: 11px;
}
.stream__card-share:hover { color: #FFFFFF; }
</style>
