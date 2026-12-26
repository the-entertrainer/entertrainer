<script setup lang="ts">
type TipId = 'work' | 'rise' | 'about' | 'skills' | 'films' | 'labs' | 'mascot' | 'sound' | 'theme'

const { hover, pop, boop, soundOn, toggleSound } = usePlayfulSfx()
const { isNight, toggleNight: toggleStudioNight } = useStudioMood()

const guitarTwang = ref(false)
const hoveredId = ref<TipId | null>(null)
const zooming = ref<{ active: boolean; x: number; y: number }>({ active: false, x: 50, y: 50 })

// Mascot interaction notes (plain concise voice, no em dashes)
const MASCOT_NOTES = [
  'Tap the WORK monitor to browse the full studio.',
  'Sticky notes open the free Rise 360 block builder.',
  'Tap the cinema projector for Mind Glitch shorts.',
  'Strum the mint guitar or tap the speaker for audio.',
  'Moon window opens Naveen Jose & the studio story.',
  'Entertrainer is not a typo.'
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
    const d = 58 + Math.random() * 52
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

function strumGuitar() {
  toggleSound()
  guitarTwang.value = false
  requestAnimationFrame(() => { guitarTwang.value = true })
}

function toggleNight() {
  pop()
  toggleStudioNight()
}

// 3D Camera pointer tilt + cursor tip
const roomEl = ref<HTMLElement | null>(null)
const targetPx = reactive({ x: 0, y: 0 })
const smoothPx = reactive({ x: 0, y: 0 })
const cursorPos = reactive({ x: 0, y: 0 })
let rafId: number | undefined

const TIPS: Record<TipId, { title: string; sub: string }> = {
  work: { title: 'Work Directory', sub: 'Browse all tools, shorts & experiments' },
  rise: { title: 'Rise Code Block Studio', sub: 'Free Canva-style builder for Articulate Rise 360' },
  about: { title: 'About Entertrainer', sub: 'Meet Naveen Jose' },
  skills: { title: 'Portable AI Skills', sub: 'Copy-ready Markdown playbooks' },
  films: { title: 'Mind Glitch Films', sub: '5 bilingual cognitive shorts · EN / हिन्दी' },
  labs: { title: 'Cognitive Labs', sub: '4 playable 1-minute brain experiments' },
  mascot: { title: 'Entertrainer', sub: 'Tap me for a cognitive note' },
  sound: { title: 'Studio Audio', sub: 'Click guitar or speaker to toggle Web Audio' },
  theme: { title: 'Studio Light Switch', sub: 'Switch between Morning Peach & Starlight Night' }
}

const activeTip = computed(() => (hoveredId.value ? TIPS[hoveredId.value] : null))

const cameraStyle = computed(() => {
  const rx = (smoothPx.y * -4.2).toFixed(2)
  const ry = (smoothPx.x * 6.2).toFixed(2)
  const tx = (smoothPx.x * -14).toFixed(1)
  const ty = (smoothPx.y * -6).toFixed(1)
  return {
    transform: `translate3d(${tx}px, ${ty}px, 0) rotateX(${rx}deg) rotateY(${ry}deg)`
  }
})

function go(to: string, fx = 50, fy = 50) {
  pop()
  zooming.value = { active: true, x: fx, y: fy }
  setTimeout(() => {
    void navigateTo(to)
    setTimeout(() => { zooming.value = { active: false, x: 50, y: 50 } }, 420)
  }, 230)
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

onMounted(() => {
  if (!isReducedMotion()) rafId = requestAnimationFrame(tick)
})

onBeforeUnmount(() => {
  clearTimeout(noteTimer)
  if (rafId) cancelAnimationFrame(rafId)
})
</script>

<template>
  <div
    ref="roomEl"
    class="sr"
    :class="{ 'is-night': isNight }"
    @pointermove="onPointerMove"
    @pointerleave="onPointerLeave"
  >
    <!-- Nighttime Stars (Depth Background) -->
    <div class="sr-stars" aria-hidden="true">
      <i style="top:12%;left:12%" /><i style="top:18%;left:34%" /><i style="top:10%;left:62%" />
      <i style="top:22%;left:78%" /><i style="top:15%;left:89%" /><i style="top:30%;left:48%" />
      <i style="top:28%;left:22%" /><i style="top:36%;left:70%" />
    </div>

    <!-- True CSS 3D Perspective Studio Viewport -->
    <div class="sr-3d-viewport">
      <!-- Architectural Monumental Back Wall Typography (Deep Z Plane) -->
      <section id="home" class="sr-title-sec" aria-label="Entertrainer headline">
        <div
          class="sr-title"
          :style="{ transform: `translate3d(${smoothPx.x * -8}px, ${smoothPx.y * -4}px, 0)` }"
        >
          COGNITIVE<br>DESIGNER
        </div>
      </section>

      <!-- Receding 3D Perspective Floor Plane -->
      <div class="sr-floor-plane" aria-hidden="true">
        <div class="sr-floor-grid" />
      </div>

      <!-- Interactive 2.5D/3D Atelier Stage -->
      <section
        id="rive"
        aria-label="Interactive 2.5D studio room"
        :style="{
          transformOrigin: `${zooming.x}% ${zooming.y}%`,
          transform: zooming.active ? 'scale(1.16)' : 'scale(1)'
        }"
      >
        <div class="inner" :style="cameraStyle">
          <!-- CENTERPIECE FOREGROUND (Z+64): Golden Coiled Snake Mascot on Books -->
          <div id="character">
            <div class="sr-ground-shadow sr-ground-shadow--center" aria-hidden="true" />
            <button
              type="button"
              class="char-btn"
              :class="{ 'is-bouncing': mascotBounce }"
              aria-label="Tap golden Entertrainer snake mascot for a cognitive note"
              @mouseenter="hoveredId = 'mascot'; hover()"
              @mouseleave="hoveredId = null"
              @click="boopMascot"
              @animationend="mascotBounce = false"
            >
              <img
                src="/art/hero-mascot.png"
                alt="Golden coiled Entertrainer snake mascot wearing round glasses perched on pastel books"
                width="596"
                height="564"
              />
              <span
                v-for="s in sparkles"
                :key="s.id"
                class="sr-spark"
                :style="{ '--tx': `${s.x}px`, '--ty': `${s.y}px`, background: s.c, width: `${s.s}px`, height: `${s.s}px` }"
                aria-hidden="true"
              />
              <Transition name="note-pop">
                <span v-if="showMascotNote" class="sr-bubble" role="status">
                  {{ MASCOT_NOTES[Math.max(0, noteIdx)] }}
                </span>
              </Transition>
            </button>
          </div>

          <!-- LEFT LOWER STATION (#desk, Z+28): Rise Sticky Notes + 3D Trestle Workbench + WORK Monitor -->
          <div id="desk" class="canvas-wrapper">
            <div class="sr-ground-shadow sr-ground-shadow--desk" aria-hidden="true" />
            <button
              type="button"
              class="sr-stickies"
              aria-label="Open free Rise 360 Code Block Studio"
              @mouseenter="hoveredId = 'rise'; hover()"
              @mouseleave="hoveredId = null"
              @click="go('/empower#rise-studio', 24, 66)"
            >
              <span class="st st--y">RISE</span>
              <span class="st st--k">360</span>
              <span class="st st--b">CODE</span>
            </button>

            <button
              type="button"
              class="sr-desk-btn"
              aria-label="Work monitor on trestle desk, click to view all studio projects"
              @mouseenter="hoveredId = 'work'; hover()"
              @mouseleave="hoveredId = null"
              @click="go('/work', 24, 72)"
            >
              <svg viewBox="0 0 320 270" class="sr-desk-svg" aria-hidden="true">
                <rect x="116" y="210" width="46" height="24" rx="12" fill="#FFFDFC" stroke="#18141E" stroke-width="4.5" />
                <circle cx="132" cy="222" r="2.6" fill="#18141E" />
                <circle cx="145" cy="222" r="2.6" fill="#18141E" />
                <path d="M104 134 V222 H116" fill="none" stroke="#18141E" stroke-width="4.5" stroke-linecap="round" />
                <rect x="130" y="130" width="22" height="32" fill="#D2CFD8" stroke="#18141E" stroke-width="4.5" />
                <rect x="108" y="158" width="66" height="8" rx="3" fill="#FFFDFC" stroke="#18141E" stroke-width="4.5" />
                <g class="desk-monitor">
                  <rect x="52" y="24" width="178" height="110" rx="6" fill="#3B3744" stroke="#18141E" stroke-width="5" />
                  <rect x="64" y="36" width="154" height="86" rx="2" fill="#16141C" />
                  <text x="141" y="92" text-anchor="middle" fill="#FFFFFF" font-family="Anton, Archivo, sans-serif" font-size="40" letter-spacing="2">WORK</text>
                </g>
                <path d="M250 110 L255 128 M261 104 L261 128 M267 112 L265 128" stroke="#18141E" stroke-width="3.5" stroke-linecap="round" />
                <rect x="245" y="128" width="24" height="38" rx="2" fill="#FFFFFF" stroke="#18141E" stroke-width="4.5" />
                <polygon points="32,178 56,268 70,268 50,178" fill="#D79E68" stroke="#18141E" stroke-width="4.5" stroke-linejoin="round" />
                <polygon points="104,178 80,268 94,268 114,178" fill="#BF824C" stroke="#18141E" stroke-width="4.5" stroke-linejoin="round" />
                <rect x="44" y="212" width="58" height="12" fill="#E8B987" stroke="#18141E" stroke-width="4" />
                <polygon points="214,178 190,268 204,268 224,178" fill="#BF824C" stroke="#18141E" stroke-width="4.5" stroke-linejoin="round" />
                <polygon points="282,178 258,268 272,268 292,178" fill="#D79E68" stroke="#18141E" stroke-width="4.5" stroke-linejoin="round" />
                <rect x="206" y="212" width="58" height="12" fill="#E8B987" stroke="#18141E" stroke-width="4" />
                <rect x="16" y="166" width="288" height="14" rx="4" fill="#EFE4C4" stroke="#18141E" stroke-width="4.5" />
                <line x1="216" y1="166" x2="216" y2="180" stroke="#18141E" stroke-width="4" />
              </svg>
            </button>
          </div>

          <!-- LEFT WALL STATION (#about-sc, Z-24): Framed Moon Window (/about) + Light Switch + Floating Cinema Projector (/elevate) -->
          <div id="about-sc" class="canvas-wrapper">
            <button
              type="button"
              class="sr-portrait"
              aria-label="Framed moon portrait, click to read about Naveen Jose and Entertrainer"
              @mouseenter="hoveredId = 'about'; hover()"
              @mouseleave="hoveredId = null"
              @click="go('/about', 26, 26)"
            >
              <svg viewBox="0 0 124 136" class="sr-portrait__svg" aria-hidden="true">
                <circle cx="62" cy="8" r="4" fill="none" stroke="#18141E" stroke-width="3.5" />
                <line x1="62" y1="11" x2="30" y2="32" stroke="#18141E" stroke-width="3.5" stroke-linecap="round" />
                <line x1="62" y1="11" x2="94" y2="32" stroke="#18141E" stroke-width="3.5" stroke-linecap="round" />
                <rect x="22" y="30" width="88" height="96" rx="4" fill="#C48952" stroke="#18141E" stroke-width="4.5" />
                <rect x="14" y="30" width="86" height="96" rx="4" fill="#DFAA74" stroke="#18141E" stroke-width="4.5" />
                <rect x="24" y="40" width="66" height="76" :fill="isNight ? '#21284B' : '#7BC2F0'" stroke="#18141E" stroke-width="3.5" />
                <path d="M84 40 C66 42 54 58 54 78 C54 98 68 112 86 116 L90 116 L90 40 Z" fill="#FDE68A" stroke="#18141E" stroke-width="3.5" />
                <circle cx="71" cy="70" r="6" fill="none" stroke="#18141E" stroke-width="2.6" />
                <circle cx="71" cy="70" r="1.8" fill="#18141E" />
                <path d="M58 84 Q66 86 74 82" fill="none" stroke="#18141E" stroke-width="2.5" stroke-linecap="round" />
              </svg>
            </button>

            <button
              type="button"
              class="sr-switch"
              :aria-pressed="isNight"
              aria-label="Wall light switch, click to toggle Day and Night room mode"
              @mouseenter="hoveredId = 'theme'; hover()"
              @mouseleave="hoveredId = null"
              @click="toggleNight"
            >
              <svg viewBox="0 0 38 52" width="26" height="36" aria-hidden="true">
                <rect x="3" y="3" width="32" height="46" rx="6" fill="#FFFFFF" stroke="#18141E" stroke-width="4" />
                <rect x="11" y="13" width="16" height="26" rx="3" :fill="isNight ? '#2A2730' : '#FFD43B'" stroke="#18141E" stroke-width="3" />
                <line x1="11" :y1="isNight ? 21 : 31" x2="27" :y2="isNight ? 21 : 31" stroke="#18141E" stroke-width="3" />
              </svg>
            </button>

            <!-- Floating 3D Cinema Reel Object -> /elevate -->
            <button
              type="button"
              class="sr-projector"
              aria-label="Floating Mind Glitch projector, click to watch 5 bilingual cognitive shorts"
              @mouseenter="hoveredId = 'films'; hover()"
              @mouseleave="hoveredId = null"
              @click="go('/elevate', 22, 34)"
            >
              <span class="sr-projector__beam" aria-hidden="true" />
              <img src="/art/art-films.png" alt="Mind Glitch retro film projector" width="160" height="160" />
              <span class="sr-obj-tag">FILMS</span>
            </button>
          </div>

          <!-- RIGHT LOWER STATION (#music, Z+34): Mint Guitar (Sound) + Dresser & Cognitive Daisy + Floating Brain Object (/engage) -->
          <div id="music" class="canvas-wrapper">
            <div class="sr-ground-shadow sr-ground-shadow--music" aria-hidden="true" />
            <button
              type="button"
              class="sr-guitar"
              :class="{ 'is-twanging': guitarTwang }"
              aria-label="Electric guitar on wall hook, click to strum audio"
              @mouseenter="hoveredId = 'sound'; hover()"
              @mouseleave="hoveredId = null"
              @click="strumGuitar"
              @animationend="guitarTwang = false"
            >
              <svg viewBox="0 0 110 210" aria-hidden="true">
                <rect x="46" y="42" width="28" height="16" rx="3" fill="#46434E" stroke="#18141E" stroke-width="4" />
                <rect x="48" y="20" width="12" height="98" fill="#E3B382" stroke="#18141E" stroke-width="4" />
                <path d="M44 10 C42 2 62 2 62 14 L58 26 L46 26 Z" fill="#FFF3D6" stroke="#18141E" stroke-width="4" />
                <path d="M38 112 C28 112 22 126 30 142 C20 156 18 186 38 194 C58 202 82 192 84 170 C86 154 74 146 76 134 C82 124 72 108 62 114 L58 122 L48 122 Z" fill="#32DAC8" stroke="#18141E" stroke-width="4.5" stroke-linejoin="round" />
                <path d="M44 128 C34 134 32 162 48 172 C62 178 68 164 60 152 L58 128 Z" fill="#FFFDFC" stroke="#18141E" stroke-width="3.5" />
                <rect x="44" y="138" width="16" height="5" rx="2" fill="#18141E" />
                <rect x="44" y="152" width="16" height="5" rx="2" fill="#18141E" />
                <line x1="52" y1="24" x2="52" y2="168" stroke="#18141E" stroke-width="1.5" opacity="0.55" />
                <line x1="56" y1="24" x2="56" y2="168" stroke="#18141E" stroke-width="1.5" opacity="0.55" />
              </svg>
            </button>

            <div v-if="soundOn" class="sr-notes" aria-hidden="true">
              <svg class="sn sn-1" viewBox="0 0 24 24" width="18" height="18"><path d="M9 18V5l10-2v13" fill="none" stroke="currentColor" stroke-width="2.4" /><circle cx="6.5" cy="18" r="2.8" fill="currentColor" /><circle cx="16.5" cy="16" r="2.8" fill="currentColor" /></svg>
              <svg class="sn sn-2" viewBox="0 0 24 24" width="16" height="16"><path d="M12 18V5l6 2" fill="none" stroke="currentColor" stroke-width="2.4" /><circle cx="9.5" cy="18" r="2.8" fill="currentColor" /></svg>
            </div>

            <div class="sr-dresser-wrap">
              <button
                type="button"
                class="sr-speaker-hit"
                aria-label="Smart speaker, click to toggle playful Web Audio sound"
                @mouseenter="hoveredId = 'sound'; hover()"
                @mouseleave="hoveredId = null"
                @click="toggleSound"
              />
              <button
                type="button"
                class="sr-dresser-btn"
                aria-label="Cognitive Labs console chest and optical flower, click to play 4 brain games"
                @mouseenter="hoveredId = 'labs'; hover()"
                @mouseleave="hoveredId = null"
                @click="go('/engage', 76, 72)"
              >
                <svg viewBox="0 0 180 196" class="sr-dresser-svg" aria-hidden="true">
                  <path d="M122 86 L152 86 L146 118 L128 118 Z" fill="#EF8D85" stroke="#18141E" stroke-width="4" stroke-linejoin="round" />
                  <line x1="137" y1="62" x2="137" y2="86" stroke="#4D8A6B" stroke-width="4" stroke-linecap="round" />
                  <ellipse cx="127" cy="76" rx="8" ry="4.5" transform="rotate(-24 127 76)" fill="#5AA87E" stroke="#18141E" stroke-width="3" />
                  <circle cx="137" cy="36" r="8" fill="#FFFFFF" stroke="#18141E" stroke-width="3.5" />
                  <circle cx="151" cy="43" r="8" fill="#FFFFFF" stroke="#18141E" stroke-width="3.5" />
                  <circle cx="153" cy="58" r="8" fill="#FFFFFF" stroke="#18141E" stroke-width="3.5" />
                  <circle cx="137" cy="64" r="8" fill="#FFFFFF" stroke="#18141E" stroke-width="3.5" />
                  <circle cx="121" cy="58" r="8" fill="#FFFFFF" stroke="#18141E" stroke-width="3.5" />
                  <circle cx="123" cy="43" r="8" fill="#FFFFFF" stroke="#18141E" stroke-width="3.5" />
                  <circle cx="137" cy="50" r="11" fill="#FFD43B" stroke="#18141E" stroke-width="3.5" />
                  <circle cx="133.5" cy="48.5" r="1.5" fill="#18141E" />
                  <circle cx="140.5" cy="48.5" r="1.5" fill="#18141E" />
                  <path d="M133.5 53 Q137 56 140.5 53" fill="none" stroke="#18141E" stroke-width="2" stroke-linecap="round" />
                  <rect x="34" y="64" width="46" height="54" rx="10" fill="#DBE4E0" stroke="#18141E" stroke-width="4" />
                  <circle cx="57" cy="104" r="4" :fill="soundOn ? '#32DAC8' : '#A098A6'" stroke="#18141E" stroke-width="2.2" />
                  <rect x="86" y="118" width="84" height="76" rx="4" fill="#EFE4C4" stroke="#18141E" stroke-width="4.5" />
                  <rect x="16" y="118" width="114" height="76" rx="4" fill="#F2E8C8" stroke="#18141E" stroke-width="4.5" />
                  <rect x="28" y="128" width="90" height="16" rx="3" fill="#DB9F67" stroke="#18141E" stroke-width="3.5" />
                  <rect x="28" y="148" width="90" height="16" rx="3" fill="#DB9F67" stroke="#18141E" stroke-width="3.5" />
                  <rect x="28" y="168" width="90" height="16" rx="3" fill="#DB9F67" stroke="#18141E" stroke-width="3.5" />
                  <line x1="65" y1="136" x2="81" y2="136" stroke="#18141E" stroke-width="3" stroke-linecap="round" />
                  <line x1="65" y1="156" x2="81" y2="156" stroke="#18141E" stroke-width="3" stroke-linecap="round" />
                  <line x1="65" y1="176" x2="81" y2="176" stroke="#18141E" stroke-width="3" stroke-linecap="round" />
                </svg>
              </button>
            </div>
          </div>

          <!-- RIGHT UPPER STATION (#social-resume, Z-12): Wall Shelf + 3D Action Cubes + AI SKILLS Signboard -->
          <div id="social-resume" class="canvas-wrapper">
            <div class="sr-shelf-unit">
              <div class="sr-shelf-row">
                <a
                  href="https://linkedin.com/in/entertrainer"
                  target="_blank"
                  rel="noopener noreferrer"
                  class="sr-cube sr-cube--sky"
                  title="LinkedIn"
                  @mouseenter="hoveredId = 'about'; hover()"
                  @mouseleave="hoveredId = null"
                >
                  <span>in</span>
                </a>
                <NuxtLink
                  to="/elevate"
                  class="sr-cube sr-cube--rose"
                  title="Mind Glitch Films"
                  @mouseenter="hoveredId = 'films'; hover()"
                  @mouseleave="hoveredId = null"
                  @click="pop()"
                >
                  <span>&#9654;</span>
                </NuxtLink>
                <NuxtLink
                  to="/engage"
                  class="sr-cube sr-cube--ink"
                  title="Cognitive Labs"
                  @mouseenter="hoveredId = 'labs'; hover()"
                  @mouseleave="hoveredId = null"
                  @click="pop()"
                >
                  <span>&#9673;</span>
                </NuxtLink>
              </div>
              <svg viewBox="0 0 220 42" class="sr-shelf-svg" aria-hidden="true">
                <polygon points="36,14 48,40 58,40 48,14" fill="#B57B48" stroke="#18141E" stroke-width="4" stroke-linejoin="round" />
                <polygon points="184,14 172,40 162,40 172,14" fill="#B57B48" stroke="#18141E" stroke-width="4" stroke-linejoin="round" />
                <rect x="6" y="4" width="208" height="12" rx="3" fill="#D79E68" stroke="#18141E" stroke-width="4.5" />
              </svg>
            </div>

            <button
              type="button"
              class="sr-sign-btn"
              aria-label="Hanging AI Skills signboard, click to browse portable AI playbooks"
              @mouseenter="hoveredId = 'skills'; hover()"
              @mouseleave="hoveredId = null"
              @click="go('/empower#portable-skills', 78, 48)"
            >
              <svg viewBox="0 0 140 84" class="sr-sign-svg" aria-hidden="true">
                <circle cx="70" cy="7" r="4" fill="none" stroke="#18141E" stroke-width="3.5" />
                <line x1="70" y1="10" x2="36" y2="28" stroke="#18141E" stroke-width="3.5" stroke-linecap="round" />
                <line x1="70" y1="10" x2="104" y2="28" stroke="#18141E" stroke-width="3.5" stroke-linecap="round" />
                <rect x="12" y="26" width="116" height="50" rx="5" fill="#DFAA74" stroke="#18141E" stroke-width="4.5" />
                <rect x="20" y="34" width="100" height="34" rx="2" fill="#16141C" />
                <text x="70" y="57" text-anchor="middle" fill="#FFFFFF" font-family="Anton, Archivo, sans-serif" font-size="19" letter-spacing="1.5">AI SKILLS</text>
              </svg>
            </button>
          </div>
        </div>

        <div class="sr-night-pool" aria-hidden="true" />
      </section>
    </div>

    <!-- MOBILE 2.5D OBJECT RING (interactive visual totems on small screens, zero normal UI lists!) -->
    <div class="sr-mob-shelf" role="navigation" aria-label="Studio objects">
      <button type="button" class="sr-mob-obj sr-mob-obj--rise" @click="go('/empower#rise-studio', 25, 75)">
        <img src="/art/art-rise.png" alt="Rise Studio" width="60" height="60" />
        <span>RISE</span>
      </button>
      <button type="button" class="sr-mob-obj sr-mob-obj--films" @click="go('/elevate', 45, 75)">
        <img src="/art/art-films.png" alt="Mind Glitch Films" width="60" height="60" />
        <span>FILMS</span>
      </button>
      <button type="button" class="sr-mob-obj sr-mob-obj--labs" @click="go('/engage', 65, 75)">
        <img src="/art/art-labs.png" alt="Brain Labs" width="60" height="60" />
        <span>LABS</span>
      </button>
      <button type="button" class="sr-mob-obj sr-mob-obj--skills" @click="go('/empower#portable-skills', 85, 75)">
        <img src="/art/art-skills.png" alt="AI Skills" width="60" height="60" />
        <span>SKILLS</span>
      </button>
    </div>

    <!-- Whisper-Quiet Cursor Hover Tooltip (Desktop) -->
    <Transition name="tip-fade">
      <div
        v-if="activeTip"
        class="sr-tip"
        :style="{ left: `${cursorPos.x + 18}px`, top: `${cursorPos.y + 16}px` }"
        aria-hidden="true"
      >
        <strong>{{ activeTip.title }}</strong>
        <span>{{ activeTip.sub }}</span>
      </div>
    </Transition>
  </div>
</template>

<style scoped>
.sr {
  position: relative;
  width: 100%;
  height: 100dvh;
  background: #FFDDE6;
  color: #18141E;
  overflow: hidden;
  font-family: var(--font-sc-body);
  transition: background-color 0.65s ease, color 0.65s ease;
}
.sr.is-night {
  background: #1B1726;
  color: #FDF4F5;
}

/* True 3D Viewport & Camera Container */
.sr-3d-viewport {
  position: relative;
  width: 100%;
  height: 100%;
  perspective: 1180px;
  perspective-origin: 50% 56%;
  transform-style: preserve-3d;
}

/* Monumental Back-Wall Title (Z -110px) */
.sr-title-sec {
  position: relative;
  z-index: 2;
  display: grid;
  padding-top: clamp(58px, 11dvh, 116px);
  text-align: center;
  pointer-events: none;
  user-select: none;
  transform-style: preserve-3d;
}
.sr-title {
  font-family: 'Anton', var(--font-wordmark, 'Archivo'), sans-serif;
  font-weight: 400;
  color: #EF99B1;
  font-size: clamp(68px, 11.4vw, 174px);
  line-height: 0.92;
  letter-spacing: -2px;
  text-transform: uppercase;
  transition: color 0.65s ease;
}
.sr.is-night .sr-title {
  color: #2A233D;
}

/* Receding 3D Floor Plane */
.sr-floor-plane {
  position: fixed;
  left: -10vw;
  right: -10vw;
  bottom: -4vh;
  height: 44vh;
  perspective: 760px;
  pointer-events: none;
  z-index: 3;
}
.sr-floor-grid {
  width: 100%;
  height: 100%;
  transform: rotateX(70deg);
  transform-origin: 50% 100%;
  border-top: 3px solid rgba(24, 20, 30, 0.14);
  background:
    linear-gradient(180deg, rgba(255, 255, 255, 0.24) 0%, rgba(239, 153, 177, 0.18) 100%),
    repeating-linear-gradient(90deg, rgba(24, 20, 30, 0.06) 0 1px, transparent 1px 64px),
    repeating-linear-gradient(0deg, rgba(24, 20, 30, 0.06) 0 1px, transparent 1px 52px);
  transition: background 0.65s ease, border-color 0.65s ease;
}
.sr.is-night .sr-floor-grid {
  border-top-color: rgba(255, 212, 59, 0.22);
  background:
    linear-gradient(180deg, rgba(42, 35, 61, 0.42) 0%, rgba(16, 13, 24, 0.72) 100%),
    repeating-linear-gradient(90deg, rgba(255, 255, 255, 0.06) 0 1px, transparent 1px 64px),
    repeating-linear-gradient(0deg, rgba(255, 255, 255, 0.06) 0 1px, transparent 1px 52px);
}

/* Twinkling Stars in Night Mode */
.sr-stars i {
  position: absolute;
  width: 4px;
  height: 4px;
  border-radius: 50%;
  background: #FFF3BA;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.6s ease;
}
.sr.is-night .sr-stars i { opacity: 0.88; animation: sr-twinkle 2.5s ease-in-out infinite alternate; }
.sr.is-night .sr-stars i:nth-child(2n) { animation-delay: 0.9s; }

/* #rive Interactive 2.5D/3D Atelier Stage */
#rive {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  padding-bottom: calc(96px + 3dvh);
  z-index: 10;
  transition: transform 0.34s cubic-bezier(0.22, 1, 0.36, 1);
  pointer-events: none;
  transform-style: preserve-3d;
}
#rive .inner {
  width: 24%;
  max-width: 332px;
  min-width: 224px;
  margin-left: auto;
  margin-right: auto;
  position: relative;
  transform-style: preserve-3d;
}
#rive button,
#rive a {
  pointer-events: auto;
}

/* Soft Ground Shadows for 3D Contact Realism */
.sr-ground-shadow {
  position: absolute;
  bottom: -6px;
  height: 16px;
  border-radius: 50%;
  background: radial-gradient(ellipse at center, rgba(24, 20, 30, 0.28) 0%, transparent 72%);
  pointer-events: none;
  z-index: -1;
}
.sr.is-night .sr-ground-shadow {
  background: radial-gradient(ellipse at center, rgba(0, 0, 0, 0.52) 0%, transparent 72%);
}
.sr-ground-shadow--center { left: 8%; right: 8%; }
.sr-ground-shadow--desk { left: 6%; right: 6%; }
.sr-ground-shadow--music { left: 28%; right: 4%; }

/* Foreground Hero Mascot (Z+64px) */
#character {
  position: relative;
  transform: translateZ(64px);
  transform-style: preserve-3d;
}
.char-btn {
  position: relative;
  width: 100%;
  border: 0;
  padding: 0;
  background: transparent;
  cursor: pointer;
  display: block;
}
.char-btn img {
  width: 100%;
  height: auto;
  display: block;
  pointer-events: none;
  animation: sr-breathe 4.6s ease-in-out infinite;
  filter: drop-shadow(0 16px 24px rgba(24, 20, 30, 0.16));
}
.char-btn.is-bouncing img {
  animation: sr-boop 0.48s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.sr-spark {
  position: absolute;
  left: 50%;
  top: 44%;
  border-radius: 50%;
  border: 2px solid #18141E;
  pointer-events: none;
  animation: sr-pop 0.68s ease-out forwards;
}
.sr-bubble {
  position: absolute;
  top: -54px;
  left: 50%;
  transform: translateX(-50%);
  background: #FFFFFF;
  color: #18141E;
  border: 2.5px solid #18141E;
  box-shadow: 0 5px 0 #18141E;
  border-radius: 999px;
  padding: 9px 16px;
  font-family: 'Nunito', var(--font-sc-body), sans-serif;
  font-weight: 700;
  font-size: 13.5px;
  white-space: nowrap;
  z-index: 40;
  pointer-events: none;
}

/* Shared Side Station Rig */
.canvas-wrapper:not(#character) {
  width: 96%;
  position: absolute;
  bottom: 0;
  transform-style: preserve-3d;
}

/* Left Lower Desk (#desk, Z+28px) */
#desk {
  left: -116%;
  display: grid;
  transform: translateZ(28px);
}
.sr-stickies {
  border: 0;
  padding: 0;
  background: transparent;
  cursor: pointer;
  display: flex;
  gap: 12px;
  align-items: flex-end;
  justify-content: flex-start;
  margin-left: 10%;
  margin-bottom: 10px;
  width: fit-content;
}
.st {
  width: 36px;
  height: 36px;
  border: 3.5px solid #18141E;
  border-radius: 4px;
  display: grid;
  place-items: center;
  font-family: 'Anton', sans-serif;
  font-size: 12px;
  letter-spacing: 0.04em;
  box-shadow: 0 4px 0 rgba(0, 0, 0, 0.16);
  transition: transform 0.35s cubic-bezier(0.34, 2.14, 0.64, 1);
}
.st--y { background: #FFD43B; color: #18141E; transform: rotate(-6deg); }
.st--k { background: #2A2730; color: #FFFFFF; transform: rotate(2deg) translateY(-12px); }
.st--b { background: #1E82C4; color: #FFFFFF; width: 44px; transform: rotate(6deg); }
.sr-stickies:hover .st--y { transform: rotate(-12deg) translateY(-7px); }
.sr-stickies:hover .st--k { transform: rotate(-3deg) translateY(-19px); }
.sr-stickies:hover .st--b { transform: rotate(12deg) translateY(-7px); }

.sr-desk-btn {
  border: 0;
  padding: 0;
  background: transparent;
  cursor: pointer;
  display: block;
  width: 100%;
}
.sr-desk-svg { width: 100%; height: auto; display: block; }
.desk-monitor {
  transform-box: fill-box;
  transform-origin: bottom center;
  transition: transform 0.45s cubic-bezier(0.34, 2.14, 0.64, 1);
}
.sr-desk-btn:hover .desk-monitor {
  transform: translateY(-6px) rotate(-1.5deg);
}

/* Left Wall Frame + Switch + Floating Mind Glitch Projector (#about-sc, Z+8px) */
.canvas-wrapper#about-sc {
  left: -130%;
  top: auto;
  bottom: 106%;
  width: 96%;
  display: flex;
  flex-direction: row-reverse;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  transform: translateZ(8px);
}
.sr-portrait {
  width: 36%;
  border: 0;
  padding: 0;
  background: transparent;
  cursor: pointer;
  transform-origin: top center;
  transition: transform 0.4s cubic-bezier(0.34, 2.14, 0.64, 1);
}
.sr-portrait:hover { transform: rotate(-3deg) scale(1.06); }
.sr-portrait__svg { width: 100%; height: auto; display: block; }
.sr-switch {
  border: 0;
  padding: 6px;
  margin: 18px -6px 0;
  background: transparent;
  cursor: pointer;
  transition: transform 0.2s ease;
}
.sr-switch:hover { transform: scale(1.14); }

/* Floating 2.5D Film Projector Object */
.sr-projector {
  position: relative;
  border: 0;
  padding: 0;
  background: transparent;
  cursor: pointer;
  width: 34%;
  display: grid;
  justify-items: center;
  gap: 2px;
  transform: translateZ(24px);
}
.sr-projector img {
  width: 100%;
  height: auto;
  display: block;
  pointer-events: none;
  animation: sr-float-slow 5.2s ease-in-out infinite;
  filter: drop-shadow(0 12px 16px rgba(24, 20, 30, 0.22));
  transition: transform 0.35s cubic-bezier(0.34, 2.14, 0.64, 1);
}
.sr-projector:hover img {
  transform: scale(1.1) rotate(-4deg);
}
.sr-projector__beam {
  position: absolute;
  left: 62%;
  top: 28%;
  width: 68px;
  height: 52px;
  background: linear-gradient(90deg, rgba(255, 212, 59, 0.46), transparent);
  clip-path: polygon(0 38%, 100% 0, 100% 100%, 0 62%);
  pointer-events: none;
  opacity: 0.72;
}
.sr-obj-tag {
  padding: 2px 8px;
  border-radius: 999px;
  background: #18141E;
  color: #FFD43B;
  font-family: 'Anton', sans-serif;
  font-size: 10px;
  letter-spacing: 0.08em;
  box-shadow: 0 3px 0 rgba(0, 0, 0, 0.16);
}

/* Right Lower Music + Cognitive Labs Console (#music, Z+34px) */
.canvas-wrapper#music {
  left: unset;
  right: -116%;
  width: 102%;
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  transform: translateZ(34px);
}
.sr-guitar {
  border: 0;
  padding: 0;
  background: transparent;
  width: 32%;
  margin-bottom: 18%;
  cursor: pointer;
  transform-origin: 50% 18%;
  transition: transform 0.35s cubic-bezier(0.34, 2.14, 0.64, 1);
}
.sr-guitar svg { width: 100%; height: auto; display: block; }
.sr-guitar:hover { transform: rotate(-5deg) scale(1.05); }
.sr-guitar.is-twanging { animation: sr-twang 0.52s ease; }

.sr-notes {
  position: absolute;
  left: 36%;
  bottom: 58%;
  display: flex;
  gap: 8px;
  color: #18141E;
  pointer-events: none;
}
.sr.is-night .sr-notes { color: #FDF4F5; }
.sn { animation: sr-note-float 1.8s ease-in-out infinite alternate; }
.sn-2 { animation-delay: 0.7s; }

.sr-dresser-wrap {
  position: relative;
  width: 66%;
}
.sr-speaker-hit {
  position: absolute;
  left: 14%;
  top: 30%;
  width: 30%;
  height: 30%;
  border: 0;
  background: transparent;
  cursor: pointer;
  z-index: 4;
}
.sr-dresser-btn {
  border: 0;
  padding: 0;
  background: transparent;
  width: 100%;
  cursor: pointer;
  display: block;
  transition: transform 0.35s cubic-bezier(0.34, 2.14, 0.64, 1);
}
.sr-dresser-btn:hover { transform: translateY(-5px); }
.sr-dresser-svg { width: 100%; height: auto; display: block; }

/* Right Upper Shelf + AI SKILLS Signboard (#social-resume, Z+8px) */
.canvas-wrapper#social-resume {
  top: auto;
  left: unset;
  right: -124%;
  bottom: 86%;
  width: 72%;
  display: grid;
  justify-items: center;
  gap: 6px;
  transform: translateZ(8px);
}
.sr-shelf-unit { width: 100%; display: grid; justify-items: center; }
.sr-shelf-row {
  display: flex;
  justify-content: space-between;
  width: 78%;
  margin-bottom: -4px;
  position: relative;
  z-index: 2;
}
.sr-cube {
  width: 38px;
  height: 38px;
  border: 3.5px solid #18141E;
  border-radius: 6px;
  display: grid;
  place-items: center;
  font-family: 'Anton', sans-serif;
  font-size: 16px;
  text-decoration: none;
  box-shadow: 3px 4px 0 rgba(0, 0, 0, 0.18);
  transition: transform 0.3s cubic-bezier(0.34, 2.14, 0.64, 1);
}
.sr-cube:hover { transform: translateY(-8px) scale(1.08); }
.sr-cube--sky { background: #1DA1F2; color: #FFFFFF; }
.sr-cube--rose { background: #E62D27; color: #FFFFFF; font-size: 13px; }
.sr-cube--ink { background: #2A2730; color: #FFFFFF; }

.sr-shelf-svg { width: 100%; height: auto; display: block; }
.sr-sign-btn {
  border: 0;
  padding: 0;
  background: transparent;
  width: 64%;
  margin-top: 2px;
  cursor: pointer;
  transform-origin: top center;
  transition: transform 0.45s cubic-bezier(0.34, 2.14, 0.64, 1);
}
.sr-sign-btn:hover { transform: rotate(-4deg) scale(1.06); }
.sr-sign-svg { width: 100%; height: auto; display: block; }

.sr-night-pool {
  position: fixed;
  inset: 0;
  pointer-events: none;
  opacity: 0;
  transition: opacity 0.65s ease;
  background: radial-gradient(circle at 24% 70%, rgba(255, 224, 150, 0.06) 0%, transparent 25%),
              radial-gradient(circle at 50% 68%, rgba(255, 214, 140, 0.05) 0%, transparent 25%),
              radial-gradient(circle at 50% 50%, transparent 44%, rgba(10, 8, 20, 0.45) 100%);
}
.sr.is-night .sr-night-pool { opacity: 1; }

/* Desktop hides mobile object shelf; Mobile displays 2.5D object totems */
.sr-mob-shelf { display: none; }

/* Cursor Hover Tooltip */
.sr-tip {
  position: fixed;
  z-index: 600;
  pointer-events: none;
  padding: 7px 12px;
  border-radius: 10px;
  background: #18141E;
  color: #FFFFFF;
  display: grid;
  gap: 1px;
  box-shadow: 0 10px 24px rgba(0, 0, 0, 0.25);
}
.sr-tip strong { font-family: 'Nunito', sans-serif; font-weight: 800; font-size: 13px; line-height: 1.1; }
.sr-tip span { font-family: var(--font-sc-mono); font-size: 9.5px; opacity: 0.78; }

@media (max-width: 1023px) {
  .sr-title { font-size: clamp(60px, 16vw, 136px); }
}

@media (max-width: 767px) {
  .canvas-wrapper:not(#character),
  .sr-tip {
    display: none !important;
  }
  .sr-title-sec { padding-top: 66px; }
  .sr-title { font-size: clamp(54px, 17vw, 82px); letter-spacing: 0; }
  #rive { padding-bottom: 196px; }
  #rive .inner { width: 56%; max-width: 224px; min-width: 186px; }
  .sr-mob-shelf {
    position: fixed;
    left: 14px;
    right: 14px;
    bottom: 92px;
    z-index: 25;
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 8px;
    perspective: 700px;
  }
  .sr-mob-obj {
    border: 2.5px solid #18141E;
    border-radius: 14px;
    background: #FFFDFC;
    color: #18141E;
    padding: 7px 4px 6px;
    display: grid;
    justify-items: center;
    gap: 3px;
    cursor: pointer;
    box-shadow: 0 5px 0 #18141E;
    transform: rotateX(8deg);
    transition: transform 0.2s cubic-bezier(0.34, 2.14, 0.64, 1);
  }
  .sr.is-night .sr-mob-obj {
    background: #2A233D;
    color: #FDF4F5;
    border-color: rgba(255, 255, 255, 0.24);
    box-shadow: 0 5px 0 #09070E;
  }
  .sr-mob-obj:active { transform: rotateX(0deg) translateY(3px); }
  .sr-mob-obj img {
    width: 44px;
    height: 44px;
    object-fit: contain;
    pointer-events: none;
    animation: sr-float-slow 4.6s ease-in-out infinite;
  }
  .sr-mob-obj span {
    font-family: 'Anton', sans-serif;
    font-size: 11px;
    letter-spacing: 0.06em;
  }
}

.note-pop-enter-active, .note-pop-leave-active { transition: opacity 0.22s ease, transform 0.24s ease; }
.note-pop-enter-from, .note-pop-leave-to { opacity: 0; transform: translate(-50%, 6px) scale(0.94); }
.tip-fade-enter-active, .tip-fade-leave-active { transition: opacity 0.14s ease; }
.tip-fade-enter-from, .tip-fade-leave-to { opacity: 0; }

@keyframes sr-breathe { 0%, 100% { translate: 0 0; } 50% { translate: 0 -6px; } }
@keyframes sr-float-slow { 0%, 100% { translate: 0 0; } 50% { translate: 0 -7px; } }
@keyframes sr-boop { 0% { scale: 1 1; } 30% { scale: 1.09 0.91; } 65% { scale: 0.96 1.04; } 100% { scale: 1 1; } }
@keyframes sr-pop { 0% { transform: translate(-50%, -50%) scale(0.35); opacity: 1; } 100% { transform: translate(calc(-50% + var(--tx)), calc(-50% + var(--ty))) scale(1); opacity: 0; } }
@keyframes sr-twang { 0%, 100% { rotate: 0deg; } 25% { rotate: -6deg; } 55% { rotate: 4deg; } 80% { rotate: -2deg; } }
@keyframes sr-twinkle { from { opacity: 0.35; } to { opacity: 1; } }
@keyframes sr-note-float { from { transform: translateY(3px); opacity: 0.55; } to { transform: translateY(-6px); opacity: 1; } }

@media (prefers-reduced-motion: reduce) {
  .char-btn img, .sr-projector img, .sr-mob-obj img, .sn { animation: none !important; }
  #rive { transition: none; }
}
html[data-reduce-motion="on"] .char-btn img,
html[data-reduce-motion="on"] .sr-projector img,
html[data-reduce-motion="on"] .sr-mob-obj img,
html[data-reduce-motion="on"] .sn { animation: none !important; }
</style>
