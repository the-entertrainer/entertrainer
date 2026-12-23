<script setup lang="ts">
import { MIND_GLITCH_VIDEOS, getElevateVideo } from '~/content/elevate-videos'

const route = useRoute()
const found = computed(() => getElevateVideo(String(route.params.slug || '')))
if (!found.value) {
  throw createError({ statusCode: 404, statusMessage: 'Episode not found', fatal: true })
}
const video = computed(() => found.value!)
const epNumber = computed(() => Math.max(1, MIND_GLITCH_VIDEOS.findIndex((v) => v.slug === video.value.slug) + 1))
const others = computed(() => MIND_GLITCH_VIDEOS.filter((v) => v.slug !== video.value.slug))

useSeoMeta({
  title: () => `${video.value.title} · Mind Glitch · Entertrainer`,
  description: () => video.value.dek,
  ogTitle: () => `${video.value.title} · Mind Glitch`,
  ogDescription: () => video.value.dek,
  ogImage: () => video.value.poster
})

const shareMsg = ref('')
let shareTimer: ReturnType<typeof setTimeout> | undefined

async function shareThisVideo() {
  if (!import.meta.client) return
  const url = window.location.href
  try {
    if (navigator.share) {
      await navigator.share({
        title: `${video.value.title} · Mind Glitch`,
        text: video.value.dek,
        url
      })
      return
    }
  } catch {
    // fallback to clipboard
  }
  try {
    await navigator.clipboard.writeText(url)
    shareMsg.value = 'Link copied!'
    clearTimeout(shareTimer)
    shareTimer = setTimeout(() => { shareMsg.value = '' }, 2400)
  } catch {
    shareMsg.value = 'Copy failed'
  }
}

onBeforeUnmount(() => clearTimeout(shareTimer))
</script>

<template>
  <div class="ep">
    <div class="ep__wrap">
      <div class="ep__top">
        <NuxtLink to="/elevate" class="ep__back br-meta">
          <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">
            <path d="M15 18l-6-6 6-6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
          <span>Mind Glitch</span>
        </NuxtLink>

        <button type="button" class="ep__share" @click="shareThisVideo">
          <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">
            <circle cx="18" cy="5" r="3" fill="none" stroke="currentColor" stroke-width="2" />
            <circle cx="6" cy="12" r="3" fill="none" stroke="currentColor" stroke-width="2" />
            <circle cx="18" cy="19" r="3" fill="none" stroke="currentColor" stroke-width="2" />
            <path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4" fill="none" stroke="currentColor" stroke-width="2" />
          </svg>
          <span>{{ shareMsg || 'Share' }}</span>
        </button>
      </div>

      <EdElevateVideoPlayer :key="video.slug" :video="video" />

      <header class="ep__head">
        <span class="br-meta ep__tag">MIND GLITCH · EP {{ String(epNumber).padStart(2, '0') }} · {{ video.tracks.en.duration }} · EN / हिन्दी</span>
        <h1 class="ep__title">{{ video.title }}</h1>
        <p class="ep__dek">{{ video.dek }}</p>
      </header>

      <section v-if="others.length" class="ep__more" aria-label="More episodes">
        <p class="br-meta ep__more-h">More in Mind Glitch</p>
        <div class="ep__more-grid">
          <NuxtLink
            v-for="item in others"
            :key="item.slug"
            :to="`/elevate/${item.slug}`"
            class="ep__card"
          >
            <img :src="item.poster" :alt="item.title" loading="lazy" />
            <div class="ep__card-info">
              <span class="ep__card-t">{{ item.title }}</span>
              <span class="br-meta ep__card-d">{{ item.tracks.en.duration }} · EN / हिन्दी</span>
            </div>
          </NuxtLink>
        </div>
      </section>

      <BrandEngage :title="video.title" prompt="Watched it? Say what it changed for you." class="ep__engage" />
    </div>
  </div>
</template>

<style scoped>
.ep {
  min-height: calc(100dvh - 58px);
  background: var(--paper);
  color: var(--ink);
  padding: clamp(20px, 3vw, 34px) var(--shell-gutter) 84px;
}

.ep__wrap {
  max-width: 960px;
  margin: 0 auto;
  display: grid;
  gap: 18px;
}

.ep__top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.ep__back {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: var(--btn-h);
  padding: 0 14px 0 10px;
  border-radius: var(--r-pill);
  border: 1px solid var(--line-strong);
  background: var(--surface-elevated);
  color: var(--ink);
  text-decoration: none;
  transition: border-color 0.16s ease, background-color 0.16s ease;
}
.ep__back:hover { border-color: var(--ink); background: var(--surface); }

.ep__share {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  min-height: var(--btn-h);
  padding: 0 18px;
  border-radius: var(--r-pill);
  border: 1px solid var(--accent);
  background: var(--accent);
  color: var(--accent-ink);
  font: 700 13.5px/1 var(--font-ui);
  cursor: pointer;
  transition: transform 0.14s ease, background-color 0.16s ease;
}
.ep__share:hover {
  background: var(--accent-strong);
  border-color: var(--accent-strong);
  transform: translateY(-1px);
}

.ep__head {
  display: grid;
  gap: 8px;
}
.ep__tag {
  color: var(--accent-text);
  font-size: 11px;
  letter-spacing: 0.12em;
}
.ep__title {
  margin: 0;
  font-family: var(--font-display);
  font-variation-settings: "opsz" 144, "SOFT" 30, "WONK" 1;
  font-weight: 700;
  font-size: clamp(28px, 4.4vw, 46px);
  line-height: 1.04;
  letter-spacing: -0.03em;
  color: var(--ink);
}
.ep__dek {
  margin: 0;
  font: 400 15.5px/1.52 var(--font-ui);
  color: var(--ink-soft);
  max-width: 64ch;
}

.ep__more {
  margin-top: 14px;
  padding-top: 18px;
  border-top: 1px solid var(--line);
  display: grid;
  gap: 12px;
}
.ep__more-h {
  margin: 0;
  color: var(--muted);
  font-size: 11px;
}
.ep__more-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
}
@media (max-width: 620px) {
  .ep__more-grid { grid-template-columns: 1fr; }
}
.ep__card {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px;
  border-radius: var(--r-panel);
  background: var(--surface-elevated);
  border: 1px solid var(--line);
  box-shadow: var(--shadow-card);
  text-decoration: none;
  color: var(--ink);
  transition: border-color 0.18s ease, transform 0.18s ease, box-shadow 0.2s ease;
}
.ep__card:hover {
  border-color: var(--accent);
  box-shadow: var(--shadow-card-hover);
  transform: translateY(-2px);
}
.ep__card img {
  width: 112px;
  aspect-ratio: 16 / 9;
  object-fit: cover;
  border-radius: 8px;
  flex: none;
}
.ep__card-info {
  display: grid;
  gap: 4px;
}
.ep__card-t {
  font: 700 15px/1.2 var(--font-display);
  color: var(--ink);
}
.ep__card-d {
  color: var(--muted);
  font-size: 10.5px;
}
</style>
