<script lang="ts">
import type { Graha } from '~/utils/astro/engine'
import type { BuddyKind } from '~/utils/astro/cast'

export interface Charm { key: string; label: string; kind?: BuddyKind; planet?: Graha; glum?: boolean; shape?: string; aria?: string }
/** Half the width of each arm, as a share of the whole. The faces never share a column with the arm above. */
const REACH = [0.365, 0.13, 0.365]
/** Where along the width something hangs, so a speech panel can point at it. */
export const hangsAt = (i: number) => 0.5 + (i % 2 ? 1 : -1) * REACH[Math.floor(i / 2)]!
</script>

<script setup lang="ts">
/**
 * A balanced mobile. Arched arms hang from one cord with something on each end; they
 * tip under the weight of whoever is picked, sway in a breeze and swing when brushed.
 */
const props = defineProps<{ items: ReadonlyArray<Charm>; active?: number }>()
defineEmits<{ pick: [number] }>()

/** How far down its own drawing each shape begins, so the thread always meets it. */
const TOP: Record<string, number> = { star: 5, moon: 11, dawn: 23, pair: 33, half: 15, coil: 19, planet: 13 }
const topOf = (c: Charm) => (!c.kind ? (c.shape === 'Love' ? 23 : 9) : c.planet === 'Moon' ? 11 : c.planet === 'Rahu' ? 19 : c.planet === 'Sun' ? 3 : TOP[c.kind]!)

const root = ref<HTMLElement>()
const arms = ref<SVGPathElement>()
const threads = ref<SVGPathElement>()
const knots = ref<SVGPathElement>()
const hung = ref<HTMLElement[]>([])
const size = ref(70)
let W = 0, H = 0, frame = 0, last = 0, px: number | null = null
const swing = Array.from({ length: 6 }, (_, i) => ({ a: 0, v: (i % 2 ? 1 : -1) * 0.5, k: 1 }))
const tilt = Array.from({ length: 3 }, () => ({ a: 0, v: 0 }))
const still = () => matchMedia('(prefers-reduced-motion: reduce)').matches || document.documentElement.dataset.reduceMotion === 'on'

function measure() {
  W = root.value!.clientWidth; H = root.value!.clientHeight
  size.value = Math.max(40, props.items.length > 2 ? Math.min(W * 0.235, (H - 52) / 4.25, 108) : Math.min(W * 0.27, (H - 34) / 1.8, 108))
  draw()
}
const n = (v: number) => v.toFixed(1)
function draw() {
  const s = size.value, many = props.items.length > 2
  const spare = Math.max(0, H - (many ? 4.25 * s + 48 : 1.75 * s + 26))
  const pivots = many ? [6 + spare * 0.25, 0.8 * s + spare * 0.4, 2.3 * s + 18 + spare * 0.65] : [6 + spare * 0.4]
  let wire = `M${n(W / 2)} -20V${n(pivots.at(-1)!)}`, arm = '', knot = ''
  pivots.forEach((y, k) => {
    const L = (many ? REACH[k]! : 0.24) * W, sag = many && k === 1 ? s * 0.12 : s * 0.2
    const cos = Math.cos(tilt[k]!.a), sin = Math.sin(tilt[k]!.a)
    const at = (x: number, d: number) => ({ x: W / 2 + x * cos - d * sin, y: y + x * sin + d * cos })
    const l = at(-L, sag), r = at(L, sag), c = at(0, -sag)
    arm += `M${n(l.x)} ${n(l.y)}Q${n(c.x)} ${n(c.y)} ${n(r.x)} ${n(r.y)}`
    knot += `M${n(W / 2 - 4)} ${n(y)}a4 4 0 1 0 8 0a4 4 0 1 0 -8 0`
    ;[l, r].forEach((end, side) => {
      const i = k * 2 + side, el = hung.value[i], one = swing[i]!
      if (!el) return
      const len = s * (0.18 + ((k + side) % 2 ? 0.26 : 0))
      const x = end.x + Math.sin(one.a) * len, down = end.y + Math.cos(one.a) * len
      // The thread runs on a little way behind the shape, so breathing never opens a gap.
      wire += `M${n(end.x)} ${n(end.y)}L${n(x + Math.sin(one.a) * 7)} ${n(down + Math.cos(one.a) * 7)}`
      el.style.transform = `translate(${n(x - s / 2)}px, ${n(down)}px) rotate(${(-one.a).toFixed(3)}rad) scale(${one.k.toFixed(3)})`
    })
  })
  arms.value?.setAttribute('d', arm); threads.value?.setAttribute('d', wire); knots.value?.setAttribute('d', knot)
}
const lean = (k: number) => (props.active === undefined || props.active < 0 || Math.floor(props.active / 2) !== k ? 0 : props.active % 2 ? 0.13 : -0.13)
function step(t: number) {
  const dt = Math.min(0.033, (t - (last || t)) / 1000)
  last = t
  tilt.forEach((arm, k) => {
    arm.v += ((lean(k) - arm.a) * 26 - arm.v * 2.2 + Math.sin(t / 1300 + k * 2.1) * 0.35) * dt
    arm.a += arm.v * dt
  })
  swing.forEach((one, i) => {
    // A pendulum, stirred by its arm and an uneven breeze.
    one.v += (-20 * one.a - 1.3 * one.v - tilt[i >> 1]!.v * 1.5 + Math.sin(t / 900 + i * 1.9) * 0.5 + Math.sin(t / 410 + i * 4.1) * 0.25) * dt
    one.a = Math.max(-0.42, Math.min(0.42, one.a + one.v * dt))
    one.k += ((props.active === i ? 1.16 : 1) - one.k) * Math.min(1, dt * 9)
  })
  draw()
  frame = requestAnimationFrame(step)
}
function settle() {
  tilt.forEach((arm, k) => { arm.a = lean(k) })
  swing.forEach((one, i) => { one.a = 0; one.k = props.active === i ? 1.16 : 1 })
  draw()
}
/** A finger or pointer passing by pushes whatever it crosses. */
function brush(e: PointerEvent) {
  const dx = px === null ? 0 : e.clientX - px
  px = e.clientX
  if (!dx) return
  hung.value.forEach((el, i) => {
    const box = el.getBoundingClientRect()
    if (Math.abs(e.clientX - box.x - box.width / 2) < box.width * 0.7 && Math.abs(e.clientY - box.y - box.height / 2) < box.height * 0.7) swing[i]!.v += Math.max(-0.5, Math.min(0.5, dx * 0.05))
  })
}
let sizer: ResizeObserver | undefined
onMounted(() => {
  sizer = new ResizeObserver(measure)
  sizer.observe(root.value!)
  measure()
  if (still()) settle()
  else frame = requestAnimationFrame(step)
})
watch(() => props.active, () => { if (still()) settle() }, { flush: 'post' })
onBeforeUnmount(() => { cancelAnimationFrame(frame); sizer?.disconnect() })
</script>

<template>
  <div ref="root" class="mo" data-noswipe @pointermove="brush" @pointerleave="px = null">
    <svg class="mo__wire" aria-hidden="true" fill="none" stroke="#17181B" stroke-linecap="round">
      <path ref="threads" stroke-width="1.6" />
      <path ref="arms" stroke-width="3.4" />
      <path ref="knots" fill="#17181B" stroke="none" />
    </svg>
    <button
      v-for="(c, i) in items" :key="c.key" ref="hung" type="button" class="mo__charm" :class="{ 'is-on': active === i }"
      :style="{ width: `${size}px` }" :aria-pressed="active === undefined ? undefined : active === i" :aria-label="c.aria ?? c.label" @click="$emit('pick', i)"
    >
      <span class="mo__body" :style="{ marginTop: `${(-topOf(c) * size) / 100}px` }">
        <EdAstroBuddy v-if="c.kind" :kind="c.kind" :planet="c.planet" :glum="c.glum" />
        <EdAstroEmblem v-else :name="c.shape!" />
      </span>
      <span class="mo__label">{{ c.label }}</span>
    </button>
  </div>
</template>

<style scoped>
.mo { position: relative; width: 100%; min-height: 150px; touch-action: pan-y; animation: lower 0.8s cubic-bezier(0.2, 1.3, 0.4, 1); }
.mo__wire { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; pointer-events: none; }
.mo__charm { position: absolute; top: 0; left: 0; display: flex; flex-direction: column; align-items: center; padding: 0; border: 0; border-radius: 18px; background: none; color: #17181b; cursor: pointer; transform-origin: 50% 0; will-change: transform; }
.mo__charm.is-on { z-index: 1; }
.mo__body { display: block; width: 100%; }
/* These hang, so they stretch and lean from the top. */
.mo__body :deep(:is(.bd__all, .bd__lean)) { transform-origin: 50% 0; }
.mo__label { width: max-content; margin-top: -1px; padding: 2px 8px; border-radius: 999px; background: #f4f1e8; font: 500 12px/1.2 var(--font-ui); }
.is-on .mo__label { background: #17181b; color: #fdfbf5; }
@keyframes lower { from { transform: translateY(-46px); opacity: 0; } }
@media (max-height: 660px) { .mo__label { font-size: 11px; padding: 1px 6px; } }
@media (prefers-reduced-motion: reduce) { .mo { animation: none; } }
</style>
