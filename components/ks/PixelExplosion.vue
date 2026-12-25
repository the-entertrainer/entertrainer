<script setup lang="ts">
/**
 * PixelExplosion — Scroll-driven full-bleed #000000 pixel particle finale.
 * Inspired by Kyoosang Choi's ACTION pixel explosion sequence:
 * thousands of glowing pixels drift in deep space and coalesce smoothly
 * into monumental pixelated "ACTION" lettering as you scroll through.
 */
const host = ref<HTMLElement | null>(null)
const canvas = ref<HTMLCanvasElement | null>(null)

interface Particle {
  hx: number
  hy: number
  sx: number
  sy: number
  size: number
  color: string
  phase: number
  drift: number
}

let particles: Particle[] = []
let stars: { x: number; y: number; r: number; a: number }[] = []
let raf = 0
let ro: ResizeObserver | null = null
let progress = 0
let smoothP = 0
let ptrX = 0
let ptrY = 0
let width = 1280
let height = 720
let disposed = false

const reduced = () =>
  typeof window !== 'undefined' && (
    window.matchMedia('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'
  )

function buildTargets(w: number, h: number) {
  const off = document.createElement('canvas')
  off.width = Math.max(320, Math.floor(w))
  off.height = Math.max(200, Math.floor(h))
  const octx = off.getContext('2d')
  if (!octx) return

  const fontSize = Math.min(w * 0.21, h * 0.42, 240)
  octx.fillStyle = '#ffffff'
  octx.font = `900 italic ${fontSize}px Lato, Arial Black, sans-serif`
  octx.textAlign = 'center'
  octx.textBaseline = 'middle'
  octx.fillText('ACTION', off.width / 2, off.height / 2)

  const img = octx.getImageData(0, 0, off.width, off.height).data
  const step = w < 720 ? 7 : 9
  const palette = ['#FFFFFF', '#FFFFFF', '#E6E5E1', '#FFD43B', '#FF4D2A', '#A8A8AD']
  const list: Particle[] = []

  for (let y = 0; y < off.height; y += step) {
    for (let x = 0; x < off.width; x += step) {
      const a = img[(y * off.width + x) * 4 + 3] ?? 0
      if (a > 140) {
        const ang = Math.random() * Math.PI * 2
        const dist = (0.18 + Math.random() * 0.52) * Math.max(w, h)
        list.push({
          hx: x,
          hy: y,
          sx: w / 2 + Math.cos(ang) * dist,
          sy: h / 2 + Math.sin(ang) * dist * 0.72,
          size: step * (0.48 + Math.random() * 0.34),
          color: palette[Math.floor(Math.random() * palette.length)]!,
          phase: Math.random() * Math.PI * 2,
          drift: 0.5 + Math.random() * 1.1
        })
      }
    }
  }
  particles = list

  stars = Array.from({ length: w < 720 ? 80 : 160 }, () => ({
    x: Math.random() * w,
    y: Math.random() * h,
    r: 0.6 + Math.random() * 1.3,
    a: 0.2 + Math.random() * 0.55
  }))
}

function updateProgress() {
  if (!host.value) return
  const rect = host.value.getBoundingClientRect()
  const vh = window.innerHeight
  const total = rect.height + vh * 0.6
  const passed = vh - rect.top
  progress = Math.max(0, Math.min(1, passed / Math.max(1, total)))
}

function draw(now: number) {
  if (!canvas.value) return
  const ctx = canvas.value.getContext('2d')
  if (!ctx) return

  const t = now * 0.001
  if (reduced()) {
    smoothP = 0.65
  } else {
    smoothP += (progress - smoothP) * 0.08
  }

  // Smooth bell curve: scattered -> crisp ACTION lock (0.42..0.72) -> scatter out
  const lock = smoothP < 0.5
    ? Math.min(1, smoothP * 2.35)
    : Math.max(0, 1 - Math.max(0, smoothP - 0.74) * 3.2)
  const ease = 1 - Math.pow(1 - lock, 3)

  ctx.fillStyle = '#000000'
  ctx.fillRect(0, 0, width, height)

  // Starfield
  for (const s of stars) {
    ctx.fillStyle = `rgba(255,255,255,${s.a * (0.6 + 0.4 * Math.sin(t + s.x))})`
    ctx.fillRect(s.x, s.y, s.r, s.r)
  }

  // Pixels assembling into monumental ACTION typography
  for (let i = 0; i < particles.length; i++) {
    const p = particles[i]!
    const jitter = (1 - ease) * 14
    const x = p.sx + (p.hx - p.sx) * ease + Math.sin(t * p.drift + p.phase) * jitter + ptrX * (1 - ease) * 24
    const y = p.sy + (p.hy - p.sy) * ease + Math.cos(t * p.drift + p.phase) * jitter + ptrY * (1 - ease) * 18
    ctx.fillStyle = p.color
    const sz = p.size * (0.72 + 0.28 * ease)
    ctx.fillRect(x, y, sz, sz)
  }
}

function resize() {
  if (!host.value || !canvas.value) return
  const dpr = Math.min(window.devicePixelRatio || 1, 2)
  width = host.value.clientWidth || window.innerWidth
  height = host.value.clientHeight || 560
  canvas.value.width = Math.floor(width * dpr)
  canvas.value.height = Math.floor(height * dpr)
  const ctx = canvas.value.getContext('2d')
  ctx?.setTransform(dpr, 0, 0, dpr, 0, 0)
  buildTargets(width, height)
  draw(performance.now())
}

function onPointer(e: PointerEvent) {
  ptrX = (e.clientX / Math.max(1, window.innerWidth)) * 2 - 1
  ptrY = (e.clientY / Math.max(1, window.innerHeight)) * 2 - 1
}

onMounted(() => {
  resize()
  updateProgress()
  ro = new ResizeObserver(resize)
  if (host.value) ro.observe(host.value)
  window.addEventListener('scroll', updateProgress, { passive: true })
  window.addEventListener('pointermove', onPointer, { passive: true })

  const loop = (now: number) => {
    if (disposed) return
    raf = requestAnimationFrame(loop)
    if (!document.hidden) draw(now)
  }
  raf = requestAnimationFrame(loop)
})

onBeforeUnmount(() => {
  disposed = true
  cancelAnimationFrame(raf)
  ro?.disconnect()
  window.removeEventListener('scroll', updateProgress)
  window.removeEventListener('pointermove', onPointer)
})
</script>

<template>
  <section ref="host" class="kpx" aria-label="Kinetic ACTION pixel sequence">
    <canvas ref="canvas" class="kpx__canvas" />
    <span class="kpx__sr">ACTION</span>
  </section>
</template>

<style scoped>
.kpx {
  position: relative;
  width: 100%;
  height: clamp(460px, 84svh, 820px);
  background: #000000;
  overflow: hidden;
}
.kpx__canvas {
  display: block;
  width: 100%;
  height: 100%;
}
.kpx__sr {
  position: absolute;
  width: 1px;
  height: 1px;
  overflow: hidden;
  clip: rect(0 0 0 0);
}
</style>
