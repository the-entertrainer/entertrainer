<script setup lang="ts">
/**
 * Living 45-degree Halftone Dot-Screen Canvas (inspired by thefold.news).
 *
 * Renders bespoke Entertrainer editorial illustrations as real-time 45-degree
 * rotated halftone dot screens in Charcoal Ink + Duotone Yellow/Cyan:
 *   - 'snake'  : Coiled Snake-'e' symbolic monolith breathing smoothly
 *   - 'llm'    : Sentence -> Tokens -> Attention -> Reply press diagram
 *   - 'pencil' : Editorial blue/gold pencil sweeping across manuscript lines
 *   - 'stack'  : Isometric 3D gliding slabs stacking cleanly
 */
const props = withDefaults(defineProps<{
  scene: 'snake' | 'llm' | 'pencil' | 'stack'
  duo?: 'yellow' | 'cyan' | 'ember'
  pitch?: number
}>(), {
  duo: 'yellow',
  pitch: 6
})

const canvasRef = ref<HTMLCanvasElement | null>(null)
let rafId = 0
let io: IntersectionObserver | null = null
let visible = true

onMounted(() => {
  const canvas = canvasRef.value
  if (!canvas) return
  const ctx = canvas.getContext('2d')
  if (!ctx) return

  const reduced = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'

  // Offscreen luminance buffer for halftone sampling
  const buf = document.createElement('canvas')
  const bctx = buf.getContext('2d', { willReadFrequently: true })
  if (!bctx) return

  let w = 0
  let h = 0
  let mx = 0.5
  let my = 0.5

  function resize() {
    if (!canvas) return
    const rect = canvas.getBoundingClientRect()
    const dpr = Math.min(window.devicePixelRatio || 1, 2)
    w = Math.max(200, Math.round(rect.width))
    h = Math.max(160, Math.round(rect.height))
    canvas.width = Math.round(w * dpr)
    canvas.height = Math.round(h * dpr)
    ctx!.setTransform(dpr, 0, 0, dpr, 0, 0)
    // Buffer at 1/2 res for silky 60fps halftone sampling
    buf.width = Math.max(80, Math.round(w * 0.5))
    buf.height = Math.max(64, Math.round(h * 0.5))
  }

  resize()
  const ro = new ResizeObserver(resize)
  ro.observe(canvas)

  function onMove(e: PointerEvent) {
    if (!canvas) return
    const r = canvas.getBoundingClientRect()
    mx = Math.max(0, Math.min(1, (e.clientX - r.left) / (r.width || 1)))
    my = Math.max(0, Math.min(1, (e.clientY - r.top) / (r.height || 1)))
  }
  canvas.addEventListener('pointermove', onMove, { passive: true })

  io = new IntersectionObserver((entries) => {
    visible = entries[0]?.isIntersecting ?? true
  }, { threshold: 0.01 })
  io.observe(canvas)

  function drawSceneToBuffer(t: number) {
    const bw = buf.width
    const bh = buf.height
    bctx!.clearRect(0, 0, bw, bh)
    bctx!.fillStyle = '#ffffff'
    bctx!.fillRect(0, 0, bw, bh)

    const cx = bw * 0.5 + (mx - 0.5) * 8
    const cy = bh * 0.5 + (my - 0.5) * 6

    if (props.scene === 'snake') {
      // Soft radial paper tone behind the coiled serpent-'e'
      const g = bctx!.createRadialGradient(cx, cy, 4, cx, cy, Math.min(bw, bh) * 0.48)
      g.addColorStop(0, 'rgba(0,0,0,0.06)')
      g.addColorStop(0.6, 'rgba(0,0,0,0.16)')
      g.addColorStop(1, 'rgba(0,0,0,0)')
      bctx!.fillStyle = g
      bctx!.fillRect(0, 0, bw, bh)

      // Symbolic single-stroke coiled snake-'e' in dark ink channel (R) + duotone accent (G)
      const s = Math.min(bw, bh) / 240
      bctx!.save()
      bctx!.translate(cx - 120 * s, cy - 120 * s)
      bctx!.scale(s, s)
      const breath = reduced ? 0 : Math.sin(t * 1.4) * 3.5

      // Trace the symbolic 'e' + extended coiled tail
      bctx!.strokeStyle = '#181818'
      bctx!.lineCap = 'round'
      bctx!.lineJoin = 'round'
      bctx!.lineWidth = 19

      bctx!.beginPath()
      // Crossbar
      bctx!.moveTo(104, 122)
      bctx!.lineTo(154, 122)
      // Upper arch + lower bowl
      for (let k = 1; k <= 54; k++) {
        const u = k / 54
        const a = -u * (1.74 * Math.PI)
        let extra = 0
        if (a < -1.35 * Math.PI) extra = 16 * Math.pow((-1.35 * Math.PI - a) / (0.39 * Math.PI), 1.6)
        bctx!.lineTo(123 + (36 + extra) * Math.cos(a), 122 + (38 + extra * 0.9) * Math.sin(a))
      }
      bctx!.stroke()

      // Extended tapering coiled tail
      const lx = 123 + 52 * Math.cos(-1.74 * Math.PI)
      const ly = 122 + 52.4 * Math.sin(-1.74 * Math.PI)
      const a0 = Math.atan2(ly - 120, lx - 120)
      const r0 = Math.hypot(lx - 120, ly - 120)
      let px = lx
      let py = ly
      for (let k = 1; k <= 64; k++) {
        const u = k / 64
        const ang = a0 - u * (1.74 * Math.PI) + (reduced ? 0 : Math.sin(t * 1.1) * 0.04 * u)
        const rad = r0 + (94 + breath - r0) * (1 - Math.pow(1 - u, 2.2))
        const nx = 120 + rad * Math.cos(ang)
        const ny = 120 + rad * Math.sin(ang)
        bctx!.lineWidth = Math.max(2.4, 18.5 * (1 - 0.88 * Math.pow(u, 1.25)))
        bctx!.beginPath()
        bctx!.moveTo(px, py)
        bctx!.lineTo(nx, ny)
        bctx!.stroke()
        px = nx
        py = ny
      }

      // Viper head at (102, 122)
      bctx!.fillStyle = '#121212'
      bctx!.beginPath()
      bctx!.ellipse(97, 122, 11, 8, 0, 0, Math.PI * 2)
      bctx!.fill()

      // Duotone accent halo (encoded in pure green channel so halftone draws yellow dots)
      bctx!.strokeStyle = 'rgb(200, 120, 40)'
      bctx!.lineWidth = 8
      bctx!.beginPath()
      bctx!.arc(120, 120, 106 + breath * 0.6, 0, Math.PI * 2)
      bctx!.stroke()
      bctx!.restore()
    } else if (props.scene === 'llm') {
      // Animated Token -> Embedding -> Attention arcs -> Next-Token bar
      const cols = 4
      const pad = bw * 0.12
      const step = (bw - pad * 2) / (cols - 1)
      bctx!.strokeStyle = '#333333'
      bctx!.lineWidth = 3
      for (let i = 0; i < cols - 1; i++) {
        const x1 = pad + i * step
        const x2 = pad + (i + 1) * step
        const pulse = reduced ? 0.5 : (Math.sin(t * 2.2 - i * 0.9) + 1) * 0.5
        bctx!.beginPath()
        bctx!.moveTo(x1, cy)
        bctx!.quadraticCurveTo((x1 + x2) * 0.5, cy - 28 - pulse * 18, x2, cy)
        bctx!.stroke()
      }
      for (let i = 0; i < cols; i++) {
        const x = pad + i * step
        const active = reduced ? 0.5 : (Math.sin(t * 2.4 - i * 1.1) + 1) * 0.5
        bctx!.fillStyle = i === cols - 1 ? '#181818' : `rgba(30,30,30,${0.45 + active * 0.5})`
        bctx!.beginPath()
        bctx!.arc(x, cy, 11 + active * 5, 0, Math.PI * 2)
        bctx!.fill()
      }
    } else if (props.scene === 'pencil') {
      // Manuscript rules + animated editorial stroke sweeping across
      bctx!.fillStyle = '#555555'
      for (let i = 0; i < 6; i++) {
        const y = bh * 0.22 + i * (bh * 0.11)
        const lw = bw * (i === 5 ? 0.45 : 0.72)
        bctx!.fillRect(bw * 0.14, y, lw, 4.5)
      }
      const sweep = reduced ? 0.55 : (Math.sin(t * 1.3) + 1) * 0.5
      bctx!.save()
      bctx!.translate(bw * (0.24 + sweep * 0.48), bh * 0.46)
      bctx!.rotate(-0.52)
      bctx!.fillStyle = '#141414'
      bctx!.fillRect(-8, -42, 16, 68)
      bctx!.beginPath()
      bctx!.moveTo(-8, 26)
      bctx!.lineTo(8, 26)
      bctx!.lineTo(0, 44)
      bctx!.closePath()
      bctx!.fill()
      bctx!.restore()
    } else if (props.scene === 'stack') {
      // Isometric gliding slabs
      const slide = reduced ? 0 : Math.sin(t * 2.1) * (bw * 0.14)
      for (let i = 0; i < 5; i++) {
        const y = bh * 0.76 - i * (bh * 0.12)
        const sw = bw * (0.52 - i * 0.05)
        const ox = i === 4 ? slide : (i % 2 === 0 ? -3 : 3)
        bctx!.fillStyle = i === 4 ? '#111111' : `rgb(${45 + i * 18}, ${45 + i * 18}, ${45 + i * 18})`
        bctx!.fillRect(cx - sw * 0.5 + ox, y, sw, bh * 0.085)
      }
    }
  }

  function render(t: number) {
    drawSceneToBuffer(t)
    const bw = buf.width
    const bh = buf.height
    const img = bctx!.getImageData(0, 0, bw, bh).data

    const dark = document.documentElement.getAttribute('data-theme') === 'dark'
    const inkColor = dark ? '#ede8df' : '#2d2926'
    const duoColor = props.duo === 'cyan' ? '#2295b7' : props.duo === 'ember' ? '#e8542a' : '#d4b22a'

    ctx!.clearRect(0, 0, w, h)

    // 45-degree rotated halftone screen grid
    const step = Math.max(4, props.pitch)
    const cos45 = Math.SQRT1_2
    const sin45 = Math.SQRT1_2
    const diag = Math.hypot(w, h)
    const half = diag * 0.55

    // Pass 1: Ink halftone dots at 45 deg
    ctx!.fillStyle = inkColor
    ctx!.beginPath()
    for (let u = -half; u <= half; u += step) {
      for (let v = -half; v <= half; v += step) {
        const sx = w * 0.5 + u * cos45 - v * sin45
        const sy = h * 0.5 + u * sin45 + v * cos45
        if (sx < 0 || sx >= w || sy < 0 || sy >= h) continue
        const bx = Math.min(bw - 1, Math.floor((sx / w) * bw))
        const by = Math.min(bh - 1, Math.floor((sy / h) * bh))
        const idx = (by * bw + bx) * 4
        const lum = (img[idx] * 0.299 + img[idx + 1] * 0.587 + img[idx + 2] * 0.114) / 255
        const darkness = 1 - lum
        if (darkness < 0.08) continue
        const r = Math.min(step * 0.48, darkness * step * 0.52)
        ctx!.moveTo(sx + r, sy)
        ctx!.arc(sx, sy, r, 0, Math.PI * 2)
      }
    }
    ctx!.fill()

    // Pass 2: Offset duotone plate (15 deg offset feel via half-pitch shift)
    ctx!.fillStyle = duoColor
    ctx!.globalAlpha = dark ? 0.55 : 0.42
    ctx!.beginPath()
    for (let u = -half + step * 0.5; u <= half; u += step * 1.25) {
      for (let v = -half + step * 0.5; v <= half; v += step * 1.25) {
        const sx = w * 0.5 + u * cos45 - v * sin45
        const sy = h * 0.5 + u * sin45 + v * cos45
        if (sx < 0 || sx >= w || sy < 0 || sy >= h) continue
        const bx = Math.min(bw - 1, Math.floor((sx / w) * bw))
        const by = Math.min(bh - 1, Math.floor((sy / h) * bh))
        const idx = (by * bw + bx) * 4
        const lum = (img[idx] + img[idx + 1] + img[idx + 2]) / (3 * 255)
        const darkness = 1 - lum
        if (darkness < 0.12 || darkness > 0.85) continue
        const r = darkness * step * 0.34
        ctx!.moveTo(sx + r, sy)
        ctx!.arc(sx, sy, r, 0, Math.PI * 2)
      }
    }
    ctx!.fill()
    ctx!.globalAlpha = 1
  }

  let start = performance.now()
  function loop(now: number) {
    rafId = requestAnimationFrame(loop)
    if (!visible) return
    const t = (now - start) * 0.001
    render(t)
    if (reduced) cancelAnimationFrame(rafId)
  }
  rafId = requestAnimationFrame(loop)

  onBeforeUnmount(() => {
    cancelAnimationFrame(rafId)
    ro.disconnect()
    io?.disconnect()
    canvas.removeEventListener('pointermove', onMove)
  })
})
</script>

<template>
  <canvas ref="canvasRef" class="ht-canvas" role="img" :aria-label="`Halftone editorial illustration: ${scene}`" />
</template>

<style scoped>
.ht-canvas {
  display: block;
  width: 100%;
  height: 100%;
}
</style>
