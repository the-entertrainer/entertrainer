<script setup lang="ts">
import { MIND_GLITCH_VIDEOS, getElevateVideo } from '~/content/elevate-videos'
import { ELEVATE_ID_INSIGHTS } from '~/content/cogsci-storyline'

const route = useRoute()
const { isNight } = useStudioMood()
const found = computed(() => getElevateVideo(String(route.params.slug || '')))
if (!found.value) {
  throw createError({ statusCode: 404, statusMessage: 'Episode not found', fatal: true })
}
const video = computed(() => found.value!)
const epNumber = computed(() => Math.max(1, MIND_GLITCH_VIDEOS.findIndex((v) => v.slug === video.value.slug) + 1))
const others = computed(() => MIND_GLITCH_VIDEOS.filter((v) => v.slug !== video.value.slug))
const insight = computed(() => ELEVATE_ID_INSIGHTS[video.value.slug])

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
    shareMsg.value = 'Link copied'
    clearTimeout(shareTimer)
    shareTimer = setTimeout(() => { shareMsg.value = '' }, 2400)
  } catch {
    shareMsg.value = 'Copy failed'
  }
}

onBeforeUnmount(() => clearTimeout(shareTimer))
</script>

<template>
  <ScSpatialStage
    :mascot-tip="video.title"
    guide-art="/art/art-films.png"
    guide-alt="Mind Glitch projector companion"
  >
    <div class="ep" :class="{ 'is-night': isNight }">
      <div class="ep__wrap">
        <div class="ep__top">
          <NuxtLink to="/elevate" class="ep__back br-meta">
            <EdSignalIcon name="arrow-left" />
            <span>Mind Glitch</span>
          </NuxtLink>

          <button type="button" class="ep__share" @click="shareThisVideo">
            <EdSignalIcon name="share" />
            <span>{{ shareMsg || 'Share' }}</span>
          </button>
        </div>

        <EdElevateVideoPlayer :key="video.slug" :video="video" />

        <header class="ep__head">
          <span class="br-meta ep__tag">Mind Glitch · EP {{ String(epNumber).padStart(2, '0') }} · {{ video.tracks.en.duration }} · EN / हिन्दी</span>
          <h1 class="ep__title br-display">{{ video.title }}</h1>
          <p class="ep__dek">{{ video.dek }}</p>
        </header>

        <aside v-if="insight" class="ep__id" aria-label="Instructional Design Playbook">
          <div class="ep__id-col">
            <span class="br-meta ep__id-k">Cognitive mechanism</span>
            <p>{{ insight.mechanism }}</p>
          </div>
          <div class="ep__id-col">
            <span class="br-meta ep__id-k">Course design rule</span>
            <p>{{ insight.designRule }}</p>
          </div>
          <div class="ep__id-col ep__id-col--sl">
            <span class="br-meta ep__id-k ep__id-k--cobalt">Build in Storyline 360</span>
            <p>{{ insight.storylineRecipe }}</p>
          </div>
        </aside>

        <section v-if="others.length" class="ep__more" aria-label="More episodes">
          <p class="br-meta ep__more-h">More in Mind Glitch</p>
          <div class="ep__more-list">
            <NuxtLink
              v-for="item in others"
              :key="item.slug"
              :to="`/elevate/${item.slug}`"
              class="ep__row"
            >
              <img :src="item.poster" :alt="item.title" width="128" height="72" loading="lazy" />
              <div class="ep__row-info">
                <span class="ep__row-t">{{ item.title }}</span>
                <span class="br-meta ep__row-d">{{ item.tracks.en.duration }} · EN / हिन्दी</span>
              </div>
              <span class="ep__row-go" aria-hidden="true">
                <EdSignalIcon name="arrow" />
              </span>
            </NuxtLink>
          </div>
        </section>

        <BrandEngage :title="video.title" prompt="Watched it? Say what it changed for you." class="ep__engage" />
      </div>
    </div>
  </ScSpatialStage>
</template>

<style scoped>
.ep {
  padding: clamp(14px, 3vw, 28px) var(--shell-gutter) 32px;
}
.ep.is-night {
  --ink: #FDF4F5;
  --ink-soft: #E2D9EE;
  --muted: #B8ABD0;
  --paper: #1B1726;
  --surface: #272238;
  --surface-elevated: #272238;
  --line-strong: rgba(255, 255, 255, 0.2);
}

.ep__wrap {
  max-width: 920px;
  margin: 0 auto;
  padding: clamp(18px, 3vw, 28px);
  border-radius: 22px;
  background: #FFFDFC;
  border: 3px solid #18141E;
  box-shadow: 0 9px 0 #18141E;
  display: grid;
  gap: 20px;
}
.ep.is-night .ep__wrap {
  background: #272238;
  border-color: rgba(255, 255, 255, 0.22);
  box-shadow: 0 9px 0 #09070E;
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
  min-height: 44px;
  padding: 0 14px 0 10px;
  border-radius: var(--r-pill);
  border: 1px solid var(--line-strong);
  background: var(--paper);
  color: var(--ink);
  text-decoration: none;
  transition: border-color 0.16s ease, background-color 0.16s ease;
}
.ep__back :deep(.ps-icon) { width: 15px; height: 15px; }
.ep__back:hover { border-color: var(--ink); background: var(--surface); }

.ep__share {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  min-height: 44px;
  padding: 0 18px;
  border-radius: var(--r-pill);
  border: 1px solid var(--accent);
  background: var(--accent);
  color: var(--accent-ink);
  font: 700 13.5px/1 var(--font-ui);
  cursor: pointer;
  transition: background-color 0.16s ease;
}
.ep__share :deep(.ps-icon) { width: 15px; height: 15px; }
.ep__share:hover { background: var(--accent-strong); border-color: var(--accent-strong); }

.ep__head { display: grid; gap: 8px; }
.ep__tag { color: var(--accent-text); font-size: 11px; }
.ep__title { margin: 0; font-size: clamp(30px, 5vw, 48px); line-height: 1.02; color: var(--ink); text-wrap: balance; }
.ep__dek { margin: 0; font: 400 16px/1.55 var(--font-ui); color: var(--ink-soft); max-width: 62ch; }

.ep__id {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
}
@media (max-width: 760px) { .ep__id { grid-template-columns: 1fr; } }
.ep__id-col {
  padding: 14px;
  border-radius: 12px;
  background: var(--surface-elevated);
  border: 1px solid var(--line-strong);
  display: grid;
  gap: 6px;
  align-content: start;
}
.ep__id-col--sl {
  border-left: 3px solid var(--cobalt);
  background: color-mix(in srgb, var(--cobalt-soft) 60%, var(--surface-elevated));
}
.ep__id-k { color: var(--accent-text); font-size: 10px; }
.ep__id-k--cobalt { color: var(--cobalt); }
.ep__id-col p { margin: 0; font: 400 13.5px/1.48 var(--font-ui); color: var(--ink-soft); }

.ep__more {
  margin-top: 10px;
  display: grid;
  gap: 0;
}

.ep__more-h {
  margin: 0;
  color: var(--muted);
  font-size: 11px;
  padding-bottom: 10px;
  border-bottom: 2px solid var(--ink);
}

.ep__more-list { display: grid; }

.ep__row {
  display: grid;
  grid-template-columns: 120px 1fr auto;
  align-items: center;
  gap: 14px;
  padding: 12px 4px;
  border-bottom: 1px solid var(--line-strong);
  text-decoration: none;
  color: var(--ink);
  transition: background-color 0.16s ease, padding-inline 0.2s var(--br-ease);
}
.ep__row:hover {
  background: color-mix(in srgb, var(--accent) 12%, transparent);
  padding-inline: 10px;
}

.ep__row img {
  width: 120px;
  height: auto;
  aspect-ratio: 16 / 9;
  object-fit: cover;
  border-radius: 7px;
  border: 1px solid var(--line);
}

.ep__row-info { display: grid; gap: 4px; min-width: 0; }
.ep__row-t { font: 700 clamp(16px, 2.2vw, 19px)/1.18 var(--font-display); color: var(--ink); }
.ep__row-d { color: var(--muted); font-size: 10.5px; }
.ep__row-go { color: var(--muted); display: grid; place-items: center; }
.ep__row-go :deep(.ps-icon) { width: 16px; height: 16px; }
.ep__row:hover .ep__row-go { color: var(--ink); }

@media (max-width: 520px) {
  .ep__row { grid-template-columns: 96px 1fr auto; gap: 10px; }
  .ep__row img { width: 96px; }
}

@media (prefers-reduced-motion: reduce) {
  .ep__back, .ep__share, .ep__row { transition: none; }
}
html[data-reduce-motion="on"] .ep__back,
html[data-reduce-motion="on"] .ep__share,
html[data-reduce-motion="on"] .ep__row { transition: none; }
</style>
