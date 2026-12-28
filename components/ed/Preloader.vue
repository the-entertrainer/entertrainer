<script setup lang="ts">
/**
 * Once per tab session: the brand snake is drawn in ink, tail to head, while a
 * dusty-blue brush shape blooms behind it. Then it shuts its eyes.
 * Tap, click, or press Escape / Space / Enter to skip.
 */
import { SNAKE_BODY_PATH, SNAKE_HEAD_PATH } from '~/utils/brandMark'
import { brandCentreline } from '~/utils/brandSpine'

const emit = defineEmits<{ complete: [] }>()

const REVEAL_PATH = 'M ' + brandCentreline().map(([x, y]) => `${x.toFixed(1)} ${y.toFixed(1)}`).join(' L ')

const leaving = ref(false)
let tDone: ReturnType<typeof setTimeout> | undefined
let tLeave: ReturnType<typeof setTimeout> | undefined

function finish() {
  if (leaving.value) return
  leaving.value = true
  clearTimeout(tDone)
  tLeave = setTimeout(() => emit('complete'), 420)
}

function onKeydown(e: KeyboardEvent) {
  if (e.key === 'Escape' || e.key === ' ' || e.key === 'Enter') finish()
}

onMounted(() => {
  window.addEventListener('keydown', onKeydown)
  const reduced = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
    || document.documentElement.getAttribute('data-reduce-motion') === 'on'
  tDone = setTimeout(finish, reduced ? 300 : 2100)
})

onBeforeUnmount(() => {
  clearTimeout(tDone)
  clearTimeout(tLeave)
  window.removeEventListener('keydown', onKeydown)
})
</script>

<template>
  <div
    class="preloader"
    :class="{ 'is-leaving': leaving }"
    role="status"
    aria-label="Loading Entertrainer"
    @click="finish"
  >
    <svg class="preloader__svg" viewBox="-20 -20 280 280" aria-hidden="true">
      <mask id="pl-draw" maskUnits="userSpaceOnUse" x="0" y="0" width="240" height="240">
        <path class="preloader__draw" :d="REVEAL_PATH" pathLength="1" fill="none" stroke="#fff" stroke-width="34" stroke-linecap="round" stroke-linejoin="round" />
      </mask>
      <path
        class="preloader__paint"
        d="M 66 212 C 30 196 8 150 22 118 C 12 82 46 50 80 46 C 108 8 170 14 186 52 C 224 62 236 106 214 134 C 236 176 198 224 154 212 C 126 240 86 236 66 212 Z"
      />
      <g mask="url(#pl-draw)">
        <path :d="SNAKE_BODY_PATH" fill="currentColor" />
      </g>
      <g class="preloader__head" transform="translate(106,122) rotate(180)">
        <path :d="SNAKE_HEAD_PATH" fill="currentColor" />
        <path class="preloader__lid" d="M 2 -5 q 5 3 9 0" fill="none" stroke-width="1.6" stroke-linecap="round" />
      </g>
    </svg>
    <div class="preloader__brand">entertrainer</div>
  </div>
</template>

<style scoped>
.preloader {
  position: fixed;
  inset: 0;
  z-index: 9999;
  background: var(--paper) var(--wash) center / 100% 100% no-repeat;
  color: var(--jacket);
  display: grid;
  place-content: center;
  justify-items: center;
  gap: 14px;
  cursor: pointer;
  user-select: none;
  -webkit-tap-highlight-color: transparent;
  transition: opacity 420ms cubic-bezier(0.22, 1, 0.36, 1);
}
:global([data-theme="dark"] .preloader) { color: var(--ink); }
.preloader.is-leaving { opacity: 0; pointer-events: none; }
.preloader__svg { width: min(74vmin, 420px); height: auto; aspect-ratio: 1; }
.preloader__paint {
  fill: var(--sky);
  opacity: 0.55;
  transform-origin: 120px 124px;
  animation: pl-bloom 1.5s cubic-bezier(0.22, 1, 0.36, 1) both;
}
.preloader__draw {
  stroke-dasharray: 1 1;
  animation: pl-draw 1.4s cubic-bezier(0.6, 0, 0.3, 1) 0.1s both;
}
.preloader__head { animation: pl-fade 0.3s ease 1.3s both; }
.preloader__lid { stroke: var(--paper); }
.preloader__brand {
  font: 800 clamp(22px, 4.4vmin, 30px)/1 var(--font-ui);
  letter-spacing: -0.055em;
  animation: pl-fade 0.6s ease 0.7s both;
}
@keyframes pl-draw { from { stroke-dashoffset: 1; } to { stroke-dashoffset: 0; } }
@keyframes pl-bloom { from { transform: scale(0.3) rotate(-30deg); opacity: 0; } }
@keyframes pl-fade { from { opacity: 0; } }
@media (prefers-reduced-motion: reduce) {
  .preloader__paint, .preloader__draw, .preloader__head, .preloader__brand { animation: none; }
}
html[data-reduce-motion="on"] .preloader__paint,
html[data-reduce-motion="on"] .preloader__draw,
html[data-reduce-motion="on"] .preloader__head,
html[data-reduce-motion="on"] .preloader__brand { animation: none; }
</style>
