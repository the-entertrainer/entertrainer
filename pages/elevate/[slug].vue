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
  min-height: 100svh;
  background: #0D0D10;
  color: #F7F1E4;
  padding: clamp(16px, 2.6vw, 30px) clamp(14px, 3vw, 28px) 84px;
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
  color: rgba(247, 241, 228, 0.78);
  text-decoration: none;
}
.ep__back:hover { color: #FFD43B; }

.ep__share {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  min-height: 36px;
  padding: 0 15px;
  border-radius: 999px;
  border: 1px solid #FFD43B;
  background: #FFD43B;
  color: #141416;
  font: 700 13px/1 var(--font-ui);
  cursor: pointer;
  transition: transform 0.14s ease, background-color 0.16s ease;
}
.ep__share:hover {
  background: #FFE270;
  transform: translateY(-1px);
}

.ep__head {
  display: grid;
  gap: 6px;
}
.ep__tag {
  color: #FFD43B;
  font-size: 11px;
  letter-spacing: 0.12em;
}
.ep__title {
  margin: 0;
  font: 800 clamp(26px, 4vw, 42px)/1.06 var(--font-ui);
  letter-spacing: -0.03em;
  color: #FFFFFF;
}
.ep__dek {
  margin: 0;
  font: 400 15px/1.5 var(--font-ui);
  color: rgba(247, 241, 228, 0.74);
  max-width: 64ch;
}

.ep__more {
  margin-top: 14px;
  padding-top: 18px;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  display: grid;
  gap: 12px;
}
.ep__more-h {
  margin: 0;
  color: rgba(247, 241, 228, 0.56);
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
  border-radius: 12px;
  background: #16161B;
  border: 1px solid rgba(255, 255, 255, 0.1);
  text-decoration: none;
  color: #FFFFFF;
  transition: border-color 0.18s ease, transform 0.18s ease;
}
.ep__card:hover {
  border-color: #FFD43B;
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
  font: 700 14.5px/1.25 var(--font-ui);
}
.ep__card-d {
  color: rgba(247, 241, 228, 0.58);
  font-size: 10.5px;
}
.ep__engage { --ink: #F7F1E4; --gray-500: rgba(247,241,228,.62); --line-strong: rgba(255,255,255,.22); color: #F7F1E4; }
</style>
