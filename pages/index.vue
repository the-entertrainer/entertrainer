<script setup lang="ts">
import { MIND_GLITCH_VIDEOS } from '~/content/elevate-videos'
import { SNAKE_BODY_PATH, SNAKE_HEAD_PATH, SNAKE_TONGUE_PATH } from '~/utils/brandMark'

useSeoMeta({
  title: 'Entertrainer',
  description: 'Entertrainer turns cognitive science, motion, and Articulate Storyline 360 code into action.',
  ogTitle: 'Entertrainer',
  ogDescription: 'Entertrainer turns cognitive science, motion, and Articulate Storyline 360 code into action.'
})

const reelIdx = ref(0)
const currentReel = computed(() => MIND_GLITCH_VIDEOS[reelIdx.value] ?? MIND_GLITCH_VIDEOS[0]!)
let reelTimer: ReturnType<typeof setInterval> | undefined

onMounted(() => {
  reelTimer = setInterval(() => {
    if (document.hidden) return
    reelIdx.value = (reelIdx.value + 1) % MIND_GLITCH_VIDEOS.length
  }, 5500)
})
onBeforeUnmount(() => clearInterval(reelTimer))
</script>

<template>
  <div class="ks-home">
    <!-- ══════════════════════════════════════════════════════════════════
         BAND 01 · ASYMMETRICAL SPLIT-TYPOGRAPHY HERO COLLAGE (#000000)
         ══════════════════════════════════════════════════════════════════ -->
    <section class="ks-hero" aria-label="Entertrainer hero collage">
      <div class="ks-hero__canvas">
        <!-- Giant outlined coiled snake "e" interlocking with ExtraBold Italic wordmark -->
        <div class="ks-hero__mark-row">
          <div class="ks-hero__outline-e" aria-hidden="true">
            <svg viewBox="0 0 240 240">
              <path
                :d="SNAKE_BODY_PATH"
                fill="none"
                stroke="#FFFFFF"
                stroke-width="2.2"
                stroke-linejoin="round"
              />
              <g transform="translate(106,122) rotate(180)">
                <path :d="SNAKE_TONGUE_PATH" fill="none" stroke="#E8352E" stroke-width="2.2" stroke-linecap="round" />
                <path :d="SNAKE_HEAD_PATH" fill="none" stroke="#FFFFFF" stroke-width="2.2" />
              </g>
            </svg>
          </div>
          <h1 class="ks-hero__name">
            <span class="ks-sr">e</span>ntertrainer
          </h1>
          <p class="ks-hero__micro">is a cognitive lab</p>
        </div>

        <!-- Center silent looping film window (Mind Glitch cinema reel) -->
        <NuxtLink :to="`/elevate/${currentReel.slug}`" class="ks-hero__reel" :aria-label="`Watch ${currentReel.title}`">
          <img
            :key="currentReel.slug"
            :src="currentReel.poster"
            :alt="currentReel.title"
            width="480"
            height="360"
            loading="eager"
          />
          <span class="ks-hero__reel-cap">0{{ reelIdx + 1 }} / {{ currentReel.title }}</span>
        </NuxtLink>

        <!-- Left stacked wide-tracked narrative waterfall -->
        <div class="ks-hero__story">
          <p class="ks-w ks-w--sm">,who builds</p>
          <p class="ks-w ks-w--it">stories</p>
          <p class="ks-w ks-w--it">,psycho</p>
          <p class="ks-w ks-w--it">logy</p>
          <p class="ks-w ks-w--sm">,and</p>
          <p class="ks-hero__climax">
            <span class="ks-w ks-w--wide">ideas</span>
            <span class="ks-w ks-w--wide">into</span>
            <span class="ks-script">action.</span>
          </p>
        </div>

        <!-- Right 90°-rotated vertical discipline spine + Devanagari calligraphy -->
        <div class="ks-hero__spine" aria-hidden="true">
          <span class="ks-spine-word">Learning Lab</span>
          <span class="ks-spine-and">and</span>
          <span class="ks-spine-word ks-spine-word--2">Storyline 360</span>
          <span class="ks-spine-deva">शिक्षण</span>
        </div>

        <!-- Minimal hairline scroll arrow on right edge -->
        <a href="#sketchbook" class="ks-hero__down" aria-label="Scroll to sketchbook">&#8595;</a>
      </div>
    </section>

    <!-- ══════════════════════════════════════════════════════════════════
         BAND 02 · INTERACTIVE STICKER SKETCHBOOK (5 Spreads + Classified Folder)
         ══════════════════════════════════════════════════════════════════ -->
    <div id="sketchbook">
      <KsSketchbook />
    </div>

    <!-- ══════════════════════════════════════════════════════════════════
         BAND 03 · ARCHITECTURAL CUTTING MAT & LIVE DRAFTING BENCH
         ══════════════════════════════════════════════════════════════════ -->
    <KsCuttingMat />

    <!-- ══════════════════════════════════════════════════════════════════
         BAND 04 · SCROLL-DRIVEN PIXEL EXPLOSION ("ACTION")
         ══════════════════════════════════════════════════════════════════ -->
    <KsPixelExplosion />

    <!-- ══════════════════════════════════════════════════════════════════
         BAND 05 · TACTILE #E6E5E1 CONTACT BUSINESS CARD
         ══════════════════════════════════════════════════════════════════ -->
    <KsContactCard />
  </div>
</template>

<style scoped>
.ks-home {
  width: 100%;
  background: #000000;
  color: #ffffff;
  overflow-x: clip;
}

.ks-sr {
  position: absolute;
  width: 1px;
  height: 1px;
  overflow: hidden;
  clip: rect(0 0 0 0);
}

/* ── BAND 01 · Kyoosang Choi Asymmetrical Split-Typography Hero ─────────── */
.ks-hero {
  position: relative;
  width: 100%;
  min-height: 100svh;
  background: #000000;
  color: #ffffff;
  display: grid;
  align-items: center;
  padding: calc(74px + var(--safe-top, 0px)) clamp(16px, 3vw, 48px) 48px;
}

.ks-hero__canvas {
  position: relative;
  width: 100%;
  max-width: 1380px;
  min-height: clamp(560px, 78svh, 760px);
  margin: 0 auto;
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 0.9fr) auto;
  grid-template-rows: auto 1fr;
  column-gap: clamp(14px, 3vw, 44px);
  row-gap: clamp(20px, 3.5vw, 38px);
}

.ks-hero__mark-row {
  grid-column: 1 / 3;
  grid-row: 1;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px clamp(10px, 2vw, 28px);
  position: relative;
  z-index: 2;
}

.ks-hero__outline-e {
  width: clamp(92px, 14vw, 198px);
  height: clamp(92px, 14vw, 198px);
  flex: none;
  margin-right: clamp(-32px, -3.5vw, -56px);
}
.ks-hero__outline-e svg { width: 100%; height: 100%; display: block; }

.ks-hero__name {
  margin: 0;
  font-family: var(--font-ks-display);
  font-weight: 900;
  font-style: italic;
  font-size: clamp(38px, 6.8vw, 96px);
  line-height: 0.9;
  letter-spacing: -0.02em;
  color: #ffffff;
}

.ks-hero__micro {
  margin: 0;
  font-family: var(--font-ks-display);
  font-weight: 300;
  font-size: clamp(10px, 1.15vw, 15px);
  line-height: 1.4;
  letter-spacing: 0.65em;
  color: rgba(255, 255, 255, 0.92);
  padding-top: 8px;
}

.ks-hero__reel {
  grid-column: 2;
  grid-row: 2;
  align-self: center;
  justify-self: center;
  position: relative;
  width: min(100%, 400px);
  aspect-ratio: 4 / 3;
  overflow: hidden;
  background: #111111;
  display: block;
  text-decoration: none;
  filter: grayscale(0.82) contrast(1.12);
  transition: filter 0.35s ease, transform 0.35s ease;
}
.ks-hero__reel:hover { filter: grayscale(0) contrast(1.05); transform: scale(1.02); }
.ks-hero__reel img { width: 100%; height: 100%; object-fit: cover; display: block; }
.ks-hero__reel-cap {
  position: absolute;
  left: 8px;
  bottom: 8px;
  background: rgba(0, 0, 0, 0.78);
  color: #ffffff;
  font-family: var(--font-ks-meta);
  font-size: 9px;
  letter-spacing: 0.1em;
  padding: 4px 7px;
  text-transform: uppercase;
}

.ks-hero__story {
  grid-column: 1 / 3;
  grid-row: 2;
  align-self: end;
  display: grid;
  gap: clamp(10px, 2vw, 24px);
  position: relative;
  z-index: 2;
  pointer-events: none;
}

.ks-w {
  margin: 0;
  font-family: var(--font-ks-display);
  font-weight: 300;
  color: #ffffff;
  line-height: 1.15;
}
.ks-w--sm { font-size: clamp(10px, 1.1vw, 15px); letter-spacing: 0.68em; }
.ks-w--it { font-style: italic; font-size: clamp(16px, 2.2vw, 28px); letter-spacing: 0.48em; }
.ks-w--wide { font-style: italic; font-size: clamp(16px, 2.4vw, 30px); letter-spacing: 0.62em; }

.ks-hero__climax {
  margin: 12px 0 0;
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  gap: 10px clamp(20px, 4vw, 68px);
}
.ks-script {
  font-family: var(--font-ks-script);
  font-size: clamp(22px, 3vw, 38px);
  line-height: 1;
  color: #ffffff;
}

.ks-hero__spine {
  grid-column: 3;
  grid-row: 1 / 3;
  display: grid;
  grid-template-columns: auto auto;
  gap: 12px 30px;
  align-items: start;
  justify-items: center;
  padding-top: 8px;
}
.ks-spine-word {
  writing-mode: vertical-rl;
  font-family: var(--font-ks-display);
  font-weight: 900;
  font-style: italic;
  font-size: clamp(26px, 4.2vw, 62px);
  line-height: 1.12;
  letter-spacing: -0.02em;
  color: #ffffff;
  white-space: nowrap;
}
.ks-spine-word--2 { grid-row: 1 / 3; }
.ks-spine-and {
  writing-mode: vertical-rl;
  font-family: var(--font-ks-display);
  font-weight: 300;
  font-size: 11px;
  letter-spacing: 0.48em;
  opacity: 0.8;
  padding-top: 12px;
}
.ks-spine-deva {
  grid-column: 1 / -1;
  font-family: 'Noto Sans Devanagari', sans-serif;
  font-weight: 400;
  font-size: clamp(28px, 3.6vw, 48px);
  letter-spacing: 0.08em;
  color: rgba(255, 255, 255, 0.34);
  writing-mode: vertical-rl;
  margin-top: 12px;
}

.ks-hero__down {
  position: absolute;
  right: 0;
  bottom: 18px;
  color: rgba(255, 255, 255, 0.72);
  font-size: 20px;
  text-decoration: none;
  padding: 8px;
  transition: transform 0.2s ease, color 0.2s ease;
}
.ks-hero__down:hover { color: #ffd43b; transform: translateY(4px); }

@media (max-width: 920px) {
  .ks-hero {
    min-height: 0;
    padding: calc(68px + var(--safe-top, 0px)) 16px 36px;
  }
  .ks-hero__canvas {
    min-height: 0;
    grid-template-columns: minmax(0, 1fr) auto;
    grid-template-rows: auto auto auto;
    column-gap: 10px;
    row-gap: 20px;
  }
  .ks-hero__mark-row {
    grid-column: 1 / -1;
    gap: 4px 10px;
  }
  .ks-hero__outline-e {
    width: 78px;
    height: 78px;
    margin-right: -18px;
  }
  .ks-hero__name { font-size: clamp(30px, 8.6vw, 44px); }
  .ks-hero__micro { width: 100%; letter-spacing: 0.38em; font-size: 9px; padding-left: 4px; }
  .ks-hero__reel {
    grid-column: 1;
    grid-row: 2;
    width: 100%;
    max-width: 260px;
    justify-self: start;
  }
  .ks-hero__spine {
    grid-column: 2;
    grid-row: 2 / 4;
    padding-top: 0;
    gap: 8px 14px;
  }
  .ks-spine-word { font-size: clamp(22px, 6.2vw, 32px); }
  .ks-spine-deva { font-size: 22px; }
  .ks-hero__story {
    grid-column: 1;
    grid-row: 3;
    align-self: start;
    gap: 8px;
  }
  .ks-w--sm { letter-spacing: 0.32em; font-size: 9px; }
  .ks-w--it { letter-spacing: 0.24em; font-size: 16px; }
  .ks-w--wide { letter-spacing: 0.28em; font-size: 16px; }
  .ks-script { font-size: 22px; }
  .ks-hero__down { display: none; }
}
</style>
