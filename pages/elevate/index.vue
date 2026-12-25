<script setup lang="ts">
import { MIND_GLITCH_VIDEOS, getElevateVideo } from '~/content/elevate-videos'
import { ELEVATE_ID_INSIGHTS } from '~/content/cogsci-storyline'

const route = useRoute()
const { pop, hover } = usePlayfulSfx()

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
  <div class="mg">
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
          src="/art/art-films.jpg"
          alt="Watercolor illustration of a vintage 16mm film projector casting rose light onto an open sketchbook"
          width="480"
          height="360"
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
</template>

<style scoped>
.mg {
  max-width: 980px;
  margin: 0 auto;
  padding: clamp(20px, 4vw, 40px) clamp(20px, 4.5vw, 40px) clamp(40px, 6vw, 64px);
  display: grid;
  gap: clamp(40px, 6vw, 64px);
}

.mg-head {
  display: grid;
  grid-template-columns: minmax(0, 1.1fr) minmax(0, 0.9fr);
  gap: clamp(20px, 4vw, 48px);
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
.mg-head__copy h1 {
  margin: 0;
  font-family: var(--font-sc-display);
  font-weight: 500;
  font-size: clamp(36px, 5.4vw, 54px);
  line-height: 1.04;
  letter-spacing: -0.025em;
  color: #231C22;
}
.mg-head__copy p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 15.5px;
  line-height: 1.65;
  color: #463E45;
  max-width: 46ch;
}
.mg-head__art {
  display: grid;
  place-items: center;
  aspect-ratio: 4 / 3;
}
.mg-head__art img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  mix-blend-mode: multiply;
  display: block;
}

.mg-screen {
  display: grid;
  gap: 18px;
  padding-top: 24px;
  border-top: 1px solid rgba(35, 28, 34, 0.12);
  scroll-margin-top: 24px;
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
.mg-link {
  color: #231C22;
  font-family: var(--font-sc-body);
  font-size: 13.5px;
  font-weight: 500;
  letter-spacing: 0;
  text-decoration: none;
  border-bottom: 1.5px solid #F67499;
  padding-bottom: 1px;
  transition: color 0.2s ease, border-color 0.2s ease;
}
.mg-link:hover { color: #C23B65; border-bottom-color: #C23B65; }

.mg-player {
  border-radius: 14px;
  overflow: hidden;
  border: 1px solid rgba(35, 28, 34, 0.1);
  background: #1A1419;
  box-shadow: 0 20px 44px -26px rgba(35, 28, 34, 0.28);
}

.mg-screen__copy { display: grid; gap: 6px; max-width: 68ch; }
.mg-screen__copy h2 {
  margin: 4px 0 0;
  font-family: var(--font-sc-display);
  font-weight: 500;
  font-size: clamp(24px, 3.4vw, 34px);
  line-height: 1.12;
  letter-spacing: -0.02em;
  color: #231C22;
}
.mg-screen__copy p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 15.5px;
  line-height: 1.6;
  color: #463E45;
}

.mg-notes {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 24px;
  padding-top: 20px;
  border-top: 1px solid rgba(35, 28, 34, 0.12);
}
.mg-note { display: grid; gap: 6px; align-content: start; }
.mg-note small {
  font-family: var(--font-sc-mono);
  font-size: 10.5px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: #C23B65;
}
.mg-note p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 13.5px;
  line-height: 1.6;
  color: #463E45;
}

.mg-index { display: grid; gap: 14px; }
.mg-list { display: grid; border-top: 1px solid rgba(35, 28, 34, 0.14); }
.mg-row {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  gap: 16px;
  align-items: center;
  padding: 18px 4px;
  border-bottom: 1px solid rgba(35, 28, 34, 0.14);
  transition: background-color 0.2s ease;
}
.mg-row.is-active { background: rgba(246, 116, 153, 0.07); padding-inline: 12px; border-radius: 10px; border-bottom-color: rgba(194, 59, 101, 0.2); }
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
  color: #C23B65;
  opacity: 0.82;
}
.mg-row__thumb {
  position: relative;
  aspect-ratio: 16 / 9;
  border-radius: 8px;
  overflow: hidden;
  border: 1px solid rgba(35, 28, 34, 0.12);
  background: #1A1419;
}
.mg-row__thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.mg-row__dur {
  position: absolute;
  right: 6px;
  bottom: 6px;
  padding: 2px 7px;
  border-radius: 999px;
  background: rgba(35, 28, 34, 0.82);
  color: #FDF4F5;
  font-family: var(--font-sc-mono);
  font-size: 9.5px;
}
.mg-row__copy { display: grid; gap: 3px; min-width: 0; }
.mg-row__copy h3 {
  margin: 0;
  font-family: var(--font-sc-display);
  font-weight: 500;
  font-size: clamp(18px, 2.2vw, 22px);
  line-height: 1.2;
  color: #231C22;
}
.mg-row__copy h3 em {
  margin-left: 8px;
  font-style: italic;
  font-size: 13px;
  color: #C23B65;
}
.mg-row__copy p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 13.5px;
  line-height: 1.48;
  color: #655A63;
}
.mg-row__link {
  font-family: var(--font-sc-body);
  font-size: 13px;
  font-weight: 500;
  color: #231C22;
  white-space: nowrap;
  text-decoration: none;
  border-bottom: 1px solid rgba(35, 28, 34, 0.28);
  padding-bottom: 1px;
}
.mg-row__link:hover { color: #C23B65; border-bottom-color: #C23B65; }

@media (max-width: 780px) {
  .mg-head, .mg-notes { grid-template-columns: 1fr; }
  .mg-row { grid-template-columns: 1fr; gap: 10px; }
  .mg-row__hit { grid-template-columns: 1fr; gap: 10px; }
  .mg-row__num { display: none; }
  .mg-row__thumb { width: min(100%, 280px); }
  .mg-row__link { justify-self: start; }
}
</style>
