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
    const reduced =
      window.matchMedia('(prefers-reduced-motion: reduce)').matches ||
      document.documentElement.getAttribute('data-reduce-motion') === 'on'
    window.scrollTo({ top: 0, behavior: reduced ? 'auto' : 'smooth' })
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
    // cancelled or unsupported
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
  <div class="elv">
    <section class="elv-hero" aria-label="Now playing">
      <BrandAuroraField tone="solar" />
      <div class="elv-hero__scrim" aria-hidden="true" />

      <div class="elv-hero__inner">
        <div class="elv-top">
          <div class="elv-top__left">
            <span class="br-meta elv-kicker">01 · Elevate · Mind Glitch Cinema</span>
            <span class="br-meta elv-ep-tag">EP {{ String(activeIndex + 1).padStart(2, '0') }} · EN / हिन्दी</span>
          </div>
          <div class="elv-top__actions">
            <button type="button" class="elv-btn" @click="shareEpisode(featured.slug, featured.title)">
              <EdSignalIcon name="share" />
              <span>{{ shareMsg || 'Share' }}</span>
            </button>
            <NuxtLink :to="`/elevate/${featured.slug}`" class="elv-btn elv-btn--gold">
              <span>Episode page</span>
              <EdSignalIcon name="arrow" />
            </NuxtLink>
          </div>
        </div>

        <EdElevateVideoPlayer :key="featured.slug" :video="featured" />

        <div class="elv-meta">
          <h1 class="elv-title br-display">{{ featured.title }}</h1>
          <p class="elv-dek">{{ featured.dek }}</p>
        </div>

        <aside v-if="activeInsight" class="elv-playbook" aria-label="Instructional Design Playbook">
          <div class="elv-pb-col">
            <span class="br-meta elv-pb-k">Cognitive mechanism</span>
            <p>{{ activeInsight.mechanism }}</p>
          </div>
          <div class="elv-pb-col">
            <span class="br-meta elv-pb-k">Course design rule</span>
            <p>{{ activeInsight.designRule }}</p>
          </div>
          <div class="elv-pb-col">
            <span class="br-meta elv-pb-k elv-pb-k--cobalt">Build in Storyline 360</span>
            <p>{{ activeInsight.storylineRecipe }}</p>
          </div>
        </aside>
      </div>
    </section>

    <section class="elv-shelf" aria-label="Mind Glitch episodes">
      <div class="elv-shelf__inner">
        <div class="elv-shelf__head">
          <h2 class="elv-shelf__title br-display">All episodes</h2>
          <span class="br-meta elv-shelf__count">{{ MIND_GLITCH_VIDEOS.length }} Shorts · Bilingual EN / हिन्दी</span>
        </div>

        <div class="elv-grid">
          <article
            v-for="(v, idx) in MIND_GLITCH_VIDEOS"
            :key="v.slug"
            class="elv-card"
            :class="{ 'is-active': v.slug === featured.slug }"
          >
            <button type="button" class="elv-card__hit" @click="selectEpisode(v.slug)">
              <div class="elv-card__thumb">
                <img :src="v.poster" :alt="v.title" width="640" height="360" loading="lazy" />
                <span class="elv-card__dur br-meta">{{ v.tracks.en.duration }}</span>
              </div>
              <div class="elv-card__body">
                <span class="br-meta elv-card__num">
                  EP {{ String(idx + 1).padStart(2, '0') }}{{ v.slug === featured.slug ? ' · Playing' : '' }}
                </span>
                <h3 class="elv-card__title br-display">{{ v.title }}</h3>
                <p class="elv-card__dek">{{ v.dek }}</p>
              </div>
            </button>
            <div class="elv-card__foot">
              <NuxtLink :to="`/elevate/${v.slug}`" class="elv-card__link br-meta">
                <span>Open playbook</span>
                <EdSignalIcon name="arrow" />
              </NuxtLink>
              <button type="button" class="elv-card__share br-meta" @click="shareEpisode(v.slug, v.title)">
                Share
              </button>
            </div>
          </article>
        </div>
      </div>
    </section>
  </div>
</template>

<style scoped>
.elv {
  background: #060608;
  color: #f5f2ea;
  min-height: 100dvh;
}

.elv-hero {
  position: relative;
  overflow: hidden;
  padding: calc(88px + var(--safe-top, 0px)) clamp(16px, 4vw, 48px) clamp(44px, 6vw, 72px);
}
.elv-hero__scrim {
  position: absolute;
  inset: 0;
  z-index: 1;
  background: linear-gradient(180deg, rgba(6, 6, 8, 0.56) 0%, rgba(6, 6, 8, 0.78) 65%, #060608 100%);
  pointer-events: none;
}
.elv-hero__inner {
  position: relative;
  z-index: 2;
  max-width: 1200px;
  margin: 0 auto;
  display: grid;
  gap: clamp(18px, 3vw, 28px);
}

.elv-top {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}
.elv-top__left { display: flex; flex-wrap: wrap; align-items: center; gap: 10px 16px; }
.elv-kicker { color: #ffd43b; font-size: 11px; }
.elv-ep-tag {
  padding: 5px 11px;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.2);
  background: rgba(255, 255, 255, 0.06);
  font-size: 10px;
}
.elv-top__actions { display: flex; flex-wrap: wrap; gap: 8px; }
.elv-btn {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  min-height: 44px;
  padding: 0 18px;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.2);
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(10px);
  color: #f5f2ea;
  font: 700 13px/1 var(--font-ui);
  text-decoration: none;
  cursor: pointer;
}
.elv-btn :deep(.ps-icon) { width: 15px; height: 15px; }
.elv-btn--gold { background: #ffd43b; color: #111114; border-color: #ffd43b; }

.elv-meta { display: grid; gap: 8px; }
.elv-title { margin: 0; font-size: clamp(28px, 5vw, 56px); line-height: 0.98; color: #ffffff; }
.elv-dek { margin: 0; font: 400 clamp(15px, 1.8vw, 18px)/1.52 var(--font-ui); color: rgba(245, 242, 234, 0.78); max-width: 66ch; }

.elv-playbook {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 16px;
  padding-top: 20px;
  border-top: 1px solid rgba(255, 255, 255, 0.16);
}
.elv-pb-col {
  padding: 16px;
  border-radius: 14px;
  border: 1px solid rgba(255, 255, 255, 0.12);
  background: rgba(14, 14, 18, 0.65);
  backdrop-filter: blur(14px);
  display: grid;
  gap: 6px;
}
.elv-pb-k { color: #ffd43b; font-size: 10px; }
.elv-pb-k--cobalt { color: #759bff; }
.elv-pb-col p { margin: 0; font: 400 14px/1.5 var(--font-ui); color: rgba(245, 242, 234, 0.86); }

.elv-shelf {
  padding: clamp(32px, 5vw, 56px) clamp(16px, 4vw, 48px) clamp(64px, 8vw, 104px);
}
.elv-shelf__inner { max-width: 1200px; margin: 0 auto; display: grid; gap: 24px; }
.elv-shelf__head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: baseline;
  gap: 8px 16px;
  padding-bottom: 14px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.16);
}
.elv-shelf__title { margin: 0; font-size: clamp(24px, 3.6vw, 36px); }
.elv-shelf__count { color: rgba(245, 242, 234, 0.6); font-size: 10.5px; }

.elv-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 20px;
}
.elv-card {
  border-radius: 16px;
  border: 1px solid rgba(255, 255, 255, 0.12);
  background: rgba(255, 255, 255, 0.03);
  overflow: hidden;
  display: flex;
  flex-direction: column;
  transition: border-color 0.2s ease, transform 0.22s var(--br-ease);
}
.elv-card:hover { border-color: rgba(255, 212, 59, 0.65); transform: translateY(-3px); }
.elv-card.is-active { border-color: #ffd43b; }

.elv-card__hit {
  border: 0;
  padding: 0;
  background: transparent;
  color: inherit;
  text-align: left;
  cursor: pointer;
  display: grid;
}
.elv-card__thumb {
  position: relative;
  aspect-ratio: 16 / 9;
  overflow: hidden;
  background: #121216;
}
.elv-card__thumb img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform 0.55s var(--br-ease); }
.elv-card:hover .elv-card__thumb img { transform: scale(1.05); }
.elv-card__dur {
  position: absolute;
  right: 10px;
  bottom: 10px;
  padding: 4px 8px;
  border-radius: 6px;
  background: rgba(6, 6, 8, 0.8);
  color: #f5f2ea;
  font-size: 10px;
}
.elv-card__body { padding: 16px 18px 10px; display: grid; gap: 6px; }
.elv-card__num { color: #ffd43b; font-size: 10px; }
.elv-card__title { margin: 0; font-size: clamp(20px, 2.2vw, 26px); line-height: 1.06; color: #ffffff; }
.elv-card__dek { margin: 0; font: 400 14px/1.48 var(--font-ui); color: rgba(245, 242, 234, 0.72); }

.elv-card__foot {
  margin-top: auto;
  padding: 10px 18px 14px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-top: 1px solid rgba(255, 255, 255, 0.08);
}
.elv-card__link {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: #ffd43b;
  text-decoration: none;
  font-size: 10.5px;
  min-height: 36px;
}
.elv-card__link :deep(.ps-icon) { width: 14px; height: 14px; }
.elv-card__share {
  border: 0;
  background: transparent;
  color: rgba(245, 242, 234, 0.68);
  cursor: pointer;
  min-height: 36px;
  font-size: 10.5px;
}

@media (max-width: 820px) {
  .elv-playbook { grid-template-columns: 1fr; }
  .elv-grid { grid-template-columns: 1fr; }
}
</style>
