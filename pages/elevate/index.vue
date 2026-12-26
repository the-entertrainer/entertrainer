<script setup lang="ts">
import { MIND_GLITCH_VIDEOS, getElevateVideo } from '~/content/elevate-videos'
import { ELEVATE_ID_INSIGHTS } from '~/content/cogsci-storyline'

const route = useRoute()
const { pop, hover } = usePlayfulSfx()
const { isNight } = useStudioMood()

useSeoMeta({
  title: 'Mind Glitch · Entertrainer',
  description: 'Bilingual animated psychology shorts in English and Hindi, each paired with a cognitive mechanism and course design note.'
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
  if (import.meta.client) {
    const el = document.getElementById('screening')
    el?.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }
}
</script>

<template>
  <ScSpatialStage
    mascot-tip="5 bilingual psychology shorts with course design notes."
    guide-art="/art/art-films.png"
    guide-alt="Mind Glitch vintage cinema projector"
  >
    <div class="mg" :class="{ 'is-night': isNight }">
      <section class="mg-head" aria-label="Mind Glitch introduction">
        <div class="mg-head__copy">
          <span class="mg-eyebrow">Plate I &middot; {{ MIND_GLITCH_VIDEOS.length }} films</span>
          <h1>Mind Glitch</h1>
          <p>
            Short bilingual psychology stories in English and Hindi. Each film pauses on one cognitive quirk, then pairs it with a practical course design note.
          </p>
        </div>
        <div class="mg-head__art">
          <img
            src="/art/art-films.png"
            alt="Illustration of a vintage 16mm film projector casting rose light onto an open sketchbook"
            width="590"
            height="500"
          />
        </div>
      </section>

      <section id="screening" class="mg-screen" aria-label="Screening room">
        <div class="mg-screen__meta">
          <span>Episode 0{{ activeIdx + 1 }} &middot; EN / हिन्दी</span>
          <NuxtLink :to="`/elevate/${featured.slug}`" class="mg-link" @mouseenter="hover()">
            Full episode page &rarr;
          </NuxtLink>
        </div>

        <div class="mg-player">
          <EdElevateVideoPlayer :key="featured.slug" :video="featured" />
        </div>

        <div class="mg-screen__copy">
          <h2>{{ featured.title }}</h2>
          <p>{{ featured.dek }}</p>
        </div>

        <div v-if="insight" class="mg-notes">
          <div class="mg-note">
            <small>Cognitive mechanism</small>
            <p>{{ insight.mechanism }}</p>
          </div>
          <div class="mg-note">
            <small>Course design rule</small>
            <p>{{ insight.designRule }}</p>
          </div>
          <div class="mg-note">
            <small>Authoring idea</small>
            <p>{{ insight.storylineRecipe }}</p>
          </div>
        </div>
      </section>

      <section class="mg-index" aria-label="All episodes">
        <span class="mg-eyebrow">Film index</span>
        <div class="mg-list">
          <article
            v-for="(v, i) in MIND_GLITCH_VIDEOS"
            :key="v.slug"
            class="mg-row"
            :class="{ 'is-active': v.slug === featured.slug }"
          >
            <button type="button" class="mg-row__hit" @mouseenter="hover()" @click="pick(v.slug)">
              <span class="mg-row__num">0{{ i + 1 }}</span>
              <div class="mg-row__thumb">
                <img :src="v.poster" :alt="v.title" width="320" height="180" loading="lazy" />
                <span class="mg-row__dur">{{ v.tracks.en.duration }}</span>
              </div>
              <div class="mg-row__copy">
                <h3>
                  {{ v.title }}
                  <em v-if="v.slug === featured.slug">Playing</em>
                </h3>
                <p>{{ v.dek }}</p>
              </div>
            </button>
            <NuxtLink :to="`/elevate/${v.slug}`" class="mg-row__link" @mouseenter="hover()">
              Playbook &rarr;
            </NuxtLink>
          </article>
        </div>
      </section>
    </div>
  </ScSpatialStage>
</template>

<style scoped>
.mg {
  max-width: 1000px;
  margin: 0 auto;
  padding: clamp(18px, 3.5vw, 36px) clamp(18px, 4.5vw, 36px) 32px;
  display: grid;
  gap: clamp(32px, 5vw, 52px);
}

.mg-head {
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
  gap: clamp(20px, 4vw, 44px);
  align-items: center;
}
.mg-head__copy { display: grid; gap: 10px; }
.mg-eyebrow {
  font-family: var(--font-sc-mono);
  font-size: 11px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #C23B65;
}
.mg.is-night .mg-eyebrow { color: #FFD43B; }
.mg-head__copy h1 {
  margin: 0;
  font-family: 'Anton', var(--font-sc-display), sans-serif;
  font-weight: 400;
  font-size: clamp(42px, 5.8vw, 64px);
  line-height: 0.98;
  letter-spacing: -0.015em;
  color: #18141E;
}
.mg.is-night .mg-head__copy h1 { color: #FFFFFF; }
.mg-head__copy p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 16px;
  line-height: 1.65;
  color: #362C33;
  max-width: 46ch;
}
.mg.is-night .mg-head__copy p { color: #E2D9EE; }
.mg-head__art {
  display: grid;
  place-items: center;
  aspect-ratio: 4 / 3;
}
.mg-head__art img {
  width: 88%;
  height: 88%;
  object-fit: contain;
  display: block;
  filter: drop-shadow(0 14px 20px rgba(24, 20, 30, 0.18));
  animation: mg-float 5.2s ease-in-out infinite;
}

/* 2.5D Screening Console Card */
.mg-screen {
  display: grid;
  gap: 18px;
  padding: clamp(18px, 3vw, 28px);
  border-radius: 22px;
  background: #FFFDFC;
  border: 3px solid #18141E;
  box-shadow: 0 9px 0 #18141E;
  scroll-margin-top: 24px;
}
.mg.is-night .mg-screen {
  background: #272238;
  border-color: rgba(255, 255, 255, 0.22);
  box-shadow: 0 9px 0 #09070E;
}
.mg-screen__meta {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  font-family: var(--font-sc-mono);
  font-size: 11px;
  letter-spacing: 0.04em;
  color: #655A63;
}
.mg.is-night .mg-screen__meta { color: #C5B9D6; }
.mg-link {
  color: #18141E;
  font-family: var(--font-sc-body);
  font-size: 13.5px;
  font-weight: 700;
  letter-spacing: 0;
  text-decoration: none;
  border-bottom: 2px solid #F67499;
  padding-bottom: 1px;
  transition: color 0.2s ease, border-color 0.2s ease;
}
.mg.is-night .mg-link { color: #FFD43B; }
.mg-link:hover { color: #C23B65; border-bottom-color: #C23B65; }

.mg-player {
  border-radius: 14px;
  overflow: hidden;
  border: 2.5px solid #18141E;
  background: #1A1419;
}

.mg-screen__copy { display: grid; gap: 6px; max-width: 68ch; }
.mg-screen__copy h2 {
  margin: 4px 0 0;
  font-family: var(--font-sc-display);
  font-weight: 600;
  font-size: clamp(24px, 3.4vw, 34px);
  line-height: 1.12;
  letter-spacing: -0.02em;
  color: #18141E;
}
.mg.is-night .mg-screen__copy h2 { color: #FFFFFF; }
.mg-screen__copy p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 15.5px;
  line-height: 1.6;
  color: #463E45;
}
.mg.is-night .mg-screen__copy p { color: #DED5EB; }

.mg-notes {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 18px;
  padding-top: 18px;
  border-top: 2px dashed rgba(24, 20, 30, 0.14);
}
.mg.is-night .mg-notes { border-top-color: rgba(255, 255, 255, 0.14); }
.mg-note { display: grid; gap: 6px; align-content: start; }
.mg-note small {
  font-family: var(--font-sc-mono);
  font-size: 10.5px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: #C23B65;
}
.mg.is-night .mg-note small { color: #FFD43B; }
.mg-note p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 13.5px;
  line-height: 1.6;
  color: #362C33;
}
.mg.is-night .mg-note p { color: #DED5EB; }

.mg-index { display: grid; gap: 14px; }
.mg-list { display: grid; gap: 12px; }
.mg-row {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  gap: 16px;
  align-items: center;
  padding: 14px 18px;
  border-radius: 16px;
  background: #FFFDFC;
  border: 2.5px solid #18141E;
  box-shadow: 0 5px 0 #18141E;
  transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1), background-color 0.2s ease;
}
.mg.is-night .mg-row {
  background: #272238;
  border-color: rgba(255, 255, 255, 0.2);
  box-shadow: 0 5px 0 #09070E;
}
.mg-row:hover { transform: translateY(-2px); }
.mg-row.is-active {
  background: #FFF4F7;
  border-color: #C23B65;
}
.mg.is-night .mg-row.is-active {
  background: #33294D;
  border-color: #FFD43B;
}
.mg-row__hit {
  border: 0;
  padding: 0;
  background: transparent;
  display: grid;
  grid-template-columns: 28px 148px minmax(0, 1fr);
  gap: 16px;
  align-items: center;
  text-align: left;
  cursor: pointer;
  color: inherit;
}
.mg-row__num {
  font-family: var(--font-sc-mono);
  font-size: 11px;
  font-weight: 700;
  color: #C23B65;
}
.mg.is-night .mg-row__num { color: #FFD43B; }
.mg-row__thumb {
  position: relative;
  aspect-ratio: 16 / 9;
  border-radius: 10px;
  overflow: hidden;
  border: 2px solid #18141E;
  background: #1A1419;
}
.mg-row__thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.mg-row__dur {
  position: absolute;
  right: 6px;
  bottom: 6px;
  padding: 2px 7px;
  border-radius: 999px;
  background: rgba(24, 20, 30, 0.86);
  color: #FDF4F5;
  font-family: var(--font-sc-mono);
  font-size: 9.5px;
}
.mg-row__copy { display: grid; gap: 3px; min-width: 0; }
.mg-row__copy h3 {
  margin: 0;
  font-family: var(--font-sc-display);
  font-weight: 600;
  font-size: clamp(18px, 2.2vw, 21px);
  line-height: 1.2;
  color: #18141E;
}
.mg.is-night .mg-row__copy h3 { color: #FFFFFF; }
.mg-row__copy h3 em {
  margin-left: 8px;
  font-style: italic;
  font-size: 13px;
  color: #C23B65;
}
.mg.is-night .mg-row__copy h3 em { color: #FFD43B; }
.mg-row__copy p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 13.5px;
  line-height: 1.48;
  color: #463E45;
}
.mg.is-night .mg-row__copy p { color: #C5B9D6; }
.mg-row__link {
  font-family: var(--font-sc-body);
  font-size: 13px;
  font-weight: 700;
  color: #18141E;
  white-space: nowrap;
  text-decoration: none;
  border-bottom: 2px solid rgba(24, 20, 30, 0.28);
  padding-bottom: 1px;
}
.mg.is-night .mg-row__link { color: #FFD43B; border-bottom-color: rgba(255, 212, 59, 0.45); }
.mg-row__link:hover { color: #C23B65; border-bottom-color: #C23B65; }

@keyframes mg-float { 0%, 100% { translate: 0 0; } 50% { translate: 0 -8px; } }

@media (max-width: 780px) {
  .mg-head, .mg-notes { grid-template-columns: 1fr; }
  .mg-row { grid-template-columns: 1fr; gap: 10px; }
  .mg-row__hit { grid-template-columns: 1fr; gap: 10px; }
  .mg-row__num { display: none; }
  .mg-row__thumb { width: min(100%, 280px); }
  .mg-row__link { justify-self: start; }
}
@media (prefers-reduced-motion: reduce) {
  .mg-head__art img { animation: none !important; }
}
html[data-reduce-motion="on"] .mg-head__art img { animation: none !important; }
</style>
