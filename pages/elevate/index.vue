<script setup lang="ts">
import { MIND_GLITCH_VIDEOS, getElevateVideo } from '~/content/elevate-videos'
import { ELEVATE_ID_INSIGHTS } from '~/content/cogsci-storyline'

const route = useRoute()

useSeoMeta({
  title: 'CASE FILE 001 · Elevate · Entertrainer',
  description: 'Bilingual 3D psychology shorts in English and Hindi with instructional design playbooks and Storyline 360 recipes.'
})

const activeSlug = ref<string>(
  typeof route.query.watch === 'string' && MIND_GLITCH_VIDEOS.some((v) => v.slug === route.query.watch)
    ? route.query.watch
    : MIND_GLITCH_VIDEOS[0]!.slug
)
const featured = computed(() => getElevateVideo(activeSlug.value) ?? MIND_GLITCH_VIDEOS[0]!)
const activeIndex = computed(() => Math.max(0, MIND_GLITCH_VIDEOS.findIndex((v) => v.slug === featured.value.slug)))
const activeInsight = computed(() => ELEVATE_ID_INSIGHTS[featured.value.slug])

function selectEp(slug: string) {
  activeSlug.value = slug
  if (import.meta.client) window.scrollTo({ top: 0, behavior: 'smooth' })
}
</script>

<template>
  <div class="cf">
    <div class="cf__wrap">
      <!-- Numbered editorial hero mirroring Kyoosang /casefile001 -->
      <section class="cf__sec">
        <div class="cf__head-row">
          <h1 class="cf__num-title">001 FEATURED FILM</h1>
          <span class="cf__meta">EP 0{{ activeIndex + 1 }} / {{ MIND_GLITCH_VIDEOS.length }} &middot; EN &amp; हिन्दी</span>
        </div>
        <p class="cf__sub">MIND GLITCH. BILINGUAL PSYCHOLOGY.</p>
        <EdElevateVideoPlayer :key="featured.slug" :video="featured" />
        <div class="cf__ep-info">
          <h2 class="cf__ep-title">{{ featured.title }}</h2>
          <p class="cf__copy">{{ featured.dek }}</p>
        </div>
      </section>

      <!-- 002 Cognitive Playbook matrix -->
      <section v-if="activeInsight" class="cf__sec">
        <h2 class="cf__num-title">002 ID PLAYBOOK</h2>
        <p class="cf__sub">POWERFUL COGNITION. PRACTICAL APPLICATION.</p>
        <div class="cf__matrix">
          <div class="cf__cell">
            <span class="cf__cell-k">MECHANISM</span>
            <p>{{ activeInsight.mechanism }}</p>
          </div>
          <div class="cf__cell">
            <span class="cf__cell-k">COURSE DESIGN RULE</span>
            <p>{{ activeInsight.designRule }}</p>
          </div>
          <div class="cf__cell cf__cell--wide">
            <span class="cf__cell-k">STORYLINE 360 RECIPE</span>
            <p>{{ activeInsight.storylineRecipe }}</p>
          </div>
        </div>
      </section>

      <!-- 003 Complete episode index -->
      <section class="cf__sec">
        <h2 class="cf__num-title">003 ALL EPISODES</h2>
        <div class="cf__grid">
          <article
            v-for="(v, i) in MIND_GLITCH_VIDEOS"
            :key="v.slug"
            class="cf__item"
            :class="{ on: v.slug === featured.slug }"
          >
            <button type="button" class="cf__item-btn" @click="selectEp(v.slug)">
              <div class="cf__thumb">
                <img :src="v.poster" :alt="v.title" width="640" height="360" loading="lazy" />
              </div>
              <div class="cf__item-body">
                <span class="cf__meta">0{{ i + 1 }} &middot; {{ v.tracks.en.duration }}</span>
                <h3>{{ v.title }}</h3>
                <p>{{ v.dek }}</p>
              </div>
            </button>
            <NuxtLink :to="`/elevate/${v.slug}`" class="cf__item-link">OPEN FULL DOSSIER &rarr;</NuxtLink>
          </article>
        </div>
      </section>
    </div>
  </div>
</template>

<style scoped>
.cf {
  min-height: 100dvh;
  background: #000000;
  color: #ffffff;
  padding: calc(88px + var(--safe-top, 0px)) clamp(16px, 4vw, 56px) 96px;
}
.cf__wrap { max-width: 1180px; margin: 0 auto; display: grid; gap: clamp(56px, 8vw, 96px); }
.cf__sec { display: grid; gap: 18px; border-top: 1px solid rgba(255, 255, 255, 0.28); padding-top: 22px; }
.cf__head-row { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; gap: 10px; }
.cf__num-title {
  margin: 0;
  font-family: var(--font-ks-display);
  font-weight: 900;
  font-style: italic;
  font-size: clamp(22px, 3vw, 34px);
  text-decoration: underline;
  text-underline-offset: 6px;
  text-decoration-thickness: 2px;
}
.cf__sub {
  margin: 0;
  font-family: var(--font-ks-display);
  font-weight: 300;
  font-size: clamp(11px, 1.3vw, 14px);
  letter-spacing: 0.34em;
  color: rgba(255, 255, 255, 0.72);
}
.cf__meta { font-family: var(--font-ks-meta); font-size: 10px; letter-spacing: 0.14em; color: rgba(255, 255, 255, 0.65); }
.cf__ep-info { display: grid; gap: 8px; }
.cf__ep-title { margin: 0; font-family: var(--font-ks-serif); font-size: clamp(26px, 4vw, 42px); font-weight: 400; }
.cf__copy { margin: 0; font-family: var(--font-ks-display); font-size: 15.5px; line-height: 1.55; color: rgba(255, 255, 255, 0.78); max-width: 66ch; }

.cf__matrix { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); border: 1px solid rgba(255, 255, 255, 0.25); }
.cf__cell { padding: 22px; border-right: 1px solid rgba(255, 255, 255, 0.2); border-bottom: 1px solid rgba(255, 255, 255, 0.2); display: grid; gap: 8px; }
.cf__cell--wide { grid-column: 1 / -1; border-right: 0; border-bottom: 0; }
.cf__cell-k { font-family: var(--font-ks-meta); font-size: 10px; letter-spacing: 0.2em; color: #1fd626; }
.cf__cell p { margin: 0; font-family: var(--font-ks-display); font-size: 14.5px; line-height: 1.55; color: rgba(255, 255, 255, 0.88); }

.cf__grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 28px 24px; }
.cf__item { border-bottom: 1px solid rgba(255, 255, 255, 0.22); padding-bottom: 16px; display: grid; gap: 12px; }
.cf__item.on { border-bottom-color: #ffd43b; }
.cf__item-btn { border: 0; background: transparent; color: inherit; padding: 0; text-align: left; cursor: pointer; display: grid; gap: 12px; }
.cf__thumb { aspect-ratio: 16 / 9; overflow: hidden; background: #111; filter: grayscale(0.7); transition: filter 0.3s ease; }
.cf__item:hover .cf__thumb, .cf__item.on .cf__thumb { filter: grayscale(0); }
.cf__thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.cf__item-body { display: grid; gap: 4px; }
.cf__item-body h3 { margin: 0; font-family: var(--font-ks-serif); font-size: 22px; font-weight: 400; }
.cf__item-body p { margin: 0; font-family: var(--font-ks-display); font-size: 13.5px; color: rgba(255, 255, 255, 0.72); line-height: 1.45; }
.cf__item-link { font-family: var(--font-ks-meta); font-size: 10px; letter-spacing: 0.16em; color: #ffffff; text-decoration: underline; text-underline-offset: 4px; justify-self: start; }

@media (max-width: 760px) {
  .cf__matrix, .cf__grid { grid-template-columns: 1fr; }
  .cf__cell { border-right: 0; }
}
</style>
