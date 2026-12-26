<script setup lang="ts">
import type { GamePose } from '~/composables/useGameWorld'

interface RoomProp {
  id: string
  label: string
  sub: string
  src: string
  alt: string
  // Position in % of the 16:9 room stage
  x: number
  bottom: number
  widthPct: number
  z: number
  // Where the snake hero walks to stand in front of this prop
  standX: number
  standY: number
  to?: string
  action?: 'night' | 'guitar'
}

const PROPS: RoomProp[] = [
  {
    id: 'moon',
    label: 'Moon Window',
    sub: 'Meet Naveen Jose',
    src: '/game/sprites/moon-frame.png',
    alt: 'Hanging walnut moon portrait window',
    x: 11,
    bottom: 53,
    widthPct: 8.2,
    z: 14,
    standX: 13,
    standY: 79,
    to: '/about'
  },
  {
    id: 'cinema',
    label: 'Velvet Cinema',
    sub: '5 Mind Glitch Films',
    src: '/game/sprites/cinema-door.png',
    alt: 'Arched glowing mini cinema theater doorway',
    x: 24.5,
    bottom: 27,
    widthPct: 12.2,
    z: 16,
    standX: 25.5,
    standY: 78,
    to: '/elevate'
  },
  {
    id: 'desk',
    label: 'Work Station',
    sub: 'Archive & Builds',
    src: '/game/sprites/work-desk.png',
    alt: 'Wooden studio workbench with glowing cyan CRT monitor',
    x: 11.5,
    bottom: 13,
    widthPct: 14.2,
    z: 30,
    standX: 19,
    standY: 85,
    to: '/work'
  },
  {
    id: 'easel',
    label: 'Rise Studio',
    sub: 'Visual Block Maker',
    src: '/game/sprites/rise-easel.png',
    alt: 'Wooden artist easel pinned with pastel Rise wireframe cards',
    x: 37.5,
    bottom: 24,
    widthPct: 11.4,
    z: 22,
    standX: 39,
    standY: 81,
    to: '/empower#rise-studio'
  },
  {
    id: 'lamp',
    label: 'Sun / Star Lamp',
    sub: 'Day & Night Switch',
    src: '/game/sprites/floor-lamp.png',
    alt: 'Brass studio lamp with dangling pull chain',
    x: 59,
    bottom: 26,
    widthPct: 9.4,
    z: 20,
    standX: 57,
    standY: 79,
    action: 'night'
  },
  {
    id: 'guitar',
    label: 'Studio Guitar',
    sub: 'Play Web Audio',
    src: '/game/sprites/guitar-amp.png',
    alt: 'Mint green guitar leaning on vintage cream amplifier',
    x: 68.5,
    bottom: 18,
    widthPct: 11.4,
    z: 28,
    standX: 65.5,
    standY: 84,
    action: 'guitar'
  },
  {
    id: 'arcade',
    label: 'Brain Arcade',
    sub: '4 Cognitive Games',
    src: '/game/sprites/arcade-cab.png',
    alt: 'Pastel pink and teal retro arcade cabinet',
    x: 79.5,
    bottom: 24,
    widthPct: 10.6,
    z: 24,
    standX: 77,
    standY: 82,
    to: '/engage'
  },
  {
    id: 'grimoire',
    label: 'AI Grimoire',
    sub: 'Portable Skills',
    src: '/game/sprites/grimoire-shelf.png',
    alt: 'Carved wooden bookshelf full of glowing AI spellbooks and crystal',
    x: 90,
    bottom: 28,
    widthPct: 11.2,
    z: 18,
    standX: 85.5,
    standY: 79,
    to: '/empower#portable-skills'
  }
]

const { isNight, toggleNight, say } = useGameWorld()
const { hover, pop, boop, toggleSound, soundOn } = usePlayfulSfx()

// Player coordinates on the walkable studio floor (% of world container)
const playerX = ref(49)
const playerY = ref(82)
const facing = ref<'left' | 'right'>('right')
const walking = ref(false)
const poseOverride = ref<GamePose | null>(null)
const hoveredPropId = ref<string | null>(null)
const tapRing = ref<{ x: number; y: number; key: number } | null>(null)
const guitarNotes = ref<{ id: number; x: number }[]>([])

// Smooth mobile panoramic camera (pans 0..100 across wider stage on narrow viewports)
const viewportW = ref(1440)
const worldRef = ref<HTMLElement | null>(null)
const camPanX = ref(0)
const manualPanOffset = ref<number | null>(null)

const isPanoramic = computed(() => viewportW.value < 920)
const worldWidthPx = computed(() => (isPanoramic.value ? 1040 : viewportW.value))
const maxCamOffset = computed(() => Math.max(0, worldWidthPx.value - viewportW.value))

watch([playerX, viewportW], () => {
  if (!isPanoramic.value) {
    camPanX.value = 0
    return
  }
  if (manualPanOffset.value !== null) {
    camPanX.value = manualPanOffset.value
    return
  }
  const charPx = (playerX.value / 100) * worldWidthPx.value
  const target = Math.max(0, Math.min(maxCamOffset.value, charPx - viewportW.value * 0.5))
  camPanX.value = target
}, { immediate: true })

let walkTarget: { x: number; y: number; prop?: RoomProp } | null = null
const pressedKeys = new Set<string>()
let rafId: number | undefined
let lastTime = 0
let noteSeq = 0
let tapSeq = 0
let poseTimer: ReturnType<typeof setTimeout> | undefined

const nearestProp = computed(() => {
  let best: RoomProp | null = null
  let bestDist = 11.5
  for (const p of PROPS) {
    const d = Math.hypot(playerX.value - p.standX, (playerY.value - p.standY) * 1.4)
    if (d < bestDist) {
      bestDist = d
      best = p
    }
  }
  return best
})

const activePropId = computed(() => hoveredPropId.value || nearestProp.value?.id || null)

const playerZ = computed(() => Math.round(playerY.value * 0.42) - 4)

const charNotes = [
  'Use WASD, Arrow keys, or tap anywhere on the wood planks to walk.',
  'Walk to the Velvet Cinema doorway for bilingual Mind Glitch shorts.',
  'Inspect the Rise Studio easel to craft Articulate Rise 360 code blocks.',
  'Pull the brass lamp cord to switch Sunlight and Starlight modes.',
  'Strum the mint guitar to jam, or test yourself at the Brain Arcade.',
  'Entertrainer is not a typo.'
]
let chatIdx = -1

function greetPlayer() {
  boop()
  chatIdx = (chatIdx + 1) % charNotes.length
  poseOverride.value = 'wave'
  say('Entertrainer', charNotes[chatIdx]!)
  clearTimeout(poseTimer)
  poseTimer = setTimeout(() => { poseOverride.value = null }, 950)
}

function triggerPropAction(prop: RoomProp) {
  walkTarget = null
  walking.value = false
  poseOverride.value = 'wave'
  clearTimeout(poseTimer)
  poseTimer = setTimeout(() => { poseOverride.value = null }, 780)

  if (prop.action === 'night') {
    pop()
    toggleNight()
    say('Brass Studio Lamp', isNight.value ? 'Cozy starlight & moonbeams activated.' : 'Warm morning sunlight fills the loft.')
    return
  }

  if (prop.action === 'guitar') {
    toggleSound()
    guitarNotes.value.push({ id: ++noteSeq, x: prop.x })
    setTimeout(() => { guitarNotes.value.shift() }, 1200)
    say('Studio Amp & Guitar', soundOn.value ? 'Playful Web Audio chords active.' : 'Studio guitar muted for quiet exploration.')
    return
  }

  if (prop.to) {
    pop()
    const target = prop.to
    say(prop.label, `Stepping inside ${prop.label}...`, { autoHideMs: 1200 })
    setTimeout(() => { void navigateTo(target) }, 220)
  }
}

function walkToProp(prop: RoomProp) {
  hover()
  manualPanOffset.value = null
  const dist = Math.hypot(playerX.value - prop.standX, playerY.value - prop.standY)
  if (dist < 4.5) {
    facing.value = prop.x < playerX.value ? 'left' : 'right'
    triggerPropAction(prop)
    return
  }
  walkTarget = { x: prop.standX, y: prop.standY, prop }
  walking.value = true
}

function onFloorClick(e: PointerEvent) {
  if (!worldRef.value) return
  const r = worldRef.value.getBoundingClientRect()
  const relX = ((e.clientX - r.left) / Math.max(1, r.width)) * 100
  const relY = ((e.clientY - r.top) / Math.max(1, r.height)) * 100
  if (relY < 62) return
  const tx = Math.max(6, Math.min(94, relX))
  const ty = Math.max(72, Math.min(90, relY))
  manualPanOffset.value = null
  walkTarget = { x: tx, y: ty }
  walking.value = true
  tapRing.value = { x: tx, y: ty, key: ++tapSeq }
  pop()
}

function panMobile(dir: -1 | 1) {
  pop()
  const cur = manualPanOffset.value ?? camPanX.value
  manualPanOffset.value = Math.max(0, Math.min(maxCamOffset.value, cur + dir * 240))
}

function isReducedMotion() {
  if (!import.meta.client) return false
  return window.matchMedia('(prefers-reduced-motion: reduce)').matches
    || document.documentElement.getAttribute('data-reduce-motion') === 'on'
}

function loop(now: number) {
  const dt = lastTime ? Math.min(0.05, (now - lastTime) / 1000) : 0.016
  lastTime = now

  let kx = 0
  let ky = 0
  if (pressedKeys.has('ArrowLeft') || pressedKeys.has('a') || pressedKeys.has('A')) kx -= 1
  if (pressedKeys.has('ArrowRight') || pressedKeys.has('d') || pressedKeys.has('D')) kx += 1
  if (pressedKeys.has('ArrowUp') || pressedKeys.has('w') || pressedKeys.has('W')) ky -= 1
  if (pressedKeys.has('ArrowDown') || pressedKeys.has('s') || pressedKeys.has('S')) ky += 1

  if (kx !== 0 || ky !== 0) {
    walkTarget = null
    manualPanOffset.value = null
    const len = Math.hypot(kx, ky)
    const speed = isReducedMotion() ? 42 : 27
    playerX.value = Math.max(6, Math.min(94, playerX.value + (kx / len) * speed * dt))
    playerY.value = Math.max(72, Math.min(90, playerY.value + (ky / len) * speed * 0.52 * dt))
    if (kx < 0) facing.value = 'left'
    if (kx > 0) facing.value = 'right'
    walking.value = true
  } else if (walkTarget) {
    const dx = walkTarget.x - playerX.value
    const dy = walkTarget.y - playerY.value
    const dist = Math.hypot(dx, dy)
    if (dist < 1.6) {
      const doneProp = walkTarget.prop
      playerX.value = walkTarget.x
      playerY.value = walkTarget.y
      walkTarget = null
      walking.value = false
      if (doneProp) {
        facing.value = doneProp.x < playerX.value ? 'left' : 'right'
        triggerPropAction(doneProp)
      }
    } else {
      const speed = isReducedMotion() ? 58 : 30
      const step = Math.min(dist, speed * dt)
      playerX.value += (dx / dist) * step
      playerY.value += (dy / dist) * step
      if (dx < -0.5) facing.value = 'left'
      if (dx > 0.5) facing.value = 'right'
      walking.value = true
    }
  } else {
    walking.value = false
  }

  rafId = requestAnimationFrame(loop)
}

function onKeyDown(e: KeyboardEvent) {
  if (e.target instanceof HTMLInputElement || e.target instanceof HTMLTextAreaElement || e.target instanceof HTMLSelectElement) return
  if (['ArrowLeft', 'ArrowRight', 'ArrowUp', 'ArrowDown', 'a', 'A', 'd', 'D', 'w', 'W', 's', 'S'].includes(e.key)) {
    pressedKeys.add(e.key)
  } else if (e.key === 'e' || e.key === 'E' || e.key === 'Enter') {
    if (nearestProp.value) triggerPropAction(nearestProp.value)
  }
}
function onKeyUp(e: KeyboardEvent) {
  pressedKeys.delete(e.key)
}
function onResize() {
  viewportW.value = window.innerWidth
  manualPanOffset.value = null
}

onMounted(() => {
  onResize()
  window.addEventListener('resize', onResize)
  window.addEventListener('keydown', onKeyDown)
  window.addEventListener('keyup', onKeyUp)
  rafId = requestAnimationFrame(loop)
})

onBeforeUnmount(() => {
  if (rafId) cancelAnimationFrame(rafId)
  clearTimeout(poseTimer)
  window.removeEventListener('resize', onResize)
  window.removeEventListener('keydown', onKeyDown)
  window.removeEventListener('keyup', onKeyUp)
})
</script>

<template>
  <div class="gw" :class="{ 'is-night': isNight }">
    <!-- Fixed 100dvh Game Camera Viewport -->
    <div class="gw__cam">
      <div
        ref="worldRef"
        class="gw__world"
        :style="{
          width: isPanoramic ? `${worldWidthPx}px` : '100%',
          transform: `translate3d(-${camPanX}px, 0, 0)`
        }"
        @pointerdown="onFloorClick"
      >
        <!-- Sogni Painted Room Layers (Day & Night Crossfade) -->
        <img
          src="/game/rooms/hub-day.webp"
          alt="Entertrainer sunlit 2D atelier studio room"
          class="gw__backdrop"
          :class="{ 'is-hidden': isNight }"
          width="1344"
          height="768"
        />
        <img
          src="/game/rooms/hub-night.webp"
          alt="Entertrainer starlit 2D studio room at night"
          class="gw__backdrop"
          :class="{ 'is-hidden': !isNight }"
          width="1344"
          height="768"
        />

        <!-- Atmospheric Sunbeams / Night Fireflies -->
        <div class="gw__motes" aria-hidden="true">
          <i style="left:22%;top:28%;animation-delay:0s" />
          <i style="left:36%;top:34%;animation-delay:1.1s" />
          <i style="left:51%;top:22%;animation-delay:2.2s" />
          <i style="left:66%;top:38%;animation-delay:0.6s" />
          <i style="left:79%;top:30%;animation-delay:1.7s" />
        </div>

        <!-- Nighttime Warm Lamp Light Cone -->
        <div v-if="isNight" class="gw__lamp-glow" aria-hidden="true" />

        <!-- Walk-Destination Floor Ring -->
        <span
          v-if="tapRing"
          :key="tapRing.key"
          class="gw__ring"
          :style="{ left: `${tapRing.x}%`, top: `${tapRing.y}%` }"
          aria-hidden="true"
        />

        <!-- 8 Sogni-Generated Interactive Game Props -->
        <button
          v-for="prop in PROPS"
          :key="prop.id"
          type="button"
          class="gw__prop"
          :class="{
            'is-hot': activePropId === prop.id,
            [`gw__prop--${prop.id}`]: true
          }"
          :style="{
            left: `${prop.x}%`,
            bottom: `${prop.bottom}%`,
            width: `${prop.widthPct}%`,
            zIndex: prop.z
          }"
          :aria-label="`${prop.label}: ${prop.sub}`"
          @mouseenter="hoveredPropId = prop.id; hover()"
          @mouseleave="hoveredPropId = null"
          @pointerdown.stop
          @click.stop="walkToProp(prop)"
        >
          <span class="gw__prop-shadow" aria-hidden="true" />
          <img :src="prop.src" :alt="prop.alt" class="gw__prop-img" />
          <span v-if="prop.id === 'cinema'" class="gw__marquee" aria-hidden="true" />
          <span class="gw__badge" :class="{ 'is-show': activePropId === prop.id }">
            <strong>{{ prop.label }}</strong>
            <small>{{ prop.sub }}</small>
          </span>
        </button>

        <!-- Floating Musical Notes from Studio Guitar -->
        <div
          v-for="n in guitarNotes"
          :key="n.id"
          class="gw__note"
          :style="{ left: `${n.x}%` }"
          aria-hidden="true"
        >
          &#9835;
        </div>

        <!-- Walkable Animated 2D Snake Explorer -->
        <div
          class="gw__player"
          :style="{
            left: `${playerX}%`,
            top: `${playerY}%`,
            zIndex: playerZ
          }"
          @pointerdown.stop
        >
          <GamePlayerCharacter
            :walking="walking"
            :facing="facing"
            :pose-override="poseOverride"
            :size="isPanoramic ? 128 : 156"
            @tap="greetPlayer"
          />
        </div>
      </div>

      <!-- Panoramic Mobile Camera Look-Around Arrows (when room wider than screen) -->
      <div v-if="isPanoramic" class="gw__mob-pan">
        <button
          v-if="camPanX > 24"
          type="button"
          class="gw__pan-btn"
          aria-label="Pan room left"
          @click="panMobile(-1)"
        >
          &larr; Left
        </button>
        <span class="gw__pan-hint">Tap floor or props to walk</span>
        <button
          v-if="camPanX < maxCamOffset - 24"
          type="button"
          class="gw__pan-btn"
          aria-label="Pan room right"
          @click="panMobile(1)"
        >
          Right &rarr;
        </button>
      </div>
      <div v-else class="gw__kb-hint" aria-hidden="true">
        <span>Walk: <b>WASD</b> / <b>Arrows</b> or <b>Click floor</b></span>
        <span>&middot;</span>
        <span>Interact: <b>Click object</b> or press <b>E</b></span>
      </div>
    </div>
  </div>
</template>

<style scoped>
.gw {
  position: relative;
  width: 100%;
  height: 100dvh;
  background: #231915;
  overflow: hidden;
  user-select: none;
}

.gw__cam {
  position: relative;
  width: 100%;
  height: 100%;
  overflow: hidden;
}

.gw__world {
  position: relative;
  height: 100%;
  margin: 0 auto;
  transition: transform 0.32s cubic-bezier(0.22, 1, 0.36, 1);
}

.gw__backdrop {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center bottom;
  transition: opacity 0.65s ease;
  pointer-events: none;
}
.gw__backdrop.is-hidden {
  opacity: 0;
}

/* Floating Sun Motes & Night Fireflies */
.gw__motes i {
  position: absolute;
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: rgba(255, 245, 198, 0.72);
  box-shadow: 0 0 10px rgba(255, 232, 148, 0.85);
  pointer-events: none;
  z-index: 6;
  animation: gw-mote 6.2s ease-in-out infinite alternate;
}
.gw.is-night .gw__motes i {
  background: #FFE58F;
  box-shadow: 0 0 14px #FFD43B;
}

.gw__lamp-glow {
  position: absolute;
  left: 41%;
  top: 24%;
  width: 36%;
  height: 58%;
  border-radius: 50%;
  background: radial-gradient(circle at 50% 42%, rgba(255, 224, 138, 0.34) 0%, rgba(255, 210, 120, 0.1) 42%, transparent 70%);
  pointer-events: none;
  z-index: 15;
}

.gw__ring {
  position: absolute;
  width: 44px;
  height: 18px;
  transform: translate(-50%, -50%);
  border-radius: 50%;
  border: 2.5px solid #FFD43B;
  pointer-events: none;
  z-index: 9;
  animation: gw-ring 0.65s ease-out forwards;
}

/* Interactive Painted Sogni Props */
.gw__prop {
  position: absolute;
  transform: translateX(-50%);
  border: 0;
  padding: 0;
  background: transparent;
  cursor: pointer;
  display: grid;
  justify-items: center;
  min-width: 72px;
}

.gw__prop-shadow {
  position: absolute;
  left: 10%;
  right: 10%;
  bottom: -4px;
  height: 14px;
  border-radius: 50%;
  background: radial-gradient(ellipse at center, rgba(20, 12, 8, 0.42) 0%, transparent 74%);
  pointer-events: none;
}

.gw__prop-img {
  position: relative;
  width: 100%;
  height: auto;
  display: block;
  pointer-events: none;
  filter: drop-shadow(0 6px 10px rgba(20, 14, 10, 0.24));
  transition: transform 0.26s cubic-bezier(0.34, 1.56, 0.64, 1), filter 0.24s ease;
}

.gw__prop:hover .gw__prop-img,
.gw__prop.is-hot .gw__prop-img {
  transform: translateY(-6px) scale(1.05);
  filter: drop-shadow(0 0 14px rgba(255, 212, 59, 0.62)) drop-shadow(0 10px 14px rgba(20, 14, 10, 0.3));
}

.gw__prop--cinema .gw__marquee {
  position: absolute;
  inset: 6% 10% 30%;
  border-radius: 999px 999px 0 0;
  background: radial-gradient(circle at center, rgba(255, 224, 130, 0.28) 0%, transparent 70%);
  pointer-events: none;
  animation: gw-twinkle 2.4s ease-in-out infinite alternate;
}

.gw__badge {
  position: absolute;
  bottom: calc(100% + 4px);
  left: 50%;
  transform: translateX(-50%) translateY(6px);
  padding: 5px 11px;
  border-radius: 12px;
  background: #FFF9EE;
  color: #18141E;
  border: 2px solid #18141E;
  box-shadow: 0 4px 0 #18141E;
  white-space: nowrap;
  display: grid;
  gap: 1px;
  opacity: 0;
  pointer-events: none;
  z-index: 40;
  transition: opacity 0.18s ease, transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1);
}
.gw__badge.is-show {
  opacity: 1;
  transform: translateX(-50%) translateY(0);
}
.gw__badge strong { font-family: 'Nunito', sans-serif; font-weight: 800; font-size: 12px; line-height: 1.1; }
.gw__badge small { font-family: var(--font-sc-mono); font-size: 9.5px; color: #C23B65; }

.gw__note {
  position: absolute;
  bottom: 42%;
  transform: translateX(-50%);
  font-size: 24px;
  font-weight: 900;
  color: #FFD43B;
  text-shadow: 0 2px 0 #18141E;
  pointer-events: none;
  z-index: 45;
  animation: gw-note-rise 1.2s ease-out forwards;
}

/* Walkable Character Anchor (bottom-center aligned to ground) */
.gw__player {
  position: absolute;
  transform: translate(-50%, -94%);
  pointer-events: auto;
}

/* Bottom Game Hints */
.gw__kb-hint {
  position: fixed;
  left: 50%;
  bottom: 12px;
  transform: translateX(-50%);
  z-index: 60;
  padding: 5px 14px;
  border-radius: 999px;
  background: rgba(24, 18, 28, 0.68);
  color: #FFF9EE;
  backdrop-filter: blur(8px);
  font-family: 'Nunito', sans-serif;
  font-size: 12px;
  display: inline-flex;
  gap: 8px;
  pointer-events: none;
}
.gw__kb-hint b { color: #FFD43B; font-weight: 800; }

.gw__mob-pan {
  position: fixed;
  left: 10px;
  right: 10px;
  bottom: calc(10px + var(--safe-bottom, 0px));
  z-index: 60;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  pointer-events: none;
}
.gw__pan-btn {
  pointer-events: auto;
  padding: 7px 12px;
  border-radius: 999px;
  background: #FFF9EE;
  color: #18141E;
  border: 2px solid #18141E;
  box-shadow: 0 3px 0 #18141E;
  font-family: 'Nunito', sans-serif;
  font-weight: 800;
  font-size: 12px;
  cursor: pointer;
}
.gw__pan-hint {
  margin: 0 auto;
  padding: 5px 11px;
  border-radius: 999px;
  background: rgba(24, 18, 28, 0.68);
  color: #FFF9EE;
  font-family: 'Nunito', sans-serif;
  font-size: 11px;
}

@keyframes gw-mote { 0% { transform: translate(0, 0); opacity: 0.45; } 100% { transform: translate(12px, -24px); opacity: 0.95; } }
@keyframes gw-ring { 0% { opacity: 0.9; transform: translate(-50%, -50%) scale(0.5); } 100% { opacity: 0; transform: translate(-50%, -50%) scale(1.6); } }
@keyframes gw-twinkle { from { opacity: 0.35; } to { opacity: 0.9; } }
@keyframes gw-note-rise { 0% { opacity: 1; transform: translate(-50%, 0); } 100% { opacity: 0; transform: translate(-50%, -52px); } }

@media (prefers-reduced-motion: reduce) {
  .gw__motes i, .gw__marquee { animation: none !important; }
  .gw__world { transition: none; }
}
html[data-reduce-motion="on"] .gw__motes i,
html[data-reduce-motion="on"] .gw__marquee { animation: none !important; }
</style>
