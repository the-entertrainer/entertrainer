<script setup lang="ts">
import { MIND_GLITCH_VIDEOS, getElevateVideo } from '~/content/elevate-videos'
import { ELEVATE_ID_INSIGHTS } from '~/content/cogsci-storyline'

const route = useRoute()
const { pop, hover } = usePlayfulSfx()

useSeoMeta({
  title: 'Mind Glitch Films · Entertrainer',
  description: 'Bilingual animated psychology shorts in English and Hindi, each paired with an instructional design rule and Storyline 360 recipe.'
})

const activeSlug = ref<string>(
  typeof route.query.watch === 'string' && MIND_GLITCH_VIDEOS.some((v) => v.slug === route.query.watch)
    ? route.query.watch
    : MIND_GLITCH_VIDEOS[0]!.slug
)
const featured = computed(() => getElevateVideo(activeSlug.value) ?? MIND_GLITCH_VIDEOS[0]!)
const activeIdx = computed(() => Math.max(0, MIND_GLITCH_VIDEOS.findIndex((v) => v.slug === featured.value.slug)))
const insight = computed(() => ELEVATE_ID_INSIGHTS[featured.value.slug])

function pick(slug: string) {
  pop()
  activeSlug.value = slug
  if (import.meta.client) window.scrollTo({ top: 0, behavior: 'smooth' })
}
</script>

<template>
  <div class="sc-pg">
    <section class="sc-pg__hero sc-pg__hero--rose">
      <div class="sc-pg__hero-copy">
        <span class="sc-badge" style="background: #FFD43B;">ELEVATE &middot; {{ MIND_GLITCH_VIDEOS.length }} FILMS</span>
        <h1>Mind Glitch Shorts</h1>
        <p>Short bilingual psychology videos in English and Hindi, paired with practical course design takeaways and Storyline 360 recipes.</p>
      </div>
      <div class="sc-pg__hero-art">
        <img src="/art/card-mind-glitch.jpg" alt="Mind Glitch retro projector illustration" width="480" height="360" />
      </div>
    </section>

    <section class="sc-player-box">
      <div class="sc-player-top">
        <span class="sc-badge" style="background: #F67499;">EP 0{{ activeIdx + 1 }} &middot; EN / हिन्दी</span>
        <NuxtLink :to="`/elevate/${featured.slug}`" class="sc-link-pill">Episode page &rarr;</NuxtLink>
      </div>
      <EdElevateVideoPlayer :key="featured.slug" :video="featured" />
      <h2>{{ featured.title }}</h2>
      <p>{{ featured.dek }}</p>

      <div v-if="insight" class="sc-notes">
        <div class="sc-note sc-note--sky">
          <small>COGNITIVE MECHANISM</small>
          <p>{{ insight.mechanism }}</p>
        </div>
        <div class="sc-note sc-note--mint">
          <small>COURSE DESIGN RULE</small>
          <p>{{ insight.designRule }}</p>
        </div>
        <div class="sc-note sc-note--gold">
          <small>BUILD IN STORYLINE 360</small>
          <p>{{ insight.storylineRecipe }}</p>
        </div>
      </div>
    </section>

    <section class="sc-list-sec">
      <h2>All episodes</h2>
      <div class="sc-ep-grid">
        <article
          v-for="(v, i) in MIND_GLITCH_VIDEOS"
          :key="v.slug"
          class="sc-ep-card"
          :class="{ 'is-active': v.slug === featured.slug }"
        >
          <button type="button" class="sc-ep-hit" @mouseenter="hover()" @click="pick(v.slug)">
            <div class="sc-ep-thumb">
              <img :src="v.poster" :alt="v.title" width="480" height="270" loading="lazy" />
              <span class="sc-ep-dur">{{ v.tracks.en.duration }}</span>
            </div>
            <div class="sc-ep-body">
              <span class="sc-ep-num">EP 0{{ i + 1 }}{{ v.slug === featured.slug ? ' · Playing' : '' }}</span>
              <h3>{{ v.title }}</h3>
              <p>{{ v.dek }}</p>
            </div>
          </button>
          <NuxtLink :to="`/elevate/${v.slug}`" class="sc-ep-more">Open playbook &rarr;</NuxtLink>
        </article>
      </div>
    </section>
  </div>
</template>

<style scoped>
.sc-pg { max-width: 1180px; margin: 0 auto; padding: clamp(20px, 4vw, 40px) clamp(16px, 4vw, 36px) 56px; display: grid; gap: 36px; }
.sc-pg__hero {
  border: 2.5px solid #1F1D2B; box-shadow: 0 7px 0 #1F1D2B; border-radius: 28px;
  padding: clamp(20px, 3.5vw, 32px); display: grid; grid-template-columns: 1.2fr 0.8fr; gap: 24px; align-items: center;
}
.sc-pg__hero--rose { background: #FDE8EF; }
.sc-pg__hero-copy { display: grid; justify-items: start; gap: 10px; }
.sc-pg__hero-copy h1 { margin: 0; font-family: var(--font-sc-display); font-size: clamp(32px, 5vw, 50px); line-height: 1.02; color: #1F1D2B; }
.sc-pg__hero-copy p { margin: 0; font-family: var(--font-sc-body); font-size: 16px; line-height: 1.5; color: #3E3A52; max-width: 48ch; }
.sc-pg__hero-art { aspect-ratio: 4 / 3; border-radius: 20px; overflow: hidden; border: 2px solid #1F1D2B; background: #FFF8F3; }
.sc-pg__hero-art img { width: 100%; height: 100%; object-fit: cover; display: block; }

.sc-badge { display: inline-flex; padding: 5px 12px; border-radius: 999px; border: 2px solid #1F1D2B; font-family: var(--font-sc-mono); font-size: 10.5px; font-weight: 600; color: #1F1D2B; }
.sc-link-pill { display: inline-flex; align-items: center; min-height: 38px; padding: 0 16px; border-radius: 999px; background: #FFD43B; border: 2px solid #1F1D2B; box-shadow: 0 3px 0 #1F1D2B; font-family: var(--font-sc-display); font-weight: 600; font-size: 13.5px; color: #1F1D2B; text-decoration: none; }

.sc-player-box {
  background: #FFFFFF; border: 2.5px solid #1F1D2B; box-shadow: 0 7px 0 #1F1D2B;
  border-radius: 26px; padding: clamp(16px, 3vw, 28px); display: grid; gap: 14px;
}
.sc-player-top { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px; }
.sc-player-box h2 { margin: 4px 0 0; font-family: var(--font-sc-display); font-size: clamp(24px, 3.6vw, 34px); color: #1F1D2B; }
.sc-player-box > p { margin: 0; font-family: var(--font-sc-body); font-size: 15.5px; color: #3E3A52; max-width: 65ch; }

.sc-notes { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; margin-top: 4px; }
.sc-note { border: 2px solid #1F1D2B; border-radius: 16px; padding: 14px; display: grid; gap: 6px; }
.sc-note small { font-family: var(--font-sc-mono); font-size: 10px; font-weight: 600; letter-spacing: 0.06em; }
.sc-note p { margin: 0; font-family: var(--font-sc-body); font-size: 13.5px; line-height: 1.48; color: #1F1D2B; }
.sc-note--sky { background: #E6F5FE; }
.sc-note--mint { background: #E3FAF6; }
.sc-note--gold { background: #FEF6D8; }

.sc-list-sec { display: grid; gap: 16px; }
.sc-list-sec h2 { margin: 0; font-family: var(--font-sc-display); font-size: clamp(24px, 3.4vw, 32px); }
.sc-ep-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 20px; }
.sc-ep-card {
  background: #FFFFFF; border: 2.5px solid #1F1D2B; box-shadow: 0 6px 0 #1F1D2B; border-radius: 22px;
  overflow: hidden; display: flex; flex-direction: column; transition: transform 0.2s var(--sc-ease);
}
.sc-ep-card:hover { transform: translateY(-4px); }
.sc-ep-card.is-active { background: #FEF6D8; }
.sc-ep-hit { border: 0; padding: 0; background: transparent; text-align: left; cursor: pointer; display: grid; color: inherit; }
.sc-ep-thumb { position: relative; aspect-ratio: 16 / 9; border-bottom: 2px solid #1F1D2B; overflow: hidden; background: #1F1D2B; }
.sc-ep-thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.sc-ep-dur { position: absolute; right: 10px; bottom: 10px; background: #1F1D2B; color: #FFF8F3; border-radius: 999px; padding: 3px 9px; font-family: var(--font-sc-mono); font-size: 10px; }
.sc-ep-body { padding: 14px 16px 8px; display: grid; gap: 4px; }
.sc-ep-num { font-family: var(--font-sc-mono); font-size: 10px; font-weight: 600; color: #855E00; }
.sc-ep-body h3 { margin: 0; font-family: var(--font-sc-display); font-size: 20px; }
.sc-ep-body p { margin: 0; font-family: var(--font-sc-body); font-size: 13.5px; color: #3E3A52; line-height: 1.45; }
.sc-ep-more { margin-top: auto; padding: 10px 16px 14px; font-family: var(--font-sc-display); font-weight: 600; font-size: 14px; color: #1F1D2B; text-decoration: underline; text-decoration-color: #F67499; text-decoration-thickness: 2px; text-underline-offset: 4px; }

@media (max-width: 820px) {
  .sc-pg__hero, .sc-notes, .sc-ep-grid { grid-template-columns: 1fr; }
}
</style>
