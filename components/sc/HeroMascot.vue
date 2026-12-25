<script setup lang="ts">
const { boop, hover } = usePlayfulSfx()

const QUIPS = [
  'Boop! Keep slides under 4 chunks.',
  'Entertrainer is not a typo.',
  'Spacing beats cramming every time.',
  'Click any card below to explore!',
  'Good learning feels like play.',
  'Build Rise blocks without HTML!'
]

const quipIdx = ref(-1)
const showBubble = ref(false)
const bouncing = ref(false)
const tilt = reactive({ x: 0, y: 0 })
const bursts = ref<{ id: number; x: number; y: number; color: string; r: number }[]>([])
let bubbleTimer: ReturnType<typeof setTimeout> | undefined
let burstSeq = 0

const activeQuip = computed(() => QUIPS[Math.max(0, quipIdx.value)] ?? QUIPS[0]!)

function onMove(e: PointerEvent) {
  const el = e.currentTarget as HTMLElement
  const r = el.getBoundingClientRect()
  const nx = (e.clientX - r.left) / Math.max(1, r.width) - 0.5
  const ny = (e.clientY - r.top) / Math.max(1, r.height) - 0.5
  tilt.y = nx * 14
  tilt.x = -ny * 10
}

function onLeave() {
  tilt.x = 0
  tilt.y = 0
}

function onBoop() {
  boop()
  quipIdx.value = (quipIdx.value + 1) % QUIPS.length
  showBubble.value = true
  bouncing.value = false
  requestAnimationFrame(() => { bouncing.value = true })

  // Burst playful pastel confetti dots around mascot
  const colors = ['#F67499', '#8FCAF0', '#34D1BF', '#FFD43B', '#EF99B1']
  const fresh = Array.from({ length: 10 }, (_, i) => {
    const ang = (Math.PI * 2 * i) / 10 + Math.random() * 0.4
    const dist = 78 + Math.random() * 54
    return {
      id: ++burstSeq,
      x: Math.cos(ang) * dist,
      y: Math.sin(ang) * dist - 14,
      color: colors[i % colors.length]!,
      r: 6 + Math.random() * 6
    }
  })
  bursts.value = fresh
  setTimeout(() => { bursts.value = [] }, 650)

  clearTimeout(bubbleTimer)
  bubbleTimer = setTimeout(() => { showBubble.value = false }, 3400)
}

onBeforeUnmount(() => clearTimeout(bubbleTimer))
</script>

<template>
  <div class="hm-stage">
    <button
      type="button"
      class="hm-btn"
      :class="{ 'is-bouncing': bouncing }"
      :style="{ transform: `perspective(900px) rotateX(${tilt.x}deg) rotateY(${tilt.y}deg)` }"
      aria-label="Tap the Entertrainer mascot for a cognitive science tip"
      @pointermove="onMove"
      @pointerenter="hover()"
      @pointerleave="onLeave"
      @click="onBoop"
      @animationend="bouncing = false"
    >
      <img
        src="/art/hero-mascot.jpg"
        alt="Friendly golden coiled Entertrainer snake mascot in tiny round glasses perched on pastel books"
        width="520"
        height="520"
        class="hm-img"
      />

      <!-- Sparkle confetti dots on click -->
      <span
        v-for="b in bursts"
        :key="b.id"
        class="hm-spark"
        :style="{
          '--tx': `${b.x}px`,
          '--ty': `${b.y}px`,
          background: b.color,
          width: `${b.r * 2}px`,
          height: `${b.r * 2}px`
        }"
        aria-hidden="true"
      />
    </button>

    <Transition name="bubble">
      <div v-if="showBubble" class="hm-bubble" role="status">
        {{ activeQuip }}
      </div>
    </Transition>

    <span class="hm-hint">Tap me!</span>
  </div>
</template>

<style scoped>
.hm-stage {
  position: relative;
  display: grid;
  justify-items: center;
  width: min(100%, 400px);
  margin: 0 auto;
}

.hm-btn {
  position: relative;
  border: 0;
  padding: 0;
  background: transparent;
  cursor: pointer;
  width: 100%;
  aspect-ratio: 1;
  display: grid;
  place-items: center;
  transition: transform 0.28s cubic-bezier(0.34, 1.56, 0.64, 1);
  animation: hm-float 4.6s ease-in-out infinite;
  -webkit-tap-highlight-color: transparent;
}
.hm-btn:focus-visible { outline: 3px solid #1F1D2B; outline-offset: 8px; border-radius: 32px; }

.hm-btn.is-bouncing {
  animation: hm-boop 0.48s cubic-bezier(0.34, 1.56, 0.64, 1);
}

.hm-img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  display: block;
  mix-blend-mode: multiply;
  user-select: none;
  pointer-events: none;
  border-radius: 28px;
}

.hm-spark {
  position: absolute;
  left: 50%;
  top: 46%;
  border-radius: 50%;
  border: 2px solid #1F1D2B;
  pointer-events: none;
  animation: hm-pop 0.62s cubic-bezier(0.19, 1, 0.22, 1) forwards;
}

.hm-bubble {
  position: absolute;
  top: -10px;
  left: 50%;
  transform: translateX(-50%);
  background: #FFFFFF;
  color: #1F1D2B;
  border: 2.5px solid #1F1D2B;
  box-shadow: 0 5px 0 #1F1D2B;
  border-radius: 999px;
  padding: 10px 18px;
  font-family: var(--font-sc-display);
  font-weight: 600;
  font-size: 14px;
  line-height: 1.2;
  white-space: nowrap;
  z-index: 5;
  pointer-events: none;
}
.hm-bubble::after {
  content: '';
  position: absolute;
  left: 50%;
  bottom: -9px;
  width: 14px;
  height: 14px;
  background: #FFFFFF;
  border-right: 2.5px solid #1F1D2B;
  border-bottom: 2.5px solid #1F1D2B;
  transform: translateX(-50%) rotate(45deg);
}

.hm-hint {
  margin-top: -12px;
  display: inline-flex;
  align-items: center;
  padding: 5px 12px;
  border-radius: 999px;
  background: #FFD43B;
  color: #1F1D2B;
  border: 2px solid #1F1D2B;
  box-shadow: 0 2px 0 #1F1D2B;
  font-family: var(--font-sc-mono);
  font-size: 10.5px;
  font-weight: 600;
  letter-spacing: 0.04em;
  transform: rotate(-3deg);
  pointer-events: none;
}

.bubble-enter-active, .bubble-leave-active { transition: opacity 0.25s ease, transform 0.3s cubic-bezier(0.34, 1.56, 0.64, 1); }
.bubble-enter-from, .bubble-leave-to { opacity: 0; transform: translate(-50%, 10px) scale(0.86); }

@keyframes hm-float {
  0%, 100% { translate: 0 0; }
  50% { translate: 0 -10px; }
}
@keyframes hm-boop {
  0% { scale: 1 1; }
  25% { scale: 1.12 0.88; }
  55% { scale: 0.94 1.08; }
  80% { scale: 1.04 0.97; }
  100% { scale: 1 1; }
}
@keyframes hm-pop {
  0% { transform: translate(-50%, -50%) scale(0.4); opacity: 1; }
  100% { transform: translate(calc(-50% + var(--tx)), calc(-50% + var(--ty))) scale(1.1); opacity: 0; }
}

@media (prefers-reduced-motion: reduce) {
  .hm-btn, .hm-btn.is-bouncing { animation: none; }
}
html[data-reduce-motion="on"] .hm-btn,
html[data-reduce-motion="on"] .hm-btn.is-bouncing { animation: none; }
</style>
