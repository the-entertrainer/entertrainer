<script setup lang="ts">
import { MIND_GLITCH_VIDEOS, getElevateVideo } from '~/content/elevate-videos'
import { ELEVATE_ID_INSIGHTS } from '~/content/cogsci-storyline'

const route = useRoute()

useSeoMeta({
  title: 'Mind Glitch · Elevate · Entertrainer',
  description: 'Bilingual 3D psychology shorts in English and Hindi on how attention, memory, and judgment work.',
  ogTitle: 'Mind Glitch · Entertrainer',
  ogDescription: 'Bilingual 3D psychology shorts in English and Hindi on how attention, memory, and judgment work.'
})

const activeSlug = ref<string>(
  typeof route.query.watch === 'string' && MIND_GLITCH_VIDEOS.some((v) => v.slug === route.query.watch)
    ? route.query.watch
    : MIND_GLITCH_VIDEOS[0]!.slug
)

const featured = computed(() => getElevateVideo(activeSlug.value) ?? MIND_GLITCH_VIDEOS[0]!)
const activeIndex = computed(() => Math.max(0, MIND_GLITCH_VIDEOS.findIndex((v) => v.slug === featured.value.slug)))
const activeInsight = computed(() => ELEVATE_ID_INSIGHTS[featured.value.slug])

const shareMsg = ref('')
let shareTimer: ReturnType<typeof setTimeout> | undefined

function selectEpisode(slug: string) {
  activeSlug.value = slug
  if (import.meta.client) {
    window.scrollTo({ top: 0, behavior: window.matchMedia('(prefers-reduced-motion: reduce)').matches || document.documentElement.getAttribute('data-reduce-motion') === 'on' ? 'auto' : 'smooth' })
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
            <span class="stream__series br-meta">Elevate · Mind Glitch</span>
            <span class="stream__ep br-meta">EP {{ String(activeIndex + 1).padStart(2, '0') }}</span>
          </div>
          <div class="stream__actions">
            <button
              type="button"
              class="stream__btn"
              @click="shareEpisode(featured.slug, featured.title)"
            >
              <EdSignalIcon name="share" />
              <span>{{ shareMsg || 'Share' }}</span>
            </button>
            <NuxtLink :to="`/elevate/${featured.slug}`" class="stream__btn stream__btn--gold">
              <span>Episode page</span>
              <EdSignalIcon name="arrow" />
            </NuxtLink>
          </div>
        </div>

        <EdElevateVideoPlayer :key="featured.slug" :video="featured" />

        <div class="stream__meta">
          <h1 class="stream__title br-display">{{ featured.title }}</h1>
          <p class="stream__dek">{{ featured.dek }}</p>
        </div>

        <aside v-if="activeInsight" class="stream__id" aria-label="Instructional Design Playbook">
          <div class="stream__id-col">
            <span class="br-meta stream__id-k">Cognitive mechanism</span>
            <p>{{ activeInsight.mechanism }}</p>
          </div>
          <div class="stream__id-col">
            <span class="br-meta stream__id-k">Course design rule</span>
            <p>{{ activeInsight.designRule }}</p>
          </div>
          <div class="stream__id-col stream__id-col--sl">
            <span class="br-meta stream__id-k stream__id-k--cobalt">Build in Storyline 360</span>
            <p>{{ activeInsight.storylineRecipe }}</p>
          </div>
        </aside>
      </section>

      <!-- Editorial Episode Index -->
      <section class="stream__shelf" aria-label="Mind Glitch episodes">
        <div class="stream__shelf-head">
          <h2 class="stream__shelf-title br-display">All episodes</h2>
          <span class="br-meta stream__shelf-count">{{ MIND_GLITCH_VIDEOS.length }} Shorts · EN / हिन्दी</span>
        </div>

        <div class="stream__list">
          <article
            v-for="(v, idx) in MIND_GLITCH_VIDEOS"
            :key="v.slug"
            class="stream__row"
            :class="{ 'is-active': v.slug === featured.slug }"
          >
            <button
              type="button"
              class="stream__row-hit"
              @click="selectEpisode(v.slug)"
            >
              <div class="stream__thumb">
                <img :src="v.poster" :alt="v.title" width="320" height="180" loading="lazy" />
                <span class="stream__dur br-meta">{{ v.tracks.en.duration }}</span>
              </div>
              <div class="stream__row-body">
                <span class="stream__row-num br-meta">
                  EP {{ String(idx + 1).padStart(2, '0') }}{{ v.slug === featured.slug ? ' · Playing' : '' }}
                </span>
                <h3 class="stream__row-title">{{ v.title }}</h3>
                <p class="stream__row-dek">{{ v.dek }}</p>
              </div>
            </button>
            <div class="stream__row-foot">
              <NuxtLink :to="`/elevate/${v.slug}`" class="stream__row-link br-meta">
                <span>Open page</span>
                <EdSignalIcon name="arrow" />
              </NuxtLink>
              <button
                type="button"
                class="stream__row-share br-meta"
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
  padding: clamp(18px, 3vw, 34px) var(--shell-gutter) 84px;
}

.stream__wrap {
  max-width: 980px;
  margin: 0 auto;
  display: grid;
  gap: clamp(28px, 4vw, 44px);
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
  font-size: 11px;
}

.stream__ep {
  padding: 3px 9px;
  border-radius: 6px;
  border: 1px solid var(--line-strong);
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
  gap: 7px;
  min-height: 44px;
  padding: 0 15px;
  border-radius: var(--r-pill);
  border: 1px solid var(--line-strong);
  background: var(--paper);
  color: var(--ink);
  font: 700 13px/1 var(--font-ui);
  text-decoration: none;
  cursor: pointer;
  transition: border-color 0.16s ease, background-color 0.16s ease, transform 0.18s var(--br-ease);
}

.stream__btn :deep(.ps-icon) { width: 15px; height: 15px; }
.stream__btn:hover { border-color: var(--ink); background: var(--surface); }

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
  gap: 8px;
  padding-top: 2px;
}

.stream__title {
  margin: 0;
  font-size: clamp(30px, 5vw, 48px);
  line-height: 1.01;
  color: var(--ink);
  text-wrap: balance;
}

.stream__dek {
  margin: 0;
  font: 400 16px/1.52 var(--font-ui);
  color: var(--ink-soft);
  max-width: 60ch;
}

.stream__id {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
  padding-top: 6px;
}
@media (max-width: 760px) { .stream__id { grid-template-columns: 1fr; } }

.stream__id-col {
  padding: 14px;
  border-radius: 12px;
  background: var(--surface-elevated);
  border: 1px solid var(--line-strong);
  display: grid;
  gap: 6px;
  align-content: start;
}
.stream__id-col--sl {
  border-left: 3px solid var(--cobalt);
  background: color-mix(in srgb, var(--cobalt-soft) 60%, var(--surface-elevated));
}
.stream__id-k { color: var(--accent-text); font-size: 10px; }
.stream__id-k--cobalt { color: var(--cobalt); }
.stream__id-col p { margin: 0; font: 400 13.5px/1.48 var(--font-ui); color: var(--ink-soft); }

.stream__shelf {
  display: grid;
  gap: 0;
}

.stream__shelf-head {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 8px 12px;
  border-bottom: 2px solid var(--ink);
  padding-bottom: 10px;
}

.stream__shelf-title {
  margin: 0;
  font-size: clamp(22px, 3.2vw, 28px);
  color: var(--ink);
}

.stream__shelf-count {
  color: var(--muted);
  font-size: 11px;
}

.stream__list {
  display: grid;
}

.stream__row {
  position: relative;
  border-bottom: 1px solid var(--line-strong);
  padding: 16px 0 8px;
  display: grid;
  gap: 6px;
  transition: background-color 0.2s ease;
}

.stream__row.is-active {
  background: color-mix(in srgb, var(--accent) 10%, transparent);
  padding-inline: 12px;
  margin-inline: -12px;
  border-bottom-color: var(--ink);
}

.stream__row.is-active::before {
  content: '';
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 4px;
  background: var(--accent);
}

.stream__row-hit {
  border: 0;
  background: transparent;
  color: inherit;
  padding: 0;
  text-align: left;
  cursor: pointer;
  display: grid;
  grid-template-columns: 200px 1fr;
  gap: 16px;
  align-items: start;
}

.stream__row-hit:focus-visible {
  outline: 3px solid var(--focus);
  outline-offset: 4px;
  border-radius: 8px;
}

.stream__thumb {
  position: relative;
  aspect-ratio: 16 / 9;
  border-radius: 10px;
  background: var(--surface-sunken);
  border: 1px solid var(--line);
  overflow: hidden;
}

.stream__thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.stream__dur {
  position: absolute;
  right: 6px;
  bottom: 6px;
  padding: 3px 7px;
  border-radius: 5px;
  background: rgba(22, 22, 24, 0.86);
  color: #FFFFFF;
  font-size: 10px;
}

.stream__row-body {
  display: grid;
  gap: 5px;
  min-width: 0;
}

.stream__row-num {
  color: var(--accent-text);
  font-size: 10.5px;
}

.stream__row-title {
  margin: 0;
  font: 700 clamp(19px, 2.8vw, 24px)/1.12 var(--font-display);
  letter-spacing: -0.025em;
  color: var(--ink);
}

.stream__row-dek {
  margin: 0;
  font: 400 14.5px/1.48 var(--font-ui);
  color: var(--ink-soft);
  max-width: 58ch;
}

.stream__row-foot {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding-left: 216px;
}

.stream__row-link {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 44px;
  color: var(--ink);
  text-decoration: none;
  font-size: 11px;
}
.stream__row-link :deep(.ps-icon) { width: 14px; height: 14px; }
.stream__row-link:hover { text-decoration: underline; text-decoration-color: var(--accent); text-underline-offset: 4px; text-decoration-thickness: 2px; }

.stream__row-share {
  border: 0;
  background: transparent;
  color: var(--muted);
  cursor: pointer;
  min-height: 44px;
  min-width: 44px;
  padding: 0 4px;
  font-size: 11px;
}
.stream__row-share:hover { color: var(--ink); }

@media (max-width: 680px) {
  .stream__row-hit {
    grid-template-columns: 1fr;
    gap: 12px;
  }
  .stream__row-foot {
    padding-left: 0;
  }
}

@media (prefers-reduced-motion: reduce) {
  .stream__btn, .stream__row { transition: none; }
}
html[data-reduce-motion="on"] .stream__btn,
html[data-reduce-motion="on"] .stream__row { transition: none; }
</style>
