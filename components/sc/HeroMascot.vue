<script setup lang="ts">
const props = withDefaults(defineProps<{
  activeArt?: string
  activeAlt?: string
  activeCaption?: string
}>(), {
  activeArt: '/art/hero-mascot.jpg',
  activeAlt: 'Watercolor illustration of a golden coiled Entertrainer snake in round glasses perched on pastel books',
  activeCaption: ''
})

const { boop, hover } = usePlayfulSfx()

const NOTES = [
  'Keep each screen focused on one clear idea.',
  'Entertrainer is not a typo.',
  'Spacing practice beats cramming every time.',
  'Hover any chapter below to glimpse its plate.',
  'Good learning feels like quiet discovery.',
  'Design Rise 360 blocks visually, no HTML needed.'
]

const noteIdx = ref(-1)
const showNote = ref(false)
const bouncing = ref(false)
const tilt = reactive({ x: 0, y: 0 })
const specks = ref<{ id: number; x: number; y: number; color: string; r: number }[]>([])
let noteTimer: ReturnType<typeof setTimeout> | undefined
let speckSeq = 0

const isMascot = computed(() => props.activeArt === '/art/hero-mascot.jpg')
const visibleCaption = computed(() => {
  if (props.activeCaption) return props.activeCaption
  if (showNote.value) return NOTES[Math.max(0, noteIdx.value)] ?? NOTES[0]!
  return ''
})

function onMove(e: PointerEvent) {
  const el = e.currentTarget as HTMLElement
  const r = el.getBoundingClientRect()
  const nx = (e.clientX - r.left) / Math.max(1, r.width) - 0.5
  const ny = (e.clientY - r.top) / Math.max(1, r.height) - 0.5
  tilt.y = nx * 9
  tilt.x = -ny * 7
}

function onLeave() {
  tilt.x = 0
  tilt.y = 0
}

function onTap() {
  boop()
  noteIdx.value = (noteIdx.value + 1) % NOTES.length
  showNote.value = true
  bouncing.value = false
  requestAnimationFrame(() => { bouncing.value = true })

  // Soft watercolor pigment specks on click
  const colors = ['#F67499', '#9DC4DA', '#84A99C', '#E9B949', '#EF99B1']
  const fresh = Array.from({ length: 8 }, (_, i) => {
    const ang = (Math.PI * 2 * i) / 8 + Math.random() * 0.45
    const dist = 70 + Math.random() * 48
    return {
      id: ++speckSeq,
      x: Math.cos(ang) * dist,
      y: Math.sin(ang) * dist - 10,
      color: colors[i % colors.length]!,
      r: 3 + Math.random() * 3.5
    }
  })
  specks.value = fresh
  setTimeout(() => { specks.value = [] }, 720)

  clearTimeout(noteTimer)
  noteTimer = setTimeout(() => { showNote.value = false }, 3800)
}

onBeforeUnmount(() => clearTimeout(noteTimer))
</script>

<template>
  <div class="hm-stage">
    <button
      type="button"
      class="hm-frame"
      :class="{ 'is-bouncing': bouncing }"
      :style="{ transform: `perspective(1000px) rotateX(${tilt.x}deg) rotateY(${tilt.y}deg)` }"
      :aria-label="isMascot ? 'Tap the Entertrainer illustration for a short learning note' : props.activeAlt"
      @pointermove="onMove"
      @pointerenter="hover()"
      @pointerleave="onLeave"
      @click="onTap"
      @animationend="bouncing = false"
    >
      <Transition name="plate" mode="out-in">
        <img
          :key="props.activeArt"
          :src="props.activeArt"
          :alt="props.activeAlt"
          width="540"
          height="420"
          class="hm-img"
        />
      </Transition>

      <span
        v-for="s in specks"
        :key="s.id"
        class="hm-speck"
        :style="{
          '--tx': `${s.x}px`,
          '--ty': `${s.y}px`,
          background: s.color,
          width: `${s.r * 2}px`,
          height: `${s.r * 2}px`
        }"
        aria-hidden="true"
      />
    </button>

    <div class="hm-caption-slot" aria-live="polite">
      <Transition name="note" mode="out-in">
        <p v-if="visibleCaption" :key="visibleCaption" class="hm-caption">
          {{ visibleCaption }}
        </p>
        <p v-else key="hint" class="hm-hint">
          Tap illustration for a note
        </p>
      </Transition>
    </div>
  </div>
</template>

<style scoped>
.hm-stage {
  position: relative;
  display: grid;
  justify-items: center;
  width: min(100%, 420px);
  margin: 0 auto;
  gap: 6px;
}

.hm-frame {
  position: relative;
  border: 0;
  padding: 0;
  background: transparent;
  cursor: pointer;
  width: 100%;
  aspect-ratio: 6 / 5;
  display: grid;
  place-items: center;
  transition: transform 0.36s var(--sc-ease);
  animation: hm-breathe 6.2s ease-in-out infinite;
  -webkit-tap-highlight-color: transparent;
}
.hm-frame:focus-visible {
  outline: 1.5px solid #C23B65;
  outline-offset: 8px;
  border-radius: 20px;
  box-shadow: none;
}

.hm-frame.is-bouncing {
  animation: hm-settle 0.56s var(--sc-ease);
}

.hm-img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  display: block;
  mix-blend-mode: multiply;
  user-select: none;
  pointer-events: none;
}

.hm-speck {
  position: absolute;
  left: 50%;
  top: 48%;
  border-radius: 50%;
  pointer-events: none;
  opacity: 0.72;
  animation: hm-drift 0.72s cubic-bezier(0.22, 1, 0.36, 1) forwards;
}

.hm-caption-slot {
  min-height: 24px;
  display: grid;
  place-items: center;
  text-align: center;
}

.hm-caption {
  margin: 0;
  font-family: var(--font-sc-display);
  font-style: italic;
  font-size: 14px;
  line-height: 1.4;
  color: #C23B65;
}

.hm-hint {
  margin: 0;
  font-family: var(--font-sc-mono);
  font-size: 10.5px;
  letter-spacing: 0.04em;
  color: #655A63;
  opacity: 0.6;
}

.plate-enter-active,
.plate-leave-active {
  transition: opacity 0.28s ease, transform 0.34s var(--sc-ease);
}
.plate-enter-from { opacity: 0; transform: scale(0.97); }
.plate-leave-to { opacity: 0; transform: scale(1.015); }

.note-enter-active,
.note-leave-active {
  transition: opacity 0.24s ease, transform 0.24s var(--sc-ease);
}
.note-enter-from { opacity: 0; transform: translateY(4px); }
.note-leave-to { opacity: 0; transform: translateY(-4px); }

@keyframes hm-breathe {
  0%, 100% { translate: 0 0; }
  50% { translate: 0 -7px; }
}
@keyframes hm-settle {
  0% { scale: 1 1; }
  28% { scale: 1.05 0.96; }
  62% { scale: 0.985 1.02; }
  100% { scale: 1 1; }
}
@keyframes hm-drift {
  0% { transform: translate(-50%, -50%) scale(0.4); opacity: 0.85; }
  100% { transform: translate(calc(-50% + var(--tx)), calc(-50% + var(--ty))) scale(1); opacity: 0; }
}

@media (prefers-reduced-motion: reduce) {
  .hm-frame,
  .hm-frame.is-bouncing { animation: none; }
}
html[data-reduce-motion="on"] .hm-frame,
html[data-reduce-motion="on"] .hm-frame.is-bouncing { animation: none; }
</style>
