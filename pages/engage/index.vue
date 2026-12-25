<script setup lang="ts">
import { ENGAGE_ID_BLUEPRINTS } from '~/content/cogsci-storyline'
const { hover, pop } = usePlayfulSfx()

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
  <div class="en">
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
          src="/art/art-labs.jpg"
          alt="Watercolor illustration of pastel wooden stacking blocks, a brass magnifying glass over an optical disc, ivory tiles, and dried eucalyptus"
          width="480"
          height="360"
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
</template>

<style scoped>
.en {
  max-width: 980px;
  margin: 0 auto;
  padding: clamp(20px, 4vw, 40px) clamp(20px, 4.5vw, 40px) clamp(40px, 6vw, 64px);
  display: grid;
  gap: clamp(36px, 5vw, 56px);
}

.en-head {
  display: grid;
  grid-template-columns: minmax(0, 1.1fr) minmax(0, 0.9fr);
  gap: clamp(20px, 4vw, 48px);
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
.en-head__copy h1 {
  margin: 0;
  font-family: var(--font-sc-display);
  font-weight: 500;
  font-size: clamp(36px, 5.4vw, 54px);
  line-height: 1.04;
  letter-spacing: -0.025em;
  color: #231C22;
}
.en-head__copy p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 15.5px;
  line-height: 1.65;
  color: #463E45;
  max-width: 46ch;
}
.en-head__art {
  display: grid;
  place-items: center;
  aspect-ratio: 4 / 3;
}
.en-head__art img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  mix-blend-mode: multiply;
  display: block;
}

.en-list {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  border-top: 1px solid rgba(35, 28, 34, 0.14);
}
.en-row {
  display: flex;
  flex-direction: column;
  gap: 16px;
  padding: clamp(22px, 3vw, 32px) clamp(12px, 2.5vw, 28px);
  border-bottom: 1px solid rgba(35, 28, 34, 0.14);
  text-decoration: none;
  color: #231C22;
  transition: background-color 0.24s ease;
}
.en-row:nth-child(odd) {
  border-right: 1px solid rgba(35, 28, 34, 0.14);
}
.en-row:hover {
  background: rgba(255, 255, 255, 0.55);
}

.en-row__top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}
.en-row__meta { display: flex; align-items: baseline; gap: 10px; }
.en-row__num { font-family: var(--font-sc-mono); font-size: 11px; color: #C23B65; }
.en-row__tag { font-family: var(--font-sc-mono); font-size: 10.5px; letter-spacing: 0.06em; text-transform: uppercase; color: #655A63; }

.en-row__body { display: grid; gap: 12px; }
.en-row__body h2 {
  margin: 0;
  font-family: var(--font-sc-display);
  font-weight: 500;
  font-size: clamp(26px, 3vw, 32px);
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
  color: #463E45;
}
.en-notes small {
  font-family: var(--font-sc-mono);
  font-size: 10px;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: #655A63;
}

.en-row__cta {
  margin-top: auto;
  padding-top: 6px;
  font-family: var(--font-sc-body);
  font-size: 13.5px;
  font-weight: 500;
  color: #231C22;
  align-self: flex-start;
  border-bottom: 1.5px solid #F67499;
  padding-bottom: 1px;
  transition: color 0.2s ease, border-color 0.2s ease;
}
.en-row:hover .en-row__cta { color: #C23B65; border-bottom-color: #C23B65; }

.en-tiles { display: flex; gap: 4px; }
.en-tiles i {
  font-style: normal;
  width: 24px;
  height: 28px;
  border-radius: 6px;
  background: #FFFFFF;
  border: 1px solid rgba(35, 28, 34, 0.2);
  display: grid;
  place-items: center;
  font-family: var(--font-sc-display);
  font-weight: 600;
  font-size: 12.5px;
  color: #231C22;
}
.en-tiles i.is-r { background: #F8E1E8; border-color: rgba(194, 59, 101, 0.35); color: #C23B65; }

@media (max-width: 780px) {
  .en-head, .en-list { grid-template-columns: 1fr; }
  .en-row:nth-child(odd) { border-right: 0; }
  .en-row { padding-inline: 4px; }
}
</style>
