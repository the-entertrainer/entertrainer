<script setup lang="ts">
import { MIND_GLITCH_VIDEOS } from '~/content/elevate-videos'
import { LLM_SKILLS } from '~/content/skills'

type Mood = 'day' | 'sunset' | 'night'
type StationId = 'films' | 'rise' | 'labs' | 'skills' | 'about'

const { hover, pop, boop, soundOn, toggleSound } = usePlayfulSfx()

const mood = ref<Mood>('day')
const lampOn = ref(true)
const menuOpen = ref(false)
const aboutOpen = ref(false)
const hoveredId = ref<StationId | 'lamp' | 'window' | 'mascot' | null>(null)
const zooming = ref<{ active: boolean; x: number; y: number }>({ active: false, x: 50, y: 50 })

// Clock hands (seeded neutral for SSR, synced on client mount)
const clock = reactive({ hour: 300, minute: 60, second: 0 })
let clockTimer: ReturnType<typeof setInterval> | undefined

function syncClock() {
  const now = new Date()
  const s = now.getSeconds()
  const m = now.getMinutes()
  const h = now.getHours() % 12
  clock.second = s * 6
  clock.minute = m * 6 + s * 0.1
  clock.hour = h * 30 + m * 0.5
}

// Mascot interaction
const MASCOT_NOTES = [
  'Tap the window to drift into night.',
  'The 16mm projector plays Mind Glitch.',
  'Open the vellum sheets for Rise Studio.',
  'Spacing beats cramming every time.',
  'Entertrainer is not a typo.',
  'Check the right shelf for 4 lab games.'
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

  const palette = ['#F67499', '#9DC4DA', '#84A99C', '#E9B949', '#FFD43B']
  sparkles.value = Array.from({ length: 10 }, (_, i) => {
    const a = (Math.PI * 2 * i) / 10 + Math.random() * 0.4
    const d = 56 + Math.random() * 56
    return {
      id: ++sparkSeq,
      x: Math.cos(a) * d,
      y: Math.sin(a) * d - 16,
      c: palette[i % palette.length]!,
      s: 6 + Math.random() * 6
    }
  })
  setTimeout(() => { sparkles.value = [] }, 760)
  clearTimeout(noteTimer)
  noteTimer = setTimeout(() => { showMascotNote.value = false }, 3800)
}

function cycleMood() {
  pop()
  const order: Mood[] = ['day', 'sunset', 'night']
  mood.value = order[(order.indexOf(mood.value) + 1) % order.length]!
  if (mood.value === 'night') lampOn.value = true
}

function toggleLamp() {
  pop()
  lampOn.value = !lampOn.value
}

// Smooth pointer parallax + cursor tooltip
const roomEl = ref<HTMLElement | null>(null)
const targetPx = reactive({ x: 0, y: 0 })
const smoothPx = reactive({ x: 0, y: 0 })
const cursorPos = reactive({ x: 0, y: 0 })
let rafId: number | undefined

const STATIONS = [
  {
    id: 'films' as StationId,
    label: 'Mind Glitch',
    meta: `${MIND_GLITCH_VIDEOS.length} bilingual films`,
    to: '/elevate',
    fx: 19,
    fy: 66,
    art: '/art/art-films.jpg',
    alt: 'Vintage 16mm film projector casting flickering rose light onto a sketchbook'
  },
  {
    id: 'rise' as StationId,
    label: 'Rise Studio',
    meta: 'Free visual block builder',
    to: '/empower#rise-studio',
    fx: 67,
    fy: 72,
    art: '/art/art-rise.jpg',
    alt: 'Translucent vellum layout sheets, ruler, pencil, and golden snake'
  },
  {
    id: 'labs' as StationId,
    label: 'Cognitive Labs',
    meta: '4 playable experiments',
    to: '/engage',
    fx: 82,
    fy: 46,
    art: '/art/art-labs.jpg',
    alt: 'Pastel wooden stacking blocks, optical disc, magnifying glass, and blank tiles'
  },
  {
    id: 'skills' as StationId,
    label: 'AI Skills',
    meta: `${LLM_SKILLS.length} portable playbooks`,
    to: '/empower#portable-skills',
    fx: 83,
    fy: 21,
    art: '/art/art-skills.jpg',
    alt: 'Friendly pastel robot presenting portable AI skill scrolls'
  },
  {
    id: 'about' as StationId,
    label: 'About',
    meta: 'Naveen Jose',
    to: '',
    fx: 42,
    fy: 27,
    art: '',
    alt: 'Framed note reading Entertrainer is not a typo'
  }
]

const hoveredMeta = computed(() => {
  if (!hoveredId.value) return null
  if (hoveredId.value === 'lamp') return { title: 'Desk Lamp', sub: lampOn.value ? 'Click to switch off' : 'Click to switch on' }
  if (hoveredId.value === 'window') return { title: `Sky · ${mood.value}`, sub: 'Click to shift light' }
  if (hoveredId.value === 'mascot') return { title: 'Entertrainer', sub: 'Click for a studio note' }
  const s = STATIONS.find((x) => x.id === hoveredId.value)
  return s ? { title: s.label, sub: s.meta } : null
})

function openStation(id: StationId) {
  pop()
  if (id === 'about') {
    aboutOpen.value = true
    return
  }
  const s = STATIONS.find((x) => x.id === id)
  if (!s) return
  zooming.value = { active: true, x: s.fx, y: s.fy }
  setTimeout(() => {
    void navigateTo(s.to)
    setTimeout(() => { zooming.value = { active: false, x: 50, y: 50 } }, 450)
  }, 300)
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

// Dust motes canvas
const dustCanvas = ref<HTMLCanvasElement | null>(null)
interface Mote { x: number; y: number; r: number; vx: number; vy: number; phase: number; alpha: number }
let motes: Mote[] = []

function isReducedMotion() {
  if (!import.meta.client) return false
  return window.matchMedia('(prefers-reduced-motion: reduce)').matches
    || document.documentElement.getAttribute('data-reduce-motion') === 'on'
}

function initDust(w: number, h: number) {
  const count = w < 720 ? 20 : 44
  motes = Array.from({ length: count }, () => ({
    x: Math.random() * w,
    y: Math.random() * h,
    r: 1.2 + Math.random() * 2.4,
    vx: 0.08 + Math.random() * 0.2,
    vy: -0.06 - Math.random() * 0.14,
    phase: Math.random() * Math.PI * 2,
    alpha: 0.28 + Math.random() * 0.55
  }))
}

function resizeCanvas() {
  const c = dustCanvas.value
  if (!c) return
  const dpr = Math.min(window.devicePixelRatio || 1, 2)
  const w = c.clientWidth
  const h = c.clientHeight
  c.width = Math.max(1, Math.floor(w * dpr))
  c.height = Math.max(1, Math.floor(h * dpr))
  const ctx = c.getContext('2d')
  ctx?.setTransform(dpr, 0, 0, dpr, 0, 0)
  initDust(w, h)
}

function tick(t: number) {
  smoothPx.x += (targetPx.x - smoothPx.x) * 0.07
  smoothPx.y += (targetPx.y - smoothPx.y) * 0.07

  const c = dustCanvas.value
  if (c && !isReducedMotion()) {
    const ctx = c.getContext('2d')
    const w = c.clientWidth
    const h = c.clientHeight
    if (ctx && w > 0 && h > 0) {
      ctx.clearRect(0, 0, w, h)
      const isNight = mood.value === 'night'
      const isSunset = mood.value === 'sunset'
      const rgb = isNight ? '255, 224, 150' : isSunset ? '255, 212, 160' : '255, 240, 200'
      for (const m of motes) {
        m.x += m.vx + Math.sin(t * 0.00055 + m.phase) * 0.14
        m.y += m.vy + Math.cos(t * 0.00045 + m.phase) * 0.06
        if (m.x > w + 10) m.x = -10
        if (m.y < -10) m.y = h + 10
        const pulse = 0.65 + 0.35 * Math.sin(t * 0.0018 + m.phase * 2)
        const a = m.alpha * pulse * (isNight ? 0.95 : 0.72)
        ctx.beginPath()
        ctx.fillStyle = `rgba(${rgb}, ${a.toFixed(3)})`
        ctx.arc(m.x, m.y, m.r, 0, Math.PI * 2)
        ctx.fill()
      }
    }
  }
  rafId = requestAnimationFrame(tick)
}

onMounted(() => {
  syncClock()
  clockTimer = setInterval(syncClock, 1000)
  resizeCanvas()
  window.addEventListener('resize', resizeCanvas)
  if (!isReducedMotion()) rafId = requestAnimationFrame(tick)
})

onBeforeUnmount(() => {
  clearInterval(clockTimer)
  clearTimeout(noteTimer)
  if (rafId) cancelAnimationFrame(rafId)
  window.removeEventListener('resize', resizeCanvas)
})

function onKey(e: KeyboardEvent) {
  if (e.key === 'Escape') {
    aboutOpen.value = false
    menuOpen.value = false
  }
}
onMounted(() => window.addEventListener('keydown', onKey))
onBeforeUnmount(() => window.removeEventListener('keydown', onKey))

const SKILLS_LIST = ['Articulate Rise 360', 'Cognitive Psychology', 'Visual Learning Systems', 'Bilingual Storytelling', 'AI Workflows', 'UX & Accessibility']
</script>

<template>
  <div
    ref="roomEl"
    class="sr-root"
    :class="[`mood-${mood}`, { 'lamp-on': lampOn, 'is-zooming': zooming.active }]"
    @pointermove="onPointerMove"
    @pointerleave="onPointerLeave"
  >
    <!-- Whisper-Quiet Floating HUD (Top Corners) -->
    <header class="sr-hud-top">
      <button type="button" class="sr-brand-pill" aria-label="Entertrainer studio room" @click="boopMascot">
        <EdWordmark variant="full" :size="22" />
        <span class="sr-brand-sub">Naveen Jose</span>
      </button>

      <div class="sr-controls">
        <button
          type="button"
          class="sr-pill"
          :aria-label="`Change room lighting (currently ${mood})`"
          @mouseenter="hover()"
          @click="cycleMood"
        >
          <!-- Sun / Sunset / Moon geometric SVG icons -->
          <svg v-if="mood === 'day'" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">
            <circle cx="12" cy="12" r="4.2" /><path d="M12 2.5v2.2M12 19.3v2.2M4.9 4.9l1.6 1.6M17.5 17.5l1.6 1.6M2.5 12h2.2M19.3 12h2.2M4.9 19.1l1.6-1.6M17.5 6.5l1.6-1.6" />
          </svg>
          <svg v-else-if="mood === 'sunset'" width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true">
            <path d="M17 18a5 5 0 0 0-10 0M12 2v5M4.2 10.2l1.4 1.4M1 18h22M18.4 11.6l1.4-1.4" />
          </svg>
          <svg v-else width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8Z" />
          </svg>
          <span class="sr-pill__lbl">{{ mood === 'day' ? 'Morning' : mood === 'sunset' ? 'Dusk' : 'Night' }}</span>
        </button>

        <button
          type="button"
          class="sr-pill"
          :class="{ 'is-on': soundOn }"
          :aria-pressed="soundOn"
          :aria-label="soundOn ? 'Mute sound' : 'Enable sound'"
          @click="toggleSound"
        >
          <span class="sr-dot" aria-hidden="true" />
          <span class="sr-pill__lbl">{{ soundOn ? 'Sound on' : 'Sound' }}</span>
        </button>

        <button
          type="button"
          class="sr-pill sr-pill--strong"
          aria-label="Open full studio menu"
          @mouseenter="hover()"
          @click="pop(); menuOpen = true"
        >
          Menu
        </button>
      </div>
    </header>

    <!-- DESKTOP: FULL-VIEWPORT LIVING ANIMATED ROOM SCENE -->
    <div
      class="sr-stage"
      :style="{
        transformOrigin: `${zooming.x}% ${zooming.y}%`,
        transform: zooming.active ? 'scale(1.18)' : 'scale(1)'
      }"
    >
      <!-- Back wall + parallax container -->
      <div
        class="sr-layer sr-layer--bg"
        :style="{ transform: `translate3d(${smoothPx.x * -14}px, ${smoothPx.y * -8}px, 0)` }"
      >
        <div class="sr-wall" />
        <div class="sr-wainscot" />
        <div class="sr-floor">
          <div class="sr-planks" />
          <div class="sr-rug" />
        </div>

        <!-- Arched Studio Window (clickable to cycle time of day!) -->
        <button
          type="button"
          class="sr-window"
          aria-label="Studio window, click to cycle Morning, Dusk, and Night lighting"
          @mouseenter="hoveredId = 'window'; hover()"
          @mouseleave="hoveredId = null"
          @click="cycleMood"
        >
          <span class="sr-sky">
            <span class="sr-celestial" />
            <span class="sr-stars" aria-hidden="true">
              <i style="top:16%;left:22%" /><i style="top:28%;left:68%" /><i style="top:12%;left:54%" />
              <i style="top:42%;left:32%" /><i style="top:34%;left:82%" /><i style="top:22%;left:14%" />
            </span>
            <span class="sr-cloud sr-cloud--1" aria-hidden="true" />
            <span class="sr-cloud sr-cloud--2" aria-hidden="true" />
          </span>
          <span class="sr-muntin-v" aria-hidden="true" />
          <span class="sr-muntin-h" aria-hidden="true" />
          <span class="sr-muntin-h sr-muntin-h--2" aria-hidden="true" />
          <span class="sr-sill" aria-hidden="true" />
          <!-- Swaying hanging plant silhouette -->
          <svg class="sr-plant" viewBox="0 0 120 150" aria-hidden="true">
            <path d="M92 0 Q96 40 82 78 Q72 104 64 134" stroke="#5E8577" stroke-width="2.5" fill="none" />
            <ellipse cx="86" cy="24" rx="13" ry="7" transform="rotate(-24 86 24)" fill="#84A99C" />
            <ellipse cx="101" cy="44" rx="12" ry="6.5" transform="rotate(28 101 44)" fill="#6C9586" />
            <ellipse cx="76" cy="60" rx="14" ry="7.5" transform="rotate(-32 76 60)" fill="#84A99C" />
            <ellipse cx="88" cy="84" rx="12" ry="6.5" transform="rotate(22 88 84)" fill="#6C9586" />
            <ellipse cx="64" cy="102" rx="13" ry="7" transform="rotate(-18 64 102)" fill="#84A99C" />
            <ellipse cx="72" cy="126" rx="10" ry="6" transform="rotate(30 72 126)" fill="#5E8577" />
          </svg>
        </button>

        <!-- Real-time Pendulum Wall Clock -->
        <div class="sr-clock" aria-hidden="true">
          <div class="sr-clock__pendulum"><span /></div>
          <div class="sr-clock__face">
            <span class="sr-hand sr-hand--h" :style="{ transform: `rotate(${clock.hour}deg)` }" />
            <span class="sr-hand sr-hand--m" :style="{ transform: `rotate(${clock.minute}deg)` }" />
            <span class="sr-hand sr-hand--s" :style="{ transform: `rotate(${clock.second}deg)` }" />
            <span class="sr-clock__pin" />
          </div>
        </div>

        <!-- Framed Wall Poster (Click opens in-room About Naveen Jose letter) -->
        <button
          type="button"
          class="sr-poster"
          :class="{ 'is-hot': hoveredId === 'about' }"
          aria-label="Framed studio note, click to read about Naveen Jose and Entertrainer"
          @mouseenter="hoveredId = 'about'; hover()"
          @mouseleave="hoveredId = null"
          @click="openStation('about')"
        >
          <span class="sr-poster__mat">
            <span class="sr-poster__kicker">Studio note</span>
            <span class="sr-poster__quote">Entertrainer<br>is not a typo.</span>
            <span class="sr-poster__sig">Naveen Jose &rarr;</span>
          </span>
        </button>

        <!-- Projection Screen Wall Glow (receives flickering beam from 16mm projector) -->
        <div class="sr-proj-screen" :class="{ 'is-hot': hoveredId === 'films' }" aria-hidden="true">
          <div class="sr-proj-screen__frame">
            <span class="sr-proj-screen__tag">MIND GLITCH</span>
            <span class="sr-proj-screen__bar" />
            <span class="sr-proj-screen__sub">EN &middot; हिन्दी</span>
          </div>
        </div>

        <!-- Right Floating Oak Wall Shelves -->
        <div class="sr-shelf sr-shelf--top" aria-hidden="true" />
        <div class="sr-shelf sr-shelf--bot" aria-hidden="true" />

        <!-- Upper Shelf Object: Pastel AI Skills Robot -->
        <button
          type="button"
          class="sr-obj sr-obj--skills"
          :class="{ 'is-hot': hoveredId === 'skills' }"
          aria-label="AI Skills robot, click to browse portable SKILL.MD playbooks"
          @mouseenter="hoveredId = 'skills'; hover()"
          @mouseleave="hoveredId = null"
          @click="openStation('skills')"
        >
          <span class="sr-robot-glow" aria-hidden="true" />
          <img src="/art/art-skills.jpg" alt="Pastel robot holding portable AI skill scrolls" width="380" height="285" />
          <span class="sr-tag">AI Skills</span>
        </button>

        <!-- Lower Shelf Object: Cognitive Labs Blocks & Optical Disc -->
        <button
          type="button"
          class="sr-obj sr-obj--labs"
          :class="{ 'is-hot': hoveredId === 'labs' }"
          aria-label="Cognitive Labs wooden blocks and optical disc, click to play 4 browser games"
          @mouseenter="hoveredId = 'labs'; hover()"
          @mouseleave="hoveredId = null"
          @click="openStation('labs')"
        >
          <img src="/art/art-labs.jpg" alt="Pastel wooden stacking blocks, optical disc, and magnifying glass" width="400" height="300" />
          <span class="sr-tag">Cognitive Labs</span>
        </button>
      </div>

      <!-- Mid-ground Diagonal Sunbeams -->
      <div class="sr-beams" aria-hidden="true" />

      <!-- Mid-Foreground Parallax Layer: Credenza + Projector + Main Oak Desk + Snake + Rise Studio -->
      <div
        class="sr-layer sr-layer--fg"
        :style="{ transform: `translate3d(${smoothPx.x * -28}px, ${smoothPx.y * -14}px, 0)` }"
      >
        <!-- Left Walnut Side Table + 16mm Projector (Mind Glitch) -->
        <div class="sr-credenza" aria-hidden="true" />
        <button
          type="button"
          class="sr-obj sr-obj--films"
          :class="{ 'is-hot': hoveredId === 'films' }"
          aria-label="Vintage 16mm projector, click to watch Mind Glitch bilingual shorts"
          @mouseenter="hoveredId = 'films'; hover()"
          @mouseleave="hoveredId = null"
          @click="openStation('films')"
        >
          <span class="sr-beam-cone" aria-hidden="true" />
          <span class="sr-reel-glint sr-reel-glint--1" aria-hidden="true" />
          <span class="sr-reel-glint sr-reel-glint--2" aria-hidden="true" />
          <img src="/art/art-films.jpg" alt="Vintage 16mm film projector" width="420" height="315" />
          <span class="sr-tag">Mind Glitch</span>
        </button>

        <!-- Main Foreground Oak Desk -->
        <div class="sr-desk" aria-hidden="true">
          <div class="sr-desk__top" />
          <div class="sr-desk__edge" />
          <div class="sr-desk__front">
            <span class="sr-drawer" /><span class="sr-drawer" />
          </div>
        </div>

        <!-- Brass Swing-Arm Desk Lamp (Click toggles desk pool on/off) -->
        <button
          type="button"
          class="sr-lamp"
          :class="{ 'is-on': lampOn, 'is-hot': hoveredId === 'lamp' }"
          :aria-pressed="lampOn"
          :aria-label="lampOn ? 'Turn off desk lamp' : 'Turn on desk lamp'"
          @mouseenter="hoveredId = 'lamp'; hover()"
          @mouseleave="hoveredId = null"
          @click="toggleLamp"
        >
          <svg viewBox="0 0 110 140" aria-hidden="true">
            <ellipse cx="32" cy="130" rx="22" ry="7" fill="#5D4B43" />
            <path d="M32 128 L20 68 L62 34" stroke="#B88E44" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none" />
            <circle cx="20" cy="68" r="5" fill="#8C662A" />
            <path d="M50 38 L78 24 L92 52 L56 62 Z" fill="#C9A052" stroke="#6B4D1C" stroke-width="2" />
            <ellipse cx="74" cy="57" rx="19" ry="6" :fill="lampOn ? '#FFF4C8' : '#75665B'" />
          </svg>
          <span v-if="lampOn" class="sr-lamp__cone" aria-hidden="true" />
        </button>

        <!-- Steaming Ceramic Tea Cup -->
        <div class="sr-tea" aria-hidden="true">
          <svg class="sr-steam" viewBox="0 0 54 64">
            <path class="st st-1" d="M16 56 C10 42 22 30 16 14" />
            <path class="st st-2" d="M28 58 C34 44 22 28 29 10" />
            <path class="st st-3" d="M40 54 C35 42 44 32 39 18" />
          </svg>
          <svg class="sr-cup" viewBox="0 0 64 52">
            <ellipse cx="30" cy="44" rx="24" ry="6" fill="#E8D7D2" stroke="#5A4B47" stroke-width="1.5" />
            <path d="M14 18 H46 V34 C46 42 38 45 30 45 C22 45 14 42 14 34 Z" fill="#FFF9F4" stroke="#5A4B47" stroke-width="1.6" />
            <path d="M46 22 C54 22 54 34 46 34" fill="none" stroke="#5A4B47" stroke-width="1.8" />
            <ellipse cx="30" cy="18" rx="16" ry="4" fill="#9E6E52" />
          </svg>
        </div>

        <!-- Centerpiece Golden Coiled Entertrainer Snake Mascot on Books -->
        <button
          type="button"
          class="sr-obj sr-obj--mascot"
          :class="{ 'is-bouncing': mascotBounce, 'is-hot': hoveredId === 'mascot' }"
          aria-label="Coiled golden Entertrainer snake mascot, tap for a learning note"
          @mouseenter="hoveredId = 'mascot'; hover()"
          @mouseleave="hoveredId = null"
          @click="boopMascot"
          @animationend="mascotBounce = false"
        >
          <img src="/art/hero-mascot.jpg" alt="Golden coiled Entertrainer snake mascot in tiny round glasses on pastel books" width="460" height="460" />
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

        <!-- Desk Right Feature: Rise 360 Translucent Vellum Blueprints -->
        <button
          type="button"
          class="sr-obj sr-obj--rise"
          :class="{ 'is-hot': hoveredId === 'rise' }"
          aria-label="Rise Code Block Studio drafting cards, click to launch free visual builder"
          @mouseenter="hoveredId = 'rise'; hover()"
          @mouseleave="hoveredId = null"
          @click="openStation('rise')"
        >
          <img src="/art/art-rise.jpg" alt="Translucent vellum layout cards, wooden ruler, mechanical pencil, and tiny golden snake" width="460" height="345" />
          <span class="sr-tag">Rise Studio &middot; Free App</span>
        </button>
      </div>

      <!-- Atmospheric Golden Dust Motes Canvas -->
      <canvas ref="dustCanvas" class="sr-dust" aria-hidden="true" />

      <!-- Theatrical Day / Sunset / Night Lighting Overlay with punched lamp holes -->
      <div class="sr-lighting" aria-hidden="true" />
    </div>

    <!-- MOBILE & TABLET: RICH INTERACTIVE DIORAMA SCROLL -->
    <div class="sr-mobile">
      <section class="srm-hero">
        <div class="srm-window" @click="cycleMood">
          <div class="sr-sky">
            <span class="sr-celestial" />
            <span class="sr-cloud sr-cloud--1" aria-hidden="true" />
            <span class="sr-cloud sr-cloud--2" aria-hidden="true" />
          </div>
          <span class="sr-muntin-v" aria-hidden="true" />
          <span class="sr-muntin-h" aria-hidden="true" />
        </div>
        <button
          type="button"
          class="srm-mascot"
          :class="{ 'is-bouncing': mascotBounce }"
          @click="boopMascot"
          @animationend="mascotBounce = false"
        >
          <img src="/art/hero-mascot.jpg" alt="Golden coiled Entertrainer snake mascot in tiny round glasses" width="380" height="380" />
          <Transition name="note-pop">
            <span v-if="showMascotNote" class="sr-bubble" role="status">
              {{ MASCOT_NOTES[Math.max(0, noteIdx)] }}
            </span>
          </Transition>
        </button>
        <p class="srm-intro">
          Instructional designer &amp; learning engineer building interactive tools, bilingual shorts, and cognitive labs.
        </p>
      </section>

      <div class="srm-shelves">
        <button
          v-for="s in STATIONS.filter((x) => x.id !== 'about')"
          :key="s.id"
          type="button"
          class="srm-shelf-item"
          @click="openStation(s.id)"
        >
          <img :src="s.art" :alt="s.alt" width="360" height="270" loading="lazy" />
          <div class="srm-shelf-copy">
            <strong>{{ s.label }}</strong>
            <span>{{ s.meta }} &rarr;</span>
          </div>
          <div class="srm-plank" aria-hidden="true" />
        </button>

        <button type="button" class="srm-note-btn" @click="openStation('about')">
          <em>Entertrainer is not a typo.</em>
          <span>Read about Naveen Jose &rarr;</span>
        </button>
      </div>
    </div>

    <!-- Hover Tooltip (Desktop) -->
    <Transition name="tip-fade">
      <div
        v-if="hoveredMeta"
        class="sr-tooltip"
        :style="{ left: `${cursorPos.x + 16}px`, top: `${cursorPos.y + 14}px` }"
        aria-hidden="true"
      >
        <strong>{{ hoveredMeta.title }}</strong>
        <span>{{ hoveredMeta.sub }}</span>
      </div>
    </Transition>

    <!-- Bottom Quick-Jump Translucent Dock -->
    <nav class="sr-dock" aria-label="Room destinations">
      <button
        v-for="s in STATIONS"
        :key="s.id"
        type="button"
        class="sr-dock__item"
        :class="{ 'is-hot': hoveredId === s.id }"
        @mouseenter="hoveredId = s.id; hover()"
        @mouseleave="hoveredId = null"
        @focus="hoveredId = s.id"
        @blur="hoveredId = null"
        @click="openStation(s.id)"
      >
        {{ s.label }}
      </button>
    </nav>

    <!-- IN-ROOM ABOUT / LETTER MODAL -->
    <Transition name="modal-fade">
      <div v-if="aboutOpen" class="sr-modal-bg" role="dialog" aria-modal="true" aria-label="About Naveen Jose and Entertrainer" @click.self="aboutOpen = false">
        <div class="sr-letter">
          <button type="button" class="sr-letter__close" aria-label="Close studio note" @click="pop(); aboutOpen = false">
            Close
          </button>
          <span class="sr-letter__kicker">From the desk of</span>
          <h2>Naveen Jose</h2>
          <p class="sr-letter__lead"><em>Entertrainer is not a typo.</em></p>
          <p>
            Good training should never feel like clicking Next until a bar hits 100%. I blend cognitive psychology, visual storytelling, and front-end engineering so learners notice, think, and remember.
          </p>
          <div class="sr-letter__tags">
            <span v-for="t in SKILLS_LIST" :key="t">{{ t }}</span>
          </div>
          <div class="sr-letter__links">
            <a href="mailto:mail@entertrainer.in">mail@entertrainer.in</a>
            <a href="https://linkedin.com/in/entertrainer" target="_blank" rel="noopener noreferrer">LinkedIn &rarr;</a>
          </div>
          <span class="sr-letter__sign">~ Curiosity first ~</span>
        </div>
      </div>
    </Transition>

    <ScMenuOverlay :open="menuOpen" @close="menuOpen = false" />
  </div>
</template>

<style scoped>
.sr-root {
  position: relative;
  width: 100%;
  min-height: 100dvh;
  background: #F9E9ED;
  color: #231C22;
  overflow: hidden;
  font-family: var(--font-sc-body);
  --wall-top: #FDF1F3;
  --wall-bot: #F3D9E0;
  --floor-a: #E3C2A6;
  --floor-b: #D2AD90;
  --sky-top: #B8DEF2;
  --sky-bot: #EEF6FA;
  --sun-col: #FFF3BA;
  --beam-col: rgba(255, 245, 214, 0.36);
}
.sr-root.mood-sunset {
  --wall-top: #FCE5DC;
  --wall-bot: #E7BDB8;
  --floor-a: #CE9E88;
  --floor-b: #B78470;
  --sky-top: #E9979F;
  --sky-bot: #FBD3A4;
  --sun-col: #FFD27A;
  --beam-col: rgba(255, 198, 134, 0.32);
}
.sr-root.mood-night {
  --wall-top: #E6D3DE;
  --wall-bot: #CDB4C5;
  --floor-a: #A78A82;
  --floor-b: #8E706A;
  --sky-top: #1E2042;
  --sky-bot: #473966;
  --sun-col: #F7F1D0;
  --beam-col: rgba(186, 200, 255, 0.14);
}

/* ===== FLOATING HUD ===== */
.sr-hud-top {
  position: fixed;
  inset: 0 0 auto 0;
  z-index: 400;
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: calc(14px + var(--safe-top, 0px)) clamp(14px, 3vw, 28px) 0;
  pointer-events: none;
}
.sr-hud-top > * { pointer-events: auto; }

.sr-brand-pill {
  border: 1px solid rgba(35, 28, 34, 0.12);
  background: rgba(253, 244, 245, 0.78);
  backdrop-filter: blur(12px);
  border-radius: 999px;
  padding: 6px 14px 6px 10px;
  display: inline-flex;
  align-items: center;
  gap: 10px;
  cursor: pointer;
  color: #231C22;
}
.sr-brand-sub {
  font-family: var(--font-sc-mono);
  font-size: 10px;
  letter-spacing: 0.05em;
  color: #655A63;
  border-left: 1px solid rgba(35, 28, 34, 0.16);
  padding-left: 10px;
}

.sr-controls { display: flex; align-items: center; gap: 8px; }
.sr-pill {
  border: 1px solid rgba(35, 28, 34, 0.14);
  background: rgba(253, 244, 245, 0.8);
  backdrop-filter: blur(12px);
  border-radius: 999px;
  min-height: 36px;
  padding: 0 13px;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: #231C22;
  font-family: var(--font-sc-body);
  font-size: 12.5px;
  font-weight: 500;
  cursor: pointer;
  transition: background-color 0.2s ease, border-color 0.2s ease, color 0.2s ease;
}
.sr-pill:hover { background: #FFFFFF; border-color: #C23B65; color: #C23B65; }
.sr-pill--strong { background: #231C22; color: #FDF4F5; border-color: #231C22; }
.sr-pill--strong:hover { background: #C23B65; border-color: #C23B65; color: #FDF4F5; }
.sr-dot { width: 6px; height: 6px; border-radius: 50%; background: rgba(35, 28, 34, 0.3); }
.sr-pill.is-on .sr-dot { background: #F67499; box-shadow: 0 0 0 3px rgba(246, 116, 153, 0.25); }

/* ===== DESKTOP ROOM STAGE ===== */
.sr-stage {
  position: relative;
  width: 100vw;
  height: 100dvh;
  overflow: hidden;
  transition: transform 0.38s cubic-bezier(0.22, 1, 0.36, 1);
}
.sr-layer {
  position: absolute;
  inset: -24px;
  will-change: transform;
}

.sr-wall {
  position: absolute;
  inset: 0 0 36% 0;
  background: radial-gradient(circle at 22% 28%, rgba(255, 255, 255, 0.42), transparent 52%),
              linear-gradient(180deg, var(--wall-top) 0%, var(--wall-bot) 100%);
  transition: background 0.8s ease;
}
.sr-wainscot {
  position: absolute;
  left: 0; right: 0; top: 58%; height: 6%;
  background: linear-gradient(180deg, #F6E6E1 0%, #E7CEC8 100%);
  border-top: 2px solid rgba(90, 66, 62, 0.22);
  border-bottom: 3px solid rgba(90, 66, 62, 0.28);
}
.sr-floor {
  position: absolute;
  left: 0; right: 0; top: 64%; bottom: 0;
  background: linear-gradient(180deg, var(--floor-a) 0%, var(--floor-b) 100%);
  transition: background 0.8s ease;
}
.sr-planks {
  position: absolute; inset: 0; opacity: 0.22;
  background-image: repeating-linear-gradient(90deg, transparent 0 110px, rgba(90, 58, 42, 0.45) 110px 112px),
                    repeating-linear-gradient(180deg, transparent 0 54px, rgba(90, 58, 42, 0.3) 54px 55px);
  transform: perspective(500px) rotateX(48deg);
  transform-origin: top center;
}
.sr-rug {
  position: absolute;
  left: 16%; right: 16%; bottom: 4%; height: 42%;
  border-radius: 50%;
  background: radial-gradient(ellipse at center, rgba(246, 178, 198, 0.45) 0%, rgba(250, 224, 232, 0.22) 66%, transparent 72%);
  border: 1.5px dashed rgba(194, 59, 101, 0.16);
}

/* Arched Studio Window */
.sr-window {
  position: absolute;
  left: 5%; top: 7%;
  width: clamp(180px, 21vw, 310px);
  height: clamp(240px, 44vh, 410px);
  padding: 0; border: 7px solid #EBD7CE;
  border-radius: 999px 999px 10px 10px;
  background: transparent;
  box-shadow: inset 0 0 0 2px rgba(90, 66, 62, 0.2), 0 14px 30px -16px rgba(35, 28, 34, 0.24);
  overflow: visible;
  cursor: pointer;
}
.sr-sky {
  position: absolute; inset: 0;
  border-radius: 999px 999px 4px 4px;
  background: linear-gradient(180deg, var(--sky-top) 0%, var(--sky-bot) 100%);
  overflow: hidden;
  display: block;
  transition: background 0.8s ease;
}
.sr-celestial {
  position: absolute;
  top: 16%; right: 20%;
  width: 52px; height: 52px; border-radius: 50%;
  background: var(--sun-col);
  box-shadow: 0 0 34px 10px var(--sun-col);
  transition: all 0.8s ease;
}
.mood-sunset .sr-celestial { top: 44%; right: 32%; }
.mood-night .sr-celestial {
  top: 18%; right: 24%; width: 42px; height: 42px;
  box-shadow: -10px 4px 0 0 #F7F1D0, 0 0 28px rgba(247, 241, 208, 0.45);
  background: transparent;
}
.sr-stars i {
  position: absolute; width: 3px; height: 3px; border-radius: 50%;
  background: #FFF9E6; opacity: 0; transition: opacity 0.6s ease;
}
.mood-night .sr-stars i { opacity: 0.9; animation: sr-twinkle 2.8s ease-in-out infinite alternate; }
.mood-night .sr-stars i:nth-child(2n) { animation-delay: 0.9s; }

.sr-cloud {
  position: absolute; border-radius: 999px; background: rgba(255, 255, 255, 0.78);
  filter: blur(0.4px);
}
.mood-night .sr-cloud { background: rgba(154, 146, 198, 0.28); }
.sr-cloud--1 { width: 88px; height: 24px; top: 34%; left: -20%; animation: sr-drift 28s linear infinite; }
.sr-cloud--2 { width: 64px; height: 18px; top: 56%; left: -10%; animation: sr-drift 36s linear infinite 9s; }
.sr-muntin-v { position: absolute; left: 50%; top: 0; bottom: 0; width: 5px; background: #EBD7CE; transform: translateX(-50%); }
.sr-muntin-h { position: absolute; left: 0; right: 0; top: 44%; height: 5px; background: #EBD7CE; }
.sr-muntin-h--2 { top: 72%; }
.sr-sill {
  position: absolute; left: -14px; right: -14px; bottom: -14px; height: 14px;
  border-radius: 4px; background: linear-gradient(180deg, #F6E6DF 0%, #D9BCB2 100%);
  box-shadow: 0 6px 14px -8px rgba(35, 28, 34, 0.3);
}
.sr-plant {
  position: absolute; right: -26px; top: 6%; width: 96px; height: 120px;
  transform-origin: 76% 0%;
  animation: sr-sway 7s ease-in-out infinite;
  pointer-events: none;
}

/* Pendulum Wall Clock */
.sr-clock {
  position: absolute;
  left: 30.5%; top: 10%;
  width: 68px; height: 68px;
}
.sr-clock__pendulum {
  position: absolute; left: 50%; top: 82%; width: 2px; height: 52px;
  background: #B88E44; transform-origin: top center;
  animation: sr-pendulum 2s ease-in-out infinite;
}
.sr-clock__pendulum span {
  position: absolute; left: -6px; bottom: -6px; width: 14px; height: 14px;
  border-radius: 50%; background: #D7AF63; border: 1.5px solid #6B4D1C;
}
.sr-clock__face {
  position: relative; width: 100%; height: 100%; border-radius: 50%;
  background: #FFF9F5; border: 4px solid #C9A052;
  box-shadow: 0 8px 18px -10px rgba(35, 28, 34, 0.25);
}
.sr-hand {
  position: absolute; left: 50%; bottom: 50%;
  transform-origin: bottom center; border-radius: 99px;
}
.sr-hand--h { width: 3px; height: 18px; margin-left: -1.5px; background: #231C22; }
.sr-hand--m { width: 2px; height: 24px; margin-left: -1px; background: #231C22; }
.sr-hand--s { width: 1.2px; height: 26px; margin-left: -0.6px; background: #C23B65; }
.sr-clock__pin { position: absolute; left: 50%; top: 50%; width: 5px; height: 5px; border-radius: 50%; background: #C23B65; transform: translate(-50%, -50%); }

/* Framed Wall Poster */
.sr-poster {
  position: absolute;
  left: 37%; top: 12%;
  width: clamp(138px, 12.5vw, 196px);
  aspect-ratio: 4 / 5;
  padding: 10px;
  border: 6px solid #D9B79C;
  border-radius: 4px;
  background: #FFF9F5;
  box-shadow: 0 12px 26px -14px rgba(35, 28, 34, 0.24);
  cursor: pointer;
  transition: transform 0.3s var(--sc-ease), box-shadow 0.3s ease;
}
.sr-poster:hover, .sr-poster.is-hot {
  transform: translateY(-5px) rotate(-1deg);
  box-shadow: 0 20px 36px -16px rgba(194, 59, 101, 0.32);
}
.sr-poster__mat {
  width: 100%; height: 100%;
  border: 1px solid rgba(35, 28, 34, 0.14);
  padding: 12px 10px;
  display: flex; flex-direction: column; justify-content: space-between; text-align: center;
  background: linear-gradient(180deg, #FDF4F5 0%, #FBE8EC 100%);
}
.sr-poster__kicker { font-family: var(--font-sc-mono); font-size: 9px; letter-spacing: 0.08em; text-transform: uppercase; color: #C23B65; }
.sr-poster__quote { font-family: var(--font-sc-display); font-style: italic; font-weight: 500; font-size: clamp(14px, 1.3vw, 19px); line-height: 1.22; color: #231C22; }
.sr-poster__sig { font-family: var(--font-sc-body); font-size: 10.5px; color: #655A63; }

/* Wall Projection Screen (receives beam from 16mm projector) */
.sr-proj-screen {
  position: absolute;
  left: 29%; top: 36%;
  width: clamp(136px, 13vw, 200px);
  aspect-ratio: 16 / 10;
  border-radius: 6px;
  background: rgba(255, 248, 242, 0.55);
  border: 1px dashed rgba(194, 59, 101, 0.2);
  display: grid; place-items: center;
  opacity: 0.68;
  transition: opacity 0.3s ease, box-shadow 0.3s ease;
}
.mood-night .sr-proj-screen, .sr-proj-screen.is-hot {
  opacity: 1;
  background: rgba(255, 224, 212, 0.85);
  box-shadow: 0 0 42px 8px rgba(246, 116, 153, 0.36);
}
.sr-proj-screen__frame { display: grid; justify-items: center; gap: 4px; animation: sr-flicker 3.2s steps(6, end) infinite; }
.sr-proj-screen__tag { font-family: var(--font-sc-display); font-weight: 600; font-size: clamp(10px, 1vw, 13px); letter-spacing: 0.14em; color: #C23B65; }
.sr-proj-screen__bar { width: 42px; height: 2px; background: #C23B65; opacity: 0.55; }
.sr-proj-screen__sub { font-family: var(--font-sc-mono); font-size: 9px; color: #655A63; }

/* Floating Oak Shelves */
.sr-shelf {
  position: absolute; right: 4.5%; width: clamp(180px, 22vw, 310px); height: 14px;
  border-radius: 3px;
  background: linear-gradient(180deg, #E2BE9F 0%, #BF9271 100%);
  box-shadow: 0 12px 16px -8px rgba(35, 28, 34, 0.28);
}
.sr-shelf--top { top: 30.5%; }
.sr-shelf--bot { top: 54.5%; }

/* Volumetric Sunbeams */
.sr-beams {
  position: absolute; inset: 0; pointer-events: none;
  background: linear-gradient(116deg,
    transparent 6%,
    var(--beam-col) 15%,
    transparent 26%,
    var(--beam-col) 30%,
    transparent 45%);
  transition: background 0.8s ease;
}

/* Credenza & Oak Desk */
.sr-credenza {
  position: absolute; left: 2%; bottom: 4%;
  width: clamp(200px, 23vw, 320px); height: 28%;
  border-radius: 6px 6px 0 0;
  background: linear-gradient(180deg, #C8A182 0%, #A87E62 18%, #986F54 100%);
  box-shadow: 0 -4px 0 rgba(255, 240, 224, 0.35), 14px 10px 28px -12px rgba(35, 28, 34, 0.3);
}
.sr-desk {
  position: absolute; left: 24%; right: 5%; bottom: -4%; height: 26%;
  pointer-events: none;
}
.sr-desk__top {
  position: absolute; inset: 0 0 68% 0;
  border-radius: 10px 10px 0 0;
  background: linear-gradient(180deg, #EDD0B5 0%, #E0BC9B 100%);
  box-shadow: 0 -3px 16px rgba(35, 28, 34, 0.08);
}
.sr-desk__edge {
  position: absolute; left: 0; right: 0; top: 32%; height: 14px;
  background: linear-gradient(180deg, #CFA27F 0%, #B48664 100%);
}
.sr-desk__front {
  position: absolute; left: 3%; right: 3%; top: calc(32% + 14px); bottom: 0;
  background: #A87C5C;
  display: grid; grid-template-columns: repeat(2, 1fr); gap: 18px; padding: 14px 24px;
}
.sr-drawer {
  border-radius: 4px;
  background: rgba(255, 235, 218, 0.14);
  border: 1px solid rgba(58, 38, 28, 0.25);
  position: relative;
}
.sr-drawer::after {
  content: ''; position: absolute; left: 50%; top: 44%;
  width: 34px; height: 5px; border-radius: 99px;
  background: #D7AF63; transform: translateX(-50%);
}

/* Interactive Painted Room Objects */
.sr-obj {
  position: absolute;
  border: 0; padding: 0; background: transparent; cursor: pointer;
  display: grid; place-items: center;
  transition: transform 0.34s var(--sc-ease), filter 0.28s ease;
  -webkit-tap-highlight-color: transparent;
}
.sr-obj img {
  width: 100%; height: 100%; object-fit: contain;
  mix-blend-mode: multiply; display: block; pointer-events: none; user-select: none;
}
.sr-obj:hover, .sr-obj.is-hot {
  transform: translateY(-7px) scale(1.045);
  filter: drop-shadow(0 14px 22px rgba(194, 59, 101, 0.25));
}
.sr-tag {
  position: absolute;
  bottom: 2px; left: 50%; transform: translateX(-50%);
  padding: 4px 10px; border-radius: 999px;
  background: rgba(253, 244, 245, 0.9);
  border: 1px solid rgba(35, 28, 34, 0.14);
  font-family: var(--font-sc-mono);
  font-size: 9.5px; letter-spacing: 0.04em; color: #231C22;
  white-space: nowrap; opacity: 0.85;
  transition: opacity 0.2s ease, background-color 0.2s ease, color 0.2s ease;
}
.sr-obj:hover .sr-tag, .sr-obj.is-hot .sr-tag {
  opacity: 1; background: #C23B65; color: #FDF4F5; border-color: #C23B65;
}

.sr-obj--skills { right: 5.5%; bottom: 69%; width: clamp(160px, 16vw, 236px); max-height: 22vh; aspect-ratio: 4 / 3; animation: sr-float 5.6s ease-in-out infinite; }
.sr-robot-glow {
  position: absolute; left: 44%; top: 34%; width: 32px; height: 22px; border-radius: 6px;
  background: rgba(114, 234, 224, 0.65); filter: blur(10px); opacity: 0.25; pointer-events: none;
}
.mood-night .sr-robot-glow { opacity: 0.95; }

.sr-obj--labs { right: 5.5%; bottom: 45%; width: clamp(170px, 17vw, 248px); max-height: 22vh; aspect-ratio: 4 / 3; animation: sr-float 6.2s ease-in-out infinite 0.8s; }

.sr-obj--films {
  left: 3.5%; bottom: 25%;
  width: clamp(175px, 19vw, 260px); aspect-ratio: 4 / 3;
}
.sr-beam-cone {
  position: absolute;
  left: 52%; top: 14%;
  width: 170%; height: 82%;
  clip-path: polygon(0 46%, 100% 0%, 100% 100%, 0 56%);
  background: linear-gradient(90deg, rgba(255, 220, 170, 0.45) 0%, rgba(246, 116, 153, 0.22) 60%, transparent 100%);
  pointer-events: none;
  transform: rotate(-16deg);
  transform-origin: left center;
  animation: sr-flicker 3.2s steps(6, end) infinite;
}
.mood-night .sr-beam-cone {
  background: linear-gradient(90deg, rgba(255, 230, 165, 0.72) 0%, rgba(246, 116, 153, 0.36) 62%, transparent 100%);
}
.sr-reel-glint {
  position: absolute; border-radius: 50%; border: 2px dashed rgba(233, 185, 73, 0.45);
  pointer-events: none; animation: sr-spin 9s linear infinite;
}
.sr-reel-glint--1 { left: 37%; top: 19%; width: 22px; height: 22px; }
.sr-reel-glint--2 { left: 26%; top: 37%; width: 20px; height: 20px; animation-direction: reverse; }

.sr-obj--mascot {
  left: 36%; bottom: 17%;
  width: clamp(190px, 21vw, 310px); aspect-ratio: 1;
  animation: sr-float 4.8s ease-in-out infinite;
}
.sr-obj--mascot.is-bouncing { animation: sr-boop 0.52s var(--sc-ease); }

.sr-obj--rise {
  right: 13%; bottom: 13%;
  width: clamp(195px, 22vw, 310px); aspect-ratio: 4 / 3;
  animation: sr-float 5.4s ease-in-out infinite 1.2s;
}

/* Desk Lamp */
.sr-lamp {
  position: absolute; left: 26%; bottom: 20%;
  width: 96px; height: 120px;
  border: 0; padding: 0; background: transparent; cursor: pointer;
}
.sr-lamp svg { width: 100%; height: 100%; display: block; }
.sr-lamp__cone {
  position: absolute; left: 28%; top: 44%;
  width: 240px; height: 200px;
  clip-path: polygon(22% 0%, 42% 0%, 100% 100%, 0% 100%);
  background: linear-gradient(180deg, rgba(255, 236, 178, 0.42) 0%, transparent 100%);
  pointer-events: none;
}
.mood-night .sr-lamp__cone { background: linear-gradient(180deg, rgba(255, 236, 170, 0.65) 0%, transparent 100%); }

/* Steaming Tea Cup */
.sr-tea { position: absolute; left: 31.5%; bottom: 17%; width: 52px; height: 92px; pointer-events: none; }
.sr-cup { position: absolute; bottom: 0; left: 0; width: 52px; }
.sr-steam { position: absolute; top: 0; left: 2px; width: 48px; height: 56px; }
.st { fill: none; stroke: rgba(120, 96, 106, 0.36); stroke-width: 2; stroke-linecap: round; animation: sr-steam 3.4s ease-in-out infinite; }
.st-2 { animation-delay: 1s; }
.st-3 { animation-delay: 2s; }

/* Mascot Thought Bubble & Sparkles */
.sr-bubble {
  position: absolute; top: -8px; left: 50%; transform: translateX(-50%);
  background: rgba(255, 251, 252, 0.96);
  color: #231C22;
  border: 1px solid rgba(194, 59, 101, 0.35);
  box-shadow: 0 12px 26px -12px rgba(35, 28, 34, 0.25);
  border-radius: 999px;
  padding: 8px 16px;
  font-family: var(--font-sc-display); font-style: italic; font-size: 13.5px;
  white-space: nowrap; z-index: 20; pointer-events: none;
}
.sr-spark {
  position: absolute; left: 50%; top: 44%; border-radius: 50%;
  pointer-events: none; animation: sr-pop 0.72s var(--sc-ease) forwards;
}

/* Dust Motes Canvas & Theatrical Lighting Layer */
.sr-dust {
  position: absolute; inset: 0; width: 100%; height: 100%; pointer-events: none; z-index: 120;
}
.sr-lighting {
  position: absolute; inset: 0; pointer-events: none; z-index: 110;
  opacity: 0; transition: opacity 0.8s ease;
}
.mood-sunset .sr-lighting {
  opacity: 1;
  background: radial-gradient(circle at 18% 35%, rgba(255, 198, 128, 0.08) 0%, rgba(162, 74, 86, 0.16) 75%);
}
.mood-night .sr-lighting {
  opacity: 1;
  background:
    radial-gradient(circle at 31% 72%, rgba(255, 224, 150, 0.02) 0%, transparent 18%),
    radial-gradient(circle at 20% 60%, rgba(246, 116, 153, 0.02) 0%, transparent 20%),
    radial-gradient(circle at 14% 28%, rgba(176, 192, 255, 0.04) 0%, rgba(26, 22, 48, 0.44) 68%);
}
.mood-night.lamp-on .sr-lighting {
  background:
    radial-gradient(circle at 34% 68%, transparent 0%, rgba(26, 22, 48, 0.04) 16%, rgba(26, 22, 48, 0.36) 56%),
    radial-gradient(circle at 83% 21%, transparent 0%, rgba(26, 22, 48, 0.18) 26%);
}

/* Hover Tooltip */
.sr-tooltip {
  position: fixed; z-index: 450; pointer-events: none;
  padding: 7px 12px; border-radius: 10px;
  background: rgba(35, 28, 34, 0.9); color: #FDF4F5;
  backdrop-filter: blur(8px);
  display: grid; gap: 1px;
  box-shadow: 0 10px 24px -10px rgba(0, 0, 0, 0.35);
}
.sr-tooltip strong { font-family: var(--font-sc-display); font-weight: 500; font-size: 13.5px; line-height: 1.1; }
.sr-tooltip span { font-family: var(--font-sc-mono); font-size: 9.5px; opacity: 0.78; }

/* Bottom Translucent Room Dock */
.sr-dock {
  position: fixed;
  left: 50%; bottom: calc(16px + var(--safe-bottom, 0px));
  transform: translateX(-50%);
  z-index: 400;
  display: inline-flex; flex-wrap: nowrap; align-items: center; gap: 4px;
  padding: 5px;
  border-radius: 999px;
  background: rgba(253, 244, 245, 0.82);
  border: 1px solid rgba(35, 28, 34, 0.14);
  backdrop-filter: blur(14px);
  box-shadow: 0 12px 30px -16px rgba(35, 28, 34, 0.25);
}
.sr-dock__item {
  border: 0; background: transparent; color: #231C22;
  border-radius: 999px; padding: 7px 14px;
  font-family: var(--font-sc-body); font-size: 12.5px; font-weight: 500;
  white-space: nowrap; cursor: pointer;
  transition: background-color 0.2s ease, color 0.2s ease;
}
.sr-dock__item:hover, .sr-dock__item.is-hot {
  background: #231C22; color: #FDF4F5;
}

/* In-Room Letter Modal */
.sr-modal-bg {
  position: fixed; inset: 0; z-index: 700;
  background: rgba(35, 28, 34, 0.36); backdrop-filter: blur(6px);
  display: grid; place-items: center; padding: 20px;
}
.sr-letter {
  position: relative; max-width: 480px; width: 100%;
  background: #FDF4F5; color: #231C22;
  border: 1px solid rgba(35, 28, 34, 0.14);
  border-radius: 18px; padding: 34px 28px 28px;
  box-shadow: 0 32px 72px -28px rgba(35, 28, 34, 0.45);
  display: grid; gap: 12px;
}
.sr-letter__close {
  position: absolute; top: 16px; right: 16px;
  border: 1px solid rgba(35, 28, 34, 0.16); background: #FFFFFF; color: #231C22;
  border-radius: 999px; padding: 5px 12px; font-size: 12px; cursor: pointer;
}
.sr-letter__kicker { font-family: var(--font-sc-mono); font-size: 10.5px; letter-spacing: 0.08em; text-transform: uppercase; color: #C23B65; }
.sr-letter h2 { margin: 0; font-family: var(--font-sc-display); font-weight: 500; font-size: 32px; line-height: 1.05; }
.sr-letter__lead { margin: 0; font-family: var(--font-sc-display); font-size: 18px; color: #C23B65; }
.sr-letter > p { margin: 0; font-size: 15px; line-height: 1.6; color: #463E45; }
.sr-letter__tags { display: flex; flex-wrap: wrap; gap: 6px; padding-top: 4px; }
.sr-letter__tags span {
  padding: 4px 10px; border-radius: 999px;
  background: #F6E4E8; font-family: var(--font-sc-mono); font-size: 10px; color: #463E45;
}
.sr-letter__links { display: flex; flex-wrap: wrap; gap: 18px; padding-top: 8px; }
.sr-letter__links a { color: #231C22; font-weight: 600; font-size: 14px; text-decoration: none; border-bottom: 1.5px solid #F67499; }
.sr-letter__sign { padding-top: 6px; font-family: var(--font-sc-display); font-style: italic; font-size: 14px; color: #C23B65; }

/* Mobile Diorama (hidden on desktop) */
.sr-mobile { display: none; }

@media (max-width: 900px) {
  .sr-root { overflow-y: auto; }
  .sr-stage, .sr-dock, .sr-tooltip, .sr-brand-sub { display: none; }
  .sr-pill__lbl { display: none; }
  .sr-mobile {
    display: grid; gap: 28px;
    padding: calc(74px + var(--safe-top, 0px)) 18px calc(36px + var(--safe-bottom, 0px));
    background: linear-gradient(180deg, var(--wall-top) 0%, var(--wall-bot) 52%, var(--floor-a) 100%);
    min-height: 100dvh;
  }
  .srm-hero { display: grid; justify-items: center; text-align: center; gap: 12px; position: relative; }
  .srm-window {
    position: relative; width: 210px; height: 140px; border: 6px solid #EBD7CE;
    border-radius: 999px 999px 8px 8px; overflow: hidden; cursor: pointer;
  }
  .srm-mascot {
    position: relative; border: 0; padding: 0; background: transparent; width: min(76vw, 290px);
    aspect-ratio: 1; margin-top: -46px; cursor: pointer;
    animation: sr-float 4.8s ease-in-out infinite;
  }
  .srm-mascot img { width: 100%; height: 100%; object-fit: contain; mix-blend-mode: multiply; display: block; }
  .srm-mascot.is-bouncing { animation: sr-boop 0.5s var(--sc-ease); }
  .srm-intro { margin: 0; max-width: 38ch; font-size: 14.5px; line-height: 1.55; color: #463E45; }

  .srm-shelves { display: grid; gap: 24px; }
  .srm-shelf-item {
    position: relative; border: 0; background: transparent; padding: 0 0 18px;
    display: grid; grid-template-columns: 128px minmax(0, 1fr); gap: 14px; align-items: center;
    text-align: left; color: #231C22; cursor: pointer;
  }
  .srm-shelf-item img { width: 100%; aspect-ratio: 4 / 3; object-fit: contain; mix-blend-mode: multiply; display: block; }
  .srm-shelf-copy { display: grid; gap: 4px; }
  .srm-shelf-copy strong { font-family: var(--font-sc-display); font-weight: 500; font-size: 22px; line-height: 1.1; }
  .srm-shelf-copy span { font-family: var(--font-sc-mono); font-size: 11px; color: #C23B65; }
  .srm-plank {
    position: absolute; left: 0; right: 0; bottom: 0; height: 10px; border-radius: 3px;
    background: linear-gradient(180deg, #E2BE9F 0%, #BF9271 100%);
    box-shadow: 0 8px 14px -8px rgba(35, 28, 34, 0.25);
  }
  .srm-note-btn {
    border: 3px solid #D9B79C; background: #FFF9F5; border-radius: 6px; padding: 18px;
    display: grid; gap: 4px; text-align: center; cursor: pointer; color: #231C22;
  }
  .srm-note-btn em { font-family: var(--font-sc-display); font-size: 19px; }
  .srm-note-btn span { font-family: var(--font-sc-mono); font-size: 10.5px; color: #C23B65; }
}

/* Transitions & Keyframes */
.note-pop-enter-active, .note-pop-leave-active { transition: opacity 0.22s ease, transform 0.24s var(--sc-ease); }
.note-pop-enter-from, .note-pop-leave-to { opacity: 0; transform: translate(-50%, 6px) scale(0.95); }
.tip-fade-enter-active, .tip-fade-leave-active { transition: opacity 0.14s ease; }
.tip-fade-enter-from, .tip-fade-leave-to { opacity: 0; }
.modal-fade-enter-active, .modal-fade-leave-active { transition: opacity 0.26s ease; }
.modal-fade-enter-from, .modal-fade-leave-to { opacity: 0; }

@keyframes sr-drift { from { transform: translateX(-20%); } to { transform: translateX(380%); } }
@keyframes sr-sway { 0%, 100% { transform: rotate(-3deg); } 50% { transform: rotate(4deg); } }
@keyframes sr-pendulum { 0%, 100% { transform: rotate(-14deg); } 50% { transform: rotate(14deg); } }
@keyframes sr-float { 0%, 100% { translate: 0 0; } 50% { translate: 0 -7px; } }
@keyframes sr-boop { 0% { scale: 1 1; } 30% { scale: 1.07 0.94; } 64% { scale: 0.97 1.03; } 100% { scale: 1 1; } }
@keyframes sr-pop { 0% { transform: translate(-50%, -50%) scale(0.3); opacity: 1; } 100% { transform: translate(calc(-50% + var(--tx)), calc(-50% + var(--ty))) scale(1); opacity: 0; } }
@keyframes sr-flicker { 0%, 100% { opacity: 0.96; } 42% { opacity: 0.84; } 58% { opacity: 0.99; } 76% { opacity: 0.88; } }
@keyframes sr-spin { to { transform: rotate(360deg); } }
@keyframes sr-steam { 0% { transform: translateY(6px); opacity: 0; } 35% { opacity: 0.7; } 100% { transform: translateY(-18px); opacity: 0; } }
@keyframes sr-twinkle { from { opacity: 0.3; } to { opacity: 1; } }

@media (prefers-reduced-motion: reduce) {
  .sr-cloud, .sr-plant, .sr-clock__pendulum, .sr-obj, .sr-reel-glint, .sr-beam-cone, .st, .sr-proj-screen__frame { animation: none !important; }
  .sr-stage { transition: none; }
}
html[data-reduce-motion="on"] .sr-cloud,
html[data-reduce-motion="on"] .sr-plant,
html[data-reduce-motion="on"] .sr-clock__pendulum,
html[data-reduce-motion="on"] .sr-obj,
html[data-reduce-motion="on"] .sr-reel-glint,
html[data-reduce-motion="on"] .sr-beam-cone,
html[data-reduce-motion="on"] .st,
html[data-reduce-motion="on"] .sr-proj-screen__frame { animation: none !important; }
</style>
