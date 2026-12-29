<script setup lang="ts">
/**
 * Once per tab session: the brand snake is drawn in ink, then travels up to its
 * place above the deck while the cards are dealt.
 * Tap, click, or press Escape / Space / Enter to skip.
 */
import { SNAKE_MARK_PATH } from '~/utils/brandMark'
import { brandCentreline } from '~/utils/brandSpine'

const props = defineProps<{ ready: boolean }>()
const emit = defineEmits<{ complete: []; leaving: [] }>()

const REVEAL_PATH = 'M ' + brandCentreline().map(([x, y]) => `${x.toFixed(1)} ${y.toFixed(1)}`).join(' L ')

const mark = ref<SVGSVGElement | null>(null)
const leaving = ref(false)
const drawn = ref(false)
let tDrawn: ReturnType<typeof setTimeout> | undefined
let tMax: ReturnType<typeof setTimeout> | undefined
let tLeave: ReturnType<typeof setTimeout> | undefined

function finish() {
  if (leaving.value) return
  leaving.value = true
  emit('leaving')
  tLeave = setTimeout(() => emit('complete'), 950)
}
function onKeydown(e: KeyboardEvent) {
  if (e.key === 'Escape' || e.key === ' ' || e.key === 'Enter') finish()
}

watch([() => props.ready, drawn], ([ready, done]) => { if (ready && done) finish() })
onMounted(() => {
  mark.value?.style.setProperty('--px', String(mark.value.clientWidth))
  window.addEventListener('keydown', onKeydown)
  const reduced = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
    || document.documentElement.getAttribute('data-reduce-motion') === 'on'
  tDrawn = setTimeout(() => { drawn.value = true }, reduced ? 200 : 1900)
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
    <svg ref="mark" class="preloader__svg" viewBox="0 0 240 240" aria-hidden="true">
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
  background: #ebe7dc;
  color: #17181b;
  display: grid;
  place-items: center;
  cursor: pointer;
  user-select: none;
  -webkit-tap-highlight-color: transparent;
  transition: background-color 300ms ease;
}
.preloader.is-leaving { background-color: transparent; pointer-events: none; }
.preloader__svg { width: min(42vmin, 300px); height: auto; aspect-ratio: 1; transition: transform 950ms cubic-bezier(0.65, 0, 0.1, 1); }
/* Lands exactly on the mark in CardDeck: 46px wide, 44px from the top. */
.is-leaving .preloader__svg { transform: translateY(calc(44px - 50svh)) scale(calc(46 / var(--px, 300))); }
.preloader__draw { stroke-dasharray: 1 1; animation: pl-draw 1.8s cubic-bezier(0.6, 0, 0.25, 1) 0.35s both; }
@keyframes pl-draw { from { stroke-dashoffset: 1; } to { stroke-dashoffset: 0; } }
@media (prefers-reduced-motion: reduce) { .preloader__draw { animation: none; } }
html[data-reduce-motion="on"] .preloader__draw { animation: none; }
</style>
