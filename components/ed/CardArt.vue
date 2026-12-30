<script setup lang="ts">
/**
 * One artwork per card, each a single idea drawn in two or three flat colours.
 * They only move while their card is at the front (`live`).
 */
import { SNAKE_MARK_PATH } from '~/utils/brandMark'
import { POUB_TITLE_PATH } from '~/utils/poubTitle'
import { getFilm } from '~/content/films'

const props = defineProps<{ id: string; live?: boolean }>()
/** A film card prints its number and name along the foot. */
const film = computed(() => getFilm(props.id))

const uid = useId()
/** Bands of the picture, and how far each one slips. */
const SLICES = [{ y: 0, h: 150, x: 0 }, { y: 150, h: 48, x: 74 }, { y: 198, h: 70, x: -34 }, { y: 268, h: 40, x: 112 }, { y: 308, h: 62, x: -66 }, { y: 370, h: 130, x: 18 }]
/** The pigeons who only watch: place on the wire, and the way they face. */
const FLOCK = [{ x: 92, y: 432, s: 1 }, { x: 206, y: 439, s: -1 }, { x: 596, y: 439, s: -1 }, { x: 712, y: 430, s: 1 }]
/** Links of the paper chain: x, y, turn. */
const LINKS = [[150, 184, 80], [152, 220, 100], [148, 256, 75], [156, 292, 100], [154, 328, 70], [170, 362, 40], [204, 384, 15], [242, 392, -10], [282, 386, 20], [320, 396, -5], [358, 390, 15], [396, 398, -10], [436, 394, 20], [474, 400, -5]] as const
</script>

<template>
  <div class="art" :class="[`is-${id}`, { 'is-live': live }]" aria-hidden="true">
    <!-- Naveen, taking a closer look. -->
    <svg v-if="id === 'naveen'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#FFCF33" /><circle cx="560" cy="206" r="150" fill="#FF4A1C" />
      <g transform="translate(66 46) scale(.6)">
        <path d="M150 820 C170 640 200 540 300 494 C370 464 424 430 462 366 L700 396 L758 456 C850 478 900 520 914 610 L950 820Z" fill="#17181B" />
        <path d="M664 470 L700 396 L758 456 L742 640Z" fill="#FBF1DC" />
        <path d="M448 312 L684 380 L690 452 L664 486 L520 440Z" fill="#6B3620" />
        <path d="M462 236 C462 150 500 40 640 32 C676 48 692 88 706 122 C704 160 738 204 736 224 C734 240 716 242 712 246 L752 270 L746 306 L756 340 C750 378 706 398 664 400 C560 396 480 350 462 300Z" fill="#8A4B2C" />
        <path d="M352 112 C346 40 420 -6 478 -12 C520 -52 622 -56 654 -14 C658 12 650 28 640 34 C584 36 536 58 512 104 C506 150 520 190 508 236 L478 246 L474 352 C416 322 384 262 372 206 C358 176 354 146 352 112Z" fill="#17181B" />
        <path d="M652 400 C632 350 648 290 668 262 C692 236 740 236 756 278 C760 292 752 296 742 290 C724 280 704 286 700 300 L748 304 C742 316 748 324 758 340 C756 380 708 402 652 400Z" fill="#17181B" />
        <ellipse cx="466" cy="288" rx="34" ry="46" fill="#8A4B2C" /><path d="M456 268 C478 264 482 292 466 308" fill="none" stroke="#6B3620" stroke-width="9" stroke-linecap="round" />
        <path d="M640 126 Q676 122 700 132" fill="none" stroke="#17181B" stroke-width="17" stroke-linecap="round" />
        <path d="M500 226 L640 172" stroke="#17181B" stroke-width="8" />
        <path d="M632 164 C652 146 684 150 690 164 C696 196 684 226 662 230 C640 224 628 196 632 164Z M700 146 C710 126 738 124 744 136 C748 164 738 190 722 192 C708 186 698 170 700 146Z" fill="#17181B" /><path d="M686 162 L702 154" stroke="#17181B" stroke-width="7" />
        <g class="a-glint"><path d="M650 208 L674 164 M716 176 L730 144" stroke="#FBF1DC" stroke-width="8" stroke-linecap="round" /></g>
        <path d="M548 470 L590 306 C566 262 566 214 580 190 C598 158 630 164 652 186 L684 224 C688 240 670 244 658 236 L636 222 C664 268 664 312 654 350 L648 476Z" fill="#A65E38" />
        <path d="M598 226 L628 252 M612 194 L644 226" stroke="#6B3620" stroke-width="7" stroke-linecap="round" />
        <path d="M548 434 Q596 456 652 446" fill="none" stroke="#FBF1DC" stroke-width="13" stroke-linecap="round" stroke-dasharray="1 17" />
        <path d="M536 462 Q600 490 664 474 C700 510 690 590 640 660 L520 820 L300 820 C400 720 460 560 536 462Z" fill="#2257F5" />
        <g fill="#FBF1DC"><circle cx="622" cy="552" r="10" /><circle cx="606" cy="586" r="10" /><circle cx="588" cy="620" r="10" /></g>
      </g>
    </svg>

    <!-- AstroClock: the sky as a dial, with the planets going round. -->
    <svg v-else-if="id === 'astroclock'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#C8B8FF" />
      <circle cx="400" cy="250" r="204" fill="#17181B" />
      <g fill="none" stroke="#C8B8FF" stroke-width="3"><circle cx="400" cy="250" r="160" /><path d="M400 46V90M400 410V454M196 250H240M560 250H604M502 73L480 111M298 427L320 389M577 148L539 170M223 352L261 330M577 352L539 330M223 148L261 170M502 427L480 389M298 73L320 111" /></g>
      <circle cx="400" cy="250" r="54" fill="#FF4A1C" />
      <g class="a-orbit"><circle cx="400" cy="250" r="105" fill="none" stroke="#FDFBF5" stroke-width="3" stroke-dasharray="1 14" stroke-linecap="round" /><circle cx="505" cy="250" r="24" fill="#FFCF33" /></g>
      <g class="a-orbit is-slow"><circle cx="400" cy="250" r="160" fill="none" /><circle cx="287" cy="137" r="19" fill="#2257F5" /><circle cx="513" cy="363" r="12" fill="#FDFBF5" /></g>
      <path d="M660 74 C722 82 744 136 722 172 C718 130 690 104 650 106 C644 94 648 80 660 74Z" fill="#FDFBF5" />
      <path d="M96 352 l10 26 26 10 -26 10 -10 26 -10 -26 -26 -10 26 -10Z M142 92 l7 18 18 7 -18 7 -7 18 -7 -18 -18 -7 18 -7Z" fill="#17181B" />
    </svg>

    <!-- The series title, over four pigeons on a wire and the one who runs it. -->
    <svg v-else-if="id === 'poub'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#FF4A1C" />
      <path d="M-10 422 Q400 462 810 418" fill="none" stroke="#17181B" stroke-width="7" />
      <g v-for="p in FLOCK" :key="p.x" :transform="`translate(${p.x} ${p.y}) scale(${p.s * 0.84} 0.84)`" fill="#17181B">
        <path d="M-34 0 C-62 -46 -40 -92 -12 -104 C-20 -140 22 -152 28 -120 L46 -112 L27 -106 C34 -88 38 -40 14 0 L-20 44 L-46 40Z" /><circle cx="10" cy="-122" r="5" fill="#FF4A1C" />
      </g>
      <path :d="POUB_TITLE_PATH" transform="translate(400 160) scale(0.72)" fill="#FFFFFF" />
      <g transform="translate(404 440) scale(0.52)">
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
      <rect y="420" width="800" height="80" fill="#FF4A1C" />
      <g transform="translate(128 420)">
        <path d="M-34 0 C-44 -46 -22 -74 6 -84 C14 -104 40 -112 66 -88 C54 -80 44 -74 34 -70 C44 -40 40 -14 30 0Z" fill="#C8B8FF" /><circle cx="14" cy="-98" r="16" fill="#C8B8FF" /><circle cx="14" cy="-98" r="8" fill="#17181B" /><circle cx="42" cy="-90" r="4.500" fill="#17181B" />
        <path d="M-32 -4 C-70 -2 -76 -26 -104 -14" fill="none" stroke="#C8B8FF" stroke-width="7" stroke-linecap="round" />
        <path d="M-52 -124 L20 -44" stroke="#FBF1DC" stroke-width="6" stroke-linecap="round" /><path d="M-52 -128 C-88 -112 -86 -70 -56 -68 C-28 -70 -28 -108 -52 -128Z" fill="#FFCF33" />
      </g>
    </svg>

    <!-- The six o'clock truck leaves with someone in it. -->
    <svg v-else-if="id === 'pigeons-of-u-block-2'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#FFCF33" /><circle cx="236" cy="250" r="150" fill="#FF4A1C" />
      <rect y="420" width="800" height="80" fill="#17181B" /><path class="a-road" d="M-160 434 H960" stroke="#FFCF33" stroke-width="6" stroke-dasharray="70 90" />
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
    <svg v-if="film?.episode" viewBox="0 0 800 500" class="art__label" :fill="id === 'pigeons-of-u-block-1' ? '#17181B' : '#FBF1DC'">
      <text x="40" y="478" class="t-ep">EPISODE {{ String(film.episode).padStart(2, '0') }}</text>
      <text x="760" y="478" text-anchor="end" class="t-name">{{ film.title }}</text>
    </svg>
    <i class="art__grain" />
  </div>
</template>

<style scoped>
.art { position: absolute; inset: 0; overflow: hidden; }
.art svg { position: absolute; left: -1px; top: -1px; width: calc(100% + 2px); height: calc(100% + 2px); display: block; object-fit: cover; }
.t-serif { font-family: var(--font-display); font-weight: 400; font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.035em; }
/* The number and the name of a film. */
.t-ep { font: 700 32px/1 var(--font-ui); letter-spacing: 0.04em; }
.t-name { font: 500 32px/1 var(--font-ui); letter-spacing: -0.01em; }
/* A little tooth, like ink on board. */
.art__grain {
  position: absolute; inset: 0; opacity: 0.2; mix-blend-mode: soft-light; pointer-events: none;
  background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 1.6 -.3'/%3E%3C/filter%3E%3Crect width='220' height='220' filter='url(%23n)'/%3E%3C/svg%3E");
}

.art [class^="a-"] { transform-box: fill-box; transform-origin: center; animation-play-state: paused; }
.is-live [class^="a-"] { animation-play-state: running; }
.art .a-orbit { transform-box: view-box; transform-origin: 400px 250px; animation: orbit 12s linear infinite; }
.art .a-orbit.is-slow { animation-duration: 36s; }
@keyframes orbit { to { transform: rotate(360deg); } }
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
.a-glint { animation: glint 5s ease-in-out infinite; }
@keyframes glint { 0%, 60%, 100% { transform: none; } 72%, 84% { transform: translateX(18px); } }
.a-road { animation: road 0.9s linear infinite; }
@keyframes road { to { transform: translateX(-160px); } }
.a-chain { animation: chain 4s ease-in-out infinite; }
@keyframes chain { 50% { transform: translateX(7px); } }
@media (prefers-reduced-motion: reduce) { .art [class^="a-"] { animation: none !important; } }
html[data-reduce-motion="on"] .art [class^="a-"] { animation: none !important; }
</style>
