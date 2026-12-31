<script setup lang="ts">
/** One small shape with a face. It blinks, bobs, looks where you point and talks. */
import type { Graha } from '~/utils/astro/engine'
import { COLORS } from '~/utils/astro/words'
import type { BuddyKind } from '~/utils/astro/cast'

const props = defineProps<{ kind: BuddyKind; planet?: Graha; glum?: boolean; talking?: boolean }>()

const BODIES: Record<Exclude<BuddyKind, 'planet'>, { fill: string; d: string }> = {
  star: { fill: '#FFCF33', d: 'M50 6Q54 6 57 13L65 31L85 33Q95 35 89 43L75 57L79 78Q80 89 70 85L50 74L30 85Q20 89 21 78L25 57L11 43Q5 35 15 33L35 31L43 13Q46 6 50 6Z' },
  moon: { fill: '#C8B8FF', d: 'M50 12a40 40 0 1 1 0 80a40 40 0 1 1 0-80Z' },
  dawn: { fill: '#FF9A3D', d: 'M8 78C8 46 27 24 50 24S92 46 92 78Q92 86 84 86H16Q8 86 8 78Z' },
  pair: { fill: '#8FCBA8', d: 'M30 24C41 24 46 34 50 34S59 24 70 24C85 24 94 39 94 56S85 88 70 88C59 88 54 80 50 80S41 88 30 88C15 88 6 73 6 56S15 24 30 24Z' },
  half: { fill: '#FDFBF5', d: 'M32 16H68Q88 16 88 36V68Q88 88 68 88H32Q12 88 12 68V36Q12 16 32 16Z' },
  coil: { fill: '#FF4A1C', d: 'M50 20C56 4 76 6 72 18C70 23 64 21 66 17C60 15 58 20 62 23C80 28 90 44 90 58C90 78 72 90 50 90S10 78 10 58S28 20 50 20Z' }
}
const body = computed(() => (props.kind === 'planet' ? { fill: COLORS[props.planet ?? 'Moon'], d: 'M50 14a37 37 0 1 1 0 74a37 37 0 1 1 0-74Z' } : BODIES[props.kind]))
/** Features are drawn light on the dark bodies. */
const line = computed(() => (props.kind === 'planet' && ['Mars', 'Saturn', 'Rahu'].includes(props.planet ?? '') ? '#FDFBF5' : '#17181B'))
const face = computed(() => ({ star: 50, moon: 50, dawn: 58, pair: 54, half: 49, coil: 54, planet: 49 })[props.kind])
/** So a row of them never blinks or bobs in step. */
const beat = computed(() => ({ star: 0, moon: 1.3, dawn: 2.1, pair: 0.7, half: 2.8, coil: 1.8, planet: 0.4 })[props.kind])
</script>

<template>
  <svg class="bd" :class="{ 'is-talking': talking }" viewBox="0 0 100 100" aria-hidden="true" :style="{ '--beat': `${-beat}s` }">
    <g class="bd__all">
      <g v-if="kind === 'planet' && planet === 'Sun'" stroke="#FFCF33" stroke-width="6" stroke-linecap="round">
        <path d="M50 3V8M50 94v3M4 51h5M91 51h5M17 18l4 4M79 80l4 4M83 18l-4 4M21 80l-4 4" />
      </g>
      <path :d="body.d" :fill="body.fill" stroke="#17181B" stroke-width="3.5" stroke-linejoin="round" />
      <g v-if="kind === 'moon'" fill="#A995EE"><circle cx="30" cy="34" r="6" /><circle cx="73" cy="70" r="8" /><circle cx="68" cy="27" r="3.5" /></g>
      <path v-if="kind === 'half'" d="M13.5 70H86.5Q85 86.5 68 86.5H32Q15 86.5 13.5 70Z" fill="#FFCF33" />
      <ellipse v-if="kind === 'planet' && planet === 'Saturn'" cx="50" cy="66" rx="48" ry="11" fill="none" stroke="#FFCF33" stroke-width="5" transform="rotate(-9 50 66)" />
      <g :transform="`translate(0 ${face})`">
        <g class="bd__eyes">
          <g v-for="x in [37, 63]" :key="x">
            <ellipse :cx="x" cy="-4" rx="8.5" ry="10" fill="#FDFBF5" stroke="#17181B" stroke-width="2" />
            <circle class="bd__pupil" :cx="x" cy="-3" r="4.6" fill="#17181B" />
            <!-- Rahu looks at you from under heavy lids. -->
            <path v-if="kind === 'coil'" :d="`M${x - 9.5} -5A8.5 10 0 0 1 ${x + 9.5} -5Z`" fill="#FF4A1C" stroke="#17181B" stroke-width="2" />
          </g>
        </g>
        <path v-if="glum && kind !== 'coil'" d="M28 -19l14 -4M72 -19l-14 -4" :stroke="line" stroke-width="3" stroke-linecap="round" />
        <ellipse class="bd__mouth--open" cx="50" cy="14" rx="7" ry="6" :fill="line" />
        <path class="bd__mouth" :d="kind === 'coil' ? 'M40 14Q52 20 62 9' : glum ? 'M41 17Q50 10 59 17' : 'M39 11Q50 23 61 11'" fill="none" :stroke="line" stroke-width="3.5" stroke-linecap="round" />
      </g>
    </g>
  </svg>
</template>

<style scoped>
.bd { display: block; width: 100%; height: auto; overflow: visible; }
.bd__all { transform-box: fill-box; transform-origin: 50% 100%; animation: bob 3.2s ease-in-out var(--beat) infinite; }
.bd__eyes { transform-box: fill-box; transform-origin: center; animation: blink 4.6s linear var(--beat) infinite; }
.bd__pupil { translate: var(--lx, 0px) var(--ly, 0px); transition: translate 160ms ease-out; }
.bd__mouth--open { opacity: 0; transform-box: fill-box; transform-origin: center; }
.is-talking .bd__mouth { animation: hush 0.36s steps(1) 7; }
.is-talking .bd__mouth--open { animation: chat 0.36s steps(1) 7; }
.is-talking .bd__all { animation: hop 0.6s cubic-bezier(0.3, 1.6, 0.4, 1), bob 3.2s ease-in-out 0.6s infinite; }
@keyframes bob { 0%, 100% { transform: none; } 50% { transform: translateY(-3px) scale(0.985, 1.02); } }
@keyframes hop { 0% { transform: scale(1.12, 0.84); } 45% { transform: translateY(-12px) scale(0.94, 1.08); } 100% { transform: none; } }
@keyframes blink { 0%, 93%, 100% { transform: scaleY(1); } 96% { transform: scaleY(0.08); } }
@keyframes chat { 0% { opacity: 1; transform: scale(1); } 50% { opacity: 1; transform: scale(0.7, 0.35); } }
@keyframes hush { 0%, 100% { opacity: 0; } }
@media (prefers-reduced-motion: reduce) { .bd * { animation: none !important; transition: none !important; } }
:global(html[data-reduce-motion="on"] .bd *) { animation: none !important; transition: none !important; }
</style>
