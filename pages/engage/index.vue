<script setup lang="ts">
import { ENGAGE_ID_BLUEPRINTS } from '~/content/cogsci-storyline'
const { hover, pop } = usePlayfulSfx()
const { isNight } = useStudioMood()

const LABS = [
  { id: 'stack', num: '01', name: 'Stack', href: '/engage/stack', tag: 'Timing & precision' },
  { id: 'word-of-the-day', num: '02', name: 'Word of the Day', href: '/engage/word-of-the-day', tag: 'Active recall' },
  { id: 'afterimage', num: '03', name: 'Afterimage', href: '/engage/afterimage', tag: 'Visual perception' },
  { id: 'mind-reader', num: '04', name: 'Mind Reader', href: '/engage/read-my-mind', tag: 'Number logic' }
]

useSeoMeta({
  title: 'Cognitive Labs · Entertrainer',
  description: 'Four one-minute interactive experiments in timing, active recall, perception, and number logic.'
})
</script>

<template>
  <ScSpatialStage
    mascot-tip="Play any lab for 60 seconds, then borrow the underlying cognitive mechanic."
    guide-art="/art/art-labs.png"
    guide-alt="Cognitive puzzle blocks and magnifying lens"
  >
    <div class="en" :class="{ 'is-night': isNight }">
      <section class="en-head" aria-label="Cognitive Labs introduction">
        <div class="en-head__copy">
          <span class="en-eyebrow">Plate III &middot; Four one-minute experiments</span>
          <h1>Cognitive Labs</h1>
          <p>
            Try each small browser game once, then borrow the underlying cognitive principle and interaction pattern for your own learning modules.
          </p>
        </div>
        <div class="en-head__art">
          <img
            src="/art/art-labs.png"
            alt="Illustration of pastel wooden stacking blocks, optical disc, and a brass magnifying glass"
            width="948"
            height="643"
          />
        </div>
      </section>

      <section class="en-list" aria-label="Playable cognitive labs">
        <NuxtLink
          v-for="lab in LABS"
          :key="lab.id"
          :to="lab.href"
          class="en-row"
          @mouseenter="hover()"
          @click="pop()"
        >
          <div class="en-row__top">
            <div class="en-row__meta">
              <span class="en-row__num">{{ lab.num }}</span>
              <span class="en-row__tag">{{ lab.tag }}</span>
            </div>
            <BrandMark v-if="lab.id !== 'word-of-the-day'" :id="lab.id" :size="44" />
            <span v-else class="en-tiles" aria-hidden="true"><i>W</i><i class="is-r">O</i><i>D</i></span>
          </div>

          <div class="en-row__body">
            <h2>{{ lab.name }}</h2>
            <div v-if="ENGAGE_ID_BLUEPRINTS[lab.id]" class="en-notes">
              <p><small>Science</small>{{ ENGAGE_ID_BLUEPRINTS[lab.id]!.cogPrinciple }}</p>
              <p><small>Design idea</small>{{ ENGAGE_ID_BLUEPRINTS[lab.id]!.storylineTip }}</p>
            </div>
          </div>

          <span class="en-row__cta">Play {{ lab.name }} &rarr;</span>
        </NuxtLink>
      </section>
    </div>
  </ScSpatialStage>
</template>

<style scoped>
.en {
  max-width: 1000px;
  margin: 0 auto;
  padding: clamp(18px, 3.5vw, 36px) clamp(18px, 4.5vw, 36px) 36px;
  display: grid;
  gap: clamp(30px, 5vw, 48px);
}

.en-head {
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
  gap: clamp(20px, 4vw, 44px);
  align-items: center;
}
.en-head__copy { display: grid; gap: 10px; }
.en-eyebrow {
  font-family: var(--font-sc-mono);
  font-size: 11px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #C23B65;
}
.en.is-night .en-eyebrow { color: #FFD43B; }
.en-head__copy h1 {
  margin: 0;
  font-family: 'Anton', var(--font-sc-display), sans-serif;
  font-weight: 400;
  font-size: clamp(42px, 5.8vw, 64px);
  line-height: 0.98;
  letter-spacing: -0.015em;
  color: #18141E;
}
.en.is-night .en-head__copy h1 { color: #FFFFFF; }
.en-head__copy p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 16px;
  line-height: 1.65;
  color: #362C33;
  max-width: 46ch;
}
.en.is-night .en-head__copy p { color: #E2D9EE; }
.en-head__art {
  display: grid;
  place-items: center;
  aspect-ratio: 4 / 3;
}
.en-head__art img {
  width: 92%;
  height: 92%;
  object-fit: contain;
  display: block;
  filter: drop-shadow(0 14px 20px rgba(24, 20, 30, 0.18));
  animation: en-float 5.2s ease-in-out infinite;
}

.en-list {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: clamp(16px, 2vw, 22px);
  perspective: 1000px;
}
.en-row {
  display: flex;
  flex-direction: column;
  gap: 16px;
  padding: clamp(20px, 3vw, 28px);
  border-radius: 20px;
  background: #FFFDFC;
  border: 3px solid #18141E;
  box-shadow: 0 8px 0 #18141E;
  text-decoration: none;
  color: #18141E;
  transform: rotateX(2.5deg);
  transition: transform 0.25s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.25s ease;
}
.en.is-night .en-row {
  background: #272238;
  color: #FDF4F5;
  border-color: rgba(255, 255, 255, 0.22);
  box-shadow: 0 8px 0 #09070E;
}
.en-row:hover {
  transform: rotateX(0deg) translateY(-5px);
  box-shadow: 0 12px 0 #18141E;
}
.en.is-night .en-row:hover {
  box-shadow: 0 12px 0 #09070E;
}

.en-row__top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}
.en-row__meta { display: flex; align-items: baseline; gap: 10px; }
.en-row__num { font-family: var(--font-sc-mono); font-size: 11px; font-weight: 700; color: #C23B65; }
.en.is-night .en-row__num { color: #FFD43B; }
.en-row__tag { font-family: var(--font-sc-mono); font-size: 10.5px; letter-spacing: 0.06em; text-transform: uppercase; color: #655A63; }
.en.is-night .en-row__tag { color: #C5B9D6; }

.en-row__body { display: grid; gap: 12px; }
.en-row__body h2 {
  margin: 0;
  font-family: var(--font-sc-display);
  font-weight: 600;
  font-size: clamp(24px, 3vw, 30px);
  line-height: 1.08;
  letter-spacing: -0.02em;
}
.en-notes { display: grid; gap: 10px; }
.en-notes p {
  margin: 0;
  display: grid;
  gap: 2px;
  font-family: var(--font-sc-body);
  font-size: 13.5px;
  line-height: 1.55;
  color: #362C33;
}
.en.is-night .en-notes p { color: #DED5EB; }
.en-notes small {
  font-family: var(--font-sc-mono);
  font-size: 10px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: #C23B65;
}
.en.is-night .en-notes small { color: #FFD43B; }

.en-row__cta {
  margin-top: auto;
  padding-top: 6px;
  font-family: var(--font-sc-body);
  font-size: 13.5px;
  font-weight: 700;
  color: #18141E;
  align-self: flex-start;
  border-bottom: 2px solid #F67499;
  padding-bottom: 1px;
}
.en.is-night .en-row__cta { color: #FFD43B; border-bottom-color: #FFD43B; }
.en-row:hover .en-row__cta { color: #C23B65; border-bottom-color: #C23B65; }

.en-tiles { display: flex; gap: 4px; }
.en-tiles i {
  font-style: normal;
  width: 24px;
  height: 28px;
  border-radius: 6px;
  background: #FFDDE6;
  border: 2px solid #18141E;
  display: grid;
  place-items: center;
  font-family: var(--font-sc-display);
  font-weight: 700;
  font-size: 12.5px;
  color: #18141E;
}
.en-tiles i.is-r { background: #FFD43B; }

@keyframes en-float { 0%, 100% { translate: 0 0; } 50% { translate: 0 -8px; } }

@media (max-width: 780px) {
  .en-head, .en-list { grid-template-columns: 1fr; }
}
@media (prefers-reduced-motion: reduce) {
  .en-head__art img { animation: none !important; }
}
html[data-reduce-motion="on"] .en-head__art img { animation: none !important; }
</style>
