<script setup lang="ts">
import { MIND_GLITCH_VIDEOS } from '~/content/elevate-videos'
import { LLM_SKILLS } from '~/content/skills'

const { hover, pop } = usePlayfulSfx()
const { isNight } = useStudioMood()

useSeoMeta({
  title: 'Work & Studio · Entertrainer',
  description: 'Free Articulate Rise 360 code block builder, Mind Glitch bilingual cognitive films, four playable labs, and portable AI skills.'
})

const CARDS = [
  {
    name: 'Rise Code Block Studio',
    year: 'App',
    tag: 'rise 360 tool',
    tagColor: '#2B8AC6',
    bg: '#E8F4FD',
    to: '/empower#rise-studio',
    img: '/art/art-rise.png',
    desc: 'Canva-like WYSIWYG code block designer with 8 templates & 1-click copy'
  },
  {
    name: 'Mind Glitch Films',
    year: `${MIND_GLITCH_VIDEOS.length} Shorts`,
    tag: 'bilingual video',
    tagColor: '#F67499',
    bg: '#FFF6F8',
    to: '/elevate',
    img: '/art/art-films.png',
    desc: 'Animated English & Hindi psychology stories + instructional design notes'
  },
  {
    name: 'Cognitive Labs',
    year: '4 Labs',
    tag: 'experiment',
    tagColor: '#1E9E8D',
    bg: '#EBFBF8',
    to: '/engage',
    img: '/art/art-labs.png',
    desc: 'Playable timing, recall, optical afterimage & number logic mechanics'
  },
  {
    name: 'Portable AI Skills',
    year: `${LLM_SKILLS.length} Playbooks`,
    tag: 'skill.md',
    tagColor: '#8B5CF6',
    bg: '#F6F2FF',
    to: '/empower#portable-skills',
    img: '/art/art-skills.png',
    desc: 'Copy-ready Markdown skills for any LLM workflow'
  },
  ...MIND_GLITCH_VIDEOS.slice(0, 2).map((v) => ({
    name: v.title,
    year: v.tracks.en.duration,
    tag: 'episode',
    tagColor: '#F67499',
    bg: '#18141E',
    dark: true,
    to: `/elevate/${v.slug}`,
    img: v.poster,
    desc: v.dek
  })),
  {
    name: 'Stack · Timing Lab',
    year: 'Playable',
    tag: 'browser game',
    tagColor: '#D97706',
    bg: '#FFFBEB',
    to: '/engage/stack',
    img: '/art/hero-mascot.png',
    desc: 'Precision motor timing drill mapped to Storyline streaks'
  }
]
</script>

<template>
  <ScSpatialStage
    mascot-tip="Every card opens a live studio room object or playable lab."
    guide-art="/art/art-rise.png"
    guide-alt="Rise Studio drafting companion"
  >
    <div class="wk-page" :class="{ 'is-night': isNight }">
      <section id="work" class="wk-inner">
        <div class="wk-head">
          <span class="wk-eyebrow">Studio Object Archive &middot; {{ CARDS.length }} builds</span>
          <h1 id="work-title">WORK</h1>
        </div>

        <div class="wk-grid">
          <NuxtLink
            v-for="card in CARDS"
            :key="card.name"
            :to="card.to"
            class="wk-card"
            :class="{ 'is-dark': card.dark }"
            :style="{ background: card.bg }"
            @mouseenter="hover()"
            @click="pop()"
          >
            <div class="wk-media">
              <img :src="card.img" :alt="card.name" loading="lazy" />
            </div>

            <div class="wk-details">
              <div class="wk-tags">
                <span class="wk-pill" :style="{ background: card.tagColor }">{{ card.tag }}</span>
                <span class="wk-pill wk-pill--arrow" aria-hidden="true">&rarr;</span>
              </div>
              <div class="wk-info">
                <span class="wk-name">{{ card.name }}</span>
                <span class="wk-year">{{ card.year }}</span>
              </div>
            </div>
          </NuxtLink>
        </div>
      </section>
    </div>
  </ScSpatialStage>
</template>

<style scoped>
.wk-page {
  font-family: 'Nunito', var(--font-sc-body), sans-serif;
}
.wk-inner {
  padding: clamp(16px, 3vw, 34px) clamp(16px, 4vw, 48px) 36px;
  max-width: 1320px;
  margin: 0 auto;
}
.wk-head {
  margin-bottom: clamp(20px, 3vw, 34px);
}
.wk-eyebrow {
  display: block;
  font-family: var(--font-sc-mono);
  font-size: 11px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #C23B65;
  margin-bottom: 4px;
}
.wk-page.is-night .wk-eyebrow { color: #FFD43B; }
#work-title {
  margin: 0;
  font-family: 'Anton', sans-serif;
  font-size: clamp(50px, 6.4vw, 96px);
  line-height: 0.94;
  letter-spacing: -1px;
  color: #18141E;
}
.wk-page.is-night #work-title { color: #FFFFFF; }

.wk-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: clamp(16px, 1.8vw, 24px);
  perspective: 1100px;
}

.wk-card {
  position: relative;
  aspect-ratio: 4 / 3;
  border-radius: 20px;
  overflow: hidden;
  text-decoration: none;
  color: #18141E;
  border: 3px solid #18141E;
  box-shadow: 0 8px 0 #18141E;
  display: flex;
  align-items: center;
  justify-content: center;
  transform: rotateX(3deg);
  transition: transform 0.28s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.28s ease;
}
.wk-page.is-night .wk-card {
  border-color: rgba(255, 255, 255, 0.22);
  box-shadow: 0 8px 0 #09070E;
}
.wk-card.is-dark { color: #FFFFFF; }
.wk-card:hover {
  transform: rotateX(0deg) translateY(-6px) scale(1.01);
  box-shadow: 0 13px 0 #18141E;
}
.wk-page.is-night .wk-card:hover {
  box-shadow: 0 13px 0 #09070E;
}

.wk-media {
  width: 100%;
  height: 100%;
  display: grid;
  place-items: center;
  padding: 20px 20px 58px;
}
.wk-card.is-dark .wk-media { padding: 0; }
.wk-media img {
  max-width: 100%;
  max-height: 100%;
  object-fit: contain;
  display: block;
  transition: transform 0.45s cubic-bezier(0.22, 1, 0.36, 1);
}
.wk-card.is-dark .wk-media img { width: 100%; height: 100%; object-fit: cover; }
.wk-card:hover .wk-media img { transform: scale(1.06); }

.wk-details {
  position: absolute;
  inset: auto 0 0 0;
  padding: 26px 18px 14px;
  background: linear-gradient(transparent, rgba(255, 255, 255, 0.94) 52%);
  display: grid;
  gap: 8px;
}
.wk-card.is-dark .wk-details {
  background: linear-gradient(transparent, rgba(24, 20, 30, 0.92) 52%);
}

.wk-tags {
  display: flex;
  align-items: center;
  gap: 8px;
}
.wk-pill {
  border-radius: 999px;
  padding: 4px 11px;
  font-size: 11px;
  font-weight: 800;
  color: #FFFFFF;
  text-transform: capitalize;
  border: 2px solid #18141E;
  opacity: 0;
  transform: translateY(6px);
  transition: opacity 0.24s ease, transform 0.24s ease;
}
.wk-pill--arrow {
  width: 26px;
  height: 26px;
  padding: 0;
  display: grid;
  place-items: center;
  background: #FFD43B;
  color: #18141E;
  transition-delay: 0.05s;
}
.wk-card:hover .wk-pill { opacity: 1; transform: translateY(0); }

.wk-info {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 10px;
}
.wk-name { font-weight: 800; font-size: 15px; }
.wk-year { font-family: var(--font-sc-mono); font-size: 11.5px; opacity: 0.72; white-space: nowrap; }

@media (max-width: 1023px) {
  .wk-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 680px) {
  .wk-grid { grid-template-columns: 1fr; }
  .wk-pill { opacity: 1; transform: none; }
}
</style>
