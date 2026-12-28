<script setup lang="ts">
/**
 * Once per tab session: the brand snake is drawn in ink, tail to head, while a
 * dusty-blue brush shape blooms behind it.
 * Tap, click, or press Escape / Space / Enter to skip.
 */
import { SNAKE_MARK_PATH, SNAKE_PAINT_PATH } from '~/utils/brandMark'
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
        <path class="preloader__draw" :d="REVEAL_PATH" pathLength="1" fill="none" stroke="#fff" stroke-width="30" stroke-linecap="round" stroke-linejoin="round" />
      </mask>
      <path class="preloader__paint" :d="SNAKE_PAINT_PATH" />
      <g mask="url(#pl-draw)">
        <path :d="SNAKE_MARK_PATH" fill="currentColor" fill-rule="evenodd" />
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
.preloader__brand {
  font: 800 clamp(22px, 4.4vmin, 30px)/1 var(--font-ui);
  letter-spacing: -0.055em;
  animation: pl-fade 0.6s ease 0.7s both;
}
@keyframes pl-draw { from { stroke-dashoffset: 1; } to { stroke-dashoffset: 0; } }
@keyframes pl-bloom { from { transform: scale(0.3) rotate(-30deg); opacity: 0; } }
@keyframes pl-fade { from { opacity: 0; } }
@media (prefers-reduced-motion: reduce) {
  .preloader__paint, .preloader__draw, .preloader__brand { animation: none; }
}
html[data-reduce-motion="on"] .preloader__paint,
html[data-reduce-motion="on"] .preloader__draw,
html[data-reduce-motion="on"] .preloader__brand { animation: none; }
</style>
