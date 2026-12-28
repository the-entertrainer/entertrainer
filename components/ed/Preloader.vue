<script setup lang="ts">
/**
 * Once per tab session: the brand snake is drawn in ink, tail to head, on the
 * same mist the 3D world begins in, then dissolves into the serpent asleep.
 * Tap, click, or press Escape / Space / Enter to skip.
 */
import { SNAKE_MARK_PATH } from '~/utils/brandMark'
import { brandCentreline } from '~/utils/brandSpine'

const props = defineProps<{ worldReady: boolean }>()
const emit = defineEmits<{ complete: [] }>()

const REVEAL_PATH = 'M ' + brandCentreline().map(([x, y]) => `${x.toFixed(1)} ${y.toFixed(1)}`).join(' L ')

const leaving = ref(false)
const drawn = ref(false)
let tDrawn: ReturnType<typeof setTimeout> | undefined
let tMax: ReturnType<typeof setTimeout> | undefined
let tLeave: ReturnType<typeof setTimeout> | undefined

function finish() {
  if (leaving.value) return
  leaving.value = true
  tLeave = setTimeout(() => emit('complete'), 1100)
}
function onKeydown(e: KeyboardEvent) {
  if (e.key === 'Escape' || e.key === ' ' || e.key === 'Enter') finish()
}

watch([() => props.worldReady, drawn], ([world, done]) => { if (world && done) finish() })
onMounted(() => {
  window.addEventListener('keydown', onKeydown)
  const reduced = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
    || document.documentElement.getAttribute('data-reduce-motion') === 'on'
  tDrawn = setTimeout(() => { drawn.value = true }, reduced ? 200 : 2300)
  tMax = setTimeout(finish, 9000)
})
onBeforeUnmount(() => {
  clearTimeout(tDrawn)
  clearTimeout(tMax)
  clearTimeout(tLeave)
  window.removeEventListener('keydown', onKeydown)
})
</script>

<template>
  <div class="preloader" :class="{ 'is-leaving': leaving }" role="status" aria-label="Loading Entertrainer" @click="finish">
    <svg class="preloader__svg" viewBox="0 0 240 240" aria-hidden="true">
      <mask id="pl-draw" maskUnits="userSpaceOnUse" x="0" y="0" width="240" height="240">
        <path class="preloader__draw" :d="REVEAL_PATH" pathLength="1" fill="none" stroke="#fff" stroke-width="34" stroke-linecap="round" stroke-linejoin="round" />
      </mask>
      <g mask="url(#pl-draw)"><path :d="SNAKE_MARK_PATH" fill="currentColor" fill-rule="evenodd" /></g>
    </svg>
  </div>
</template>

<style scoped>
.preloader {
  position: fixed;
  inset: 0;
  z-index: 9999;
  background: linear-gradient(#8496a2, #b4c1c9 62%, #aab8c0);
  color: #17181b;
  display: grid;
  place-items: center;
  cursor: pointer;
  user-select: none;
  -webkit-tap-highlight-color: transparent;
  transition: opacity 1100ms cubic-bezier(0.45, 0, 0.2, 1);
}
.preloader.is-leaving { opacity: 0; pointer-events: none; }
.preloader__svg { width: min(42vmin, 340px); height: auto; aspect-ratio: 1; }
.preloader__draw { stroke-dasharray: 1 1; animation: pl-draw 1.8s cubic-bezier(0.6, 0, 0.25, 1) 0.35s both; }
@keyframes pl-draw { from { stroke-dashoffset: 1; } to { stroke-dashoffset: 0; } }
@media (prefers-reduced-motion: reduce) { .preloader__draw { animation: none; } }
html[data-reduce-motion="on"] .preloader__draw { animation: none; }
</style>
