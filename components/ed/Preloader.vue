<script setup lang="ts">
/**
 * Once per tab session: the brand snake is drawn tail to head, flicks its
 * tongue, then travels up to its place above the deck while the cards are dealt.
 * Tap, click, or press Escape / Space / Enter to hurry it along.
 */
import { SNAKE_MARK_PATH } from '~/utils/brandMark'
import { brandCentreline } from '~/utils/brandSpine'

const props = defineProps<{ ready: boolean }>()
const emit = defineEmits<{ complete: []; leaving: [] }>()

/** When the drawing and the first tongue flick are over, in ms from the first paint. */
const DRAWN = 2050
const FLIGHT = 900

/**
 * The pen, in two strokes: the coil, then the head. The coil passes right
 * beside the head, so the head stays covered, along the coil's own edges, until
 * the pen comes round to it.
 */
const PEN = (() => {
  const c = brandCentreline()
  const at = (i: number) => c[Math.max(0, Math.min(c.length - 1, i))]!
  const run = [0]
  for (let i = 1; i < c.length; i++) run.push(run[i - 1]! + Math.hypot(at(i)[0] - at(i - 1)[0], at(i)[1] - at(i - 1)[1]))
  const all = run[run.length - 1]!
  return [[0, 34, 30], [34, 38, 27]].map(([a, b, width]) => {
    let d = `M${at(a!).join(' ')}`
    for (let i = a!; i < b!; i++) {
      const [p, q, r, s] = [at(i - 1), at(i), at(i + 1), at(i + 2)]
      const n = (v: number) => v.toFixed(1)
      d += `C${n(q[0] + (r[0] - p[0]) / 6)} ${n(q[1] + (r[1] - p[1]) / 6)} ${n(r[0] - (s[0] - q[0]) / 6)} ${n(r[1] - (s[1] - q[1]) / 6)} ${n(r[0])} ${n(r[1])}`
    }
    return { d, width, style: { '--from': (run[a!]! / all).toFixed(4), '--span': ((run[b!]! - run[a!]!) / all).toFixed(4) } }
  })
})()

const HEAD = 'M125 95C115 99 108.800 104 107.800 111C107.200 118 107.200 126 108.400 134C110 140 116 147 126 152H139V95ZM91.500 98C89.200 106 88.400 113 88.400 121C88.400 130 90 137 92.500 144H74V98Z'

const root = ref<HTMLElement | null>(null)
const mark = ref<SVGSVGElement | null>(null)
const leaving = ref(false)
const drawn = ref(false)
let reduced = false
const timers: Array<ReturnType<typeof setTimeout>> = []

function finish() {
  if (leaving.value) return
  leaving.value = true
  emit('leaving')
  const from = mark.value?.getBoundingClientRect()
  const to = document.querySelector('.deck__mark svg')?.getBoundingClientRect()
  if (reduced || !from || !to || !mark.value?.animate) {
    root.value?.animate?.([{ opacity: 1 }, { opacity: 0 }], { duration: 180, fill: 'both' })
    timers.push(setTimeout(() => emit('complete'), 190))
    return
  }
  // It lands exactly on the mark above the deck, wherever that is on this screen.
  const x = to.left + to.width / 2 - from.left - from.width / 2
  const y = to.top + to.height / 2 - from.top - from.height / 2
  const flight = mark.value.animate(
    [{ transform: 'none' }, { transform: `translate(${x}px, ${y}px) scale(${to.width / from.width})` }],
    { duration: FLIGHT, easing: 'cubic-bezier(0.62, 0, 0.12, 1)', fill: 'both' }
  )
  flight.onfinish = () => emit('complete')
  timers.push(setTimeout(() => emit('complete'), FLIGHT + 400))
}
/** The drawing runs on at speed instead of jumping to its end. */
function hurry() {
  if (drawn.value) { finish(); return }
  root.value?.getAnimations?.({ subtree: true }).forEach((a) => a.updatePlaybackRate(7))
  timers.push(setTimeout(() => { drawn.value = true; finish() }, 260))
}
function onKeydown(e: KeyboardEvent) {
  if (e.key === 'Escape' || e.key === ' ' || e.key === 'Enter') hurry()
}

watch([() => props.ready, drawn], ([ready, done]) => { if (ready && done) finish() })
onMounted(() => {
  window.addEventListener('keydown', onKeydown)
  reduced = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches
    || document.documentElement.getAttribute('data-reduce-motion') === 'on'
  // The drawing starts with the first paint, before this code has loaded.
  const played = Number(mark.value?.getAnimations?.()[0]?.currentTime ?? 0)
  timers.push(setTimeout(() => { drawn.value = true }, reduced ? 250 : Math.max(0, DRAWN - played)))
  timers.push(setTimeout(finish, 6000))
})
onBeforeUnmount(() => {
  timers.forEach(clearTimeout)
  window.removeEventListener('keydown', onKeydown)
})
</script>

<template>
  <div ref="root" class="preloader" :class="{ 'is-leaving': leaving }" role="status" aria-label="Loading Entertrainer" @click="hurry">
    <svg ref="mark" class="preloader__svg" viewBox="0 0 240 240" aria-hidden="true">
      <mask id="pl-draw" maskUnits="userSpaceOnUse" x="0" y="0" width="240" height="240">
        <template v-for="(p, i) in PEN" :key="p.d">
          <path v-if="i" :d="HEAD" fill="#000" />
          <path class="preloader__pen" :d="p.d" :style="p.style" pathLength="1" fill="none" stroke="#fff" :stroke-width="p.width" stroke-linecap="round" stroke-linejoin="round" />
        </template>
      </mask>
      <path class="preloader__tongue" d="M88 121.700 H64 M64 121.700 Q58 121 54 115 M64 121.700 Q58 122.400 54 128.400" fill="none" stroke="#FF4A1C" stroke-width="4" stroke-linecap="round" />
      <g :mask="leaving ? undefined : 'url(#pl-draw)'"><path :d="SNAKE_MARK_PATH" fill="currentColor" fill-rule="evenodd" /></g>
    </svg>
  </div>
</template>

<style>
/* One clock for both strokes of the pen. */
@property --pen { syntax: "<number>"; inherits: true; initial-value: 0; }
</style>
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
  transition: background-color 200ms ease;
}
.preloader.is-leaving { background-color: transparent; pointer-events: none; }
.preloader__svg { width: min(42vmin, 300px); height: auto; aspect-ratio: 1; overflow: visible; --pen: 1; animation: pl-pen 1.4s cubic-bezier(0.42, 0.06, 0.3, 1) 60ms backwards; }
@keyframes pl-pen { from { --pen: 0; } to { --pen: 1; } }
.preloader__pen { stroke-dasharray: 1 2; stroke-dashoffset: calc(1.03 - 1.03 * clamp(0, (var(--pen) - var(--from)) / var(--span), 1)); }
/* It flicks its tongue, and does it again now and then while you wait. */
.preloader__tongue { transform-origin: 88px 121.700px; transform: scaleX(0); animation: pl-tongue 2.6s 1.38s infinite; }
@keyframes pl-tongue {
  0% { transform: scaleX(0); animation-timing-function: cubic-bezier(0.2, 0.9, 0.3, 1); }
  5% { transform: scaleX(1) rotate(-7deg); }
  9% { transform: scaleX(0.9) rotate(9deg); }
  13% { transform: scaleX(1) rotate(-5deg); }
  17% { transform: scaleX(0.94) rotate(5deg); animation-timing-function: cubic-bezier(0.6, 0, 0.9, 0.4); }
  23%, 100% { transform: scaleX(0); }
}
.is-leaving .preloader__tongue { visibility: hidden; }
@media (prefers-reduced-motion: reduce) { .preloader__svg, .preloader__tongue { animation: none; } }
html[data-reduce-motion="on"] :is(.preloader__svg, .preloader__tongue) { animation: none; }
</style>
