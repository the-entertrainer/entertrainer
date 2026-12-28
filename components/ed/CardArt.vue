<script setup lang="ts">
/**
 * One artwork per card, each a single idea drawn in two or three flat colours.
 * They only move while their card is at the front (`live`).
 */
import { SNAKE_MARK_PATH } from '~/utils/brandMark'

defineProps<{ id: string; live?: boolean }>()

/** Willow has 105 qubits, so there are 105 dots. */
const QUBITS = Array.from({ length: 105 }, (_, i) => ({ x: i % 15, y: Math.floor(i / 15) }))
/** Every eye in the crowd is looking somewhere else. */
const EYES = Array.from({ length: 15 }, (_, i) => {
  const a = [2.6, 0.4, 3.9, 5.6, 1.2, 0.1, 2.2, 0, 4.4, 3.1, 5.1, 1.7, 3.6, 0.9, 2.9][i]!
  return { x: 80 + (i % 5) * 160, y: 95 + Math.floor(i / 5) * 155, dx: Math.cos(a) * 24, dy: Math.sin(a) * 9, me: i === 7 }
})
const RAYS = Array.from({ length: 24 }, (_, i) => i * 15)
</script>

<template>
  <div class="art" :class="[`is-${id}`, { 'is-live': live }]" aria-hidden="true">
    <!-- The serpent, too large to see whole. -->
    <template v-if="id === 'ideas'">
      <img class="art__photo" src="/cards/scales.webp" alt="" width="1280" height="800" draggable="false" />
      <svg viewBox="0 0 800 500"><text x="400" y="288" text-anchor="middle" class="t-serif" font-size="98" fill="#F4EEDF">I make ideas stick.</text></svg>
    </template>
    <img v-else-if="id === 'naveen'" class="art__photo" src="/cards/eye.webp" alt="" width="1280" height="800" draggable="false" />

    <!-- An unfinished word, and the dot that will not leave you alone. -->
    <svg v-else-if="id === 'mind-glitch-zeigarnik-effect'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#FF4A1C" />
      <text x="60" y="302" class="t-serif" font-size="176" fill="#FBF1DC" textLength="560" lengthAdjust="spacingAndGlyphs">unfinishe</text>
      <path d="M716 130 V300 M716 246 a42 46 0 1 0 0 18" fill="none" stroke="#FBF1DC" stroke-width="5" stroke-dasharray="3 14" stroke-linecap="round" />
      <circle class="a-nag" cx="716" cy="386" r="15" fill="#FBF1DC" />
    </svg>

    <svg v-else-if="id === 'google-willow-quantum-chip'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#14110E" />
      <g fill="#FF8A1F">
        <circle v-for="(q, i) in QUBITS" :key="i" class="a-qubit" :cx="99 + q.x * 43" :cy="121 + q.y * 43" :r="7 + 6.5 * Math.exp(-((q.x - 7) ** 2 + (q.y - 3) ** 2) / 12)" :style="{ '--d': Math.hypot(q.x - 7, q.y - 3) }" />
      </g>
    </svg>

    <svg v-else-if="id === 'mind-glitch-spotlight-effect'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#1C1658" />
      <circle class="a-spot" cx="400" cy="250" r="104" fill="#FFE27A" />
      <g v-for="(e, i) in EYES" :key="i" :transform="`translate(${e.x} ${e.y})`">
        <path d="M-56 0 Q0 -50 56 0 Q0 50 -56 0Z" :fill="e.me ? '#FF4A1C' : '#C9C2F5'" />
        <circle class="a-look" :cx="e.me ? 0 : e.dx" :cy="e.me ? 0 : e.dy" :r="e.me ? 20 : 15" fill="#1C1658" :style="{ '--d': i }" />
      </g>
    </svg>

    <!-- A shark, older than the tree on its back. -->
    <svg v-else-if="id === 'sharks-older-than-trees'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#F7B9C6" />
      <g class="a-swim">
        <path d="M58 330 C150 214 300 196 392 200 L470 92 C480 130 488 170 510 214 C590 232 640 254 684 268 L772 168 C762 230 756 262 762 292 C766 330 776 366 788 408 L690 322 C620 350 560 366 500 374 L536 452 C480 440 430 412 402 384 C270 398 140 384 58 330Z" fill="#0E3A46" />
        <path d="M74 338 C170 350 290 356 398 344 C330 392 170 392 74 338Z" fill="#F7B9C6" />
        <circle cx="178" cy="276" r="10" fill="#F7B9C6" />
        <path d="M278 262 q-14 32 0 62 M304 258 q-14 34 0 68 M330 256 q-14 36 0 70" fill="none" stroke="#F7B9C6" stroke-width="7" stroke-linecap="round" />
        <path d="M330 202 V166" stroke="#0E3A46" stroke-width="7" /><circle cx="330" cy="150" r="24" fill="#2F9E6B" />
      </g>
    </svg>

    <!-- One small shoot, and everything that happened first. -->
    <svg v-else-if="id === 'mind-glitch-bamboo-principle'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#0D4A33" />
      <rect width="800" height="132" fill="#C6F06A" />
      <g fill="none" stroke-linecap="round">
        <path d="M400 132 V74 M400 98 q22 -4 30 -28 M400 110 q-22 -4 -30 -24" stroke="#0D4A33" stroke-width="10" />
        <g class="a-root" stroke="#C6F06A" stroke-width="9">
          <path pathLength="1" d="M400 132 V470" />
          <path pathLength="1" d="M400 160 C400 260 300 250 290 460" /><path pathLength="1" d="M400 160 C400 260 500 250 510 460" />
          <path pathLength="1" d="M400 150 C390 220 200 210 180 450" /><path pathLength="1" d="M400 150 C410 220 600 210 620 450" />
          <path pathLength="1" d="M400 142 C370 190 110 170 70 430" /><path pathLength="1" d="M400 142 C430 190 690 170 730 430" />
        </g>
      </g>
    </svg>

    <svg v-else-if="id === 'mythos-short'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#64101A" />
      <g class="a-sun" stroke="#F3A83B" stroke-width="9" stroke-linecap="round"><path v-for="r in RAYS" :key="r" d="M400 78 V46" :transform="`rotate(${r} 400 250)`" /></g>
      <circle cx="400" cy="250" r="146" fill="#F3A83B" />
      <g fill="none" stroke="#64101A" stroke-linecap="round" stroke-linejoin="round">
        <path d="M452 122 C442 158 516 196 516 250 C516 304 442 342 452 378" stroke-width="15" />
        <path d="M452 122 L330 250 L452 378" stroke-width="3.5" />
        <path d="M330 250 H606" stroke-width="8" /><path d="M344 236 l-26 -14 M344 264 l-26 14 M362 236 l-26 -14 M362 264 l-26 14" stroke-width="6" />
      </g>
      <path d="M598 230 L648 250 L598 270Z" fill="#FBF1DC" />
    </svg>

    <!-- The first peak is always the proudest. -->
    <svg v-else-if="id === 'mind-glitch-dunning-kruger'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#FFCF33" />
      <path d="M0 500 V470 C110 460 130 128 236 128 C342 128 340 430 452 430 C570 430 620 260 800 226 V500Z" fill="#17181B" />
      <path class="a-crown" d="M182 116 L170 46 L206 78 L236 34 L266 78 L302 46 L290 116Z" fill="#FF4A1C" />
      <g stroke="#FFCF33" stroke-width="8" stroke-linecap="round" fill="none"><path d="M198 208 q12 -14 24 0 M250 208 q12 -14 24 0" /><path d="M206 246 q30 30 62 0" /></g>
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
.a-nag { animation: nag 2.6s cubic-bezier(0.3, 0, 0.3, 1) infinite; }
@keyframes nag { 0%, 55%, 100% { transform: none; } 65% { transform: translateY(-26px) scale(0.94, 1.08); } 75% { transform: scale(1.14, 0.84); } 84% { transform: translateY(-9px); } 92% { transform: none; } }
.a-qubit { animation: qubit 3.4s ease-in-out calc(var(--d) * 0.16s) infinite; }
@keyframes qubit { 0%, 60%, 100% { transform: none; opacity: 1; } 22% { transform: scale(0.42); opacity: 0.55; } }
.a-look { animation: look 5s ease-in-out calc(var(--d) * -0.7s) infinite; }
@keyframes look { 0%, 44%, 100% { transform: none; } 50%, 92% { transform: translateX(6px); } }
.a-spot { animation: spot 4s ease-in-out infinite; }
@keyframes spot { 50% { transform: scale(1.05); } }
.a-swim { animation: swim 5s ease-in-out infinite; }
@keyframes swim { 50% { transform: translate(-8px, 7px) rotate(-1.2deg); } }
.a-root path { stroke-dasharray: 1; }
.is-live .a-root path { animation: root 2.2s cubic-bezier(0.5, 0, 0.2, 1) both; }
@keyframes root { from { stroke-dashoffset: 1; } to { stroke-dashoffset: 0; } }
.a-sun { transform-box: view-box !important; transform-origin: 400px 250px !important; animation: sun 40s linear infinite; }
@keyframes sun { to { transform: rotate(360deg); } }
.a-crown { transform-origin: 50% 100% !important; animation: crown 3.6s ease-in-out infinite; }
@keyframes crown { 0%, 100% { transform: rotate(-4deg); } 50% { transform: rotate(5deg); } }
.a-tongue { transform-origin: 0 50% !important; animation: tongue 3.2s ease-in-out infinite; }
@keyframes tongue { 0%, 50%, 100% { transform: scaleX(0); } 58%, 66%, 74% { transform: scaleX(1) rotate(-7deg); } 62%, 70% { transform: scaleX(0.92) rotate(9deg); } 84% { transform: scaleX(0); } }
.a-sink { animation: sink 6s ease-in-out infinite; }
@keyframes sink { 50% { transform: translateY(26px) rotate(5deg); } }
.a-wave { animation: wave 7s linear infinite; }
@keyframes wave { to { transform: translateX(200px); } }
@media (prefers-reduced-motion: reduce) { .art [class^="a-"], .a-root path { animation: none !important; } }
html[data-reduce-motion="on"] .art [class^="a-"], html[data-reduce-motion="on"] .a-root path { animation: none !important; }
</style>
