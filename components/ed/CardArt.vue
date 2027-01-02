<script setup lang="ts">
/**
 * One artwork per card, each a single idea drawn in two or three flat colours.
 * They only move while their card is at the front (`live`).
 */
import { SNAKE_MARK_PATH } from '~/utils/brandMark'
import { POUB_TITLE_PATH } from '~/utils/poubTitle'
import { LOGO_BITS, LOGO_BOLT, LOGO_BRAIN, LOGO_CURD, LOGO_EDGE, LOGO_FAT, LOGO_POT, LOGO_SUB } from '~/utils/braincurd'
import { getFilm } from '~/content/films'

const props = defineProps<{ id: string; live?: boolean }>()
/** A film card prints its number and name along the foot. */
const film = computed(() => getFilm(props.id))

const uid = useId()
/** The two words of the Braincurd logo. */
const LOGO_ROWS = [{ letters: LOGO_BRAIN, paper: '#C8B8FF', mark: '#A28CEB' }, { letters: LOGO_CURD, paper: '#FBF1DC', mark: '#D8CFBB' }]
/** The pigeons who only watch: place on the wire, and the way they face. */
const FLOCK = [{ x: 92, y: 432, s: 1 }, { x: 206, y: 439, s: -1 }, { x: 596, y: 439, s: -1 }, { x: 712, y: 430, s: 1 }]
/** The street, minding its own business. */
const CROWD = [{ x: 74, y: 404, s: -1.05 }, { x: 178, y: 372, s: -0.8 }, { x: 640, y: 372, s: 0.8 }, { x: 742, y: 404, s: 1.05 }]
/** Sleep, drifting off the boring section: place and size. */
const ZEDS = [{ x: 624, y: 330, size: 46 }, { x: 670, y: 300, size: 58 }, { x: 722, y: 334, size: 40 }]
/** Links of the paper chain: x, y, turn. */
const LINKS = [[150, 184, 80], [152, 220, 100], [148, 256, 75], [156, 292, 100], [154, 328, 70], [170, 362, 40], [204, 384, 15], [242, 392, -10], [282, 386, 20], [320, 396, -5], [358, 390, 15], [396, 398, -10], [436, 394, 20], [474, 400, -5]] as const
</script>

<template>
  <div class="art" :class="[`is-${id}`, { 'is-live': live }]" aria-hidden="true">
    <!-- Naveen, taking a closer look. The about card. -->
    <svg v-if="id === 'naveen'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#FFCF33" />
      <circle class="a-sun" cx="556" cy="372" r="132" fill="#FF4A1C" />
      <circle class="a-ring" cx="556" cy="372" r="158" fill="none" stroke="#FF4A1C" stroke-width="10" stroke-linecap="round" stroke-dasharray="2 39.36" />
      <g class="a-breathe"><g transform="translate(-14 46) scale(.6)">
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
      </g></g>
      <!-- Written the way his note is, and owning up to it. -->
      <g class="t-hand" font-size="66" fill="#17181B" text-anchor="end">
        <text class="a-sign is-1" x="764" y="88">The boring</text>
        <text class="a-sign is-2" x="764" y="160">about me</text>
        <text class="a-sign is-3" x="764" y="232">section</text>
      </g>
      <path class="a-flourish" d="M556 258 Q664 238 768 250" fill="none" stroke="#17181B" stroke-width="8" stroke-linecap="round" pathLength="1" stroke-dasharray="1 2" />
      <g class="t-hand" fill="#17181B">
        <text v-for="(z, i) in ZEDS" :key="i" class="a-zed" :x="z.x" :y="z.y" :font-size="z.size" :style="{ animationDelay: `${i * 0.9}s` }">z</text>
      </g>
    </svg>

    <!-- AstroClock: its own day clock. -->
    <template v-else-if="id === 'astroclock'">
      <div class="art__clock"><EdAstroDial /></div>
      <svg viewBox="0 0 800 500">
        <text class="t-serif" x="400" y="90" text-anchor="middle" font-size="84" fill="#FBF1DC"><tspan v-for="(l, i) in 'AstroClock'" :key="i" class="a-dawn" :style="{ animationDelay: `${i * 0.13}s` }">{{ l }}</tspan></text>
        <g transform="translate(150 62)"><path class="a-star" d="M0 -26 Q4 -4 26 0 Q4 4 0 26 Q-4 4 -26 0 Q-4 -4 0 -26Z" fill="#FFCF33" /></g>
        <g transform="translate(652 62)"><path class="a-star" d="M0 -18 Q3 -3 18 0 Q3 3 0 18 Q-3 3 -18 0 Q-3 -3 0 -18Z" fill="#FFCF33" /></g>
      </svg>
    </template>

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

    <!-- Braincurd: your mind, churned. The same drawing opens every film in the series. -->
    <svg v-else-if="id === 'mind'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#2257F5" />
      <g class="a-rays"><path v-for="i in 12" :key="i" d="M400 250 L330 -410 H470Z" fill="#173FBF" :transform="`rotate(${i * 30 + 14} 400 250)`" /></g>
      <g fill="#FFCF33" stroke="#17181B" stroke-width="7" stroke-linejoin="round"><path v-for="(b, i) in LOGO_BITS.bolts" :key="i" :d="LOGO_BOLT" :transform="`translate(${b[0]} ${b[1]}) rotate(${b[2]}) scale(${b[3]})`" /></g>
      <g v-for="(t, i) in LOGO_BITS.twinkles" :key="`t${i}`" :transform="`translate(${t[0]} ${t[1]}) scale(${t[2]! / 20})`"><path class="a-twinkle" d="M0 -20 L4 -4 L20 0 L4 4 L0 20 L-4 4 L-20 0 L-4 -4Z" fill="#FFCF33" /></g>
      <path v-for="(d, i) in LOGO_BITS.drops" :key="`d${i}`" d="M0 -22 C16 2 14 18 0 18 S-16 2 0 -22Z" fill="#FBF1DC" stroke="#17181B" stroke-width="6" stroke-linejoin="round" :transform="`translate(${d[0]} ${d[1]}) rotate(${d[2]}) scale(.82)`" />
      <g :transform="`translate(${LOGO_POT.x} ${LOGO_POT.y}) rotate(${LOGO_POT.r}) scale(${LOGO_POT.s})`" stroke-linejoin="round" stroke-linecap="round">
        <g transform="translate(46 -66) rotate(30)" fill="none"><g class="a-churn"><path :d="LOGO_POT.stick" stroke="#17181B" stroke-width="25" /><path :d="LOGO_POT.stick" stroke="#EFAE12" stroke-width="13" /><path :d="LOGO_POT.grip" stroke="#D93A10" stroke-width="13" /></g></g>
        <g transform="translate(-12 -136)"><g class="a-bob">
          <path :d="LOGO_POT.brain" fill="#17181B" stroke="#17181B" stroke-width="20" /><path :d="LOGO_POT.brain" fill="#C8B8FF" /><path :d="LOGO_POT.folds" fill="none" stroke="#A28CEB" stroke-width="5" />
          <g v-for="x in [-18, 18]" :key="x" :transform="`translate(${x} -6)`"><circle r="14" fill="#FBF1DC" /><g class="a-dizzy"><circle r="14" fill="none" /><path :d="LOGO_POT.spiral" fill="none" stroke="#17181B" stroke-width="3.4" /></g></g>
          <path :d="LOGO_POT.grin" fill="#17181B" /><circle cx="2" cy="31" r="6" fill="#FF4A1C" />
        </g></g>
        <path :d="LOGO_POT.body + LOGO_POT.rim + LOGO_POT.curd" fill="#17181B" stroke="#17181B" stroke-width="20" />
        <path :d="LOGO_POT.body" fill="#FF4A1C" /><path :d="LOGO_POT.shade" fill="#D93A10" /><path :d="LOGO_POT.trim" fill="none" stroke="#FFCF33" stroke-width="6" /><path :d="LOGO_POT.rim" fill="#D93A10" /><path :d="LOGO_POT.curd" fill="#FBF1DC" /><path d="M-66 -62 q20 -12 40 -6 M30 -70 q18 -4 30 4" fill="none" stroke="#D8CFBB" stroke-width="5" />
      </g>
      <!-- Every edge first, then the paper, so the letters of a word share one outline. -->
      <g v-for="(row, n) in LOGO_ROWS" :key="`r${n}`" fill="none" stroke-linecap="round" stroke-linejoin="round">
        <g v-for="edge in [true, false]" :key="String(edge)"><g v-for="l in row.letters" :key="l.ch" :transform="`translate(${l.x} ${l.y}) rotate(${l.r}) scale(${l.s})`">
          <path v-if="l.drips" :d="l.drips.map(([x, y, far]) => `M${x} ${y} v${far}`).join('')" :stroke="edge ? '#17181B' : row.paper" :stroke-width="edge ? 34 : 15" />
          <path :d="l.bone" :stroke="edge ? '#17181B' : row.paper" :stroke-width="edge ? LOGO_EDGE : LOGO_FAT" /><path v-if="!edge" :d="l.marks" :stroke="row.mark" stroke-width="6" />
        </g></g>
      </g>
      <g transform="translate(404 446) rotate(-2)">
        <g stroke="#17181B" stroke-width="9" stroke-linejoin="round"><path d="M-226 -18 L-276 -10 L-252 16 L-280 44 L-206 36Z M226 -18 L276 -10 L252 16 L280 44 L206 36Z" fill="#EFAE12" /><path d="M-232 -30 Q0 -42 232 -30 V30 Q0 18 -232 30Z" fill="#FFCF33" /></g>
        <text class="t-mind" y="10" text-anchor="middle" font-size="47" fill="#17181B">{{ LOGO_SUB.en }}</text>
      </g>
    </svg>

    <svg v-else-if="id === 'hello'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#C8B8FF" />
      <text x="400" y="318" text-anchor="middle" class="t-serif" font-size="232" fill="#17181B">hello</text>
      <path class="a-tongue" d="M646 262 h58 M704 262 q22 0 34 -18 M704 262 q22 0 34 18" fill="none" stroke="#FF4A1C" stroke-width="9" stroke-linecap="round" />
    </svg>

    <!-- Nothing holds him but the minutes he has paid. -->
    <svg v-else-if="id === 'sunk-cost-fallacy'" viewBox="0 0 800 500">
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

    <!-- One light, and everybody else looking the other way. -->
    <svg v-else-if="id === 'spotlight-effect'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#17181B" />
      <g class="a-cone"><path d="M322 -10 H478 L604 392 H196Z" fill="#FFCF33" /><ellipse cx="400" cy="392" rx="204" ry="40" fill="#FFCF33" /></g>
      <g v-for="p in CROWD" :key="p.x" :transform="`translate(${p.x} ${p.y}) scale(${p.s} ${Math.abs(p.s)})`" fill="#2257F5">
        <path d="M-34 0 C-62 -46 -40 -92 -12 -104 C-20 -140 22 -152 28 -120 L46 -112 L27 -106 C34 -88 38 -40 14 0 L-20 44 L-46 40Z" /><circle cx="10" cy="-122" r="5" fill="#17181B" />
      </g>
      <g transform="translate(398 392)">
        <path d="M-52 -30 L-150 14 L-122 38 L-10 -4Z" fill="#17181B" /><path d="M-14 -8 V6 M26 -8 V6" stroke="#FF4A1C" stroke-width="10" stroke-linecap="round" />
        <path d="M-60 -20 C-104 -110 -62 -176 -40 -206 C-52 -300 56 -312 68 -236 C76 -200 104 -92 46 -8Z" fill="#FBF1DC" />
        <path d="M-118 -214 C-148 -232 -128 -276 -92 -268 C-40 -284 60 -284 106 -268 C142 -276 162 -232 132 -214 L132 -112 Q8 -96 -118 -112Z M-40 -212 V-176 Q14 -164 74 -176 V-212 C66 -246 -30 -250 -40 -212Z" fill="#FF4A1C" fill-rule="evenodd" />
        <path d="M-100 -224 C-128 -238 -112 -258 -88 -250 C-36 -266 56 -266 102 -250 C126 -258 142 -238 114 -224 L114 -128 Q8 -114 -100 -128Z" fill="#FFCF33" /><path d="M-84 -196 h12 M-68 -160 h12 M-30 -144 h12 M18 -138 h12 M62 -148 h12 M88 -178 h10 M86 -212 h12" stroke="#FF4A1C" stroke-width="9" stroke-linecap="round" />
        <path d="M-46 -200 C-58 -304 60 -318 74 -236 L82 -186 Q14 -172 -46 -186Z" fill="#FF4A1C" /><path d="M-40 -206 C-52 -300 56 -312 68 -236 L74 -192 Q14 -180 -40 -192Z" fill="#FBF1DC" />
        <path d="M64 -250 L116 -226 L68 -214Z" fill="#17181B" /><path d="M8 -270 L56 -258" stroke="#17181B" stroke-width="9" stroke-linecap="round" />
        <g class="a-blink"><circle cx="34" cy="-244" r="15" fill="#FFCF33" /><circle cx="38" cy="-243" r="6.500" fill="#17181B" /></g>
      </g>
    </svg>

    <!-- A perfect shelf, checked with a perfect ruler. The marble has its own view. -->
    <svg v-else-if="id === 'dunning-kruger-effect'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#FF4A1C" /><rect y="418" width="800" height="82" fill="#17181B" />
      <path d="M372 418 L380 214 H410 L406 418Z M668 418 L654 262 H684 L702 418Z" fill="#17181B" />
      <path d="M336 192 Q560 196 736 262 L728 290 Q556 226 336 222Z M364 318 Q540 312 706 344 L704 366 Q540 336 364 342Z" fill="#17181B" />
      <path d="M336 146 Q560 150 746 216 L734 252 Q556 188 336 184Z" fill="#FFCF33" /><path d="M364 150 V166 M396 151 V174 M428 153 V169 M460 156 V179 M492 160 V176 M524 165 V188 M556 171 V187 M588 178 V201 M620 187 V203 M652 196 V219 M684 207 V223" stroke="#17181B" stroke-width="6" />
      <g class="a-roll"><circle cx="392" cy="122" r="25" fill="#2257F5" /><path d="M374 122 q18 -18 36 0" fill="none" stroke="#FBF1DC" stroke-width="7" stroke-linecap="round" /></g>
      <g transform="translate(176 418)">
        <path d="M-66 -10 C-116 -4 -120 -34 -158 -18" fill="none" stroke="#C8B8FF" stroke-width="11" stroke-linecap="round" />
        <path d="M-70 0 C-92 -96 -66 -186 -20 -224 C20 -254 74 -238 146 -184 C156 -176 150 -164 138 -164 L62 -146 C84 -96 82 -36 62 0Z" fill="#C8B8FF" />
        <circle cx="-22" cy="-222" r="42" fill="#C8B8FF" /><circle cx="-22" cy="-222" r="23" fill="#17181B" /><circle cx="148" cy="-176" r="10" fill="#17181B" />
        <path d="M34 -210 L80 -202" stroke="#17181B" stroke-width="8" stroke-linecap="round" /><path d="M42 -190 q14 14 30 2" fill="none" stroke="#17181B" stroke-width="8" stroke-linecap="round" />
        <path d="M-56 -240 L38 -286 L46 -270 L-48 -224Z" fill="#FFCF33" /><path d="M38 -286 L62 -290 L46 -270Z" fill="#FBF1DC" />
        <path d="M16 -122 H48 L42 -78 H22Z" fill="#17181B" /><circle cx="32" cy="-62" r="25" fill="#FFCF33" /><circle cx="32" cy="-62" r="10" fill="#FF4A1C" />
      </g>
    </svg>

    <!-- A letter he did not finish, circling the light. -->
    <svg v-else-if="id === 'zeigarnik-effect'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#2257F5" />
      <circle class="a-lamp" cx="560" cy="196" r="150" fill="#FFCF33" /><path d="M560 -10 V112" stroke="#17181B" stroke-width="9" /><rect x="536" y="104" width="48" height="44" rx="6" fill="#17181B" /><path d="M540 148 C540 170 508 178 508 218 A52 52 0 0 0 612 218 C612 178 580 170 580 148Z" fill="#FBF1DC" /><path d="M542 160 V206 L560 188 L578 206 V160" fill="none" stroke="#FF4A1C" stroke-width="7" stroke-linejoin="round" />
      <g transform="translate(330 206) rotate(-10)">
        <g v-for="s in [-1, 1]" :key="s" :transform="`scale(${s} 1)`"><g class="a-wing">
          <path d="M8 14 C48 30 96 34 124 26 L106 98 C74 120 28 114 8 44Z" fill="#C8B8FF" /><path d="M8 -18 L48 -122 C100 -140 160 -122 176 -84 L148 22 C102 32 46 26 8 10Z" fill="#FBF1DC" />
          <path d="M52 -86 q12 -9 24 0 t24 0 t24 0 t20 0 M46 -54 q12 -9 24 0 t24 0 t24 0 t18 0 M40 -22 q12 -9 24 0 t24 0" fill="none" stroke="#2257F5" stroke-width="8" stroke-linecap="round" />
        </g></g>
        <path d="M-6 -48 C-16 -84 -32 -96 -50 -96 M6 -48 C16 -84 32 -96 50 -96" fill="none" stroke="#17181B" stroke-width="7" stroke-linecap="round" />
        <ellipse cy="16" rx="19" ry="58" fill="#17181B" /><circle cy="-38" r="21" fill="#17181B" /><circle cx="-8" cy="-41" r="5" fill="#FFCF33" /><circle cx="9" cy="-41" r="5" fill="#FFCF33" />
      </g>
      <path d="M-10 500 V396 C40 340 124 344 176 390 L810 418 V500Z" fill="#17181B" />
      <g transform="translate(96 384)"><circle cx="-34" cy="-46" r="36" fill="#C8B8FF" /><circle cx="-34" cy="-46" r="18" fill="#17181B" /><path d="M-54 34 C-66 -52 14 -92 76 -44 L126 -14 C134 -6 128 6 116 4 L60 20Z" fill="#C8B8FF" /><circle cx="124" cy="-6" r="9" fill="#17181B" /><g class="a-blink"><circle cx="46" cy="-32" r="15" fill="#FBF1DC" /><circle cx="51" cy="-36" r="7" fill="#17181B" /></g></g>
    </svg>

    <!-- What you see in a few weeks, and what was going on below. -->
    <svg v-else-if="id === 'bamboo-principle'" viewBox="0 0 800 500">
      <defs><clipPath :id="`ground-${uid}`"><rect y="-40" width="800" height="329" /></clipPath></defs>
      <rect width="800" height="500" fill="#FFCF33" /><circle cx="250" cy="176" r="96" fill="#FF4A1C" /><rect y="290" width="800" height="210" fill="#17181B" />
      <path d="M84 378 C160 330 226 420 320 384 S470 344 552 392 S640 398 652 380" fill="none" stroke="#FBF1DC" stroke-width="17" stroke-linecap="round" />
      <path d="M130 370 L118 412 M196 376 L204 426 M268 394 L256 432 M352 376 L362 420 M430 362 L420 412 M506 372 L520 424 M584 398 L574 434" stroke="#FBF1DC" stroke-width="6" stroke-linecap="round" />
      <path d="M112 362 V292 M226 382 V292 M356 372 V292 M494 366 V292 M646 380 V292" stroke="#FBF1DC" stroke-width="12" />
      <g class="a-sap" fill="none" stroke="#FFCF33" stroke-width="13" stroke-linecap="round" stroke-dasharray="1 71"><path d="M84 378 C160 330 226 420 320 384 S470 344 552 392 S640 398 652 380" /></g>
      <g stroke="#17181B" stroke-width="6" stroke-linejoin="round">
        <path d="M106 292 V252 H118 V292Z M218 292 V212 H234 V292Z M345 292 V158 H367 V292Z M480 292 V96 H508 V292Z" fill="#2257F5" />
        <path d="M218 252 H234 M345 246 H367 M345 202 H367 M480 242 H508 M480 192 H508 M480 144 H508" />
        <g :clip-path="`url(#ground-${uid})`"><g class="a-shoot"><path d="M622 292 V-20 H670 V292Z" fill="#2257F5" /><path d="M622 222 H670 M622 150 H670 M622 78 H670 M622 8 H670" /><path stroke="none" fill="#17181B" d="M646 78 Q690 26 740 48 Q700 96 646 78Z M646 150 Q604 98 556 122 Q596 168 646 150Z" /></g></g>
      </g>
      <g fill="#17181B"><path d="M112 254 Q92 224 66 232 Q82 262 112 254 Q136 224 160 236 Q142 262 112 254Z M226 214 Q202 178 172 188 Q194 224 226 214 Q252 176 284 192 Q258 224 226 214Z M356 162 Q328 118 290 132 Q318 172 356 162 Q388 116 424 136 Q394 172 356 162Z M494 100 Q462 48 418 64 Q450 112 494 100 Q532 48 574 70 Q538 112 494 100Z" /></g>
    </svg>

    <!-- What they hear is the dots. What you hear is the stars. -->
    <svg v-else-if="id === 'curse-of-knowledge'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#10256B" /><circle cx="676" cy="92" r="50" fill="#FBF1DC" /><rect y="424" width="800" height="76" fill="#17181B" />
      <path d="M104 384 V330 M147 384 V330 M190 384 V190 M233 384 V190 M276 384 V150 M319 384 V150 M362 384 V190 M448 384 V230 M491 384 V230 M534 384 V250 M577 384 V250 M620 384 V290 M663 384 V290 M706 384 V330" stroke="#FF4A1C" stroke-width="4" stroke-dasharray="1 11" stroke-linecap="round" />
      <g fill="#FF4A1C"><circle cx="104" cy="384" r="9" /> <circle cx="147" cy="384" r="9" /> <circle cx="190" cy="384" r="9" /> <circle cx="233" cy="384" r="9" /> <circle cx="276" cy="384" r="9" /> <circle cx="319" cy="384" r="9" /> <circle cx="362" cy="384" r="9" /> <circle cx="448" cy="384" r="9" /> <circle cx="491" cy="384" r="9" /> <circle cx="534" cy="384" r="9" /> <circle cx="577" cy="384" r="9" /> <circle cx="620" cy="384" r="9" /> <circle cx="663" cy="384" r="9" /> <circle cx="706" cy="384" r="9" /></g>
      <g fill="#FFCF33">
        <g transform="translate(104 300)"><path class="a-note" style="animation-delay: 0.00s" d="M0 -21 L6 -8 L20 -6 L9 3 L12 17 L0 10 L-12 17 L-9 3 L-20 -6 L-6 -8Z" /></g>
        <g transform="translate(147 300)"><path class="a-note" style="animation-delay: 0.28s" d="M0 -21 L6 -8 L20 -6 L9 3 L12 17 L0 10 L-12 17 L-9 3 L-20 -6 L-6 -8Z" /></g>
        <g transform="translate(190 160)"><path class="a-note" style="animation-delay: 0.56s" d="M0 -21 L6 -8 L20 -6 L9 3 L12 17 L0 10 L-12 17 L-9 3 L-20 -6 L-6 -8Z" /></g>
        <g transform="translate(233 160)"><path class="a-note" style="animation-delay: 0.84s" d="M0 -21 L6 -8 L20 -6 L9 3 L12 17 L0 10 L-12 17 L-9 3 L-20 -6 L-6 -8Z" /></g>
        <g transform="translate(276 120)"><path class="a-note" style="animation-delay: 1.12s" d="M0 -21 L6 -8 L20 -6 L9 3 L12 17 L0 10 L-12 17 L-9 3 L-20 -6 L-6 -8Z" /></g>
        <g transform="translate(319 120)"><path class="a-note" style="animation-delay: 1.40s" d="M0 -21 L6 -8 L20 -6 L9 3 L12 17 L0 10 L-12 17 L-9 3 L-20 -6 L-6 -8Z" /></g>
        <g transform="translate(362 160)"><path class="a-note" style="animation-delay: 1.68s" d="M0 -21 L6 -8 L20 -6 L9 3 L12 17 L0 10 L-12 17 L-9 3 L-20 -6 L-6 -8Z" /></g>
        <g transform="translate(448 200)"><path class="a-note" style="animation-delay: 1.96s" d="M0 -21 L6 -8 L20 -6 L9 3 L12 17 L0 10 L-12 17 L-9 3 L-20 -6 L-6 -8Z" /></g>
        <g transform="translate(491 200)"><path class="a-note" style="animation-delay: 2.24s" d="M0 -21 L6 -8 L20 -6 L9 3 L12 17 L0 10 L-12 17 L-9 3 L-20 -6 L-6 -8Z" /></g>
        <g transform="translate(534 220)"><path class="a-note" style="animation-delay: 2.52s" d="M0 -21 L6 -8 L20 -6 L9 3 L12 17 L0 10 L-12 17 L-9 3 L-20 -6 L-6 -8Z" /></g>
        <g transform="translate(577 220)"><path class="a-note" style="animation-delay: 2.80s" d="M0 -21 L6 -8 L20 -6 L9 3 L12 17 L0 10 L-12 17 L-9 3 L-20 -6 L-6 -8Z" /></g>
        <g transform="translate(620 260)"><path class="a-note" style="animation-delay: 3.08s" d="M0 -21 L6 -8 L20 -6 L9 3 L12 17 L0 10 L-12 17 L-9 3 L-20 -6 L-6 -8Z" /></g>
        <g transform="translate(663 260)"><path class="a-note" style="animation-delay: 3.36s" d="M0 -21 L6 -8 L20 -6 L9 3 L12 17 L0 10 L-12 17 L-9 3 L-20 -6 L-6 -8Z" /></g>
        <g transform="translate(706 300)"><path class="a-note" style="animation-delay: 3.64s" d="M0 -21 L6 -8 L20 -6 L9 3 L12 17 L0 10 L-12 17 L-9 3 L-20 -6 L-6 -8Z" /></g>
      </g>
    </svg>

    <!-- One more feather. It hardly hurts. -->
    <svg v-else-if="id === 'people-pleasing'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#C8B8FF" /><rect y="404" width="800" height="96" fill="#17181B" />
      <g transform="translate(250 408) scale(1.56)">
        <path d="M-62 -70 L-150 -30 L-136 -6 L-40 -30Z" fill="#D63A10" /><ellipse cy="-92" rx="88" ry="84" fill="#D9D0BB" />
        <path d="M-27 -122 q7 7 14 0 M-5 -90 q7 7 14 0 M31 -88 q7 7 14 0 M-25 -54 q7 7 14 0 M13 -54 q7 7 14 0 M15 -24 q7 7 14 0" fill="none" stroke="#B9AE97" stroke-width="5" stroke-linecap="round" /><g fill="#FF4A1C"><path transform="translate(-34 -150) rotate(7)" d="M0 -32 C24 -18 20 18 0 34 C-20 18 -24 -18 0 -32Z" /><path transform="translate(2 -158) rotate(-0)" d="M0 -32 C24 -18 20 18 0 34 C-20 18 -24 -18 0 -32Z" /><path transform="translate(38 -148) rotate(-8)" d="M0 -32 C24 -18 20 18 0 34 C-20 18 -24 -18 0 -32Z" /><path transform="translate(-58 -118) rotate(13)" d="M0 -32 C24 -18 20 18 0 34 C-20 18 -24 -18 0 -32Z" /><path transform="translate(20 -124) rotate(-4)" d="M0 -32 C24 -18 20 18 0 34 C-20 18 -24 -18 0 -32Z" /><path transform="translate(58 -116) rotate(-13)" d="M0 -32 C24 -18 20 18 0 34 C-20 18 -24 -18 0 -32Z" /><path transform="translate(-70 -86) rotate(15)" d="M0 -32 C24 -18 20 18 0 34 C-20 18 -24 -18 0 -32Z" /><path transform="translate(-34 -90) rotate(7)" d="M0 -32 C24 -18 20 18 0 34 C-20 18 -24 -18 0 -32Z" /><path transform="translate(72 -84) rotate(-16)" d="M0 -32 C24 -18 20 18 0 34 C-20 18 -24 -18 0 -32Z" /><path transform="translate(-56 -54) rotate(12)" d="M0 -32 C24 -18 20 18 0 34 C-20 18 -24 -18 0 -32Z" /><path transform="translate(56 -52) rotate(-12)" d="M0 -32 C24 -18 20 18 0 34 C-20 18 -24 -18 0 -32Z" /><path transform="translate(-20 -26) rotate(4)" d="M0 -32 C24 -18 20 18 0 34 C-20 18 -24 -18 0 -32Z" /></g>
        <path d="M-34 -166 v40 M2 -174 v40 M38 -164 v40 M-58 -134 v40 M20 -140 v40 M58 -132 v40 M-70 -102 v40 M-34 -106 v40 M72 -100 v40 M-56 -70 v40 M56 -68 v40 M-20 -42 v40" stroke="#D63A10" stroke-width="4" stroke-linecap="round" />
        <g transform="translate(8 -196)"><circle r="54" fill="#D63A10" /><ellipse cx="16" cy="10" rx="36" ry="32" fill="#FBF1DC" /><path d="M46 -12 L92 -2 L48 8Z" fill="#FFCF33" /><path d="M4 -2 q14 -14 28 0" fill="none" stroke="#17181B" stroke-width="6" stroke-linecap="round" /><circle cx="-8" cy="20" r="9" fill="#FF4A1C" opacity=".7" /></g>
      </g>
      <g transform="translate(470 196) rotate(64)"><g class="a-give"><path transform="scale(1.56)" d="M0 -32 C24 -18 20 18 0 34 C-20 18 -24 -18 0 -32Z" fill="#FF4A1C" /><path d="M0 -26 V38" stroke="#D63A10" stroke-width="6" stroke-linecap="round" /></g></g>
      <g transform="translate(640 392)"><path d="M-112 -34 C-100 54 100 54 112 -34 Q0 -6 -112 -34Z" fill="#6B3620" /><g transform="translate(-10 -62)"><circle r="44" fill="#2257F5" /><path d="M-16 -38 Q-22 -64 -2 -60 Q4 -74 14 -38Z" fill="#2257F5" /><path d="M-34 -8 L-72 2 L-34 14Z" fill="#FFCF33" /><g class="a-blink"><circle cx="-12" cy="-8" r="13" fill="#FBF1DC" /><circle cx="-17" cy="-9" r="6" fill="#17181B" /></g></g><path d="M-110 -36 C-98 52 98 52 110 -36 Q0 -2 -110 -36Z" fill="#6B3620" /><path d="M-90 -18 q40 30 84 18 M-40 6 q50 22 100 -12 M10 -14 q40 12 84 -6" fill="none" stroke="#8A4B2C" stroke-width="7" stroke-linecap="round" /></g>
    </svg>

    <!-- Count the samosa passes. -->
    <svg v-else-if="id === 'inattentional-blindness'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#FF4A1C" /><path d="M8 0 h34 l7 424 h-48Z" fill="#D93A10" /><path d="M102 0 h34 l7 424 h-48Z" fill="#D93A10" /><path d="M196 0 h34 l7 424 h-48Z" fill="#D93A10" /><path d="M290 0 h34 l7 424 h-48Z" fill="#D93A10" /><path d="M384 0 h34 l7 424 h-48Z" fill="#D93A10" /><path d="M478 0 h34 l7 424 h-48Z" fill="#D93A10" /><path d="M572 0 h34 l7 424 h-48Z" fill="#D93A10" /><path d="M666 0 h34 l7 424 h-48Z" fill="#D93A10" /><path d="M760 0 h34 l7 424 h-48Z" fill="#D93A10" /><circle cx="0" cy="-8" r="46" fill="#A82E0E" /><circle cx="80" cy="-8" r="46" fill="#A82E0E" /><circle cx="160" cy="-8" r="46" fill="#A82E0E" /><circle cx="240" cy="-8" r="46" fill="#A82E0E" /><circle cx="320" cy="-8" r="46" fill="#A82E0E" /><circle cx="400" cy="-8" r="46" fill="#A82E0E" /><circle cx="480" cy="-8" r="46" fill="#A82E0E" /><circle cx="560" cy="-8" r="46" fill="#A82E0E" /><circle cx="640" cy="-8" r="46" fill="#A82E0E" /><circle cx="720" cy="-8" r="46" fill="#A82E0E" /><circle cx="800" cy="-8" r="46" fill="#A82E0E" /><rect y="424" width="800" height="76" fill="#17181B" /><rect x="0" y="404" width="800" height="30" rx="0" fill="#10296F" /><g transform="translate(400 408) rotate(0) scale(0.6 0.6)"><g transform="scale(1 1)"><g stroke="#FF4A1C" stroke-width="11" stroke-linecap="round" fill="none"><path d="M-14 -40 L-14 -6 h28 m-28 0 h-14"/><path d="M30 -40 L32 -6 h28 m-28 0 h-14"/></g><g transform="translate(0 -16)" ><path d="M-60 -110 L-204 2 L-170 24 L-130 14 L-118 34 L0 -20Z" fill="#17181B" /><path d="M-84 -30 C-108 -150 -40 -214 26 -238 L130 -210 C142 -120 96 -20 6 -18 C-30 -14 -70 -16 -84 -30Z" fill="#17181B" /><g transform="translate(74 -246) rotate(0)" ><path d="M-66 54 C-74 -40 -10 -86 52 -62 C88 -44 92 10 64 40 C30 66 -30 76 -66 54Z" fill="#17181B" /><path d="M-46 -36 L-62 -96 L-12 -66 L-20 -112 L32 -66Z" fill="#17181B" /><path d="M62 -46 L166 -12 L66 6Z" fill="#17181B" /><path d="M58 2 L142 -2 L54 26Z" fill="#17181B" /><g><circle cx="30" cy="-22" r="18" fill="#FFCF33" /><circle cx="34" cy="-30.1" r="8.5" fill="#17181B" /></g></g><g transform="rotate(0 20 -166)" ><path d="M-56 -46 C-76 -120 -22 -168 30 -176 C50 -120 20 -62 -56 -46Z" fill="#2257F5" /><path d="M-40 -70 q34 -18 50 -54 M-44 -96 q26 -14 38 -38" fill="none" stroke="#FBF1DC" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity=".4"/></g></g></g></g><g transform="translate(150 414) rotate(0) scale(0.8 0.8)"><g transform="scale(1 1)"><path d="M-58 -22 C-120 -10 -130 -60 -178 -36.6" fill="none" stroke="#DDD8CC" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" /><ellipse cx="-28" cy="-8" rx="32" ry="12" fill="#DDD8CC"/><ellipse cx="34" cy="-8" rx="32" ry="12" fill="#DDD8CC"/><g transform="translate(0 0)" ><path d="M-72 -10 C-104 -100 -74 -190 -22 -214 C40 -226 84 -150 86 -84 C88 -46 84 -24 70 -10 C40 0 -40 0 -72 -10Z" fill="#FFFFFF" /><g transform="translate(6 -196) rotate(0)" ><circle cx="30" cy="-48" r="32" fill="#DDD8CC" /><circle cx="30" cy="-48" r="16" fill="#17181B" /><path d="M-64 10 C-60 -50 10 -66 66 -46 L142 2 C156 12 150 26 136 26 L52 48 C4 62 -58 62 -64 10Z" fill="#FFFFFF" /><path d="M84 36 q14 8 26 -6" fill="none" stroke="#17181B" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" /><circle cx="146" cy="12" r="11" fill="#17181B" /><circle cx="-26" cy="-36" r="43" fill="#FFFFFF" /><circle cx="-26" cy="-36" r="25" fill="#17181B" /><g><circle cx="52" cy="-12" r="16" fill="#FBF1DC" /><circle cx="57.8" cy="-15.6" r="7.5" fill="#17181B" /></g><path d="M112 20 l34 14 M110 14 l40 0" fill="none" stroke="#17181B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/></g><path d="M34,-116 Q92.2 -126.2 124,-176" fill="none" stroke="#DDD8CC" stroke-width="25" stroke-linecap="round" stroke-linejoin="round" /><circle cx="124" cy="-176" r="16" fill="#DDD8CC" /><g transform="translate(124 -176)" ></g></g></g></g><g transform="translate(650 414) rotate(0) scale(-0.8 0.8)"><g transform="scale(1 1)"><path d="M-58 -22 C-120 -10 -130 -60 -178 -43.5" fill="none" stroke="#DDD8CC" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" /><ellipse cx="-28" cy="-8" rx="32" ry="12" fill="#DDD8CC"/><ellipse cx="34" cy="-8" rx="32" ry="12" fill="#DDD8CC"/><g transform="translate(0 0)" ><path d="M-72 -10 C-104 -100 -74 -190 -22 -214 C40 -226 84 -150 86 -84 C88 -46 84 -24 70 -10 C40 0 -40 0 -72 -10Z" fill="#FFFFFF" /><g transform="translate(6 -196) rotate(0)" ><circle cx="30" cy="-48" r="32" fill="#DDD8CC" /><circle cx="30" cy="-48" r="16" fill="#17181B" /><path d="M-64 10 C-60 -50 10 -66 66 -46 L142 2 C156 12 150 26 136 26 L52 48 C4 62 -58 62 -64 10Z" fill="#FFFFFF" /><path d="M84 36 q14 8 26 -6" fill="none" stroke="#17181B" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" /><circle cx="146" cy="12" r="11" fill="#17181B" /><circle cx="-26" cy="-36" r="43" fill="#FFFFFF" /><circle cx="-26" cy="-36" r="25" fill="#17181B" /><g><circle cx="52" cy="-12" r="16" fill="#FBF1DC" /><circle cx="57.8" cy="-15.6" r="7.5" fill="#17181B" /></g><path d="M112 20 l34 14 M110 14 l40 0" fill="none" stroke="#17181B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/></g><path d="M34,-116 Q92.2 -126.2 124,-176" fill="none" stroke="#DDD8CC" stroke-width="25" stroke-linecap="round" stroke-linejoin="round" /><circle cx="124" cy="-176" r="16" fill="#DDD8CC" /><g transform="translate(124 -176)" ></g></g></g></g><path d="M262 236 Q400 20 538 236" fill="none" stroke="#FBF1DC" stroke-width="7" stroke-linecap="round" stroke-dasharray="1 20" /><g class="a-pass"><g transform="translate(262 236) rotate(0) scale(1 1)"><path d="M0 -34 Q8 -36 12 -28 L40 20 Q42 30 30 30 H-30 Q-42 30 -40 20 L-12 -28 Q-8 -36 0 -34Z" fill="#FFCF33" /><path d="M-26 18 q7 -9 13 0 t13 0 t13 0 t13 0 M-8 -14 L-17 3 M8 -10 L13 1" fill="none" stroke="#D93A10" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" /></g></g>
    </svg>

    <!-- The holes are where it could take a hit. -->
    <svg v-else-if="id === 'survivorship-bias'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#FFCF33" /><rect y="424" width="800" height="76" fill="#17181B" /><rect x="112" y="34" width="576" height="352" rx="10" fill="#EBE7DC" /><rect x="96" y="24" width="608" height="16" rx="8" fill="#17181B" /><g transform="translate(400 222) rotate(0) scale(0.6 0.6)"><g transform="scale(1 1)" ><path d="M-40 -96 C-150 -170 -330 -190 -500 -96 L-470 -60 L-492 -34 L-430 -14 L-444 22 L-370 24 L-376 62 L-290 50 L-284 92 L-196 66 L-180 106 L-60 70Z" fill="#FBF1DC" /><path d="M-90 -70 C-200 -110 -330 -120 -450 -84 M-90 -30 C-190 -50 -300 -46 -400 -16 M-90 16 C-170 10 -240 26 -310 40" fill="none" stroke="#D8CFBB" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" /></g><g transform="scale(-1 1)" ><path d="M-40 -96 C-150 -170 -330 -190 -500 -96 L-470 -60 L-492 -34 L-430 -14 L-444 22 L-370 24 L-376 62 L-290 50 L-284 92 L-196 66 L-180 106 L-60 70Z" fill="#FBF1DC" /><path d="M-90 -70 C-200 -110 -330 -120 -450 -84 M-90 -30 C-190 -50 -300 -46 -400 -16 M-90 16 C-170 10 -240 26 -310 40" fill="none" stroke="#D8CFBB" stroke-width="11" stroke-linecap="round" stroke-linejoin="round" /></g><path d="M0 -250 C36 -250 54 -222 52 -184 C76 -140 78 40 40 130 L92 262 L46 244 L30 286 L0 256 L-30 286 L-46 244 L-92 262 L-40 130 C-78 40 -76 -140 -52 -184 C-54 -222 -36 -250 0 -250Z" fill="#FBF1DC" /><path d="M-28 170 L-44 226 M0 176 V236 M28 170 L44 226" fill="none" stroke="#D8CFBB" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" /><path d="M-13 -246 L0 -292 L13 -246Z" fill="#FF4A1C" /><circle cx="-26" cy="-212" r="8" fill="#17181B" /><circle cx="26" cy="-212" r="8" fill="#17181B" /></g><g transform="translate(400 222) rotate(0) scale(0.6 0.6)"><g class="a-holes"><g transform="translate(-310 -80) rotate(0) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(250 -60) rotate(47) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(20 222) rotate(94) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(400 -70) rotate(141) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(-200 -20) rotate(188) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(-420 -96) rotate(235) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(330 -130) rotate(282) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(-36 236) rotate(329) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(160 20) rotate(376) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(-260 26) rotate(423) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(290 10) rotate(470) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(-150 -110) rotate(517) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(440 -40) rotate(564) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(-360 -20) rotate(611) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(200 -120) rotate(658) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(52 246) rotate(705) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(-110 40) rotate(752) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(370 6) rotate(799) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(-240 -130) rotate(846) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(130 -70) rotate(893) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(-470 -76) rotate(940) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(230 50) rotate(987) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(-330 -140) rotate(1034) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(-8 200) rotate(1081) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(110 50) rotate(1128) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g><g transform="translate(-180 60) rotate(1175) scale(1.1 1.1)"><path d="M-15 -4 L-6 -15 L9 -13 L16 2 L6 15 L-10 12Z" fill="#FF4A1C" transform="scale(1)"/></g></g></g>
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

    <!-- She fills the sky. He is the small one, and her golgappa has just landed on him. -->
    <svg v-else-if="id === 'pigeons-of-u-block-3'" viewBox="0 0 800 500">
      <rect width="800" height="500" fill="#FF4A1C" /><circle cx="452" cy="196" r="172" fill="#FFCF33" />
      <path d="M352 88 C236 62 168 150 184 236 C194 296 128 330 60 318 C104 372 176 372 214 336 C206 384 170 408 132 410 C206 446 292 402 300 326 L330 250Z" fill="#17181B" />
      <path d="M322 104 C236 106 206 170 220 236 C230 288 190 330 136 342 M330 138 C262 150 250 204 256 252 C262 306 236 356 194 382" fill="none" stroke="#C8B8FF" stroke-width="9" stroke-linecap="round" />
      <path d="M306 470 C296 408 318 366 330 318 C296 296 282 254 288 208 C296 132 352 92 420 100 C482 108 512 150 510 202 C506 252 470 286 418 300 C420 356 470 392 476 470Z" fill="#17181B" />
      <path d="M500 168 C548 164 592 190 612 238 C576 236 536 246 494 242Z" fill="#17181B" /><path d="M484 226 C520 222 562 226 592 232" fill="none" stroke="#FF4A1C" stroke-width="5" stroke-linecap="round" />
      <path d="M286 190 C278 112 356 72 436 92 L484 118 L478 140 C420 116 332 116 314 196Z" fill="#FBF1DC" />
      <path d="M296 122 C276 40 386 -2 474 48 C518 76 510 116 478 122 C474 108 440 98 404 98 C360 100 322 112 292 136Z" fill="#17181B" /><path d="M322 82 C346 38 412 28 460 62" fill="none" stroke="#C8B8FF" stroke-width="9" stroke-linecap="round" />
      <g class="a-blink"><path d="M386 214 C404 184 452 180 480 198 C466 232 416 240 386 214Z" fill="#FBF1DC" /><path d="M416 189 C432 183 452 184 466 190 C468 214 456 228 440 228 C424 228 412 212 416 189Z" fill="#FFCF33" /><circle cx="442" cy="204" r="9" fill="#17181B" /><path d="M356 190 L384 210 C408 184 452 182 484 198 C456 164 402 166 380 194Z" fill="#17181B" /></g>
      <path d="M362 200 C396 160 450 156 486 190" fill="none" stroke="#C8B8FF" stroke-width="7" stroke-linecap="round" />
      <circle cx="338" cy="314" r="33" fill="none" stroke="#FFCF33" stroke-width="12" />
      <rect y="420" width="800" height="80" fill="#17181B" />
      <g transform="translate(672 422)">
        <path d="M42 -6 C84 -2 82 -34 108 -26" fill="none" stroke="#FBF1DC" stroke-width="7" stroke-linecap="round" />
        <path d="M44 0 C54 -44 34 -74 6 -84 C-4 -106 -34 -112 -66 -86 C-54 -78 -44 -74 -34 -70 C-44 -40 -40 -14 -30 0Z" fill="#FBF1DC" />
        <circle cx="2" cy="-98" r="17" fill="#FBF1DC" /><circle cx="2" cy="-98" r="8" fill="#17181B" /><circle cx="-36" cy="-88" r="4.500" fill="#17181B" />
        <path d="M-52 -98 C-48 -122 -12 -126 -8 -104 C-10 -92 -16 -98 -20 -92 C-24 -84 -30 -98 -36 -98 C-42 -98 -46 -88 -52 -98Z" fill="#2257F5" /><path d="M-46 -112 A18 18 0 0 1 -12 -112 L-20 -118 L-28 -110 L-36 -118Z" fill="#FFCF33" />
      </g>
      <g fill="#FFCF33"><circle cx="656" cy="250" r="7" /><circle cx="642" cy="282" r="5" /></g>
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
.t-hand { font-family: 'Kalam', cursive; font-weight: 400; letter-spacing: -0.02em; }
.t-mind { font-family: var(--font-ui); font-weight: 800; letter-spacing: -0.01em; }
/* A little tooth, like ink on board. */
.art__grain {
  position: absolute; inset: 0; opacity: 0.2; mix-blend-mode: soft-light; pointer-events: none;
  background: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='220' height='220'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='2' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 1.6 -.3'/%3E%3C/filter%3E%3Crect width='220' height='220' filter='url(%23n)'/%3E%3C/svg%3E");
}

.art [class^="a-"] { transform-box: fill-box; transform-origin: center; animation-play-state: paused; }
.is-live [class^="a-"] { animation-play-state: running; }
.art__clock { position: absolute; inset: 0; background: #ff4a1c; --play: paused; }
.art .art__clock .dial { position: absolute; inset: 23% auto auto 27.25%; width: 45.5%; height: 72.8%; }
.is-live .art__clock { --play: running; }
.a-blink { animation: blink 4.6s linear infinite; }
@keyframes blink { 0%, 93%, 100% { transform: none; } 96.5% { transform: scaleY(0.06); } }
/* The churner goes round, the brain goes with it, and its eyes have given up. */
.a-churn { transform-origin: 50% 100% !important; animation: churn 1.5s ease-in-out infinite; }
@keyframes churn { 0%, 100% { transform: rotate(-15deg); } 50% { transform: rotate(15deg); } }
.a-bob { animation: bob 1.5s ease-in-out infinite; }
@keyframes bob { 0%, 100% { transform: translateX(-7px) rotate(-8deg); } 50% { transform: translateX(7px) rotate(8deg); } }
.a-dizzy { animation: dizzy 1.4s linear infinite; }
@keyframes dizzy { to { transform: rotate(360deg); } }
.a-rays { transform-origin: 400px 250px !important; transform-box: view-box !important; animation: dizzy 90s linear infinite; }
.a-twinkle { animation: twinkle 1.8s ease-in-out infinite; }
@keyframes twinkle { 50% { transform: scale(0.55); } }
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
/* The light flickers, the marble tries the shelf, the moth flutters, the grove sends sunlight along. */
.a-cone { animation: cone 6s linear infinite; }
@keyframes cone { 0%, 70%, 73%, 76%, 100% { opacity: 1; } 71.5%, 74.5% { opacity: 0.25; } }
.a-roll { animation: roll 6s cubic-bezier(0.6, 0, 0.9, 0.5) infinite; }
@keyframes roll { 0%, 45% { transform: none; } 72% { transform: translate(300px, 74px) rotate(690deg); } 82%, 100% { transform: translate(420px, 420px) rotate(900deg); } }
.a-wing { transform-origin: 0 50% !important; animation: wing 2.4s ease-in-out infinite; }
@keyframes wing { 0%, 24%, 48%, 100% { transform: none; } 12%, 36% { transform: scaleX(0.55); } }
.a-lamp { animation: lamp 2.4s ease-in-out infinite; }
@keyframes lamp { 50% { transform: scale(1.05); } }
.a-sap { animation: sap 1.8s linear infinite; }
@keyframes sap { to { stroke-dashoffset: -72; } }
.a-shoot { transform-origin: 50% 100% !important; animation: shoot 5s cubic-bezier(0.3, 0, 0.1, 1) infinite; }
@keyframes shoot { 0% { transform: translateY(300px); } 40%, 100% { transform: none; } }
/* A tap lifts into a star, and a feather leaves. */
.a-note { animation: note 6s ease-in-out infinite; }
@keyframes note { 0%, 10%, 100% { transform: none; } 4% { transform: scale(1.5) rotate(14deg); } }
.a-give { animation: give 4.4s ease-in-out infinite; }
@keyframes give { 0%, 100% { transform: translate(-6px, 16px) rotate(-10deg); } 50% { transform: translate(8px, -18px) rotate(12deg); } }
.a-pass { animation: pass 2.6s ease-in-out infinite alternate; }
@keyframes pass { 0%, 12% { transform: none; } 50% { transform: translate(138px, -128px) rotate(160deg); } 88%, 100% { transform: translate(276px, 0) rotate(320deg); } }
.a-holes { animation: holes 5s ease-in-out infinite; }
@keyframes holes { 50% { transform: scale(1.03); } }
/* The three names. Each rests whole, so it reads on a card that is standing still. */
.a-sign { animation: 8s cubic-bezier(0.4, 0, 0.3, 1) infinite; }
.a-sign.is-1 { animation-name: sign-1; }
.a-sign.is-2 { animation-name: sign-2; }
.a-sign.is-3 { animation-name: sign-3; }
/* The three lines clear together, then are written one after another. */
@keyframes sign-1 { 0%, 58% { clip-path: inset(-30% -5%); opacity: 1; } 63% { clip-path: inset(-30% -5%); opacity: 0; } 64% { clip-path: inset(-30% 105% -30% -5%); opacity: 1; } 74%, 100% { clip-path: inset(-30% -5%); } }
@keyframes sign-2 { 0%, 58% { clip-path: inset(-30% -5%); opacity: 1; } 63% { clip-path: inset(-30% -5%); opacity: 0; } 64%, 74% { clip-path: inset(-30% 105% -30% -5%); opacity: 1; } 83%, 100% { clip-path: inset(-30% -5%); } }
@keyframes sign-3 { 0%, 58% { clip-path: inset(-30% -5%); opacity: 1; } 63% { clip-path: inset(-30% -5%); opacity: 0; } 64%, 83% { clip-path: inset(-30% 105% -30% -5%); opacity: 1; } 91%, 100% { clip-path: inset(-30% -5%); } }
.a-flourish { animation: flourish 8s cubic-bezier(0.4, 0, 0.3, 1) infinite; }
@keyframes flourish { 0%, 58% { stroke-dashoffset: 0; opacity: 1; } 63% { opacity: 0; } 64%, 91% { stroke-dashoffset: 1.01; opacity: 1; } 97%, 100% { stroke-dashoffset: 0; } }
.a-sun { animation: sun 4s ease-in-out infinite; }
@keyframes sun { 50% { transform: scale(1.07); } }
.a-ring { animation: ring 24s linear infinite; }
@keyframes ring { to { transform: rotate(360deg); } }
.a-breathe { transform-origin: 50% 100% !important; animation: breathe 4s ease-in-out infinite; }
@keyframes breathe { 50% { transform: scale(1.018); } }
.a-zed { opacity: 0; animation: zed 2.7s ease-out infinite; }
@keyframes zed { 0% { opacity: 0; transform: translate(0, 14px) scale(0.7); } 30%, 60% { opacity: 1; } 100% { opacity: 0; transform: translate(16px, -44px) rotate(12deg); } }
.a-dawn { animation: dawn 4.2s ease-in-out infinite; }
@keyframes dawn { 0%, 30%, 100% { fill: #fbf1dc; } 12% { fill: #ffcf33; } }
.a-star { animation: star 4.2s ease-in-out infinite; }
@keyframes star { 0%, 100% { transform: none; } 50% { transform: rotate(90deg) scale(0.6); } }
.a-tear { animation: tear 4.4s steps(1, end) infinite; }
@keyframes tear { 0%, 71%, 79%, 100% { transform: none; clip-path: none; } 72% { transform: translateX(18px); clip-path: inset(0 0 52% 0); } 74% { transform: translateX(-22px); clip-path: inset(46% 0 0 0); } 76% { transform: translateX(8px); clip-path: inset(28% 0 30% 0); } 77% { transform: none; clip-path: none; } }
.a-fringe-l { transform: translateX(-5px); animation: fringe-l 4.4s steps(1, end) infinite; }
@keyframes fringe-l { 0%, 71%, 79%, 100% { transform: translateX(-5px); } 72% { transform: translate(-30px, 4px); } 74% { transform: translateX(16px); } 76% { transform: translate(-14px, -3px); } }
.a-fringe-r { transform: translateX(5px); animation: fringe-r 4.4s steps(1, end) infinite; }
@keyframes fringe-r { 0%, 71%, 79%, 100% { transform: translateX(5px); } 72% { transform: translate(28px, -4px); } 74% { transform: translateX(-20px); } 76% { transform: translate(14px, 3px); } }
@media (prefers-reduced-motion: reduce) { .art [class^="a-"] { animation: none !important; } }
html[data-reduce-motion="on"] .art [class^="a-"] { animation: none !important; }
</style>
