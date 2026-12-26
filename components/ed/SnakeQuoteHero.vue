<script setup lang="ts">
/**
 * Centered real black-and-white coiled snake `e` emblem with poetic quotes
 * appearing one at a time, gliding slowly along the exact outer contour,
 * and fading gently away into the background.
 */
const QUOTES = [
  'Lead me from the unreal to the real, from darkness to light.',
  'Nothing in this world purifies like knowledge.',
  'Truth alone prevails, never falsehood.',
  'Knowledge is that which liberates.',
  'Arise, awake; seek out the wise and learn.',
  'May my mind hold only good and gentle resolve.',
  'From calm clarity, all sorrow quietly dissolves.',
  'Walk on, keep moving; fortune smiles on the one who keeps going.',
  'Evenness of mind is called yoga.',
  'Consciousness itself is boundless.',
  'Who truly knows where this creation came from?',
  'The earth is my mother; I am her child.'
]

// Exact outer contour offset 26px radially outward from utils/brandMark.ts
// mapped to match the centered 620x620 real B&W snake inside a 1000x1000 viewBox.
const CONTOUR_PATH =
  'M 490.6 809.1 Q 427.9 794.3 397.7 781.1 Q 367.5 767.9 340.6 748.5 ' +
  'Q 313.6 729.0 291.4 704.2 Q 269.1 679.4 252.7 650.3 Q 236.3 621.2 226.5 589.3 ' +
  'Q 216.7 557.4 213.9 524.0 Q 211.2 490.7 215.8 457.6 Q 220.4 424.5 231.9 393.3 ' +
  'Q 243.4 362.1 261.3 334.2 Q 279.2 306.4 302.6 283.1 Q 326.1 259.8 354.0 242.4 ' +
  'Q 381.8 224.9 412.5 214.0 Q 443.2 203.1 475.2 199.1 Q 507.2 195.2 539.0 198.4 ' +
  'Q 570.8 201.6 600.7 211.4 Q 630.6 221.3 657.2 237.4 Q 683.9 253.5 706.0 274.8 ' +
  'Q 728.1 296.0 744.5 321.1 Q 761.0 346.3 771.2 374.0 Q 781.4 401.6 785.0 430.3 ' +
  'Q 788.6 459.0 785.7 487.1 Q 782.7 515.2 773.5 541.1 Q 764.3 567.0 749.9 589.4 ' +
  'Q 735.5 611.8 716.1 629.8 Q 696.8 647.9 671.7 660.7 Q 646.6 673.5 618.5 679.1 ' +
  'Q 590.5 684.8 564.5 683.4 Q 538.5 682.0 516.5 675.8 Q 494.5 669.5 487.9 666.9 T 481.2 664.3'

// Single serene quote runner: glides slowly along the upper contour with zero overlap.
const CYCLE_MS = 14000
const START_OFFSET_MIN = 8
const START_OFFSET_MAX = 46

const currentQuote = ref(QUOTES[0]!)
const startOffset = ref(24)
const quoteOpacity = ref(0.88)

let raf = 0
let startTime = 0

function smoothFade(phase: number): number {
  // Quiet breath at cycle boundary, gentle fade in, long clear glide, gentle fade out
  if (phase < 0.04 || phase > 0.96) return 0
  if (phase < 0.22) {
    const t = (phase - 0.04) / 0.18
    return t * t * (3 - 2 * t)
  }
  if (phase > 0.74) {
    const t = (0.96 - phase) / 0.22
    return t * t * (3 - 2 * t)
  }
  return 1
}

function tick(now: number) {
  const elapsed = now - startTime
  // Seed slightly into the visible sweet spot so opening frame shows a clear arching quote
  const raw = elapsed / CYCLE_MS + 0.36
  const cycleIndex = Math.floor(raw)
  const phase = raw - cycleIndex

  currentQuote.value = QUOTES[cycleIndex % QUOTES.length]!
  startOffset.value = Number((START_OFFSET_MIN + phase * (START_OFFSET_MAX - START_OFFSET_MIN)).toFixed(2))
  quoteOpacity.value = Number((smoothFade(phase) * 0.9).toFixed(3))

  raf = requestAnimationFrame(tick)
}

onMounted(() => {
  const osReduce = (() => {
    try { return window.matchMedia('(prefers-reduced-motion: reduce)').matches } catch { return false }
  })()
  const appReduce = document.documentElement.getAttribute('data-reduce-motion') === 'on'
  if (osReduce || appReduce) {
    currentQuote.value = QUOTES[0]!
    startOffset.value = 24
    quoteOpacity.value = 0.84
    return
  }
  startTime = performance.now()
  raf = requestAnimationFrame(tick)
})

onBeforeUnmount(() => cancelAnimationFrame(raf))
</script>

<template>
  <div class="sqh" aria-label="Entertrainer coiled snake emblem with contemplative quotes">
    <div class="sqh__halo" aria-hidden="true" />

    <svg
      class="sqh__svg"
      viewBox="0 0 1000 1000"
      role="img"
      aria-label="Real black and white coiled snake shaped as the letter e"
    >
      <defs>
        <path id="snake-contour-track" :d="CONTOUR_PATH" fill="none" />
      </defs>

      <!-- Hairline contour track hugging the real snake silhouette -->
      <path
        :d="CONTOUR_PATH"
        fill="none"
        stroke="currentColor"
        stroke-opacity="0.09"
        stroke-width="1.2"
        stroke-linecap="round"
      />

      <!-- Centered real black-and-white coiled snake -->
      <image
        href="/brand/snake-e-real-bw-cutout.png"
        x="190"
        y="190"
        width="620"
        height="620"
        preserveAspectRatio="xMidYMid meet"
        class="sqh__snake"
      />

      <!-- Single uninterrupted quote gliding smoothly along the contour -->
      <text
        class="sqh__quote-text"
        :style="{ opacity: quoteOpacity }"
        aria-hidden="true"
      >
        <textPath
          href="#snake-contour-track"
          :startOffset="`${startOffset}%`"
          method="align"
          spacing="auto"
        >
          {{ currentQuote }}
        </textPath>
      </text>
    </svg>
  </div>
</template>

<style scoped>
.sqh {
  position: relative;
  width: min(88vw, 620px);
  aspect-ratio: 1;
  display: grid;
  place-items: center;
  color: var(--ink);
  user-select: none;
}

.sqh__halo {
  position: absolute;
  inset: 14%;
  border-radius: 50%;
  background: radial-gradient(circle, color-mix(in srgb, var(--ink) 8%, transparent) 0%, transparent 70%);
  pointer-events: none;
}

.sqh__svg {
  position: relative;
  width: 100%;
  height: 100%;
  display: block;
  overflow: visible;
}

.sqh__snake {
  transform-box: fill-box;
  transform-origin: center;
  filter: grayscale(1) contrast(1.08);
  animation: sqh-breathe 6.5s ease-in-out infinite;
}
:global(html[data-theme="light"] .sqh__snake) {
  filter: grayscale(1) contrast(1.22);
}
@keyframes sqh-breathe {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.018); }
}

.sqh__quote-text {
  fill: currentColor;
  font-family: var(--font-display);
  font-style: italic;
  font-weight: 500;
  font-size: 24px;
  letter-spacing: 0.03em;
}

@media (max-width: 640px) {
  .sqh { width: min(96vw, 440px); }
  .sqh__quote-text { font-size: 26px; }
}
@media (prefers-reduced-motion: reduce) {
  .sqh__snake { animation: none; }
}
html[data-reduce-motion="on"] .sqh__snake { animation: none; }
</style>
