<script setup lang="ts">
import { useThemeStore } from '~/stores/theme'
import { ELEVATE_VIDEOS, type ElevateVideo } from '~/content/elevate-videos'
import { playPress } from '~/utils/pressSound'
import { haptic } from '~/utils/haptic'
import type { OrbitTelemetry } from '~/components/ed/Viper3DHero.vue'

export type SpaceFilter = 'all' | 'mind-glitch' | 'shorts' | 'pages'

export interface SpaceFrontInfo {
  index: number
  total: number
  title: string
  meta: string
  kind: 'video' | 'page'
  to?: string
  action?: 'about' | 'search' | 'settings'
}

const props = withDefaults(defineProps<{
  filter?: SpaceFilter
}>(), { filter: 'all' })

const emit = defineEmits<{
  openAbout: []
  openSearch: []
  openSettings: []
  frontChange: [info: SpaceFrontInfo | null]
}>()

const theme = useThemeStore()
const router = useRouter()

type SpaceItem =
  | {
      kind: 'video'
      id: string
      group: 'mind-glitch' | 'shorts'
      title: string
      dek: string
      meta: string
      poster: string
      videoSrc: string
      to: string
    }
  | {
      kind: 'page'
      id: string
      group: 'pages'
      title: string
      dek: string
      meta: string
      icon: 'search' | 'settings' | 'info'
      action: 'about' | 'search' | 'settings'
    }

const allItems: SpaceItem[] = [
  ...ELEVATE_VIDEOS.map((v: ElevateVideo): SpaceItem => ({
    kind: 'video',
    id: v.slug,
    group: v.series,
    title: v.title,
    dek: v.dek,
    meta: `${v.tracks.en.duration}${v.tracks.hi ? ' · EN/HI' : ''}`,
    poster: v.poster,
    videoSrc: v.tracks.en.video,
    to: `/elevate/${v.slug}`
  })),
  {
    kind: 'page',
    id: 'page-about',
    group: 'pages',
    title: 'About',
    dek: 'Short psychology films and animated essays directed by Naveen Jose.',
    meta: 'Studio',
    icon: 'info',
    action: 'about'
  },
  {
    kind: 'page',
    id: 'page-search',
    group: 'pages',
    title: 'Search',
    dek: 'Jump directly to any film, chapter, or language edition.',
    meta: 'Ctrl K',
    icon: 'search',
    action: 'search'
  },
  {
    kind: 'page',
    id: 'page-settings',
    group: 'pages',
    title: 'Settings',
    dek: 'Tune motion intensity, monochrome theme, and tactile press sound.',
    meta: 'Motion',
    icon: 'settings',
    action: 'settings'
  }
]

const visibleItems = computed(() => {
  if (props.filter === 'all') return allItems
  return allItems.filter((it) => it.group === props.filter)
})

const stageEl = ref<HTMLElement | null>(null)
const cameraEl = ref<HTMLElement | null>(null)
const trackPathEl = ref<SVGEllipseElement | null>(null)
const shelfEl = ref<HTMLElement | null>(null)
const viperRef = ref<{ triggerFlick: () => void } | null>(null)

const panelEls = new Map<string, HTMLElement>()
function setPanelRef(id: string, el: unknown) {
  if (el instanceof HTMLElement) panelEls.set(id, el)
  else panelEls.delete(id)
}

const isMobileShelf = ref(false)
const hoveredId = ref<string | null>(null)
const previewId = ref<string | null>(null)
const dragging = ref(false)
const reduced = ref(false)
const calm = ref(false)
const frontIdx = ref(0)

const hoveredDek = computed(() => {
  if (!hoveredId.value) return null
  return visibleItems.value.find((it) => it.id === hoveredId.value)?.dek ?? null
})

// Shared mutable telemetry read directly by Viper3DHero in RAF (zero Vue churn!)
const orbitTelemetry: OrbitTelemetry = {
  focusX: 0,
  focusY: 0,
  hasFocus: false,
  velAngle: 0,
  pulse: 0
}

let stageW = 1280
let stageH = 760
let orbitAngle = 0.0
let tiltX = 0
let tiltY = 0
let targetTiltX = 0
let targetTiltY = 0
let velAngle = 0
let raf = 0
let lastNow = 0
let dragMoved = false
let dragResetTimer: ReturnType<typeof setTimeout> | undefined
let previewTimer: ReturnType<typeof setTimeout> | undefined
let dragStartX = 0
let dragStartAngle = 0
let ro: ResizeObserver | null = null
let motionObserver: MutationObserver | null = null
let osMedia: MediaQueryList | null = null
let lastEmittedFrontId = ''

function readMotionPrefs() {
  let osRed = false
  try { osRed = window.matchMedia('(prefers-reduced-motion: reduce)').matches } catch { osRed = false }
  const html = document.documentElement
  reduced.value = osRed || html.getAttribute('data-reduce-motion') === 'on'
  calm.value = !reduced.value && html.getAttribute('data-motion') === 'calm'
}

function updateStageSize() {
  if (!stageEl.value) return
  const r = stageEl.value.getBoundingClientRect()
  stageW = Math.max(300, r.width)
  stageH = Math.max(360, r.height)
  isMobileShelf.value = window.innerWidth <= 760
  if (!isMobileShelf.value) applyOrbitTransforms()
}

function computeOrbitRadii() {
  // Clamp ry tightly so even at 1280x720 laptop height front-scaled cards never clip bottom bar!
  const cardHalfH = stageW <= 1360 ? 74 : 80
  const rx = Math.min(stageW * 0.425, 560)
  const ry = Math.max(122, Math.min(stageH * 0.305, stageH * 0.5 - cardHalfH - 18, 224))
  const rz = Math.min(stageW * 0.145, 200)
  const cy = -6
  return { rx, ry, rz, cy }
}

function emitFront(idx: number) {
  const list = visibleItems.value
  const item = list[idx]
  if (!item) {
    if (lastEmittedFrontId !== '') {
      lastEmittedFrontId = ''
      emit('frontChange', null)
    }
    return
  }
  if (item.id === lastEmittedFrontId && frontIdx.value === idx) return
  lastEmittedFrontId = item.id
  frontIdx.value = idx
  emit('frontChange', {
    index: idx,
    total: list.length,
    title: item.title,
    meta: item.meta,
    kind: item.kind,
    to: item.kind === 'video' ? item.to : undefined,
    action: item.kind === 'page' ? item.action : undefined
  })
}

function applyOrbitTransforms() {
  if (isMobileShelf.value) return
  const list = visibleItems.value
  const n = list.length || 1
  const { rx, ry, rz, cy } = computeOrbitRadii()

  if (cameraEl.value) {
    cameraEl.value.style.transform = `rotateX(${tiltX.toFixed(2)}deg) rotateY(${tiltY.toFixed(2)}deg)`
  }
  if (trackPathEl.value) {
    trackPathEl.value.setAttribute('rx', rx.toFixed(1))
    trackPathEl.value.setAttribute('ry', ry.toFixed(1))
    trackPathEl.value.setAttribute('cy', String(cy))
  }

  let bestFrontIdx = 0
  let bestZ = -Infinity
  let focusFound = false

  for (let idx = 0; idx < list.length; idx++) {
    const item = list[idx]!
    const el = panelEls.get(item.id)
    const a = orbitAngle + (idx / n) * Math.PI * 2
    const x = Math.sin(a) * rx
    const y = Math.cos(a) * ry + cy
    const z = Math.cos(a) * rz
    const depthNorm = (z / rz + 1) * 0.5 // 0 (back) .. 1 (front)

    if (z > bestZ) {
      bestZ = z
      bestFrontIdx = idx
    }

    const isHovered = hoveredId.value === item.id
    if (isHovered) {
      orbitTelemetry.focusX = Math.max(-1, Math.min(1, x / Math.max(1, rx)))
      orbitTelemetry.focusY = Math.max(-1, Math.min(1, y / Math.max(1, ry)))
      focusFound = true
    }

    if (!el) continue

    const faceY = -Math.sin(a) * 18
    const faceX = -Math.cos(a) * 10
    const baseScale = 0.78 + depthNorm * 0.25
    const scale = isHovered ? Math.max(1.07, baseScale + 0.12) : baseScale
    const popZ = isHovered ? 115 : 0

    // Keep hovered panel cleanly inside viewport vertically on compact laptops
    const clampedY = isHovered
      ? Math.max(-stageH * 0.5 + 94, Math.min(stageH * 0.5 - 94, y))
      : y

    const opacity = isHovered
      ? 1
      : hoveredId.value
        ? 0.42 + depthNorm * 0.34
        : 0.56 + depthNorm * 0.44

    // Subtle optical depth-of-field blur on far-back cards (disabled when hovered or reduced)
    const blurPx = (isHovered || reduced.value || depthNorm > 0.48)
      ? 0
      : Number(((0.48 - depthNorm) * 2.2).toFixed(2))

    // Back cards tuck behind the 3D viper (zIndex 5..17); front cards glide ahead (25..41)
    const zIndex = isHovered ? 60 : z >= 0 ? 25 + Math.round(depthNorm * 16) : 5 + Math.round(depthNorm * 12)

    // Key-light top-left bevel sheen shifting with card orientation
    const rimAlpha = (0.14 + depthNorm * 0.28 + (isHovered ? 0.3 : 0)).toFixed(2)

    el.style.transform = `translate3d(${x.toFixed(1)}px, ${clampedY.toFixed(1)}px, ${(z + popZ).toFixed(1)}px) rotateY(${faceY.toFixed(1)}deg) rotateX(${faceX.toFixed(1)}deg) scale(${scale.toFixed(3)})`
    el.style.opacity = opacity.toFixed(3)
    el.style.zIndex = String(zIndex)
    el.style.filter = blurPx > 0.08 ? `blur(${blurPx}px)` : ''
    el.style.setProperty('--rim-alpha', rimAlpha)
  }

  orbitTelemetry.hasFocus = focusFound
  orbitTelemetry.velAngle = velAngle
  emitFront(bestFrontIdx)
}

function stepOrbit(dir: number) {
  const n = Math.max(1, visibleItems.value.length)
  const step = (Math.PI * 2) / n
  if (isMobileShelf.value && shelfEl.value) {
    shelfEl.value.scrollBy({ left: dir * 212, behavior: reduced.value ? 'auto' : 'smooth' })
    playPress('tap')
    haptic(6)
    return
  }
  if (reduced.value) {
    orbitAngle += dir * step
    applyOrbitTransforms()
  } else {
    velAngle += dir * step * 0.14
  }
  orbitTelemetry.pulse = 1
  playPress('tap')
  haptic(6)
}

function onPointerDown(e: PointerEvent) {
  if (isMobileShelf.value) return
  if (e.button !== 0 && e.pointerType === 'mouse') return
  clearTimeout(dragResetTimer)
  dragging.value = true
  dragMoved = false
  dragStartX = e.clientX
  dragStartAngle = orbitAngle
  velAngle = 0
}

function onPointerMove(e: PointerEvent) {
  if (isMobileShelf.value || !stageEl.value) return
  const r = stageEl.value.getBoundingClientRect()
  const nx = ((e.clientX - r.left) / Math.max(1, r.width)) * 2 - 1
  const ny = ((e.clientY - r.top) / Math.max(1, r.height)) * 2 - 1
  targetTiltY = Math.max(-1, Math.min(1, nx)) * 6.5
  targetTiltX = -Math.max(-1, Math.min(1, ny)) * 4.5

  if (dragging.value) {
    const dx = e.clientX - dragStartX
    if (Math.abs(dx) > 6) dragMoved = true
    const next = dragStartAngle - dx * 0.0046
    velAngle = (next - orbitAngle) * 0.65
    orbitAngle = next
    applyOrbitTransforms()
  }
}

function onPointerUp() {
  dragging.value = false
  if (dragMoved) {
    clearTimeout(dragResetTimer)
    dragResetTimer = setTimeout(() => { dragMoved = false }, 85)
  }
}

function onDocLeave(e: MouseEvent) {
  if (!e.relatedTarget) {
    dragging.value = false
    targetTiltX = 0
    targetTiltY = 0
  }
}

function onWinBlur() {
  dragging.value = false
  targetTiltX = 0
  targetTiltY = 0
}

function onWheel(e: WheelEvent) {
  if (isMobileShelf.value || reduced.value) return
  e.preventDefault()
  const delta = Math.abs(e.deltaX) > Math.abs(e.deltaY) ? e.deltaX : e.deltaY
  velAngle += delta * 0.00018
}

function onKeydown(e: KeyboardEvent) {
  if (document.querySelector('[data-overlay-open="true"]')) return
  const tag = (document.activeElement?.tagName || '').toLowerCase()
  if (tag === 'input' || tag === 'textarea' || tag === 'select') return
  if (e.key === 'ArrowRight') {
    e.preventDefault()
    stepOrbit(1)
  } else if (e.key === 'ArrowLeft') {
    e.preventDefault()
    stepOrbit(-1)
  } else if (e.key === 'Enter' && (document.activeElement === document.body || document.activeElement === stageEl.value)) {
    const cur = visibleItems.value[frontIdx.value]
    if (cur) {
      e.preventDefault()
      activate(cur, e)
    }
  }
}

function onPanelEnter(item: SpaceItem) {
  hoveredId.value = item.id
  clearTimeout(previewTimer)
  if (!isMobileShelf.value && !reduced.value && item.kind === 'video') {
    previewTimer = setTimeout(() => {
      if (hoveredId.value === item.id) previewId.value = item.id
    }, 240)
  }
}

function onPanelLeave(item: SpaceItem) {
  if (hoveredId.value === item.id) hoveredId.value = null
  if (previewId.value === item.id) previewId.value = null
  clearTimeout(previewTimer)
}

function onViperPoke() {
  viperRef.value?.triggerFlick()
  orbitTelemetry.pulse = 1
  playPress('tap')
  haptic(10)
}

function onShelfScroll() {
  if (!shelfEl.value) return
  const cards = shelfEl.value.querySelectorAll<HTMLElement>('.sp-shelf__card')
  if (!cards.length) return
  const centerX = shelfEl.value.scrollLeft + shelfEl.value.clientWidth * 0.5
  let best = 0
  let bestDist = Infinity
  cards.forEach((c, i) => {
    const d = Math.abs(c.offsetLeft + c.offsetWidth * 0.5 - centerX)
    if (d < bestDist) { bestDist = d; best = i }
  })
  emitFront(best)
}

function activate(item: SpaceItem, e: Event) {
  if (dragMoved) {
    e.preventDefault()
    return
  }
  playPress(item.kind === 'video' ? 'page' : 'tap')
  haptic(10)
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

function tick(now: number) {
  const dt = Math.min(0.05, Math.max(0.001, (now - lastNow) / 1000))
  lastNow = now

  orbitTelemetry.pulse *= Math.pow(0.05, dt)
  if (orbitTelemetry.pulse < 0.01) orbitTelemetry.pulse = 0

  if (!isMobileShelf.value) {
    tiltX += (targetTiltX - tiltX) * 0.08
    tiltY += (targetTiltY - tiltY) * 0.08

    if (!dragging.value) {
      const autoSpeed = calm.value ? 0.028 : 0.068
      if (!hoveredId.value && !reduced.value) {
        orbitAngle += dt * autoSpeed
      }
      orbitAngle += velAngle
      velAngle *= Math.pow(0.05, dt)

      // Gentle magnetic detent pulls nearest item cleanly toward front center when coasting stops
      if (Math.abs(velAngle) < 0.0005 && hoveredId.value === null && reduced.value) {
        velAngle = 0
      } else if (Math.abs(velAngle) < 0.0012 && !hoveredId.value) {
        velAngle = 0
      }
    }

    applyOrbitTransforms()
  }

  raf = requestAnimationFrame(tick)
}

watch(() => props.filter, () => {
  orbitAngle = 0
  velAngle = 0
  hoveredId.value = null
  previewId.value = null
  orbitTelemetry.pulse = 0.85
  nextTick(() => {
    if (isMobileShelf.value && shelfEl.value) {
      shelfEl.value.scrollTo({ left: 0, behavior: 'auto' })
      emitFront(0)
    } else {
      applyOrbitTransforms()
    }
  })
})

onMounted(() => {
  readMotionPrefs()
  updateStageSize()

  try {
    osMedia = window.matchMedia('(prefers-reduced-motion: reduce)')
    osMedia.addEventListener?.('change', readMotionPrefs)
  } catch { /* ignore */ }

  motionObserver = new MutationObserver(() => {
    readMotionPrefs()
    applyOrbitTransforms()
  })
  motionObserver.observe(document.documentElement, {
    attributes: true,
    attributeFilter: ['data-reduce-motion', 'data-motion']
  })

  if (typeof ResizeObserver !== 'undefined' && stageEl.value) {
    ro = new ResizeObserver(updateStageSize)
    ro.observe(stageEl.value)
  }
  window.addEventListener('resize', updateStageSize)
  window.addEventListener('keydown', onKeydown)
  document.addEventListener('mouseleave', onDocLeave)
  window.addEventListener('blur', onWinBlur)

  nextTick(() => {
    applyOrbitTransforms()
    emitFront(0)
  })

  lastNow = performance.now()
  raf = requestAnimationFrame(tick)
})

onBeforeUnmount(() => {
  cancelAnimationFrame(raf)
  clearTimeout(dragResetTimer)
  clearTimeout(previewTimer)
  ro?.disconnect()
  motionObserver?.disconnect()
  osMedia?.removeEventListener?.('change', readMotionPrefs)
  window.removeEventListener('resize', updateStageSize)
  window.removeEventListener('keydown', onKeydown)
  document.removeEventListener('mouseleave', onDocLeave)
  window.removeEventListener('blur', onWinBlur)
})
</script>

<template>
  <div
    ref="stageEl"
    class="sp3d"
    :class="{ 'is-dragging': dragging, 'is-mobile-shelf': isMobileShelf }"
    @pointerdown="onPointerDown"
    @pointermove="onPointerMove"
    @pointerup="onPointerUp"
    @pointercancel="onPointerUp"
    @wheel="onWheel"
  >
    <!-- Desktop 3D spatial orbit -->
    <div v-if="!isMobileShelf" ref="cameraEl" class="sp3d__camera">
      <!-- Subtle hairline orbital meridian track framing the studio silhouette -->
      <svg class="sp3d__track" viewBox="-700 -400 1400 800" aria-hidden="true">
        <ellipse
          ref="trackPathEl"
          cx="0"
          cy="-8"
          rx="520"
          ry="210"
          fill="none"
          stroke="currentColor"
          stroke-opacity="0.11"
          stroke-width="1"
          stroke-dasharray="4 10"
        />
      </svg>

      <!-- Sculpted, weight-painted 3D monochrome pit viper centerpiece -->
      <div class="sp3d__center">
        <EdViper3DHero
          ref="viperRef"
          :theme="theme.theme"
          :hovered-dek="hoveredDek"
          :orbit-telemetry="orbitTelemetry"
        />
        <button
          type="button"
          class="sp3d__poke"
          aria-label="Inspect 3D viper"
          @click.stop="onViperPoke"
        />
      </div>

      <!-- 3D Orbital Panels: all 8 films + About, Search, Settings -->
      <button
        v-for="item in visibleItems"
        :key="item.id"
        :ref="(el) => setPanelRef(item.id, el)"
        type="button"
        class="sp3d__panel"
        :class="[
          item.kind === 'video' ? 'sp3d__panel--video' : 'sp3d__panel--page',
          { 'is-hovered': hoveredId === item.id }
        ]"
        :aria-label="item.kind === 'video' ? `Watch ${item.title}` : `Open ${item.title}`"
        @pointerenter="onPanelEnter(item)"
        @pointerleave="onPanelLeave(item)"
        @focus="onPanelEnter(item)"
        @blur="onPanelLeave(item)"
        @click="activate(item, $event)"
      >
        <template v-if="item.kind === 'video'">
          <div class="sp3d__media">
            <img :src="item.poster" :alt="item.title" width="320" height="180" draggable="false" />
            <video
              v-if="previewId === item.id"
              :src="item.videoSrc"
              class="sp3d__preview"
              autoplay
              muted
              loop
              playsinline
              preload="none"
              aria-hidden="true"
            />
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

    <!-- Mobile crisp snap-scroll coverflow deck (zero overlap, 44px+ targets) -->
    <div v-else class="sp-mobile">
      <div class="sp-mobile__hero">
        <EdViper3DHero
          ref="viperRef"
          :theme="theme.theme"
          :hovered-dek="hoveredDek"
          :orbit-telemetry="orbitTelemetry"
        />
        <button
          type="button"
          class="sp3d__poke"
          aria-label="Inspect 3D viper"
          @click="onViperPoke"
        />
      </div>

      <div
        ref="shelfEl"
        class="sp-shelf"
        role="region"
        aria-label="Films and pages carousel"
        @scroll.passive="onShelfScroll"
      >
        <button
          v-for="item in visibleItems"
          :key="item.id"
          type="button"
          class="sp-shelf__card"
          :class="item.kind === 'video' ? 'sp-shelf__card--video' : 'sp-shelf__card--page'"
          :aria-label="item.kind === 'video' ? `Watch ${item.title}` : `Open ${item.title}`"
          @click="activate(item, $event)"
        >
          <template v-if="item.kind === 'video'">
            <div class="sp3d__media">
              <img :src="item.poster" :alt="item.title" width="320" height="180" draggable="false" />
              <span class="sp-shelf__play" aria-hidden="true">
                <svg viewBox="0 0 24 24" width="12" height="12"><path d="M8 5.5v13l10-6.5z" fill="currentColor" /></svg>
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
  perspective: 1450px;
  cursor: grab;
  touch-action: none;
  user-select: none;
}
.sp3d.is-dragging { cursor: grabbing; }
.sp3d.is-mobile-shelf {
  cursor: default;
  touch-action: pan-x pan-y;
  perspective: none;
}

.sp3d__camera {
  position: relative;
  width: 100%;
  height: 100%;
  transform-style: preserve-3d;
  display: grid;
  place-items: center;
  will-change: transform;
}

.sp3d__track {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  color: var(--ink);
  pointer-events: none;
  z-index: 2;
  transform: translate3d(0, 0, -40px);
}

.sp3d__center {
  position: relative;
  z-index: 20;
  transform: translate3d(0, 0, 0);
  pointer-events: none;
  display: grid;
  place-items: center;
}

.sp3d__center :deep(.v3d) {
  width: min(56vw, calc(100dvh - 256px), 470px);
}

.sp3d__poke {
  position: absolute;
  inset: 22%;
  border: 0;
  border-radius: 50%;
  background: transparent;
  cursor: pointer;
  pointer-events: auto;
}
.sp3d__poke:focus-visible {
  outline: 1px dashed color-mix(in srgb, var(--ink) 45%, transparent);
  outline-offset: 6px;
}

/* Sharp frosted architectural glass without per-card backdrop-filter (keeps preserve-3d crisp!) */
.sp3d__panel {
  --rim-alpha: 0.24;
  position: absolute;
  left: 50%;
  top: 50%;
  margin-left: -92px;
  margin-top: -69px;
  width: 184px;
  border-radius: 12px;
  border: 1px solid color-mix(in srgb, var(--ink) 22%, transparent);
  border-top-color: color-mix(in srgb, var(--ink) calc(var(--rim-alpha) * 100%), transparent);
  background:
    linear-gradient(
      145deg,
      color-mix(in srgb, var(--ink) 7%, var(--surface-elevated)) 0%,
      color-mix(in srgb, var(--surface-elevated) 95%, transparent) 100%
    );
  color: var(--ink);
  padding: 6px;
  text-align: left;
  cursor: pointer;
  transform-style: preserve-3d;
  backface-visibility: visible;
  will-change: transform, opacity;
  box-shadow: 0 18px 46px -14px rgba(0, 0, 0, 0.78);
  transition: border-color 180ms ease, box-shadow 220ms ease;
}
:global(html[data-theme="light"] .sp3d__panel) {
  box-shadow: 0 16px 38px -14px rgba(0, 0, 0, 0.22);
}
.sp3d__panel.is-hovered {
  border-color: var(--ink);
  box-shadow: 0 28px 68px -14px rgba(0, 0, 0, 0.92);
}
:global(html[data-theme="light"] .sp3d__panel.is-hovered) {
  box-shadow: 0 24px 54px -12px rgba(0, 0, 0, 0.34);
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
.sp3d__media img,
.sp3d__preview {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}
.sp3d__preview {
  position: absolute;
  inset: 0;
  animation: sp-fade-in 260ms ease both;
}
@keyframes sp-fade-in {
  from { opacity: 0; }
  to { opacity: 1; }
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
  font: 600 11.5px/1.22 var(--font-ui);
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
  height: 112px;
  display: grid;
  place-items: center;
  padding: 12px;
  text-align: center;
}
@media (max-width: 1360px) and (min-width: 761px) {
  .sp3d__panel {
    width: 162px;
    margin-left: -81px;
    margin-top: -62px;
  }
  .sp3d__panel--page {
    height: 102px;
  }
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

/* ── Mobile Coverflow Shelf (<= 760px) ───────────────────────────── */
.sp-mobile {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: space-between;
  padding: 6px 0 12px;
  gap: 6px;
  overflow: hidden;
}

.sp-mobile__hero {
  position: relative;
  flex: 1 1 auto;
  min-height: 0;
  width: 100%;
  display: grid;
  place-items: center;
}

.sp-mobile__hero :deep(.v3d) {
  width: min(86vw, calc(100dvh - 308px), 340px);
}

.sp-shelf {
  flex: 0 0 auto;
  width: 100%;
  display: flex;
  align-items: stretch;
  gap: 12px;
  overflow-x: auto;
  overflow-y: hidden;
  scroll-snap-type: x mandatory;
  padding: 4px 18px 8px;
  scrollbar-width: none;
  -webkit-overflow-scrolling: touch;
}
.sp-shelf::-webkit-scrollbar { display: none; }

.sp-shelf__card {
  flex: 0 0 198px;
  min-height: 148px;
  scroll-snap-align: center;
  border-radius: 12px;
  border: 1px solid var(--line-strong);
  background: var(--surface-elevated);
  color: var(--ink);
  padding: 7px;
  display: grid;
  gap: 7px;
  text-align: left;
  cursor: pointer;
  box-shadow: 0 12px 28px -12px rgba(0, 0, 0, 0.55);
  transition: transform 160ms ease, border-color 160ms ease;
}
:global(html[data-theme="light"] .sp-shelf__card) {
  box-shadow: 0 10px 24px -12px rgba(0, 0, 0, 0.16);
}
.sp-shelf__card:active {
  transform: scale(0.97);
  border-color: var(--ink);
}
.sp-shelf__card--page {
  flex: 0 0 144px;
  place-items: center;
  text-align: center;
  padding: 14px;
}
.sp-shelf__play {
  position: absolute;
  right: 7px;
  bottom: 7px;
  width: 24px;
  height: 24px;
  border-radius: 50%;
  background: rgba(255, 255, 255, 0.94);
  color: #000;
  display: grid;
  place-items: center;
}

@media (max-width: 380px) {
  .sp-mobile__hero :deep(.v3d) {
    width: min(82vw, calc(100dvh - 294px), 275px);
  }
  .sp-shelf__card {
    flex: 0 0 184px;
    min-height: 138px;
  }
  .sp-shelf__card--page {
    flex: 0 0 132px;
  }
}
</style>
