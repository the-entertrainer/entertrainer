<script setup lang="ts">
import { ENGAGE_ID_BLUEPRINTS } from '~/content/cogsci-storyline'
const { hover, pop } = usePlayfulSfx()

const LABS = [
  { id: 'stack', num: '01', name: 'Stack', href: '/engage/stack', tag: 'TIMING & PRECISION', bg: '#FEF6D8', pill: '#FFD43B' },
  { id: 'word-of-the-day', num: '02', name: 'Word of the Day', href: '/engage/word-of-the-day', tag: 'ACTIVE RECALL', bg: '#FDE8EF', pill: '#F67499' },
  { id: 'afterimage', num: '03', name: 'Afterimage', href: '/engage/afterimage', tag: 'VISUAL PERCEPTION', bg: '#E6F5FE', pill: '#8FCAF0' },
  { id: 'mind-reader', num: '04', name: 'Mind Reader', href: '/engage/read-my-mind', tag: 'NUMBER LOGIC', bg: '#E3FAF6', pill: '#34D1BF' }
]

useSeoMeta({
  title: 'Cognitive Science Labs · Entertrainer',
  description: 'Four one-minute interactive browser games paired with cognitive science insights and Storyline 360 mechanics.'
})
</script>

<template>
  <div class="sc-pg">
    <section class="sc-pg__hero sc-pg__hero--mint">
      <div class="sc-pg__hero-copy">
        <span class="sc-badge" style="background: #34D1BF;">ENGAGE &middot; 4 PLAYABLE LABS</span>
        <h1>Cognitive Science Labs</h1>
        <p>Play each one-minute browser game first, then adapt the underlying psychology trick and Storyline 360 trigger pattern into your own courses.</p>
      </div>
      <div class="sc-pg__hero-art">
        <img src="/art/card-games.jpg" alt="Playful tabletop collage of stacking blocks, letter tiles, optical disc, and magnifying glass" width="480" height="360" />
      </div>
    </section>

    <section class="sc-gm-grid" aria-label="Playable cognitive labs">
      <NuxtLink
        v-for="lab in LABS"
        :key="lab.id"
        :to="lab.href"
        class="sc-gm-card"
        :style="{ background: lab.bg }"
        @mouseenter="hover()"
        @click="pop()"
      >
        <div class="sc-gm-top">
          <span class="sc-badge" :style="{ background: lab.pill }">{{ lab.num }} &middot; {{ lab.tag }}</span>
          <BrandMark v-if="lab.id !== 'word-of-the-day'" :id="lab.id" :size="56" />
          <span v-else class="sc-tiles" aria-hidden="true"><i>W</i><i class="is-y">O</i><i>D</i></span>
        </div>

        <h2>{{ lab.name }}</h2>

        <div v-if="ENGAGE_ID_BLUEPRINTS[lab.id]" class="sc-gm-notes">
          <p><strong>Science:</strong> {{ ENGAGE_ID_BLUEPRINTS[lab.id]!.cogPrinciple }}</p>
          <p><strong>Storyline 360:</strong> {{ ENGAGE_ID_BLUEPRINTS[lab.id]!.storylineTip }}</p>
        </div>

        <span class="sc-gm-cta">Play {{ lab.name }} &rarr;</span>
      </NuxtLink>
    </section>
  </div>
</template>

<style scoped>
.sc-pg { max-width: 1180px; margin: 0 auto; padding: clamp(20px, 4vw, 40px) clamp(16px, 4vw, 36px) 56px; display: grid; gap: 36px; }
.sc-pg__hero {
  border: 2.5px solid #1F1D2B; box-shadow: 0 7px 0 #1F1D2B; border-radius: 28px;
  padding: clamp(20px, 3.5vw, 32px); display: grid; grid-template-columns: 1.2fr 0.8fr; gap: 24px; align-items: center;
}
.sc-pg__hero--mint { background: #E3FAF6; }
.sc-pg__hero-copy { display: grid; justify-items: start; gap: 10px; }
.sc-pg__hero-copy h1 { margin: 0; font-family: var(--font-sc-display); font-size: clamp(32px, 5vw, 50px); line-height: 1.02; color: #1F1D2B; }
.sc-pg__hero-copy p { margin: 0; font-family: var(--font-sc-body); font-size: 16px; line-height: 1.5; color: #3E3A52; max-width: 48ch; }
.sc-pg__hero-art { aspect-ratio: 4 / 3; border-radius: 20px; overflow: hidden; border: 2px solid #1F1D2B; background: #FFF8F3; }
.sc-pg__hero-art img { width: 100%; height: 100%; object-fit: cover; display: block; }

.sc-badge { display: inline-flex; padding: 5px 12px; border-radius: 999px; border: 2px solid #1F1D2B; font-family: var(--font-sc-mono); font-size: 10px; font-weight: 600; color: #1F1D2B; }

.sc-gm-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 22px; }
.sc-gm-card {
  display: flex; flex-direction: column; gap: 14px;
  border: 2.5px solid #1F1D2B; box-shadow: 0 7px 0 #1F1D2B; border-radius: 26px;
  padding: 22px; text-decoration: none; color: #1F1D2B;
  transition: transform 0.22s var(--sc-ease), box-shadow 0.22s ease;
}
.sc-gm-card:hover { transform: translate(-2px, -5px) rotate(-0.5deg); box-shadow: 0 12px 0 #1F1D2B; }
.sc-gm-top { display: flex; justify-content: space-between; align-items: center; gap: 12px; }
.sc-gm-card h2 { margin: 0; font-family: var(--font-sc-display); font-size: clamp(24px, 3vw, 32px); line-height: 1.05; }
.sc-gm-notes { display: grid; gap: 6px; padding-top: 8px; border-top: 2px dashed rgba(31, 29, 43, 0.2); }
.sc-gm-notes p { margin: 0; font-family: var(--font-sc-body); font-size: 13.5px; line-height: 1.48; color: #3E3A52; }
.sc-gm-cta { margin-top: auto; padding-top: 6px; font-family: var(--font-sc-display); font-weight: 700; font-size: 15px; text-decoration: underline; text-decoration-thickness: 2px; text-underline-offset: 4px; }

.sc-tiles { display: flex; gap: 4px; }
.sc-tiles i {
  font-style: normal; width: 28px; height: 32px; border-radius: 8px;
  background: #FFFFFF; border: 2px solid #1F1D2B; display: grid; place-items: center;
  font-family: var(--font-sc-display); font-weight: 700; font-size: 14px;
}
.sc-tiles i.is-y { background: #FFD43B; }

@media (max-width: 820px) {
  .sc-pg__hero, .sc-gm-grid { grid-template-columns: 1fr; }
}
</style>
