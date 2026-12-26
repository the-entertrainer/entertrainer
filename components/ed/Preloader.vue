<script setup lang="ts">
/**
 * Cinema black-and-white snake-`e` preloader (once per tab session).
 *
 * Reveals the real monochrome coiled snake photograph (`/brand/snake-e-real-bw.webp`),
 * matched pixel-for-pixel to the Entertrainer `e` silhouette in `utils/brandMark.ts`,
 * using an animated spiral mask, gentle organic settle turbulence, razor-thin
 * orbital progress ring, subtle eye glint, and tracked monochrome wordmark.
 * Tap, click, or press Escape / Space / Enter to skip immediately.
 */
const emit = defineEmits<{ complete: [] }>()

const leaving = ref(false)
const reduced = ref(false)
const progress = ref(0)
const eyeGlint = ref(0)
const turbScale = ref(0)
const turbFreq = ref('0.012 0.018')
const headReveal = ref(0)
const sheenX = ref(-420)
const wordOpacity = ref(0)
const maskPathEl = ref<SVGPathElement | null>(null)
const totalLen = ref(2600)

// Exact centerline spine from utils/brandMark.ts mapped onto the 1024x1024 real B&W snake image.
const REVEAL_PATH =
  'M 469.8 878.6 L 370.0 852.4 L 281.7 799.2 L 212.1 723.4 L 167.2 631.4 L 150.3 531.1 ' +
  'L 162.6 430.9 L 202.5 339.4 L 266.2 264.2 L 347.4 211.2 L 438.8 184.4 L 531.9 185.1 ' +
  'L 618.6 212.0 L 691.5 261.6 L 745.0 328.2 L 775.3 404.6 L 781.3 483.2 L 764.2 556.4 ' +
  'L 727.8 617.6 L 677.5 661.8 L 605.7 686.0 L 536.9 684.3 L 481.1 664.6 L 434.4 635.4 ' +
  'L 400.0 591.7 L 383.5 537.6 L 387.4 480.8 L 411.1 429.8 L 451.2 391.8 L 501.9 372.5 ' +
  'L 555.7 374.6 L 604.9 397.8 L 642.3 438.7 L 662.5 491.4 L 595.7 519.9 L 512.0 519.9 ' +
  'L 432.0 524.0'

const RING_R = 456
const RING_CIRC = 2 * Math.PI * RING_R

let raf = 0
let tFail: ReturnType<typeof setTimeout> | undefined
let tLeave: ReturnType<typeof setTimeout> | undefined

function clamp(v: number, lo: number, hi: number) {
  return v < lo ? lo : v > hi ? hi : v
}

function easeInOutCubic(t: number) {
  const x = clamp(t, 0, 1)
  return x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2
}

function easeOutCubic(t: number) {
  return 1 - Math.pow(1 - clamp(t, 0, 1), 3)
}

function finish() {
  if (leaving.value) return
  leaving.value = true
  cancelAnimationFrame(raf)
  tLeave = setTimeout(() => emit('complete'), 420)
}

function onKeydown(e: KeyboardEvent) {
  if (e.key === 'Escape' || e.key === ' ' || e.key === 'Enter') {
    finish()
  }
}

const dashOffset = computed(() => totalLen.value * (1 - progress.value))
const ringOffset = computed(() => RING_CIRC * (1 - progress.value))

onMounted(() => {
  window.addEventListener('keydown', onKeydown)

  const osReduce = (() => {
    try { return window.matchMedia('(prefers-reduced-motion: reduce)').matches } catch { return false }
  })()
  const appReduce = document.documentElement.getAttribute('data-reduce-motion') === 'on'
  reduced.value = osReduce || appReduce

  if (maskPathEl.value) {
    try { totalLen.value = maskPathEl.value.getTotalLength() } catch { /* fallback */ }
  }

  if (reduced.value) {
    progress.value = 1
    headReveal.value = 1
    wordOpacity.value = 1
    turbScale.value = 0
    tFail = setTimeout(finish, 260)
    return
  }

  const TOTAL_MS = 1950
  const UNCOIL_MS = 1380
  const start = performance.now()

  tFail = setTimeout(finish, 2700)

  const tick = (now: number) => {
    const el = now - start
    const pRaw = clamp(el / UNCOIL_MS, 0, 1)
    const p = easeInOutCubic(pRaw)
    progress.value = p

    // Delayed head bloom prevents inner curve pass from clipping the snout early.
    headReveal.value = easeOutCubic(clamp((p - 0.72) / 0.28, 0, 1))

    // Organic subtle scale ripple that settles cleanly into photographic stillness.
    const settle = 1 - easeOutCubic(clamp((el - 150) / 1150, 0, 1))
    turbScale.value = Number((settle * 7.5 * Math.sin(el * 0.011 + 0.6)).toFixed(2))
    const fx = (0.011 + 0.002 * Math.sin(el * 0.005)).toFixed(4)
    const fy = (0.015 + 0.002 * Math.cos(el * 0.006)).toFixed(4)
    turbFreq.value = `${fx} ${fy}`

    // Soft silver rim sheen sweeping across the real scales once formed.
    if (el >= 760 && el <= 1780) {
      const st = easeInOutCubic((el - 760) / 1020)
      sheenX.value = -420 + st * 1760
    } else if (el > 1780) {
      sheenX.value = 1480
    }

    // Brief razor-sharp catchlight glint on the real viper eye.
    if (el >= 1320 && el <= 1720) {
      const gt = (el - 1320) / 400
      eyeGlint.value = Math.sin(gt * Math.PI)
    } else {
      eyeGlint.value = 0
    }

    // Tracked monochrome wordmark fades in gracefully beneath the coil.
    wordOpacity.value = easeOutCubic(clamp((el - 540) / 680, 0, 1))

    if (el >= TOTAL_MS) {
      progress.value = 1
      headReveal.value = 1
      turbScale.value = 0
      wordOpacity.value = 1
      finish()
      return
    }
    raf = requestAnimationFrame(tick)
  }

  raf = requestAnimationFrame(tick)
})

onBeforeUnmount(() => {
  cancelAnimationFrame(raf)
  clearTimeout(tFail)
  clearTimeout(tLeave)
  window.removeEventListener('keydown', onKeydown)
})
</script>

<template>
  <div
    class="preloader"
    :class="{ 'is-leaving': leaving }"
    role="status"
    aria-live="polite"
    aria-label="Loading Entertrainer"
    @click="finish"
  >
    <div class="preloader__stage">
      <div class="preloader__halo" :style="{ opacity: 0.25 + progress * 0.55 }" aria-hidden="true" />

      <svg
        class="preloader__svg"
        viewBox="0 0 1024 1024"
        width="512"
        height="512"
        aria-hidden="true"
      >
        <defs>
          <filter id="snake-settle" x="-5%" y="-5%" width="110%" height="110%">
            <feTurbulence
              type="fractalNoise"
              :baseFrequency="turbFreq"
              numOctaves="2"
              seed="7"
              result="noise"
            />
            <feDisplacementMap
              in="SourceGraphic"
              in2="noise"
              :scale="Math.abs(turbScale)"
              xChannelSelector="R"
              yChannelSelector="G"
            />
          </filter>

          <mask id="snake-uncoil-mask" maskUnits="userSpaceOnUse">
            <rect width="1024" height="1024" fill="#000000" />
            <path
              ref="maskPathEl"
              :d="REVEAL_PATH"
              fill="none"
              stroke="#FFFFFF"
              stroke-width="88"
              stroke-linecap="round"
              stroke-linejoin="round"
              :stroke-dasharray="totalLen"
              :stroke-dashoffset="dashOffset"
            />
            <ellipse
              cx="438"
              cy="526"
              :rx="headReveal * 96"
              :ry="headReveal * 68"
              fill="#FFFFFF"
            />
          </mask>

          <linearGradient id="snake-sheen" x1="0" y1="0" x2="1" y2="0.4">
            <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0" />
            <stop offset="46%" stop-color="#FFFFFF" stop-opacity="0.24" />
            <stop offset="50%" stop-color="#FFFFFF" stop-opacity="0.42" />
            <stop offset="54%" stop-color="#FFFFFF" stop-opacity="0.24" />
            <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0" />
          </linearGradient>

          <radialGradient id="eye-glint-grad" cx="50%" cy="50%" r="50%">
            <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.95" />
            <stop offset="38%" stop-color="#FFFFFF" stop-opacity="0.32" />
            <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0" />
          </radialGradient>

          <mask id="snake-only-alpha" maskUnits="userSpaceOnUse">
            <rect width="1024" height="1024" fill="#000000" />
            <image
              href="/brand/snake-e-real-bw.webp"
              width="1024"
              height="1024"
              preserveAspectRatio="xMidYMid meet"
            />
          </mask>
        </defs>

        <!-- Hairline monochrome orbital progress track -->
        <circle
          cx="512"
          cy="512"
          :r="RING_R"
          fill="none"
          stroke="rgba(255,255,255,0.08)"
          stroke-width="1.5"
        />
        <circle
          cx="512"
          cy="512"
          :r="RING_R"
          fill="none"
          stroke="rgba(255,255,255,0.72)"
          stroke-width="1.75"
          stroke-linecap="round"
          :stroke-dasharray="RING_CIRC"
          :stroke-dashoffset="ringOffset"
          transform="rotate(-90 512 512)"
        />

        <!-- Real photorealistic B&W coiled snake revealed along the exact e silhouette -->
        <g mask="url(#snake-uncoil-mask)">
          <g :filter="Math.abs(turbScale) > 0.15 ? 'url(#snake-settle)' : undefined">
            <image
              href="/brand/snake-e-real-bw.webp"
              width="1024"
              height="1024"
              preserveAspectRatio="xMidYMid meet"
              class="preloader__img"
            />
          </g>

          <!-- Sweeping monochrome silver specular sheen -->
          <rect
            :x="sheenX"
            y="100"
            width="280"
            height="824"
            fill="url(#snake-sheen)"
            mask="url(#snake-only-alpha)"
            style="mix-blend-mode: screen;"
          />
        </g>

        <!-- Subtle catchlight pulse over the real eye -->
        <circle
          cx="431"
          cy="525"
          r="26"
          fill="url(#eye-glint-grad)"
          :opacity="eyeGlint * 0.78"
        />
      </svg>

      <div class="preloader__brand" :style="{ opacity: wordOpacity }">
        entertrainer
      </div>
    </div>
  </div>
</template>

<style scoped>
.preloader {
  position: fixed;
  inset: 0;
  z-index: 9999;
  background: #000000;
  display: grid;
  place-items: center;
  cursor: pointer;
  opacity: 1;
  transition: opacity 420ms cubic-bezier(0.22, 1, 0.36, 1);
  user-select: none;
  -webkit-tap-highlight-color: transparent;
}
.preloader.is-leaving {
  opacity: 0;
  pointer-events: none;
}

.preloader__stage {
  position: relative;
  display: grid;
  place-items: center;
  gap: 20px;
}

.preloader__halo {
  position: absolute;
  width: min(68vmin, 420px);
  height: min(68vmin, 420px);
  border-radius: 50%;
  background: radial-gradient(circle, rgba(255, 255, 255, 0.08) 0%, rgba(255, 255, 255, 0.02) 45%, rgba(0, 0, 0, 0) 72%);
  pointer-events: none;
}

.preloader__svg {
  position: relative;
  width: min(74vmin, 420px);
  height: min(74vmin, 420px);
  display: block;
  overflow: visible;
  animation: pl-breathe 2.4s ease-in-out infinite;
}
@keyframes pl-breathe {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.016); }
}

.preloader__img {
  filter: grayscale(1) contrast(1.04);
}

.preloader__brand {
  position: relative;
  font: 600 12px/1 var(--font-mono);
  letter-spacing: 0.36em;
  text-transform: uppercase;
  color: rgba(255, 255, 255, 0.76);
  padding-left: 0.36em;
  transition: opacity 260ms ease;
}

@media (prefers-reduced-motion: reduce) {
  .preloader__svg { animation: none; }
}
html[data-reduce-motion="on"] .preloader__svg { animation: none; }
</style>
