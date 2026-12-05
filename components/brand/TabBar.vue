<script setup lang="ts">
/**
 * Apple-grade liquid-glass sliding bottom navigation bar (mobile <= 860px).
 * Supports both instant tap AND smooth horizontal thumb-slide across the bar:
 * drag your finger across Home · Elevate · Empower · Engage · About and the
 * glowing pill tracks your thumb continuously with haptic detents, shifting
 * pages seamlessly on release.
 */
const TABS = [
  { href: '/', label: 'Home', icon: 'home' },
  { href: '/elevate', label: 'Elevate', icon: 'watch' },
  { href: '/empower', label: 'Empower', icon: 'skills' },
  { href: '/engage', label: 'Engage', icon: 'play' },
  { href: '/about', label: 'About', icon: 'me' }
]
const route = useRoute()
const router = useRouter()
const barRef = ref<HTMLElement | null>(null)

const active = computed(() => {
  const p = route.path
  if (p === '/') return 0
  if (p.startsWith('/elevate')) return 1
  if (p.startsWith('/empower')) return 2
  if (p.startsWith('/engage')) return 3
  if (p.startsWith('/about')) return 4
  return 0
})

const dragging = ref(false)
const dragFloat = ref(0) // continuous 0..4 position while dragging
const previewIdx = ref(-1)

const pillPos = computed(() => (dragging.value ? dragFloat.value : active.value))
const visualIdx = computed(() => (dragging.value && previewIdx.value >= 0 ? previewIdx.value : active.value))

function indexFromClientX(clientX: number): { flt: number; idx: number } {
  const el = barRef.value
  if (!el) return { flt: active.value, idx: active.value }
  const rect = el.getBoundingClientRect()
  const innerW = Math.max(1, rect.width - 8)
  const rel = Math.max(0, Math.min(innerW, clientX - rect.left - 4))
  const slotW = innerW / TABS.length
  const flt = Math.max(0, Math.min(TABS.length - 1, (rel - slotW / 2) / slotW))
  const idx = Math.max(0, Math.min(TABS.length - 1, Math.floor(rel / slotW)))
  return { flt, idx }
}

let startX = 0
let moved = false

function onPointerDown(e: PointerEvent) {
  if (e.button !== 0 && e.pointerType === 'mouse') return
  startX = e.clientX
  moved = false
  barRef.value?.setPointerCapture?.(e.pointerId)
}

function onPointerMove(e: PointerEvent) {
  if (!barRef.value?.hasPointerCapture?.(e.pointerId)) return
  if (Math.abs(e.clientX - startX) > 7) moved = true
  if (!moved) return
  dragging.value = true
  const { flt, idx } = indexFromClientX(e.clientX)
  dragFloat.value = flt
  if (idx !== previewIdx.value) {
    previewIdx.value = idx
    haptic(6)
  }
}

function onPointerUp(e: PointerEvent) {
  if (barRef.value?.hasPointerCapture?.(e.pointerId)) {
    barRef.value.releasePointerCapture(e.pointerId)
  }
  if (!dragging.value) return
  const target = TABS[previewIdx.value]
  dragging.value = false
  previewIdx.value = -1
  if (target && target.href !== route.path) {
    haptic(10)
    void router.push(target.href)
  }
}

function tap(i: number) {
  if (moved) return
  haptic(i === active.value ? [4, 24, 4] : 8)
  if (i === active.value) window.scrollTo({ top: 0, behavior: motionLevel() === 'off' ? 'auto' : 'smooth' })
}
</script>

<template>
  <nav
    ref="barRef"
    class="tb"
    :class="{ 'is-dragging': dragging }"
    aria-label="Sections"
    @pointerdown="onPointerDown"
    @pointermove="onPointerMove"
    @pointerup="onPointerUp"
    @pointercancel="onPointerUp"
  >
    <span
      class="tb__pill"
      :class="{ 'is-dragging': dragging }"
      :style="{ '--i': pillPos }"
      aria-hidden="true"
    />
    <NuxtLink
      v-for="(t, i) in TABS"
      :key="t.href"
      :to="t.href"
      class="tb__tab"
      :class="{ 'is-lit': visualIdx === i }"
      :aria-current="active === i ? 'page' : undefined"
      draggable="false"
      @click="tap(i)"
    >
      <svg viewBox="0 0 24 24" class="tb__ico" aria-hidden="true">
        <g fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">
          <template v-if="t.icon === 'home'">
            <circle cx="12" cy="13" r="4.2" /><path d="M3 20h18M12 3.5v2M4.8 8l1.4 1.4M19.2 8l-1.4 1.4" />
          </template>
          <template v-else-if="t.icon === 'watch'">
            <rect x="3" y="5" width="18" height="14" rx="3" /><polygon points="10,9 15.5,12 10,15" fill="currentColor" stroke="none" />
          </template>
          <template v-else-if="t.icon === 'skills'">
            <path d="M12 3l2.6 5.4L20 11l-5.4 2.6L12 19l-2.6-5.4L4 11l5.4-2.6z" />
          </template>
          <template v-else-if="t.icon === 'play'">
            <rect x="4" y="15" width="16" height="4" rx="1.5" /><rect x="6" y="10" width="12" height="4" rx="1.5" /><rect x="8" y="5" width="8" height="4" rx="1.5" />
          </template>
          <template v-else>
            <circle cx="12" cy="8.5" r="3.8" /><path d="M4.5 20c1-3.8 4-5.6 7.5-5.6s6.5 1.8 7.5 5.6" />
          </template>
        </g>
      </svg>
      <span class="tb__label">{{ t.label }}</span>
    </NuxtLink>
  </nav>
</template>

<style scoped>
.tb { display: none; }
@media (max-width: 860px) {
  .tb {
    position: fixed;
    left: 12px;
    right: 12px;
    bottom: calc(12px + env(safe-area-inset-bottom, 0px));
    z-index: 8000;
    display: grid;
    grid-template-columns: repeat(5, 1fr);
    height: 64px;
    padding: 0 4px;
    background: color-mix(in srgb, var(--br-ink) 84%, transparent);
    -webkit-backdrop-filter: blur(22px) saturate(1.8);
    backdrop-filter: blur(22px) saturate(1.8);
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 999px;
    color: var(--br-paper);
    box-shadow: 0 14px 36px -10px rgba(0, 0, 0, 0.48), inset 0 1px 0 rgba(255, 255, 255, 0.12);
    touch-action: pan-y;
    user-select: none;
    view-transition-name: tabbar;
  }
}
.tb__tab {
  position: relative;
  z-index: 2;
  display: grid;
  justify-items: center;
  align-content: center;
  gap: 3px;
  min-height: 48px;
  color: rgba(247, 241, 228, 0.72);
  text-decoration: none;
  -webkit-tap-highlight-color: transparent;
  transition: color 0.22s ease, transform 0.18s cubic-bezier(0.22, 1, 0.36, 1);
}
.tb__tab.is-lit { color: #12110F; }
.tb__ico { width: 22px; height: 22px; transition: transform 0.32s cubic-bezier(0.34, 1.56, 0.64, 1); }
.tb__tab.is-lit .tb__ico { transform: translateY(-1px) scale(1.08); }
.tb__label { font: 600 10.5px/1 var(--font-ui); letter-spacing: 0.015em; }
.tb__pill {
  position: absolute;
  top: 5px;
  bottom: 5px;
  left: 4px;
  z-index: 1;
  width: calc((100% - 8px) / 5);
  border-radius: 999px;
  background: var(--br-sun, #FFD43B);
  box-shadow: 0 4px 14px rgba(255, 212, 59, 0.35);
  transform: translateX(calc(var(--i) * 100%));
  transition: transform 0.44s cubic-bezier(0.32, 1.28, 0.48, 1), scale 0.2s ease;
  will-change: transform;
}
.tb__pill.is-dragging {
  transition: none;
  scale: 1.04 0.96;
}
@media (prefers-reduced-motion: reduce) {
  .tb__pill, .tb__ico { transition: none; }
}
</style>
