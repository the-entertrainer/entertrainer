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
/** The pigeons who only watch: place on the wire, and the way they face. */
const FLOCK = [{ x: 92, y: 366, s: 1 }, { x: 196, y: 374, s: -1 }, { x: 610, y: 374, s: -1 }, { x: 716, y: 362, s: 1 }]
/** Links of the paper chain: x, y, turn. */
const LINKS = [[150, 184, 80], [152, 220, 100], [148, 256, 75], [156, 292, 100], [154, 328, 70], [170, 362, 40], [204, 384, 15], [242, 392, -10], [282, 386, 20], [320, 396, -5], [358, 390, 15], [396, 398, -10], [436, 394, 20], [474, 400, -5]] as const
</script>

<template>
  <div class="art" :class="[`is-${id}`, { 'is-live': live }]" aria-hidden="true">
    <!-- The serpent, too large to see whole. -->
    <template v-if="id === 'ideas'">
      <img class="art__photo" src="/cards/scales.webp" alt="" width="1280" height="800" draggable="false" />
      <svg viewBox="0 0 800 500"><text x="400" y="288" text-anchor="middle" class="t-serif" font-size="98" fill="#F4EEDF">I make ideas stick.</text></svg>
    </template>
    <img v-else-if="id === 'naveen'" class="art__photo" src="/cards/eye.webp" alt="" width="1280" height="800" draggable="false" />

    <!-- Four pigeons on a wire, and the one who runs it. -->
    <svg v-else-if="id === 'poub'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#FF4A1C" />
      <path d="M-10 356 Q400 396 810 350" fill="none" stroke="#17181B" stroke-width="7" />
      <g v-for="p in FLOCK" :key="p.x" :transform="`translate(${p.x} ${p.y}) scale(${p.s} 1)`" fill="#17181B">
        <path d="M-34 0 C-62 -46 -40 -92 -12 -104 C-20 -140 22 -152 28 -120 L46 -112 L27 -106 C34 -88 38 -40 14 0 L-20 44 L-46 40Z" /><circle cx="10" cy="-122" r="5" fill="#FF4A1C" />
      </g>
      <g transform="translate(408 376)">
        <path d="M-74 0 C-130 -96 -92 -190 -36 -218 C-50 -300 52 -320 62 -246 C80 -190 84 -84 34 0 L-34 96 L-98 88Z" fill="#FBF1DC" />
        <path d="M58 -262 L104 -240 L60 -226Z" fill="#17181B" />
        <path d="M-52 -196 Q6 -138 72 -186" fill="none" stroke="#FFCF33" stroke-width="15" stroke-linecap="round" stroke-dasharray="1 20" />
        <circle cx="16" cy="-146" r="17" fill="#FFCF33" />
        <g class="a-blink"><circle cx="24" cy="-254" r="16" fill="#FF4A1C" /><circle cx="27" cy="-254" r="6.500" fill="#17181B" /></g>
        <path d="M2 -278 L46 -266" stroke="#17181B" stroke-width="9" stroke-linecap="round" />
        <path d="M-66 -40 C-84 -98 -62 -140 -30 -150 C-8 -108 -14 -50 -46 0Z" fill="#E4D6BA" />
        <path d="M-16 0 V14 M18 0 V14" stroke="#17181B" stroke-width="9" stroke-linecap="round" />
      </g>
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

    <!-- Nothing holds him but the minutes he has paid. -->
    <svg v-else-if="id === 'mind-glitch-sunk-cost-fallacy'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#C8B8FF" /><rect y="418" width="800" height="82" fill="#17181B" />
      <path d="M150 420 V96" stroke="#17181B" stroke-width="16" /><rect x="86" y="70" width="128" height="96" rx="12" fill="#FF4A1C" /><path d="M150 92 V120 L168 132" fill="none" stroke="#FBF1DC" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" /><rect x="112" y="150" width="76" height="8" rx="4" fill="#17181B" />
      <g transform="translate(492 408)">
        <path d="M-60 -110 L-214 -6 L-150 10 L0 -20Z" fill="#17181B" /><path d="M-84 -30 C-108 -150 -40 -214 26 -238 C22 -318 126 -336 146 -268 C146 -232 134 -214 122 -204 C136 -120 96 -20 6 -18Z" fill="#17181B" />
        <path d="M136 -290 L236 -258 L140 -240Z" fill="#17181B" /><path d="M36 -276 L18 -334 L78 -306 L62 -340 L108 -300Z" fill="#17181B" />
        <g class="a-blink"><circle cx="100" cy="-272" r="17" fill="#FFCF33" /><circle cx="106" cy="-272" r="7" fill="#17181B" /></g>
        <path d="M-46 -52 C-66 -120 -20 -166 26 -172 C44 -120 18 -66 -46 -52Z" fill="#2257F5" /><path d="M-10 -20 V0 M34 -24 V0" stroke="#FF4A1C" stroke-width="10" stroke-linecap="round" />
      </g>
      <g class="a-chain" fill="none" stroke="#FBF1DC" stroke-width="13"><ellipse v-for="(l, i) in LINKS" :key="i" :cx="l[0]" :cy="l[1]" rx="26" ry="16" :transform="`rotate(${l[2]} ${l[0]} ${l[1]})`" /></g>
    </svg>

    <!-- New in the block, and already noticed. -->
    <svg v-else-if="id === 'pigeons-of-u-block-1'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#17181B" />
      <path d="M250 520 C230 330 300 270 372 232 C340 90 520 40 566 160 C584 206 580 236 590 262 C660 330 676 420 670 520Z" fill="#FBF1DC" />
      <path d="M352 168 L262 214 L364 226Z" fill="#FFCF33" />
      <path d="M372 134 L446 152" stroke="#17181B" stroke-width="15" stroke-linecap="round" />
      <g class="a-stare"><circle cx="420" cy="178" r="25" fill="#FF4A1C" /><circle cx="411" cy="183" r="10" fill="#17181B" /></g>
      <path d="M336 278 Q440 392 604 288" fill="none" stroke="#FFCF33" stroke-width="22" stroke-linecap="round" stroke-dasharray="1 30" />
      <rect y="440" width="800" height="60" fill="#FF4A1C" />
      <g transform="translate(128 440)">
        <path d="M-34 0 C-44 -46 -22 -74 6 -84 C14 -104 40 -112 66 -88 C54 -80 44 -74 34 -70 C44 -40 40 -14 30 0Z" fill="#C8B8FF" /><circle cx="14" cy="-98" r="16" fill="#C8B8FF" /><circle cx="14" cy="-98" r="8" fill="#17181B" /><circle cx="42" cy="-90" r="4.500" fill="#17181B" />
        <path d="M-32 -4 C-70 -2 -76 -26 -104 -14" fill="none" stroke="#C8B8FF" stroke-width="7" stroke-linecap="round" />
        <path d="M-52 -124 L20 -44" stroke="#FBF1DC" stroke-width="6" stroke-linecap="round" /><path d="M-52 -128 C-88 -112 -86 -70 -56 -68 C-28 -70 -28 -108 -52 -128Z" fill="#FFCF33" />
      </g>
    </svg>

    <!-- The six o'clock truck leaves with someone in it. -->
    <svg v-else-if="id === 'pigeons-of-u-block-2'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#FFCF33" /><circle cx="236" cy="250" r="150" fill="#FF4A1C" />
      <rect y="420" width="800" height="80" fill="#17181B" /><path class="a-road" d="M-160 460 H960" stroke="#FFCF33" stroke-width="9" stroke-dasharray="70 90" />
      <g class="a-jolt">
        <g fill="#17181B"><circle cx="196" cy="206" r="58" /><circle cx="296" cy="190" r="66" /><circle cx="404" cy="200" r="60" /><circle cx="482" cy="212" r="44" /></g>
        <g fill="#C8B8FF"><path d="M214 150 C214 112 300 98 352 118 C380 104 418 116 436 142 C412 152 386 156 366 152 C320 172 240 176 214 150Z" /><circle cx="362" cy="112" r="17" /><path d="M250 118 L236 74 M286 110 L292 62" stroke="#C8B8FF" stroke-width="12" stroke-linecap="round" /><path d="M218 148 C176 150 176 116 140 124" fill="none" stroke="#C8B8FF" stroke-width="8" stroke-linecap="round" /></g>
        <circle cx="362" cy="112" r="8" fill="#17181B" /><path d="M388 126 l12 12 m0 -12 l-12 12" stroke="#17181B" stroke-width="5" stroke-linecap="round" />
        <path d="M120 200 H540 V400 H120Z" fill="#2257F5" /><path d="M548 236 H640 L686 312 V400 H548Z" fill="#2257F5" /><path d="M572 258 H628 L656 312 H572Z" fill="#FBF1DC" />
        <path d="M120 292 H540" stroke="#FBF1DC" stroke-width="24" /><path d="M190 200 V276 M260 200 V276 M330 200 V276 M400 200 V276 M470 200 V276 M190 308 V400 M260 308 V400 M330 308 V400 M400 308 V400 M470 308 V400" stroke="#0A2A9E" stroke-width="7" />
      </g>
      <g fill="#17181B" stroke="#FFCF33" stroke-width="8"><circle cx="212" cy="404" r="40" /><circle cx="318" cy="404" r="40" /><circle cx="606" cy="404" r="40" /></g>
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
.a-blink { animation: blink 4.6s linear infinite; }
@keyframes blink { 0%, 93%, 100% { transform: none; } 96.5% { transform: scaleY(0.06); } }
.a-slip { transform: translateX(var(--x)); animation: slip 5s cubic-bezier(0.7, 0, 0.2, 1) infinite; }
@keyframes slip { 0%, 38%, 100% { transform: translateX(var(--x)); } 48%, 82% { transform: none; } 86% { transform: translateX(calc(var(--x) * -0.5)); } }
.a-tongue { transform-origin: 0 50% !important; animation: tongue 3.2s ease-in-out infinite; }
@keyframes tongue { 0%, 50%, 100% { transform: scaleX(0); } 58%, 66%, 74% { transform: scaleX(1) rotate(-7deg); } 62%, 70% { transform: scaleX(0.92) rotate(9deg); } 84% { transform: scaleX(0); } }
.a-stare { animation: stare 5s ease-in-out infinite; }
@keyframes stare { 0%, 55%, 100% { transform: none; } 63%, 88% { transform: scale(1.32); } }
.a-jolt { animation: jolt 1.1s ease-in-out infinite; }
@keyframes jolt { 0%, 60%, 100% { transform: none; } 20% { transform: translateY(-7px) rotate(-0.4deg); } 40% { transform: translateY(2px); } }
.a-road { animation: road 0.9s linear infinite; }
@keyframes road { to { transform: translateX(-160px); } }
.a-chain { animation: chain 4s ease-in-out infinite; }
@keyframes chain { 50% { transform: translateX(7px); } }
@media (prefers-reduced-motion: reduce) { .art [class^="a-"] { animation: none !important; } }
html[data-reduce-motion="on"] .art [class^="a-"] { animation: none !important; }
</style>
