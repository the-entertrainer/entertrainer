<script setup lang="ts">
/**
 * One artwork per card, each a single idea drawn in two or three flat colours.
 * They only move while their card is at the front (`live`).
 */
import { SNAKE_MARK_PATH } from '~/utils/brandMark'

defineProps<{ id: string; live?: boolean }>()

const uid = useId()
/** Bands of the picture, and how far each one slips. */
const SLICES = [{ y: 0, h: 150, x: 0 }, { y: 150, h: 48, x: 74 }, { y: 198, h: 70, x: -34 }, { y: 268, h: 40, x: 112 }, { y: 308, h: 62, x: -66 }, { y: 370, h: 130, x: 18 }]
</script>

<template>
  <div class="art" :class="[`is-${id}`, { 'is-live': live }]" aria-hidden="true">
    <!-- The serpent, too large to see whole. -->
    <template v-if="id === 'ideas'">
      <img class="art__photo" src="/cards/scales.webp" alt="" width="1280" height="800" draggable="false" />
      <svg viewBox="0 0 800 500"><text x="400" y="288" text-anchor="middle" class="t-serif" font-size="98" fill="#F4EEDF">I make ideas stick.</text></svg>
    </template>
    <img v-else-if="id === 'naveen'" class="art__photo" src="/cards/eye.webp" alt="" width="1280" height="800" draggable="false" />

    <!-- Someone is already behind the curtain. -->
    <svg v-else-if="id === 'originals'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#17181B" />
      <g class="a-peek" fill="#FBF1DC">
        <path class="a-blink" d="M340 262 q30 -34 58 0 q-28 30 -58 0Z" /><path class="a-blink" d="M412 262 q28 -34 58 0 q-30 30 -58 0Z" />
        <circle cx="374" cy="260" r="9" fill="#17181B" /><circle cx="446" cy="260" r="9" fill="#17181B" />
      </g>
      <g class="a-left"><path d="M-120 0 H404 C392 130 366 190 330 262 C312 330 330 420 344 500 H-120Z" fill="#FF4A1C" />
        <path d="M70 0 C66 180 54 340 60 500 M170 0 C164 180 140 330 150 500 M262 0 C252 170 214 300 232 500 M344 0 C330 150 276 240 292 500" fill="none" stroke="#C92F0B" stroke-width="13" /></g>
      <g class="a-right"><path d="M920 0 H396 C408 130 440 190 480 262 C498 330 476 420 462 500 H920Z" fill="#FF4A1C" />
        <path d="M730 0 C734 180 746 340 740 500 M630 0 C636 180 662 330 650 500 M538 0 C548 170 590 300 570 500 M456 0 C470 150 530 240 512 500" fill="none" stroke="#C92F0B" stroke-width="13" /></g>
    </svg>

    <!-- A face, slipping out of line and back. -->
    <svg v-else-if="id === 'glitch'" viewBox="0 0 800 500">
      <defs>
        <clipPath v-for="(s, i) in SLICES" :id="`slice-${uid}-${i}`" :key="i"><rect x="0" :y="s.y" width="800" :height="s.h + 0.6" /></clipPath>
      </defs>
      <rect width="800" height="500" fill="#2257F5" />
      <g v-for="(s, i) in SLICES" :key="i" class="a-slip" :style="{ '--x': `${s.x}px` }">
        <g :clip-path="`url(#slice-${uid}-${i})`">
          <circle cx="400" cy="250" r="188" fill="#FFCF33" />
          <g fill="none" stroke="#17181B" stroke-width="15" stroke-linecap="round"><path d="M318 176 V222 M482 176 V222" /><path d="M296 304 q104 92 208 0" /></g>
        </g>
      </g>
    </svg>

    <svg v-else-if="id === 'hello'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#C8B8FF" />
      <text x="400" y="318" text-anchor="middle" class="t-serif" font-size="232" fill="#17181B">hello</text>
      <path class="a-tongue" d="M646 262 h58 M704 262 q22 0 34 -18 M704 262 q22 0 34 18" fill="none" stroke="#FF4A1C" stroke-width="9" stroke-linecap="round" />
    </svg>

    <!-- What you paid is already under water. -->
    <svg v-else-if="id === 'mind-glitch-sunk-cost-fallacy'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#2257F5" />
      <g class="a-sink">
        <circle cx="400" cy="262" r="136" fill="#FBF1DC" /><circle cx="400" cy="262" r="108" fill="none" stroke="#2257F5" stroke-width="7" />
        <g fill="none" stroke="#2257F5" stroke-width="13" stroke-linecap="round" stroke-linejoin="round"><circle cx="400" cy="206" r="14" /><path d="M400 220 V326 M362 246 H438 M334 278 q8 48 66 48 q58 0 66 -48" /></g>
      </g>
      <path class="a-wave" d="M-200 270 q50 -34 100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 V520 H-200Z" fill="#0A2A9E" opacity="0.86" />
    </svg>

    <svg v-else viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#17181B" />
      <g transform="translate(220 70) scale(1.5)"><path :d="SNAKE_MARK_PATH" fill="#EDE8DB" fill-rule="evenodd" /></g>
    </svg>
    <i class="art__grain" />
  </div>
</template>

<style scoped>
.art { position: absolute; inset: 0; overflow: hidden; }
.art svg, .art__photo { position: absolute; left: -1px; top: -1px; width: calc(100% + 2px); height: calc(100% + 2px); display: block; object-fit: cover; }
.t-serif { font-family: var(--font-display); font-weight: 400; font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.035em; }
/* A little tooth, like ink on board. */
.art__grain {
  position: absolute; inset: 0; opacity: 0.2; mix-blend-mode: soft-light; pointer-events: none;
  background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 1.6 -.3'/%3E%3C/filter%3E%3Crect width='220' height='220' filter='url(%23n)'/%3E%3C/svg%3E");
}
.is-ideas .art__photo { filter: brightness(0.42) contrast(1.1); transform: scale(1.08); }

.art [class^="a-"] { transform-box: fill-box; transform-origin: center; animation-play-state: paused; }
.is-live [class^="a-"] { animation-play-state: running; }
.a-peek { animation: peek 7s ease-in-out infinite; }
@keyframes peek { 0%, 30%, 100% { transform: translateX(-7px); } 42%, 78% { transform: translateX(9px); } }
.a-blink { animation: blink 4.6s linear infinite; }
@keyframes blink { 0%, 93%, 100% { transform: none; } 96.5% { transform: scaleY(0.06); } }
.a-left { animation: left 6s ease-in-out infinite; }
.a-right { animation: right 6s ease-in-out infinite; }
@keyframes left { 50% { transform: translateX(-11px); } }
@keyframes right { 50% { transform: translateX(11px); } }
.a-slip { transform: translateX(var(--x)); animation: slip 5s cubic-bezier(0.7, 0, 0.2, 1) infinite; }
@keyframes slip { 0%, 38%, 100% { transform: translateX(var(--x)); } 48%, 82% { transform: none; } 86% { transform: translateX(calc(var(--x) * -0.5)); } }
.a-tongue { transform-origin: 0 50% !important; animation: tongue 3.2s ease-in-out infinite; }
@keyframes tongue { 0%, 50%, 100% { transform: scaleX(0); } 58%, 66%, 74% { transform: scaleX(1) rotate(-7deg); } 62%, 70% { transform: scaleX(0.92) rotate(9deg); } 84% { transform: scaleX(0); } }
.a-sink { animation: sink 6s ease-in-out infinite; }
@keyframes sink { 50% { transform: translateY(26px) rotate(5deg); } }
.a-wave { animation: wave 7s linear infinite; }
@keyframes wave { to { transform: translateX(200px); } }
@media (prefers-reduced-motion: reduce) { .art [class^="a-"] { animation: none !important; } }
html[data-reduce-motion="on"] .art [class^="a-"] { animation: none !important; }
</style>
