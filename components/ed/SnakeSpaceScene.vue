<script setup lang="ts">
import { useThemeStore } from '~/stores/theme'
import { ELEVATE_VIDEOS, type ElevateVideo } from '~/content/elevate-videos'

export type SpaceFilter = 'all' | 'mind-glitch' | 'shorts' | 'pages'

const props = withDefaults(defineProps<{
  filter?: SpaceFilter
}>(), { filter: 'all' })

const emit = defineEmits<{
  openAbout: []
  openSearch: []
  openSettings: []
}>()

const theme = useThemeStore()
const router = useRouter()

type SpaceItem =
  | { kind: 'video'; id: string; group: 'mind-glitch' | 'shorts'; title: string; meta: string; poster: string; to: string }
  | { kind: 'page'; id: string; group: 'pages'; title: string; meta: string; icon: 'search' | 'settings' | 'info' | 'sun' | 'moon'; action: 'about' | 'search' | 'settings' }

const allItems: SpaceItem[] = [
  ...ELEVATE_VIDEOS.map((v: ElevateVideo): SpaceItem => ({
    kind: 'video',
    id: v.slug,
    group: v.series,
    title: v.title,
    meta: `${v.tracks.en.duration}${v.tracks.hi ? ' · EN/HI' : ''}`,
    poster: v.poster,
    to: `/elevate/${v.slug}`
  })),
  { kind: 'page', id: 'page-about', group: 'pages', title: 'About', meta: 'Contact', icon: 'info', action: 'about' },
  { kind: 'page', id: 'page-search', group: 'pages', title: 'Search', meta: 'Ctrl K', icon: 'search', action: 'search' },
  { kind: 'page', id: 'page-settings', group: 'pages', title: 'Settings', meta: 'Motion', icon: 'settings', action: 'settings' }
]

const visibleItems = computed(() => {
  if (props.filter === 'all') return allItems
  return allItems.filter((it) => it.group === props.filter)
})

const stageEl = ref<HTMLElement | null>(null)
const stageW = ref(1280)
const stageH = ref(760)
const orbitAngle = ref(0.28)
const tiltX = ref(0)
const tiltY = ref(0)
const hoveredId = ref<string | null>(null)
const dragging = ref(false)
const reduced = ref(false)

let raf = 0
let lastNow = 0
let velAngle = 0
let dragMoved = false
let dragResetTimer: ReturnType<typeof setTimeout> | undefined
let dragStartX = 0
let dragStartAngle = 0
let targetTiltX = 0
let targetTiltY = 0
let ro: ResizeObserver | null = null

function updateStageSize() {
  if (!stageEl.value) return
  const r = stageEl.value.getBoundingClientRect()
  stageW.value = Math.max(300, r.width)
  stageH.value = Math.max(360, r.height)
}

function onPointerDown(e: PointerEvent) {
  if (e.button !== 0 && e.pointerType === 'mouse') return
  clearTimeout(dragResetTimer)
  dragging.value = true
  dragMoved = false
  dragStartX = e.clientX
  dragStartAngle = orbitAngle.value
  velAngle = 0
}

function onPointerMove(e: PointerEvent) {
  if (!stageEl.value) return
  const r = stageEl.value.getBoundingClientRect()
  const nx = ((e.clientX - r.left) / Math.max(1, r.width)) * 2 - 1
  const ny = ((e.clientY - r.top) / Math.max(1, r.height)) * 2 - 1
  targetTiltY = Math.max(-1, Math.min(1, nx)) * 8
  targetTiltX = -Math.max(-1, Math.min(1, ny)) * 5.5

  if (dragging.value) {
    const dx = e.clientX - dragStartX
    if (Math.abs(dx) > 6) dragMoved = true
    const next = dragStartAngle - dx * 0.0046
    velAngle = (next - orbitAngle.value) * 0.65
    orbitAngle.value = next
  }
}

function onPointerUp() {
  dragging.value = false
  if (dragMoved) {
    clearTimeout(dragResetTimer)
    dragResetTimer = setTimeout(() => { dragMoved = false }, 80)
  }
}

function onPointerLeave() {
  dragging.value = false
  targetTiltX = 0
  targetTiltY = 0
}

function onWheel(e: WheelEvent) {
  if (reduced.value) return
  e.preventDefault()
  const delta = Math.abs(e.deltaX) > Math.abs(e.deltaY) ? e.deltaX : e.deltaY
  velAngle += delta * 0.00018
}

function onKeydown(e: KeyboardEvent) {
  const tag = (document.activeElement?.tagName || '').toLowerCase()
  if (tag === 'input' || tag === 'textarea' || tag === 'select') return
  if (e.key === 'ArrowRight') velAngle += 0.022
  if (e.key === 'ArrowLeft') velAngle -= 0.022
}

function activate(item: SpaceItem, e: Event) {
  if (dragMoved) {
    e.preventDefault()
    return
  }
  if (item.kind === 'video') {
    void router.push(item.to)
  } else if (item.action === 'about') {
    emit('openAbout')
  } else if (item.action === 'search') {
    emit('openSearch')
  } else {
    emit('openSettings')
  }
}

const panelStyles = computed(() => {
  const list = visibleItems.value
  const n = list.length || 1
  const w = stageW.value
  const h = stageH.value
  const isMobile = w <= 760
  const isTiny = w <= 420

  // Wide elliptical 3D orbit frames the centered living snake with clean top/bottom clearance
  const rx = isTiny ? w * 0.35 : isMobile ? w * 0.37 : Math.min(w * 0.405, 560)
  const ry = isTiny ? h * 0.34 : isMobile ? h * 0.35 : Math.min(h * 0.325, 255)
  const rz = isMobile ? 120 : Math.min(w * 0.145, 200)
  const cy = isMobile ? 0 : -10

  const out: Record<string, { style: Record<string, string>; isFront: boolean; z: number }> = {}

  list.forEach((item, idx) => {
    const a = orbitAngle.value + (idx / n) * Math.PI * 2
    const x = Math.sin(a) * rx
    const y = Math.cos(a) * ry + cy
    const z = Math.cos(a) * rz
    const depthNorm = (z / rz + 1) * 0.5 // 0 (back) .. 1 (front)

    const isHovered = hoveredId.value === item.id
    const faceY = -Math.sin(a) * (isMobile ? 14 : 18)
    const faceX = -Math.cos(a) * 10
    const baseScale = isMobile ? 0.70 + depthNorm * 0.30 : 0.78 + depthNorm * 0.28
    const scale = isHovered ? Math.max(1.08, baseScale + 0.14) : baseScale
    const popZ = isHovered ? 120 : 0
    const opacity = isHovered
      ? 1
      : hoveredId.value
        ? 0.38 + depthNorm * 0.34
        : isMobile
          ? 0.42 + depthNorm * 0.56
          : 0.56 + depthNorm * 0.44

    // Panels behind (z < 0) tuck smoothly behind the snake (z-index 5..18);
    // front/lower panels glide cleanly in front (z-index 25..42)
    const zIndex = isHovered ? 60 : z >= 0 ? 25 + Math.round(depthNorm * 16) : 5 + Math.round(depthNorm * 12)

    out[item.id] = {
      isFront: z >= 0,
      z,
      style: {
        transform: `translate3d(${x.toFixed(1)}px, ${y.toFixed(1)}px, ${(z + popZ).toFixed(1)}px) rotateY(${faceY.toFixed(1)}deg) rotateX(${faceX.toFixed(1)}deg) scale(${scale.toFixed(3)})`,
        opacity: opacity.toFixed(3),
        zIndex: String(zIndex)
      }
    }
  })

  return out
})

function tick(now: number) {
  const dt = Math.min(0.05, Math.max(0.001, (now - lastNow) / 1000))
  lastNow = now

  // Silky pointer parallax camera tilt
  tiltX.value += (targetTiltX - tiltX.value) * 0.08
  tiltY.value += (targetTiltY - tiltY.value) * 0.08

  if (!dragging.value) {
    if (!hoveredId.value && !reduced.value) {
      orbitAngle.value += dt * 0.075 // gentle meditative orbit
    }
    orbitAngle.value += velAngle
    velAngle *= Math.pow(0.06, dt)
    if (Math.abs(velAngle) < 0.0001) velAngle = 0
  }

  raf = requestAnimationFrame(tick)
}

onMounted(() => {
  const osReduce = (() => {
    try { return window.matchMedia('(prefers-reduced-motion: reduce)').matches } catch { return false }
  })()
  const appReduce = document.documentElement.getAttribute('data-reduce-motion') === 'on'
  reduced.value = osReduce || appReduce

  updateStageSize()
  if (typeof ResizeObserver !== 'undefined' && stageEl.value) {
    ro = new ResizeObserver(updateStageSize)
    ro.observe(stageEl.value)
  }
  window.addEventListener('resize', updateStageSize)
  window.addEventListener('keydown', onKeydown)

  if (!reduced.value) {
    lastNow = performance.now()
    raf = requestAnimationFrame(tick)
  }
})

onBeforeUnmount(() => {
  cancelAnimationFrame(raf)
  clearTimeout(dragResetTimer)
  if (ro) ro.disconnect()
  window.removeEventListener('resize', updateStageSize)
  window.removeEventListener('keydown', onKeydown)
})
</script>

<template>
  <div
    ref="stageEl"
    class="sp3d"
    :class="{ 'is-dragging': dragging }"
    @pointerdown="onPointerDown"
    @pointermove="onPointerMove"
    @pointerup="onPointerUp"
    @pointercancel="onPointerUp"
    @pointerleave="onPointerLeave"
    @wheel="onWheel"
  >
    <div
      class="sp3d__camera"
      :style="{ transform: `rotateX(${tiltX.toFixed(2)}deg) rotateY(${tiltY.toFixed(2)}deg)` }"
    >
      <!-- Central living real black-and-white coiled snake + outer contour quotes -->
      <div class="sp3d__center">
        <EdSnakeQuoteHero :theme="theme.theme" />
      </div>

      <!-- 3D Orbital Panels: all 8 videos + About, Search, Settings -->
      <button
        v-for="item in visibleItems"
        :key="item.id"
        type="button"
        class="sp3d__panel"
        :class="[
          item.kind === 'video' ? 'sp3d__panel--video' : 'sp3d__panel--page',
          { 'is-hovered': hoveredId === item.id }
        ]"
        :style="panelStyles[item.id]?.style"
        :aria-label="item.kind === 'video' ? `Watch ${item.title}` : `Open ${item.title}`"
        @pointerenter="hoveredId = item.id"
        @pointerleave="hoveredId = null"
        @focus="hoveredId = item.id"
        @blur="hoveredId = null"
        @click="activate(item, $event)"
      >
        <template v-if="item.kind === 'video'">
          <div class="sp3d__media">
            <img :src="item.poster" :alt="item.title" width="320" height="180" draggable="false" />
            <span class="sp3d__play" aria-hidden="true">
              <svg viewBox="0 0 24 24" width="14" height="14"><path d="M8 5.5v13l10-6.5z" fill="currentColor" /></svg>
            </span>
          </div>
          <div class="sp3d__info">
            <span class="sp3d__title">{{ item.title }}</span>
            <span class="sp3d__meta">{{ item.meta }}</span>
          </div>
        </template>

        <template v-else>
          <div class="sp3d__page-in">
            <span class="sp3d__page-ic" aria-hidden="true">
              <EdSignalIcon :name="item.icon === 'info' ? 'star' : item.icon" />
            </span>
            <span class="sp3d__title">{{ item.title }}</span>
            <span class="sp3d__meta">{{ item.meta }}</span>
          </div>
        </template>
      </button>
    </div>
  </div>
</template>

<style scoped>
.sp3d {
  position: relative;
  width: 100%;
  height: 100%;
  overflow: hidden;
  display: grid;
  place-items: center;
  perspective: 1400px;
  cursor: grab;
  touch-action: none;
  user-select: none;
}
.sp3d.is-dragging { cursor: grabbing; }

.sp3d__camera {
  position: relative;
  width: 100%;
  height: 100%;
  transform-style: preserve-3d;
  display: grid;
  place-items: center;
}

.sp3d__center {
  position: relative;
  z-index: 20;
  transform: translate3d(0, 0, 0);
  pointer-events: none;
  display: grid;
  place-items: center;
}

.sp3d__center :deep(.sqh) {
  width: min(56vw, calc(100dvh - 280px), 460px);
}

.sp3d__panel {
  position: absolute;
  left: 50%;
  top: 50%;
  margin-left: -88px;
  margin-top: -66px;
  width: 176px;
  border-radius: 12px;
  border: 1px solid color-mix(in srgb, var(--ink) 22%, transparent);
  background: color-mix(in srgb, var(--surface-elevated) 86%, transparent);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  color: var(--ink);
  padding: 6px;
  text-align: left;
  cursor: pointer;
  transform-style: preserve-3d;
  backface-visibility: visible;
  will-change: transform, opacity;
  box-shadow: 0 16px 42px -12px rgba(0, 0, 0, 0.72);
  transition: border-color 180ms ease, box-shadow 220ms ease;
}
:global(html[data-theme="light"] .sp3d__panel) {
  box-shadow: 0 16px 38px -14px rgba(0, 0, 0, 0.22);
}
.sp3d__panel.is-hovered {
  border-color: var(--ink);
  box-shadow: 0 24px 60px -12px rgba(0, 0, 0, 0.88);
}
:global(html[data-theme="light"] .sp3d__panel.is-hovered) {
  box-shadow: 0 24px 52px -12px rgba(0, 0, 0, 0.34);
}

.sp3d__panel--video {
  display: grid;
  gap: 6px;
}

.sp3d__media {
  position: relative;
  aspect-ratio: 16 / 9;
  border-radius: 7px;
  overflow: hidden;
  background: #000;
}
.sp3d__media img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}
.sp3d__play {
  position: absolute;
  left: 50%;
  top: 50%;
  transform: translate(-50%, -50%) scale(0.85);
  width: 30px;
  height: 30px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.94);
  color: #000;
  display: grid;
  place-items: center;
  opacity: 0;
  transition: opacity 160ms ease, transform 180ms var(--ts-ease);
}
.sp3d__panel.is-hovered .sp3d__play {
  opacity: 1;
  transform: translate(-50%, -50%) scale(1);
}

.sp3d__info {
  display: grid;
  gap: 2px;
  padding: 0 3px 2px;
}
.sp3d__title {
  font: 600 11.5px/1.2 var(--font-ui);
  color: var(--ink);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.sp3d__meta {
  font: 500 9.5px/1.2 var(--font-mono);
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--muted);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.sp3d__panel--page {
  height: 120px;
  display: grid;
  place-items: center;
  padding: 12px;
  text-align: center;
}
.sp3d__page-in {
  width: 100%;
  min-width: 0;
  display: grid;
  justify-items: center;
  gap: 6px;
}
.sp3d__page-ic {
  width: 34px;
  height: 34px;
  border-radius: 50%;
  border: 1px solid var(--line-strong);
  display: grid;
  place-items: center;
  color: var(--ink);
}
.sp3d__page-ic :deep(.ps-icon) { width: 15px; height: 15px; }

@media (max-width: 760px) {
  .sp3d { perspective: 1000px; }
  .sp3d__center :deep(.sqh) {
    width: min(64vw, calc(100dvh - 300px), 270px);
  }
  .sp3d__panel {
    width: 104px;
    margin-left: -52px;
    margin-top: -42px;
    padding: 4px;
    border-radius: 10px;
  }
  .sp3d__panel--page {
    height: 78px;
    padding: 6px;
  }
  .sp3d__page-ic { width: 24px; height: 24px; }
  .sp3d__page-ic :deep(.ps-icon) { width: 12px; height: 12px; }
  .sp3d__title { font-size: 9.5px; max-width: 100%; }
  .sp3d__meta { font-size: 8px; max-width: 100%; }
}

@media (max-width: 420px) {
  .sp3d__center :deep(.sqh) {
    width: min(62vw, calc(100dvh - 280px), 215px);
  }
  .sp3d__panel {
    width: 90px;
    margin-left: -45px;
    margin-top: -38px;
  }
  .sp3d__panel--page { height: 70px; }
}
</style>
