<script setup lang="ts">
import { MIND_GLITCH_VIDEOS } from '~/content/elevate-videos'
import { LLM_SKILLS } from '~/content/skills'

type StationId = 'rise' | 'films' | 'labs' | 'skills' | 'about' | 'mascot' | 'window' | 'sound'

const { hover, pop, boop, soundOn, toggleSound } = usePlayfulSfx()

const isNight = ref(false)
const menuOpen = ref(false)
const aboutOpen = ref(false)
const hoveredId = ref<StationId | null>(null)
const zooming = ref<{ active: boolean; x: number; y: number }>({ active: false, x: 50, y: 50 })

// Mascot quips + gentle bursts
const MASCOT_NOTES = [
  'Click the trestle monitor to build Rise 360 blocks.',
  'Click the moon window to switch day & night.',
  'Spacing beats cramming every time.',
  'Entertrainer is not a typo.',
  'Tap the projector for bilingual Mind Glitch shorts.',
  'Four quick cognitive games await on the right.'
]
const noteIdx = ref(-1)
const showMascotNote = ref(false)
const mascotBounce = ref(false)
const sparkles = ref<{ id: number; x: number; y: number; c: string; s: number }[]>([])
let noteTimer: ReturnType<typeof setTimeout> | undefined
let sparkSeq = 0

function boopMascot() {
  boop()
  noteIdx.value = (noteIdx.value + 1) % MASCOT_NOTES.length
  showMascotNote.value = true
  mascotBounce.value = false
  requestAnimationFrame(() => { mascotBounce.value = true })

  const palette = ['#F67499', '#8FCAF0', '#34D1BF', '#FFD43B', '#EF99B1']
  sparkles.value = Array.from({ length: 10 }, (_, i) => {
    const a = (Math.PI * 2 * i) / 10 + Math.random() * 0.4
    const d = 64 + Math.random() * 52
    return {
      id: ++sparkSeq,
      x: Math.cos(a) * d,
      y: Math.sin(a) * d - 18,
      c: palette[i % palette.length]!,
      s: 7 + Math.random() * 6
    }
  })
  setTimeout(() => { sparkles.value = [] }, 720)
  clearTimeout(noteTimer)
  noteTimer = setTimeout(() => { showMascotNote.value = false }, 3600)
}

function toggleNight() {
  pop()
  isNight.value = !isNight.value
}

// Smooth subtle pointer parallax + crisp cursor tooltip
const roomEl = ref<HTMLElement | null>(null)
const targetPx = reactive({ x: 0, y: 0 })
const smoothPx = reactive({ x: 0, y: 0 })
const cursorPos = reactive({ x: 0, y: 0 })
let rafId: number | undefined

const TOOLTIPS: Record<StationId, { title: string; sub: string }> = {
  rise: { title: 'Rise Code Block Studio', sub: 'Free Canva-like builder for Articulate Rise 360' },
  films: { title: 'Mind Glitch Films', sub: `${MIND_GLITCH_VIDEOS.length} bilingual shorts · EN / हिन्दी` },
  skills: { title: 'Portable AI Skills', sub: `${LLM_SKILLS.length} tool-agnostic SKILL.MD playbooks` },
  labs: { title: 'Cognitive Labs', sub: '4 playable perception & memory games' },
  about: { title: 'About Naveen Jose', sub: 'Read the studio note' },
  mascot: { title: 'Entertrainer', sub: 'Tap for a cognitive note' },
  window: { title: 'Studio Window', sub: 'Click to toggle Day / Night light' },
  sound: { title: 'Room Audio', sub: 'Click speaker to toggle Web Audio SFX' }
}

const hoveredTip = computed(() => (hoveredId.value ? TOOLTIPS[hoveredId.value] : null))

function go(to: string, fx: number, fy: number) {
  pop()
  zooming.value = { active: true, x: fx, y: fy }
  setTimeout(() => {
    void navigateTo(to)
    setTimeout(() => { zooming.value = { active: false, x: 50, y: 50 } }, 420)
  }, 260)
}

function onPointerMove(e: PointerEvent) {
  if (e.pointerType !== 'mouse') return
  const r = roomEl.value?.getBoundingClientRect()
  if (!r) return
  targetPx.x = (e.clientX - r.left) / Math.max(1, r.width) - 0.5
  targetPx.y = (e.clientY - r.top) / Math.max(1, r.height) - 0.5
  cursorPos.x = e.clientX
  cursorPos.y = e.clientY
}

function onPointerLeave() {
  targetPx.x = 0
  targetPx.y = 0
  hoveredId.value = null
}

function isReducedMotion() {
  if (!import.meta.client) return false
  return window.matchMedia('(prefers-reduced-motion: reduce)').matches
    || document.documentElement.getAttribute('data-reduce-motion') === 'on'
}

function tick() {
  smoothPx.x += (targetPx.x - smoothPx.x) * 0.08
  smoothPx.y += (targetPx.y - smoothPx.y) * 0.08
  rafId = requestAnimationFrame(tick)
}

function onKey(e: KeyboardEvent) {
  if (e.key === 'Escape') {
    aboutOpen.value = false
    menuOpen.value = false
  }
}

onMounted(() => {
  window.addEventListener('keydown', onKey)
  if (!isReducedMotion()) rafId = requestAnimationFrame(tick)
})

onBeforeUnmount(() => {
  window.removeEventListener('keydown', onKey)
  clearTimeout(noteTimer)
  if (rafId) cancelAnimationFrame(rafId)
})

const SKILLS_LIST = ['Articulate Rise 360', 'Cognitive Psychology', 'Visual Code Blocks', 'Bilingual Storytelling', 'AI Workflows', 'UX & Accessibility']
</script>

<template>
  <div
    ref="roomEl"
    class="room"
    :class="{ 'is-night': isNight, 'is-zooming': zooming.active }"
    @pointermove="onPointerMove"
    @pointerleave="onPointerLeave"
  >
    <!-- Top Bare Chrome: Only subtle wordmark left + single round white Menu button top-right (2024.sumatran.cat) -->
    <div class="room-top">
      <button type="button" class="room-mark" aria-label="Entertrainer studio room" @click="boopMascot">
        <EdWordmark variant="full" :size="22" />
      </button>

      <button
        type="button"
        class="room-menu-btn"
        :aria-expanded="menuOpen"
        aria-label="Open full navigation menu"
        @mouseenter="hover()"
        @click="pop(); menuOpen = true"
      >
        <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true">
          <path d="M4 7h16M4 12h12M4 17h16" />
        </svg>
      </button>
    </div>

    <!-- DESKTOP FULL-VIEWPORT ILLUSTRATED ATELIER -->
    <div
      class="room-stage"
      :style="{
        transformOrigin: `${zooming.x}% ${zooming.y}%`,
        transform: zooming.active ? 'scale(1.16)' : 'scale(1)'
      }"
    >
      <!-- Monumental Ghost Display Typography Behind the Room -->
      <div
        class="room-bg-type"
        :style="{ transform: `translate3d(${smoothPx.x * -10}px, ${smoothPx.y * -6}px, 0)` }"
        aria-hidden="true"
      >
        <span>COGNITIVE</span>
        <span>DESIGNER</span>
      </div>

      <!-- Nighttime Ambient Stars -->
      <div class="room-stars" aria-hidden="true">
        <i style="top:12%;left:14%" /><i style="top:18%;left:38%" /><i style="top:10%;left:62%" />
        <i style="top:24%;left:78%" /><i style="top:16%;left:90%" /><i style="top:30%;left:52%" />
      </div>

      <!-- Unified Crisp Horizon Baseline -->
      <div class="room-floor-line" aria-hidden="true" />

      <!-- Mid-Wall Layer -->
      <div
        class="room-layer room-layer--wall"
        :style="{ transform: `translate3d(${smoothPx.x * -16}px, ${smoothPx.y * -8}px, 0)` }"
      >
        <!-- Framed Moon / Sun Window (Top-Left — Click toggles Day / Night lighting!) -->
        <button
          type="button"
          class="r-window"
          aria-label="Framed moon and sun window, click to switch Day and Night mode"
          @mouseenter="hoveredId = 'window'; hover()"
          @mouseleave="hoveredId = null"
          @click="toggleNight"
        >
          <svg viewBox="0 0 60 18" class="r-hanger" aria-hidden="true">
            <line x1="30" y1="3" x2="10" y2="17" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" />
            <line x1="30" y1="3" x2="50" y2="17" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" />
            <circle cx="30" cy="3.5" r="2.6" fill="currentColor" />
          </svg>
          <svg viewBox="0 0 110 112" class="r-window__svg" aria-hidden="true">
            <rect x="6" y="4" width="98" height="102" rx="4" fill="#FDF8F9" stroke="#18141E" stroke-width="4" />
            <rect x="14" y="12" width="82" height="86" :fill="isNight ? '#1E2547' : '#85C4EE'" stroke="#18141E" stroke-width="3" />
            <circle v-if="!isNight" cx="70" cy="38" r="14" fill="#FFD43B" stroke="#18141E" stroke-width="2.5" />
            <path v-if="!isNight" d="M22 70 Q38 56 56 70 Q72 80 88 66" fill="none" stroke="#FFFFFF" stroke-width="4" stroke-linecap="round" opacity="0.85" />
            <g v-else>
              <path d="M56 28 A18 18 0 1 0 74 58 A14 14 0 1 1 56 28 Z" fill="#FFF3BA" stroke="#18141E" stroke-width="2.5" />
              <circle cx="32" cy="34" r="2.2" fill="#FFF8DC" />
              <circle cx="42" cy="76" r="1.8" fill="#FFF8DC" />
              <circle cx="78" cy="72" r="2.2" fill="#FFF8DC" />
            </g>
            <line x1="14" y1="54" x2="96" y2="54" stroke="#18141E" stroke-width="2.5" opacity="0.28" />
          </svg>
        </button>

        <!-- Sticky Note Tags Above Desk -->
        <button
          type="button"
          class="r-stickies"
          aria-label="Design notes for Rise Code Block Studio"
          @mouseenter="hoveredId = 'rise'; hover()"
          @mouseleave="hoveredId = null"
          @click="go('/empower#rise-studio', 18, 68)"
        >
          <span class="r-sticky r-sticky--y">RISE</span>
          <span class="r-sticky r-sticky--k">360</span>
          <span class="r-sticky r-sticky--b">WYSIWYG</span>
        </button>

        <!-- Center-Left Framed Hanging Studio Quote (Click opens About letter) -->
        <button
          type="button"
          class="r-quote"
          aria-label="Framed studio note, click to read about Naveen Jose and Entertrainer"
          @mouseenter="hoveredId = 'about'; hover()"
          @mouseleave="hoveredId = null"
          @click="pop(); aboutOpen = true"
        >
          <svg viewBox="0 0 60 18" class="r-hanger" aria-hidden="true">
            <line x1="30" y1="3" x2="10" y2="17" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" />
            <line x1="30" y1="3" x2="50" y2="17" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" />
            <circle cx="30" cy="3.5" r="2.6" fill="currentColor" />
          </svg>
          <span class="r-quote__board">
            <small>ABOUT</small>
            <strong>Entertrainer is not a typo.</strong>
          </span>
        </button>

        <!-- Floating Film Shelf with Transparent 16mm Projector (Mind Glitch -> /elevate) -->
        <button
          type="button"
          class="r-films"
          aria-label="16mm Mind Glitch projector, click to watch bilingual psychology shorts"
          @mouseenter="hoveredId = 'films'; hover()"
          @mouseleave="hoveredId = null"
          @click="go('/elevate', 40, 36)"
        >
          <span class="r-beam" aria-hidden="true" />
          <img src="/art/art-films.png" alt="Vintage 16mm film projector casting light onto sketchbook" width="590" height="500" class="r-cutout" />
          <span class="r-shelf-plank r-shelf-plank--sm" aria-hidden="true" />
        </button>

        <!-- Top-Right Hanging Shelf (LinkedIn / Email / Quick Links matching 2024.sumatran.cat) -->
        <div class="r-top-shelf" aria-label="Quick studio links">
          <div class="r-shelf-tiles">
            <a href="https://linkedin.com/in/entertrainer" target="_blank" rel="noopener noreferrer" class="r-tile r-tile--sky" title="LinkedIn" @mouseenter="hover()">in</a>
            <NuxtLink to="/elevate" class="r-tile r-tile--rose" title="Mind Glitch" @mouseenter="hover()" @click="pop()">&#9654;</NuxtLink>
            <a href="mailto:mail@entertrainer.in" class="r-tile r-tile--ink" title="Email Naveen" @mouseenter="hover()">@</a>
          </div>
          <div class="r-shelf-plank" aria-hidden="true" />
        </div>

        <!-- Hanging AI Skills Signboard below top-right shelf -->
        <button
          type="button"
          class="r-signboard"
          aria-label="Portable AI Skills signboard"
          @mouseenter="hoveredId = 'skills'; hover()"
          @mouseleave="hoveredId = null"
          @click="go('/empower#portable-skills', 70, 58)"
        >
          <svg viewBox="0 0 60 18" class="r-hanger" aria-hidden="true">
            <line x1="30" y1="3" x2="10" y2="17" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" />
            <line x1="30" y1="3" x2="50" y2="17" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" />
            <circle cx="30" cy="3.5" r="2.6" fill="currentColor" />
          </svg>
          <span class="r-signboard__frame">AI SKILLS</span>
        </button>
      </div>

      <!-- Foreground Floor Layer (All anchored directly to the horizon floor line at bottom: 11%!) -->
      <div
        class="room-layer room-layer--floor"
        :style="{ transform: `translate3d(${smoothPx.x * -24}px, ${smoothPx.y * -10}px, 0)` }"
      >
        <!-- STATION 1 (LEFT FLOOR): Trestle Monitor Desk + Transparent Rise Blueprints -->
        <button
          type="button"
          class="r-desk"
          aria-label="Trestle desk with Rise 360 Code Block Studio monitor, click to launch app"
          @mouseenter="hoveredId = 'rise'; hover()"
          @mouseleave="hoveredId = null"
          @click="go('/empower#rise-studio', 19, 70)"
        >
          <svg viewBox="0 0 310 230" class="r-desk__svg" aria-hidden="true">
            <rect x="112" y="176" width="44" height="24" rx="12" fill="#FFF8F5" stroke="#18141E" stroke-width="4" />
            <circle cx="128" cy="188" r="2.5" fill="#18141E" />
            <circle cx="140" cy="188" r="2.5" fill="#18141E" />
            <path d="M102 108 V188 H112" fill="none" stroke="#18141E" stroke-width="4" stroke-linecap="round" />

            <rect x="128" y="102" width="16" height="26" fill="#D5D2DB" stroke="#18141E" stroke-width="4" />
            <rect x="108" y="124" width="56" height="8" rx="3" fill="#FFF8F5" stroke="#18141E" stroke-width="4" />
            <rect x="52" y="14" width="168" height="94" rx="5" fill="#2A2730" stroke="#18141E" stroke-width="4.5" />
            <rect x="64" y="26" width="144" height="70" rx="2" fill="#16141C" />
            <text x="136" y="69" text-anchor="middle" fill="#FFFFFF" font-family="Archivo, sans-serif" font-weight="800" font-size="23" letter-spacing="1.5">RISE</text>

            <path d="M244 88 L249 102 M254 84 L254 102" stroke="#18141E" stroke-width="3.5" stroke-linecap="round" />
            <rect x="239" y="102" width="22" height="30" rx="2" fill="#FFFFFF" stroke="#18141E" stroke-width="4" />

            <polygon points="36,144 58,228 70,228 52,144" fill="#D79E68" stroke="#18141E" stroke-width="4" stroke-linejoin="round" />
            <polygon points="96,144 74,228 86,228 106,144" fill="#C48850" stroke="#18141E" stroke-width="4" stroke-linejoin="round" />
            <rect x="44" y="176" width="54" height="10" fill="#E8BA88" stroke="#18141E" stroke-width="4" />

            <polygon points="214,144 192,228 204,228 224,144" fill="#C48850" stroke="#18141E" stroke-width="4" stroke-linejoin="round" />
            <polygon points="274,144 252,228 264,228 284,144" fill="#D79E68" stroke="#18141E" stroke-width="4" stroke-linejoin="round" />
            <rect x="206" y="176" width="54" height="10" fill="#E8BA88" stroke="#18141E" stroke-width="4" />

            <rect x="18" y="132" width="274" height="15" rx="3" fill="#EFE4C4" stroke="#18141E" stroke-width="4.5" />
          </svg>
          <img src="/art/art-rise.png" alt="Rise 360 drafting layout sheets" width="527" height="459" class="r-desk__cards" />
        </button>

        <!-- STATION 2 (CENTER FLOOR): Coiled Snake Mascot on Book Stack -->
        <button
          type="button"
          class="r-mascot"
          :class="{ 'is-bouncing': mascotBounce }"
          aria-label="Entertrainer coiled golden snake mascot on books, tap for a studio note"
          @mouseenter="hoveredId = 'mascot'; hover()"
          @mouseleave="hoveredId = null"
          @click="boopMascot"
          @animationend="mascotBounce = false"
        >
          <img src="/art/hero-mascot.png" alt="Golden coiled Entertrainer snake mascot in tiny round glasses on books" width="596" height="564" />
          <span
            v-for="s in sparkles"
            :key="s.id"
            class="r-spark"
            :style="{ '--tx': `${s.x}px`, '--ty': `${s.y}px`, background: s.c, width: `${s.s}px`, height: `${s.s}px` }"
            aria-hidden="true"
          />
          <Transition name="note-pop">
            <span v-if="showMascotNote" class="r-bubble" role="status">
              {{ MASCOT_NOTES[Math.max(0, noteIdx)] }}
            </span>
          </Transition>
        </button>

        <!-- STATION 3 (RIGHT-CENTER FLOOR): Robot Desk for AI Skills (/empower#portable-skills) -->
        <button
          type="button"
          class="r-skills"
          aria-label="Pastel AI Skills robot at desk with skill scrolls, click to browse Markdown playbooks"
          @mouseenter="hoveredId = 'skills'; hover()"
          @mouseleave="hoveredId = null"
          @click="go('/empower#portable-skills', 70, 72)"
        >
          <img src="/art/art-skills.png" alt="Friendly pastel robot on a desk presenting portable AI skill scrolls" width="1040" height="702" />
        </button>

        <!-- STATION 4 (FAR-RIGHT FLOOR): Drawer Cabinet + Speaker (Sound Toggle) + Cognitive Labs (Jenga & Optical Disc) -->
        <div class="r-labs-group">
          <button
            type="button"
            class="r-speaker"
            :class="{ 'is-playing': soundOn }"
            :aria-pressed="soundOn"
            :aria-label="soundOn ? 'Mute studio audio' : 'Play studio audio'"
            @mouseenter="hoveredId = 'sound'; hover()"
            @mouseleave="hoveredId = null"
            @click="toggleSound"
          >
            <svg viewBox="0 0 60 66" width="56" height="62" aria-hidden="true">
              <path v-if="soundOn" class="r-note r-note--1" d="M12 18 V7 L22 4 V15" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" />
              <circle v-if="soundOn" class="r-note r-note--1" cx="9" cy="18" r="3" fill="currentColor" />
              <circle v-if="soundOn" class="r-note r-note--2" cx="20" cy="15" r="3" fill="currentColor" />
              <rect x="14" y="24" width="32" height="38" rx="6" fill="#DCE9E4" stroke="#18141E" stroke-width="4" />
              <circle cx="30" cy="40" r="8" fill="#18141E" opacity="0.16" />
              <circle cx="30" cy="54" r="2.8" :fill="soundOn ? '#34D1BF' : '#9E96A4'" stroke="#18141E" stroke-width="1.8" />
            </svg>
          </button>

          <button
            type="button"
            class="r-labs"
            aria-label="Cognitive Labs wooden blocks and optical disc on cabinet, click to play 4 browser experiments"
            @mouseenter="hoveredId = 'labs'; hover()"
            @mouseleave="hoveredId = null"
            @click="go('/engage', 89, 70)"
          >
            <img src="/art/art-labs.png" alt="Stacking wooden blocks, swirling optical disc, and magnifying glass" width="948" height="643" class="r-labs__art" />
            <svg viewBox="0 0 150 112" class="r-cabinet" aria-hidden="true">
              <rect x="8" y="8" width="134" height="100" rx="5" fill="#EFE4C4" stroke="#18141E" stroke-width="4.5" />
              <rect x="20" y="20" width="90" height="22" rx="3" fill="#DEAC79" stroke="#18141E" stroke-width="3.5" />
              <rect x="20" y="48" width="90" height="22" rx="3" fill="#DEAC79" stroke="#18141E" stroke-width="3.5" />
              <rect x="20" y="76" width="90" height="22" rx="3" fill="#DEAC79" stroke="#18141E" stroke-width="3.5" />
              <line x1="56" y1="31" x2="74" y2="31" stroke="#18141E" stroke-width="3" stroke-linecap="round" />
              <line x1="56" y1="59" x2="74" y2="59" stroke="#18141E" stroke-width="3" stroke-linecap="round" />
              <line x1="56" y1="87" x2="74" y2="87" stroke="#18141E" stroke-width="3" stroke-linecap="round" />
            </svg>
          </button>
        </div>
      </div>

      <!-- Subtle Lamp Pool Overlay when Night Mode active -->
      <div class="room-night-veil" aria-hidden="true" />
    </div>

    <!-- MOBILE / NARROW VIEWPORT SCENE (Matching 2024.sumatran.cat Mobile Composition) -->
    <div class="rmob">
      <div class="rmob-type" aria-hidden="true">
        <span>COGNITIVE</span>
        <span>DESIGNER</span>
      </div>

      <button
        type="button"
        class="rmob-mascot"
        :class="{ 'is-bouncing': mascotBounce }"
        aria-label="Tap golden snake mascot"
        @click="boopMascot"
        @animationend="mascotBounce = false"
      >
        <img src="/art/hero-mascot.png" alt="Golden coiled Entertrainer snake mascot on books" width="596" height="564" />
        <Transition name="note-pop">
          <span v-if="showMascotNote" class="r-bubble" role="status">
            {{ MASCOT_NOTES[Math.max(0, noteIdx)] }}
          </span>
        </Transition>
      </button>

      <div class="rmob-floor-line" aria-hidden="true" />

      <div class="rmob-copy">
        <h1>Naveen Jose.</h1>
        <p>Instructional designer building Rise 360 tools, bilingual shorts, and cognitive labs.</p>
      </div>

      <!-- Mobile Floating Icon Bar (Exact 2024.sumatran.cat pill!) -->
      <nav class="rmob-dock" aria-label="Mobile navigation">
        <button type="button" class="rmob-dock__btn is-active" aria-label="Toggle Day / Night light" @click="toggleNight">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M3 10.5L12 3l9 7.5V20a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1v-9.5Z" />
          </svg>
        </button>
        <button type="button" class="rmob-dock__btn" aria-label="About Naveen Jose" @click="pop(); aboutOpen = true">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <circle cx="12" cy="8" r="4" /><path d="M5 20a7 7 0 0 1 14 0" />
          </svg>
        </button>
        <NuxtLink to="/empower#rise-studio" class="rmob-dock__btn" aria-label="Rise Code Block Studio" @click="pop()">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M3 7a2 2 0 0 1 2-2h5l2 2h7a2 2 0 0 1 2 2v8a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V7Z" />
          </svg>
        </NuxtLink>
        <NuxtLink to="/elevate" class="rmob-dock__btn" aria-label="Mind Glitch Shorts" @click="pop()">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <polygon points="7 5 19 12 7 19 7 5" />
          </svg>
        </NuxtLink>
        <NuxtLink to="/engage" class="rmob-dock__btn" aria-label="Cognitive Labs" @click="pop()">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <circle cx="12" cy="12" r="8" /><circle cx="12" cy="12" r="3" />
          </svg>
        </NuxtLink>
        <span class="rmob-dock__sep" aria-hidden="true" />
        <a href="mailto:mail@entertrainer.in" class="rmob-dock__btn" aria-label="Email Naveen Jose">
          <svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <rect x="3" y="5" width="18" height="14" rx="2" /><path d="M3 7l9 6 9-6" />
          </svg>
        </a>
      </nav>
    </div>

    <!-- Cursor Tooltip on Hover (Desktop only) -->
    <Transition name="tip-fade">
      <div
        v-if="hoveredTip"
        class="room-tip"
        :style="{ left: `${cursorPos.x + 18}px`, top: `${cursorPos.y + 16}px` }"
        aria-hidden="true"
      >
        <strong>{{ hoveredTip.title }}</strong>
        <span>{{ hoveredTip.sub }}</span>
      </div>
    </Transition>

    <!-- IN-ROOM ABOUT LETTER MODAL -->
    <Transition name="modal-fade">
      <div v-if="aboutOpen" class="r-modal-bg" role="dialog" aria-modal="true" aria-label="About Naveen Jose and Entertrainer" @click.self="aboutOpen = false">
        <div class="r-letter">
          <button type="button" class="r-letter__close" aria-label="Close studio note" @click="pop(); aboutOpen = false">
            Close
          </button>
          <span class="r-letter__kicker">Naveen Jose &middot; entertrainer.in</span>
          <h2>Entertrainer is not a typo.</h2>
          <p>
            Good training should never feel like clicking Next until a bar hits 100%. I blend cognitive psychology, visual storytelling, and practical front-end tools so learners notice, think, and remember.
          </p>
          <div class="r-letter__tags">
            <span v-for="t in SKILLS_LIST" :key="t">{{ t }}</span>
          </div>
          <div class="r-letter__links">
            <a href="mailto:mail@entertrainer.in">mail@entertrainer.in</a>
            <a href="https://linkedin.com/in/entertrainer" target="_blank" rel="noopener noreferrer">LinkedIn &rarr;</a>
          </div>
          <span class="r-letter__sign">~ Curiosity first ~</span>
        </div>
      </div>
    </Transition>

    <ScMenuOverlay :open="menuOpen" @close="menuOpen = false" />
  </div>
</template>

<style scoped>
.room {
  position: relative;
  width: 100%;
  height: 100dvh;
  background: #FCDFE6;
  color: #18141E;
  overflow: hidden;
  font-family: var(--font-sc-body);
  transition: background-color 0.65s ease, color 0.65s ease;
}
.room.is-night {
  background: #1B1726;
  color: #F9EFF2;
}
.room.is-night .room-mark {
  --ink: #F9EFF2;
  color: #F9EFF2;
  opacity: 0.9;
}

/* Minimal Corner Chrome */
.room-top {
  position: fixed;
  inset: 0 0 auto 0;
  z-index: 420;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: calc(18px + var(--safe-top, 0px)) clamp(18px, 3vw, 32px) 0;
  pointer-events: none;
}
.room-top > * { pointer-events: auto; }

.room-mark {
  border: 0;
  background: transparent;
  padding: 6px;
  cursor: pointer;
  color: inherit;
  opacity: 0.82;
  transition: opacity 0.2s ease, transform 0.2s ease;
}
.room-mark:hover { opacity: 1; transform: scale(1.03); }

.room-menu-btn {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  border: 0;
  background: #FFFFFF;
  color: #18141E;
  box-shadow: 0 8px 24px -6px rgba(24, 20, 30, 0.2);
  display: grid;
  place-items: center;
  cursor: pointer;
  transition: transform 0.22s var(--sc-ease), box-shadow 0.22s ease;
}
.room-menu-btn:hover { transform: scale(1.07); box-shadow: 0 12px 28px -6px rgba(24, 20, 30, 0.28); }

/* Stage */
.room-stage {
  position: relative;
  width: 100vw;
  height: 100dvh;
  transition: transform 0.34s cubic-bezier(0.22, 1, 0.36, 1);
}

.room-bg-type {
  position: absolute;
  inset: 0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: flex-start;
  padding-top: clamp(54px, 10vh, 118px);
  pointer-events: none;
  user-select: none;
}
.room-bg-type span {
  display: block;
  font-family: var(--font-wordmark, 'Archivo', sans-serif);
  font-weight: 800;
  font-size: clamp(78px, 12.2vw, 184px);
  line-height: 0.88;
  letter-spacing: -0.04em;
  color: #F3A2B6;
  transition: color 0.65s ease;
}
.room.is-night .room-bg-type span { color: #272138; }

.room-stars i {
  position: absolute;
  width: 4px; height: 4px; border-radius: 50%;
  background: #FFF3BA; opacity: 0; transition: opacity 0.6s ease;
}
.room.is-night .room-stars i { opacity: 0.85; animation: rm-twinkle 2.6s ease-in-out infinite alternate; }
.room.is-night .room-stars i:nth-child(2n) { animation-delay: 0.9s; }

/* Single Crisp Horizon Baseline (exact 2024.sumatran.cat rhythm!) */
.room-floor-line {
  position: absolute;
  left: 5%; right: 5%; bottom: 11%;
  height: 3px;
  border-radius: 99px;
  background: rgba(24, 20, 30, 0.14);
  z-index: 4;
}
.room.is-night .room-floor-line { background: rgba(255, 255, 255, 0.16); }

.room-layer {
  position: absolute;
  inset: 0;
  pointer-events: none;
}
.room-layer button,
.room-layer a { pointer-events: auto; }
.room-layer--wall { z-index: 10; }
.room-layer--floor { z-index: 20; }

/* Symmetrical Picture Wire Hangers */
.r-hanger {
  display: block;
  width: 56px;
  height: 16px;
  margin: 0 auto -3px;
  color: #18141E;
  pointer-events: none;
}
.room.is-night .r-hanger { color: #B8AECB; }

/* Framed Moon/Sun Window */
.r-window {
  position: absolute;
  left: 16%; top: 14%;
  width: clamp(86px, 8.2vw, 118px);
  border: 0; padding: 0; background: transparent; cursor: pointer;
  transform-origin: top center;
  transition: transform 0.28s var(--sc-ease);
}
.r-window:hover { transform: rotate(-2deg) scale(1.06); }
.r-window__svg { width: 100%; height: auto; display: block; }

/* Sticky Notes Above Desk */
.r-stickies {
  position: absolute;
  left: 6%; top: 41%;
  display: flex; gap: 10px; align-items: flex-end;
  border: 0; padding: 0; background: transparent; cursor: pointer;
}
.r-sticky {
  display: grid; place-items: center;
  width: 42px; height: 42px;
  border: 3px solid #18141E;
  border-radius: 3px;
  font-family: var(--font-wordmark, 'Archivo', sans-serif);
  font-weight: 800; font-size: 11px; color: #18141E;
  box-shadow: 0 3px 0 rgba(24, 20, 30, 0.14);
  transition: transform 0.24s var(--sc-ease);
}
.r-sticky--y { background: #FFD43B; transform: rotate(-7deg); }
.r-sticky--k { background: #2A2730; color: #FFFFFF; transform: rotate(-2deg) translateY(-14px); }
.r-sticky--b { background: #2B8AC6; color: #FFFFFF; width: 58px; font-size: 9px; transform: rotate(5deg); }
.r-stickies:hover .r-sticky--y { transform: rotate(-12deg) translateY(-5px); }
.r-stickies:hover .r-sticky--k { transform: rotate(2deg) translateY(-20px); }
.r-stickies:hover .r-sticky--b { transform: rotate(10deg) translateY(-5px); }

/* Center-Left Framed Quote */
.r-quote {
  position: absolute;
  left: 27%; top: 13.5%;
  border: 0; padding: 0; background: transparent; cursor: pointer;
  transform-origin: top center;
  transition: transform 0.28s var(--sc-ease);
}
.r-quote:hover { transform: rotate(2deg) scale(1.05); }
.r-quote__board {
  display: grid; gap: 3px;
  width: clamp(134px, 11vw, 162px);
  padding: 12px 10px;
  background: #1B1722; color: #FFFFFF;
  border: 5px solid #D79E68; outline: 3px solid #18141E;
  border-radius: 3px;
  text-align: center;
}
.r-quote__board small { font-family: var(--font-sc-mono); font-size: 9px; letter-spacing: 0.12em; color: #F67499; }
.r-quote__board strong { font-family: var(--font-sc-display); font-style: italic; font-weight: 500; font-size: 13.5px; line-height: 1.18; }

/* 16mm Film Projector on Center-Left Wall Shelf */
.r-films {
  position: absolute;
  left: 27%; top: 36%;
  width: clamp(148px, 13.5vw, 196px);
  border: 0; padding: 0; background: transparent; cursor: pointer;
  display: grid; justify-items: center;
  transition: transform 0.3s var(--sc-ease), filter 0.25s ease;
}
.r-films:hover { transform: translateY(-6px) scale(1.05); filter: drop-shadow(0 12px 18px rgba(24, 20, 30, 0.18)); }
.r-cutout { width: 100%; height: auto; display: block; position: relative; z-index: 2; }
.r-shelf-plank {
  width: 100%; height: 12px;
  background: #D79E68; border: 3.5px solid #18141E; border-radius: 2px;
  box-shadow: 0 4px 0 rgba(24, 20, 30, 0.15);
}
.r-shelf-plank--sm { width: 92%; margin-top: -16px; position: relative; z-index: 1; }
.r-beam {
  position: absolute; left: 56%; top: 10%;
  width: 150px; height: 78px;
  clip-path: polygon(0 45%, 100% 0, 100% 100%, 0 58%);
  background: linear-gradient(90deg, rgba(255, 224, 150, 0.48), transparent);
  transform: rotate(-14deg); transform-origin: left center;
  opacity: 0.45; transition: opacity 0.4s ease;
  pointer-events: none;
}
.room.is-night .r-beam, .r-films:hover .r-beam { opacity: 0.95; }

/* Top-Right Shelf & AI Skills Hanging Signboard */
.r-top-shelf {
  position: absolute; right: 6.5%; top: 28%;
  width: clamp(164px, 14vw, 212px);
  display: grid; gap: 0;
}
.r-shelf-tiles {
  display: flex; justify-content: space-around; align-items: flex-end;
  padding: 0 12px; margin-bottom: -2px; position: relative; z-index: 2;
}
.r-tile {
  width: 40px; height: 40px;
  border: 3.5px solid #18141E; border-radius: 5px;
  display: grid; place-items: center;
  font-family: var(--font-wordmark, 'Archivo', sans-serif);
  font-weight: 800; font-size: 16px; text-decoration: none;
  box-shadow: 3px 3px 0 rgba(24, 20, 30, 0.18);
  transition: transform 0.22s var(--sc-ease);
}
.r-tile:hover { transform: translateY(-6px) scale(1.06); }
.r-tile--sky { background: #1DA1F2; color: #FFFFFF; }
.r-tile--rose { background: #E62D27; color: #FFFFFF; font-size: 13px; }
.r-tile--ink { background: #2A2730; color: #FFFFFF; }

.r-signboard {
  position: absolute; right: 9.5%; top: 38.5%;
  border: 0; padding: 0; background: transparent; cursor: pointer;
  transform-origin: top center;
  transition: transform 0.28s var(--sc-ease);
}
.r-signboard:hover { transform: rotate(-2.5deg) scale(1.05); }
.r-signboard__frame {
  display: block;
  padding: 12px 22px;
  background: #1B1722; color: #FFFFFF;
  border: 5px solid #D79E68; outline: 3px solid #18141E;
  font-family: var(--font-wordmark, 'Archivo', sans-serif);
  font-weight: 800; font-size: 15px; letter-spacing: 0.08em;
}

/* FLOOR STATION 1: Left Trestle Desk */
.r-desk {
  position: absolute; left: 4.5%; bottom: 11%;
  width: clamp(235px, 23vw, 340px);
  border: 0; padding: 0; background: transparent; cursor: pointer;
  transition: transform 0.3s var(--sc-ease);
}
.r-desk:hover { transform: translateY(-5px); }
.r-desk__svg { width: 100%; height: auto; display: block; }
.r-desk__cards {
  position: absolute; right: -22%; bottom: 30%;
  width: 50%; height: auto; pointer-events: none;
  filter: drop-shadow(0 8px 14px rgba(24, 20, 30, 0.14));
  transition: transform 0.32s var(--sc-ease);
}
.r-desk:hover .r-desk__cards { transform: translateY(-6px) rotate(2deg); }

/* FLOOR STATION 2: Centerpiece Transparent Snake Mascot */
.r-mascot {
  position: absolute; left: 48.5%; bottom: 10.6%;
  transform: translateX(-50%);
  width: clamp(190px, 19vw, 275px);
  border: 0; padding: 0; background: transparent; cursor: pointer;
  -webkit-tap-highlight-color: transparent;
}
.r-mascot img {
  width: 100%; height: auto; display: block; pointer-events: none;
  animation: rm-breathe 4.6s ease-in-out infinite;
}
.r-mascot.is-bouncing img { animation: rm-boop 0.48s var(--sc-ease); }

.r-spark {
  position: absolute; left: 50%; top: 44%; border-radius: 50%;
  border: 2px solid #18141E; pointer-events: none;
  animation: rm-pop 0.68s var(--sc-ease) forwards;
}
.r-bubble {
  position: absolute; top: -50px; left: 50%; transform: translateX(-50%);
  background: #FFFFFF; color: #18141E;
  border: 2.5px solid #18141E; box-shadow: 0 5px 0 #18141E;
  border-radius: 999px; padding: 9px 16px;
  font-family: var(--font-sc-display); font-weight: 600; font-size: 13.5px;
  white-space: nowrap; z-index: 40; pointer-events: none;
}

/* FLOOR STATION 3: Pastel AI Skills Robot Desk */
.r-skills {
  position: absolute; right: 21.5%; bottom: 10.8%;
  width: clamp(180px, 17.5vw, 252px);
  border: 0; padding: 0; background: transparent; cursor: pointer;
  transition: transform 0.3s var(--sc-ease), filter 0.25s ease;
}
.r-skills img { width: 100%; height: auto; display: block; pointer-events: none; }
.r-skills:hover { transform: translateY(-6px) scale(1.03); filter: drop-shadow(0 12px 20px rgba(24, 20, 30, 0.16)); }

/* FLOOR STATION 4: Cognitive Labs Cabinet + Music Speaker */
.r-labs-group {
  position: absolute; right: 4%; bottom: 11%;
  width: clamp(134px, 12vw, 178px);
}
.r-labs {
  position: relative; width: 100%;
  border: 0; padding: 0; background: transparent; cursor: pointer;
  transition: transform 0.3s var(--sc-ease);
}
.r-labs:hover { transform: translateY(-5px); }
.r-cabinet { width: 100%; height: auto; display: block; }
.r-labs__art {
  position: absolute; left: 4%; bottom: 92%; width: 92%; height: auto;
  pointer-events: none;
  filter: drop-shadow(0 6px 12px rgba(24, 20, 30, 0.12));
  transition: transform 0.32s var(--sc-ease);
}
.r-labs:hover .r-labs__art { transform: translateY(-6px) scale(1.04); }

.r-speaker {
  position: absolute; left: -36%; bottom: 0;
  border: 0; padding: 0; background: transparent; cursor: pointer;
  transition: transform 0.22s var(--sc-ease);
}
.r-speaker:hover { transform: scale(1.08); }
.r-note { animation: rm-float 1.6s ease-in-out infinite alternate; }

.room-night-veil {
  position: absolute; inset: 0; pointer-events: none; z-index: 30;
  opacity: 0; transition: opacity 0.65s ease;
  background: radial-gradient(circle at 20% 62%, rgba(255, 224, 150, 0.06) 0%, transparent 24%),
              radial-gradient(circle at 50% 62%, rgba(255, 214, 140, 0.06) 0%, transparent 22%),
              radial-gradient(circle at 50% 50%, transparent 45%, rgba(12, 10, 22, 0.42) 100%);
}
.room.is-night .room-night-veil { opacity: 1; }

/* Cursor Hover Tooltip */
.room-tip {
  position: fixed; z-index: 480; pointer-events: none;
  padding: 8px 13px; border-radius: 10px;
  background: #18141E; color: #FDF4F5;
  display: grid; gap: 1px;
  box-shadow: 0 12px 28px -8px rgba(0, 0, 0, 0.36);
}
.room-tip strong { font-family: var(--font-sc-display); font-weight: 500; font-size: 13.5px; line-height: 1.1; }
.room-tip span { font-family: var(--font-sc-mono); font-size: 9.5px; opacity: 0.78; }

/* In-Room About Letter Modal */
.r-modal-bg {
  position: fixed; inset: 0; z-index: 700;
  background: rgba(24, 20, 30, 0.42); backdrop-filter: blur(6px);
  display: grid; place-items: center; padding: 20px;
}
.r-letter {
  position: relative; max-width: 480px; width: 100%;
  background: #FFF9FA; color: #18141E;
  border: 2.5px solid #18141E; box-shadow: 0 8px 0 #18141E;
  border-radius: 22px; padding: 34px 28px 28px;
  display: grid; gap: 12px;
}
.r-letter__close {
  position: absolute; top: 16px; right: 16px;
  border: 1.5px solid #18141E; background: #FFFFFF; color: #18141E;
  border-radius: 999px; padding: 5px 12px; font-size: 12px; font-weight: 600; cursor: pointer;
}
.r-letter__kicker { font-family: var(--font-sc-mono); font-size: 10.5px; letter-spacing: 0.08em; text-transform: uppercase; color: #C23B65; }
.r-letter h2 { margin: 0; font-family: var(--font-sc-display); font-weight: 600; font-size: 32px; line-height: 1.05; }
.r-letter > p { margin: 0; font-size: 15px; line-height: 1.6; color: #3F3946; }
.r-letter__tags { display: flex; flex-wrap: wrap; gap: 6px; padding-top: 4px; }
.r-letter__tags span {
  padding: 4px 10px; border-radius: 999px; border: 1.5px solid rgba(24, 20, 30, 0.25);
  background: #FDE8EE; font-family: var(--font-sc-mono); font-size: 10px; color: #18141E;
}
.r-letter__links { display: flex; flex-wrap: wrap; gap: 18px; padding-top: 6px; }
.r-letter__links a { color: #18141E; font-weight: 700; font-size: 14px; text-decoration: none; border-bottom: 2px solid #F67499; }
.r-letter__sign { padding-top: 6px; font-family: var(--font-sc-display); font-style: italic; font-size: 14px; color: #C23B65; }

/* MOBILE DIORAMA (Matches ref_2024_mobile.png cleanly) */
.rmob { display: none; }

@media (max-width: 960px) {
  .room-stage, .room-tip { display: none; }
  .rmob {
    height: 100dvh;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: space-between;
    padding: calc(76px + var(--safe-top, 0px)) 20px calc(22px + var(--safe-bottom, 0px));
    text-align: center;
    position: relative;
  }
  .rmob-type { pointer-events: none; user-select: none; }
  .rmob-type span {
    display: block;
    font-family: var(--font-wordmark, 'Archivo', sans-serif);
    font-weight: 800;
    font-size: clamp(48px, 14vw, 72px);
    line-height: 0.9;
    letter-spacing: -0.04em;
    color: #F3A2B6;
    transition: color 0.65s ease;
  }
  .room.is-night .rmob-type span { color: #272138; }

  .rmob-mascot {
    position: relative; border: 0; padding: 0; background: transparent;
    width: min(64vw, 240px); cursor: pointer;
    margin-top: -16px;
  }
  .rmob-mascot img {
    width: 100%; height: auto; display: block;
    animation: rm-breathe 4.6s ease-in-out infinite;
  }
  .rmob-mascot.is-bouncing img { animation: rm-boop 0.48s var(--sc-ease); }

  .rmob-floor-line {
    width: 68%; height: 2.5px; border-radius: 99px;
    background: rgba(24, 20, 30, 0.14);
    margin-top: -18px;
  }
  .room.is-night .rmob-floor-line { background: rgba(255, 255, 255, 0.16); }

  .rmob-copy { display: grid; gap: 4px; max-width: 34ch; }
  .rmob-copy h1 { margin: 0; font-family: var(--font-sc-display); font-size: 22px; font-weight: 600; }
  .rmob-copy p { margin: 0; font-size: 13.5px; line-height: 1.45; opacity: 0.78; }

  .rmob-dock {
    display: inline-flex; align-items: center; gap: 6px;
    padding: 7px 10px;
    border-radius: 999px;
    background: #FFFFFF;
    color: #18141E;
    box-shadow: 0 12px 30px -10px rgba(24, 20, 30, 0.22);
  }
  .rmob-dock__btn {
    width: 40px; height: 40px; border-radius: 50%; border: 0;
    background: #F4F2F5; color: #18141E;
    display: grid; place-items: center; text-decoration: none; cursor: pointer;
    transition: background-color 0.2s ease, transform 0.16s ease;
  }
  .rmob-dock__btn.is-active { background: #FDE2E9; color: #C23B65; }
  .rmob-dock__btn:active { transform: scale(0.92); }
  .rmob-dock__sep { width: 1px; height: 22px; background: rgba(24, 20, 30, 0.14); margin: 0 2px; }
}

.note-pop-enter-active, .note-pop-leave-active { transition: opacity 0.22s ease, transform 0.24s var(--sc-ease); }
.note-pop-enter-from, .note-pop-leave-to { opacity: 0; transform: translate(-50%, 6px) scale(0.95); }
.tip-fade-enter-active, .tip-fade-leave-active { transition: opacity 0.14s ease; }
.tip-fade-enter-from, .tip-fade-leave-to { opacity: 0; }
.modal-fade-enter-active, .modal-fade-leave-active { transition: opacity 0.24s ease; }
.modal-fade-enter-from, .modal-fade-leave-to { opacity: 0; }

@keyframes rm-breathe { 0%, 100% { translate: 0 0; } 50% { translate: 0 -6px; } }
@keyframes rm-boop { 0% { scale: 1 1; } 30% { scale: 1.08 0.92; } 64% { scale: 0.97 1.03; } 100% { scale: 1 1; } }
@keyframes rm-pop { 0% { transform: translate(-50%, -50%) scale(0.35); opacity: 1; } 100% { transform: translate(calc(-50% + var(--tx)), calc(-50% + var(--ty))) scale(1); opacity: 0; } }
@keyframes rm-twinkle { from { opacity: 0.35; } to { opacity: 1; } }
@keyframes rm-float { from { transform: translateY(2px); } to { transform: translateY(-4px); } }

@media (prefers-reduced-motion: reduce) {
  .r-mascot img, .rmob-mascot img, .r-note { animation: none !important; }
  .room-stage { transition: none; }
}
html[data-reduce-motion="on"] .r-mascot img,
html[data-reduce-motion="on"] .rmob-mascot img,
html[data-reduce-motion="on"] .r-note { animation: none !important; }
</style>
