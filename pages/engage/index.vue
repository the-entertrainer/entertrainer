<script setup lang="ts">
import { ENGAGE_ID_BLUEPRINTS } from '~/content/cogsci-storyline'

const LABS = [
  { id: 'stack', num: '01', name: 'Stack', href: '/engage/stack', meta: 'TIMING & PRECISION', count: '38 TILES' },
  { id: 'word-of-the-day', num: '02', name: 'Word of the Day', href: '/engage/word-of-the-day', meta: 'ACTIVE RECALL', count: 'DAILY' },
  { id: 'afterimage', num: '03', name: 'Afterimage', href: '/engage/afterimage', meta: 'VISUAL PERCEPTION', count: '60 SEC' },
  { id: 'mind-reader', num: '04', name: 'Mind Reader', href: '/engage/read-my-mind', meta: 'NUMBER LOGIC', count: '33 TILES' }
]

const MOSAIC_TILES = Array.from({ length: 24 }, (_, i) => LABS[i % LABS.length]!)

useSeoMeta({
  title: 'Visual Archive · Engage · Entertrainer',
  description: 'Pure white gallery archive of one-minute cognitive science labs and Storyline 360 mechanics.'
})
</script>

<template>
  <div class="arc">
    <div class="arc__wrap">
      <!-- Pure white gallery mosaic matching Kyoosang Choi /archive -->
      <section class="arc__mosaic-sec" aria-label="Interactive lab tile archive">
        <div class="arc__mosaic">
          <NuxtLink
            v-for="(t, i) in MOSAIC_TILES"
            :key="i"
            :to="t.href"
            class="arc__tile"
            :aria-label="`Play ${t.name}`"
          >
            <span class="arc__tile-n">{{ String(i + 1).padStart(2, '0') }}</span>
            <span class="arc__tile-t">{{ t.name }}</span>
          </NuxtLink>
          <div class="arc__center-msg" aria-hidden="true">
            <span>PRESS ANY TILE</span>
            <strong>TO PLAY</strong>
          </div>
        </div>
      </section>

      <!-- Monochrome specimen index with CogSci + Storyline 360 notes -->
      <section class="arc__index" aria-label="Cognitive lab notes">
        <header class="arc__head">
          <h1>Latest Studies</h1>
          <span>4 INTERACTIVE LABS</span>
        </header>

        <div class="arc__list">
          <NuxtLink v-for="lab in LABS" :key="lab.id" :to="lab.href" class="arc__row">
            <div class="arc__row-left">
              <span class="arc__note">Note 0{{ lab.num }}</span>
              <h2>{{ lab.name }}</h2>
              <span class="arc__meta">{{ lab.meta }} &middot; {{ lab.count }}</span>
            </div>
            <div class="arc__row-mid">
              <p v-if="ENGAGE_ID_BLUEPRINTS[lab.id]">
                <strong>Science:</strong> {{ ENGAGE_ID_BLUEPRINTS[lab.id]!.cogPrinciple }}
              </p>
              <p v-if="ENGAGE_ID_BLUEPRINTS[lab.id]">
                <strong>Storyline 360:</strong> {{ ENGAGE_ID_BLUEPRINTS[lab.id]!.storylineTip }}
              </p>
            </div>
            <span class="arc__play">PLAY &rarr;</span>
          </NuxtLink>
        </div>
      </section>
    </div>
  </div>
</template>

<style scoped>
.arc {
  min-height: 100dvh;
  background: #ffffff;
  color: #000000;
  padding: calc(88px + var(--safe-top, 0px)) clamp(16px, 4vw, 56px) 96px;
}
.arc__wrap { max-width: 1200px; margin: 0 auto; display: grid; gap: clamp(48px, 7vw, 88px); }

.arc__mosaic {
  position: relative;
  display: grid;
  grid-template-columns: repeat(6, minmax(0, 1fr));
  gap: 8px;
}
.arc__tile {
  aspect-ratio: 1;
  border: 1px solid rgba(0, 0, 0, 0.2);
  background: #f5f5f3;
  color: #111111;
  text-decoration: none;
  padding: 10px;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  transition: background-color 0.2s ease, color 0.2s ease, transform 0.2s ease;
}
.arc__tile:nth-child(3n) { background: #111111; color: #ffffff; }
.arc__tile:nth-child(5n) { background: #e6e5e1; color: #111111; }
.arc__tile:hover { background: #ffd43b; color: #000000; transform: scale(0.97); }
.arc__tile-n { font-family: var(--font-ks-meta); font-size: 9px; opacity: 0.65; }
.arc__tile-t { font-family: var(--font-ks-serif); font-size: 12px; line-height: 1.15; }

.arc__center-msg {
  position: absolute;
  left: 50%; top: 50%;
  transform: translate(-50%, -50%);
  background: #ffffff;
  border: 1px solid #000000;
  padding: 18px 28px;
  display: grid;
  text-align: center;
  gap: 2px;
  pointer-events: none;
  box-shadow: 0 18px 40px rgba(0, 0, 0, 0.14);
}
.arc__center-msg span { font-family: var(--font-ks-meta); font-size: 10px; letter-spacing: 0.22em; }
.arc__center-msg strong { font-family: var(--font-ks-display); font-weight: 900; font-style: italic; font-size: 24px; }

.arc__index { display: grid; gap: 20px; }
.arc__head {
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline;
  border-bottom: 1px solid #000000; padding-bottom: 12px;
}
.arc__head h1 { margin: 0; font-family: var(--font-ks-serif); font-size: clamp(28px, 4vw, 44px); font-weight: 400; }
.arc__head span { font-family: var(--font-ks-meta); font-size: 10px; letter-spacing: 0.18em; }

.arc__list { display: grid; }
.arc__row {
  display: grid;
  grid-template-columns: 240px minmax(0, 1fr) auto;
  gap: 24px;
  align-items: center;
  padding: 24px 6px;
  border-bottom: 1px solid rgba(0, 0, 0, 0.2);
  color: #000000;
  text-decoration: none;
  transition: background-color 0.2s ease, padding-inline 0.2s ease;
}
.arc__row:hover { background: #f2f1ed; padding-inline: 16px; }
.arc__note { font-family: var(--font-ks-meta); font-size: 9.5px; letter-spacing: 0.18em; color: #555; }
.arc__row-left h2 { margin: 4px 0; font-family: var(--font-ks-serif); font-size: 28px; font-weight: 400; line-height: 1.05; }
.arc__meta { font-family: var(--font-ks-meta); font-size: 9.5px; letter-spacing: 0.12em; color: #444; }
.arc__row-mid { display: grid; gap: 6px; }
.arc__row-mid p { margin: 0; font-family: var(--font-ks-display); font-size: 13.5px; line-height: 1.48; color: #222; }
.arc__play { font-family: var(--font-ks-meta); font-size: 10.5px; letter-spacing: 0.18em; text-decoration: underline; text-underline-offset: 4px; }

@media (max-width: 820px) {
  .arc__mosaic { grid-template-columns: repeat(3, minmax(0, 1fr)); }
  .arc__row { grid-template-columns: 1fr; gap: 12px; padding: 20px 0; }
  .arc__row:hover { padding-inline: 0; }
}
</style>
