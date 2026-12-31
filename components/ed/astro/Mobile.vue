<script setup lang="ts">
/**
 * A hanging mobile: things on threads that sway in a breeze, swing when you brush
 * past them and drop lower when picked. Each one appears once.
 */
import type { Graha } from '~/utils/astro/engine'
import type { BuddyKind } from '~/utils/astro/cast'

export interface Charm { key: string; label?: string; kind?: BuddyKind; planet?: Graha; glum?: boolean; fill?: string; aria?: string }
const props = defineProps<{ items: ReadonlyArray<Charm>; active?: number }>()
defineEmits<{ pick: [number] }>()

/** Neighbours hang at very different lengths, so they never bump into each other. */
const DROPS = [0.03, 0.64, 0.12, 0.7, 0, 0.55]
const hangs = ref<HTMLElement[]>([])
const swing = DROPS.map((_, i) => ({ a: 0, v: (i % 2 ? 1 : -1) * 6 }))
let frame = 0, last = 0, px: number | null = null

const still = () => matchMedia('(prefers-reduced-motion: reduce)').matches || document.documentElement.dataset.reduceMotion === 'on'
function step(t: number) {
  const dt = Math.min(0.033, (t - (last || t)) / 1000)
  last = t
  hangs.value.forEach((el, i) => {
    const s = swing[i]!
    // A pendulum with a little friction and an uneven breeze. Longer threads swing slower.
    const pull = 16 - (DROPS[i] ?? 0) * 9
    const breeze = Math.sin(t / 900 + i * 1.9) * 9 + Math.sin(t / 370 + i * 4.1) * 4
    s.v += (-pull * s.a - 0.9 * s.v + breeze) * dt
    // The longer the thread, the smaller the angle, so nothing swings off the edge.
    const reach = Math.min(28, (Math.asin(Math.min(1, 14 / Math.max(14, el.offsetHeight))) * 180) / Math.PI)
    s.a = Math.max(-reach, Math.min(reach, s.a + s.v * dt))
    if (Math.abs(s.a) === reach) s.v *= 0.5
    el.style.rotate = `${s.a.toFixed(2)}deg`
  })
  frame = requestAnimationFrame(step)
}
/** A finger or pointer passing by pushes whatever it crosses. */
function brush(e: PointerEvent) {
  const dx = px === null ? 0 : e.clientX - px
  px = e.clientX
  hangs.value.forEach((el, i) => {
    const box = el.querySelector('.mo__charm')!.getBoundingClientRect()
    if (Math.abs(e.clientX - box.x - box.width / 2) < box.width && Math.abs(e.clientY - box.y - box.height / 2) < box.height) swing[i]!.v -= dx * 2.2
  })
}
function kick(i: number) { swing[i]!.v += (Math.random() < 0.5 ? -1 : 1) * 50 }
onMounted(() => { if (!still()) frame = requestAnimationFrame(step) })
onBeforeUnmount(() => cancelAnimationFrame(frame))
</script>

<template>
  <div class="mo" data-noswipe :style="{ '--n': props.items.length }" @pointermove="brush" @pointerleave="px = null">
    <i class="mo__bar" />
    <div
      v-for="(c, i) in items" :key="c.key" ref="hangs" class="mo__hang" :class="{ 'is-on': active === i }"
      :style="{ '--at': (i + 0.5) / items.length, '--d': (DROPS[i % DROPS.length]! + (active === i ? 0.16 : 0)) }"
    >
      <i class="mo__thread" />
      <button type="button" class="mo__charm" :aria-pressed="active === i" :aria-label="c.aria ?? c.label" @click="kick(i); $emit('pick', i)">
        <EdAstroBuddy v-if="c.kind" :kind="c.kind" :planet="c.planet" :glum="c.glum" />
        <span v-else class="mo__tag" :style="{ background: c.fill }">{{ c.label }}</span>
        <span v-if="c.kind && c.label" class="mo__label">{{ c.label }}</span>
      </button>
    </div>
  </div>
</template>

<style scoped>
.mo { --size: min(68px, 17vw, 9.5dvh); position: relative; width: 100%; min-height: 200px; overflow-x: clip; container-type: size; touch-action: pan-y; }
.mo__bar { position: absolute; top: 0; left: calc(18px + (100% - 36px) * 0.5 / var(--n)); right: calc(18px + (100% - 36px) * 0.5 / var(--n)); height: 4px; border-radius: 4px; background: #17181b; }
.mo__hang { position: absolute; top: 2px; left: calc(18px + (100% - 36px) * var(--at)); display: flex; flex-direction: column; align-items: center; width: var(--size); margin-left: calc(var(--size) / -2); transform-origin: 50% 0; pointer-events: none; }
.mo__thread { width: 1.5px; height: max(8px, calc((100cqh - var(--size) - 44px) * var(--d))); background: #17181b; transition: height 600ms cubic-bezier(0.3, 1.6, 0.4, 1); }
.mo__charm { position: relative; display: grid; justify-items: center; width: var(--size); padding: 0; border: 0; border-radius: 16px; background: none; color: #17181b; cursor: pointer; pointer-events: auto; transform-origin: 50% 0; transition: scale 500ms cubic-bezier(0.3, 1.8, 0.4, 1); }
.is-on { z-index: 1; }
.is-on .mo__charm { scale: 1.22; }
.mo__tag { display: grid; place-items: center; width: var(--size); aspect-ratio: 1; border: 2.5px solid #17181b; border-radius: 50%; font: 500 clamp(10.5px, 3.1vw, 13px)/1 var(--font-ui); }
.is-on .mo__tag { background: #17181b !important; color: #fdfbf5; }
.mo__label { width: max-content; max-width: calc(var(--size) * 1.4); margin-top: 2px; font: 500 11px/1.15 var(--font-ui); text-align: center; }
.is-on .mo__label { font-weight: 700; }
@media (max-height: 660px) { .mo { --size: min(48px, 14vw); min-height: 180px; } }
@media (prefers-reduced-motion: reduce) { .mo__thread, .mo__charm { transition: none; } }
</style>
