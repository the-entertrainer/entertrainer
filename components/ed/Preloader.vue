<script setup lang="ts">
/**
 * Home ident, once per tab session (app.vue owns the gate).
 *
 * A smooth, procedural high-DPI Canvas2D spiral-`e` snake animation:
 * - Arc-length parameterized Catmull-Rom spine measured from the Entertrainer
 *   spiral-`e` mark, centered cleanly on a #161618 stage in both themes.
 * - Real travelling slither physics with damped lateral undulation, organic
 *   head sway, and smooth deceleration into the exact resting logo mark.
 * - Directional tubular shading across every cross-section normal, interlocking
 *   micro-scales in material space, signature dark dorsal diamond saddles,
 *   self-shadow under the neck fold, and a traveling specular sheen sweep.
 * - Sculpted snake head with nostril pits, obsidian eye with specular glint,
 *   a subtle calm blink, and a double-flicking undulating forked ember tongue.
 *
 * Reduced motion and no-JS render the crisp static inline SVG mark instead,
 * with a CSS failsafe so the overlay can never strand a visitor.
 */
const emit = defineEmits<{ complete: [] }>()
const leaving = ref(false)
const canvasEl = ref<HTMLCanvasElement | null>(null)
const canvasActive = ref(false)

let raf = 0
let t1: ReturnType<typeof setTimeout> | undefined
let t2: ReturnType<typeof setTimeout> | undefined
let t3: ReturnType<typeof setTimeout> | undefined

type Sample = {
  x: number
  y: number
  tx: number
  ty: number
  nx: number
  ny: number
  s: number
}

// Measured spiral-`e` waypoints (shifted by +17.5, -14.8 so the resting coil
// sits dead-center inside the 480x480 logical frame, with a rounded right fold
// that eliminates the sharp kink from the original frame dump).
const RAW_POINTS: Array<[number, number]> = [
  [236.4, 389.7],
  [171.7, 368.8],
  [123.7, 320.2],
  [103.1, 255.0],
  [110.6, 187.4],
  [146.1, 130.3],
  [202.9, 96.4],
  [268.4, 92.8],
  [328.2, 121.3],
  [366.5, 176.3],
  [377.4, 242.2],
  [354.6, 302.7],
  [309.8, 343.0],
  [255.7, 358.3],
  [204.8, 342.5],
  [166.0, 310.8],
  [150.7, 264.4],
  [151.2, 218.9],
  [169.0, 178.0],
  [202.6, 150.0],
  [244.8, 139.4],
  [287.6, 150.4],
  [321.3, 181.0],
  [336.5, 211.0],
  [338.2, 226.5],
  [329.5, 235.5],
  [311.0, 232.0],
  [276.0, 227.5],
  [225.5, 225.2],
]

// Canonical material positions of the signature dark saddle diamonds (0=tail..1=neck)
const SADDLE_POSITIONS = [0.16, 0.29, 0.42, 0.56, 0.70, 0.82]

function clamp(v: number, lo: number, hi: number) {
  return v < lo ? lo : v > hi ? hi : v
}

function lerp(a: number, b: number, t: number) {
  return a + (b - a) * t
}

function smoothstep(edge0: number, edge1: number, x: number) {
  const t = clamp((x - edge0) / (edge1 - edge0), 0, 1)
  return t * t * (3 - 2 * t)
}

function easeOutQuint(x: number) {
  return 1 - Math.pow(1 - clamp(x, 0, 1), 5)
}

function easeInOutCubic(x: number) {
  const t = clamp(x, 0, 1)
  return t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2
}

// Evaluate Catmull-Rom spline with phantom end tangents
function catmullRom(p0: number, p1: number, p2: number, p3: number, t: number) {
  const t2 = t * t
  const t3 = t2 * t
  return 0.5 * (
    (2 * p1) +
    (-p0 + p2) * t +
    (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 +
    (-p0 + 3 * p1 - 3 * p2 + p3) * t3
  )
}

function buildSpine(pts: Array<[number, number]>, sampleCount = 520): { samples: Sample[]; totalLen: number } {
  const dense: Array<{ x: number; y: number; s: number }> = []
  const n = pts.length
  const stepsPerSeg = 22
  let acc = 0

  for (let i = 0; i < n - 1; i++) {
    const p0 = pts[Math.max(0, i - 1)]
    const p1 = pts[i]
    const p2 = pts[i + 1]
    const p3 = pts[Math.min(n - 1, i + 2)]
    const segSteps = i === n - 2 ? stepsPerSeg : stepsPerSeg
    for (let j = 0; j < segSteps; j++) {
      const t = j / segSteps
      const x = catmullRom(p0[0], p1[0], p2[0], p3[0], t)
      const y = catmullRom(p0[1], p1[1], p2[1], p3[1], t)
      if (dense.length > 0) {
        const prev = dense[dense.length - 1]
        acc += Math.hypot(x - prev.x, y - prev.y)
      }
      dense.push({ x, y, s: acc })
    }
  }
  const last = pts[n - 1]
  const prev = dense[dense.length - 1]
  acc += Math.hypot(last[0] - prev.x, last[1] - prev.y)
  dense.push({ x: last[0], y: last[1], s: acc })

  const totalLen = acc
  const rawSamples: Array<{ x: number; y: number; s: number }> = []
  let idx = 0
  for (let i = 0; i < sampleCount; i++) {
    const targetS = (i / (sampleCount - 1)) * totalLen
    while (idx < dense.length - 2 && dense[idx + 1].s < targetS) idx++
    const a = dense[idx]
    const b = dense[idx + 1]
    const span = Math.max(0.0001, b.s - a.s)
    const frac = clamp((targetS - a.s) / span, 0, 1)
    rawSamples.push({
      x: lerp(a.x, b.x, frac),
      y: lerp(a.y, b.y, frac),
      s: targetS,
    })
  }

  // Smoothed tangents & normals across a small window so curvature rotates smoothly
  const win = 4
  const samples: Sample[] = rawSamples.map((pt, i) => {
    const a = rawSamples[Math.max(0, i - win)]
    const b = rawSamples[Math.min(sampleCount - 1, i + win)]
    const dx = b.x - a.x
    const dy = b.y - a.y
    const mag = Math.hypot(dx, dy) || 1
    const tx = dx / mag
    const ty = dy / mag
    return { x: pt.x, y: pt.y, tx, ty, nx: -ty, ny: tx, s: pt.s }
  })

  return { samples, totalLen }
}

function sampleAt(samples: Sample[], totalLen: number, s: number): Sample {
  const clamped = clamp(s, 0, totalLen)
  const f = (clamped / totalLen) * (samples.length - 1)
  const i0 = Math.floor(f)
  const i1 = Math.min(samples.length - 1, i0 + 1)
  const t = f - i0
  const a = samples[i0]
  const b = samples[i1]
  const tx = lerp(a.tx, b.tx, t)
  const ty = lerp(a.ty, b.ty, t)
  const mag = Math.hypot(tx, ty) || 1
  const ntx = tx / mag
  const nty = ty / mag
  return {
    x: lerp(a.x, b.x, t),
    y: lerp(a.y, b.y, t),
    tx: ntx,
    ty: nty,
    nx: -nty,
    ny: ntx,
    s: clamped,
  }
}

// Anatomical width profile (0 = fine whip tail, 1 = sleek neck behind head)
function bodyRadius(u: number, breatheWave: number): number {
  const tip = Math.pow(clamp(u, 0, 1), 0.56)
  const belly = 1 + 0.16 * Math.sin(clamp(u, 0, 1) * Math.PI)
  const neckTaper = u > 0.84 ? 1 - 0.22 * smoothstep(0.84, 1.0, u) : 1
  return (1.9 + 11.4 * tip * belly * neckTaper) * breatheWave
}

// Realistic double-flick forked tongue intensity [0..1] + vertical whip angle
function tongueState(el: number): { ext: number; whip: number } {
  // First quick darting flick
  if (el >= 1140 && el <= 1360) {
    const t = (el - 1140) / 220
    const ext = t < 0.34 ? easeOutQuint(t / 0.34) : t < 0.68 ? 1 : 1 - easeInOutCubic((t - 0.68) / 0.32)
    return { ext, whip: Math.sin(t * Math.PI * 3.0) * 5.2 }
  }
  // Second slightly longer curious flick
  if (el >= 1420 && el <= 1700) {
    const t = (el - 1420) / 280
    const ext = t < 0.28 ? easeOutQuint(t / 0.28) : t < 0.64 ? 1 : 1 - easeInOutCubic((t - 0.64) / 0.36)
    return { ext: ext * 1.08, whip: Math.sin(t * Math.PI * 3.4 + 0.5) * 6.4 }
  }
  return { ext: 0, whip: 0 }
}

function finish() {
  if (leaving.value) return
  leaving.value = true
  t2 = setTimeout(() => emit('complete'), 420)
}

function startAnimation() {
  const canvas = canvasEl.value
  if (!canvas) return
  const ctx = canvas.getContext('2d')
  if (!ctx) return

  const LOGICAL = 480
  const dpr = Math.min(window.devicePixelRatio || 1, 2.5)
  canvas.width = Math.round(LOGICAL * dpr)
  canvas.height = Math.round(LOGICAL * dpr)

  const { samples, totalLen } = buildSpine(RAW_POINTS, 540)
  const segCount = 156
  const t0 = performance.now()

  // Reusable point buffers to avoid per-frame allocations
  const spinePts: Array<{ x: number; y: number; tx: number; ty: number; nx: number; ny: number; r: number; u: number }> =
    new Array(segCount + 1)

  const drawFrame = (now: number) => {
    const el = now - t0
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0)
    ctx.clearRect(0, 0, LOGICAL, LOGICAL)

    // Smooth entry & travel along the spiral-e path
    const travelP = easeOutQuint(el / 1080)
    const subtleSettle = el > 900 ? Math.sin((el - 900) * 0.0085) * 0.003 * Math.exp(-(el - 900) * 0.0032) : 0
    const headFrac = clamp(travelP + subtleSettle, 0.01, 1)
    const headS = headFrac * totalLen
    // Tail smoothly anchors near 0 once the body has slid past initial emergence
    const bodySpanFrac = clamp(0.14 + 0.86 * smoothstep(0, 0.62, travelP), 0.14, 1)
    const tailS = Math.max(0, headS - bodySpanFrac * totalLen)
    const visibleLen = Math.max(24, headS - tailS)

    // Lateral slither undulation decays gracefully to 0 as snake locks into mark
    const waveDecay = 1 - smoothstep(0.55, 0.99, travelP)
    const breatheGlobal = el < 980
      ? 1
      : 1 + 0.014 * Math.sin((el - 980) * 0.0052) * Math.exp(-Math.max(0, el - 1900) * 0.003)

    // Entrance fade/scale
    const enterAlpha = smoothstep(0, 140, el)
    const enterScale = 0.93 + 0.07 * easeOutQuint(el / 420)

    ctx.save()
    ctx.globalAlpha = enterAlpha
    ctx.translate(LOGICAL / 2, LOGICAL / 2)
    ctx.scale(enterScale * breatheGlobal, enterScale * breatheGlobal)
    ctx.translate(-LOGICAL / 2, -LOGICAL / 2)

    // Soft ambient warm gold bloom behind the coil
    const glowAlpha = 0.12 + 0.08 * smoothstep(0.2, 1, travelP) + 0.025 * Math.sin(el * 0.004)
    const aura = ctx.createRadialGradient(240, 232, 34, 240, 232, 198)
    aura.addColorStop(0, `rgba(255, 212, 59, ${glowAlpha.toFixed(3)})`)
    aura.addColorStop(0.6, `rgba(247, 183, 51, ${(glowAlpha * 0.35).toFixed(3)})`)
    aura.addColorStop(1, 'rgba(22, 22, 24, 0)')
    ctx.fillStyle = aura
    ctx.fillRect(0, 0, LOGICAL, LOGICAL)

    // Build live slithering spine samples
    for (let i = 0; i <= segCount; i++) {
      const u = i / segCount
      const s = tailS + u * visibleLen
      const base = sampleAt(samples, totalLen, s)
      const env = Math.sin(u * Math.PI) * waveDecay
      const slither = env * 6.8 * Math.sin(s * 0.044 - el * 0.0115)
      const x = base.x + base.nx * slither
      const y = base.y + base.ny * slither
      // Peristaltic subtle breathing swell traveling tail->head after settling
      const breathWave = el < 960
        ? 1
        : 1 + 0.042 * Math.sin(u * 4.5 - (el - 960) * 0.0062) * smoothstep(960, 1280, el)
      const r = bodyRadius(u, breathWave) * (0.72 + 0.28 * smoothstep(0, 0.35, travelP))
      spinePts[i] = { x, y, tx: base.tx, ty: base.ty, nx: base.nx, ny: base.ny, r, u }
    }

    // Recompute live tangent/normal from displaced spine points for zero distortion
    for (let i = 0; i <= segCount; i++) {
      const a = spinePts[Math.max(0, i - 2)]
      const b = spinePts[Math.min(segCount, i + 2)]
      const dx = b.x - a.x
      const dy = b.y - a.y
      const mag = Math.hypot(dx, dy) || 1
      spinePts[i].tx = dx / mag
      spinePts[i].ty = dy / mag
      spinePts[i].nx = -spinePts[i].ty
      spinePts[i].ny = spinePts[i].tx
    }

    // 1. Subtle ground contact shadow beneath the entire snake
    ctx.save()
    ctx.lineCap = 'round'
    ctx.lineJoin = 'round'
    for (let i = 0; i < segCount; i += 2) {
      const a = spinePts[i]
      const b = spinePts[Math.min(segCount, i + 2)]
      ctx.beginPath()
      ctx.moveTo(a.x + 2, a.y + 6)
      ctx.lineTo(b.x + 2, b.y + 6)
      ctx.strokeStyle = 'rgba(0, 0, 0, 0.36)'
      ctx.lineWidth = a.r * 2.15
      ctx.stroke()
    }
    ctx.restore()

    // Traveling wet-gold specular sheen sweep (tail -> head once mostly coiled)
    const sheenCenter = el > 760 ? lerp(-0.18, 1.18, easeInOutCubic((el - 760) / 860)) : -1

    // 2. Layered seamless tubular body segments with continuous directional lighting
    const lightX = -0.62
    const lightY = -0.78
    const mixRgb = (a: [number, number, number], b: [number, number, number], t: number): [number, number, number] => [
      Math.round(lerp(a[0], b[0], t)),
      Math.round(lerp(a[1], b[1], t)),
      Math.round(lerp(a[2], b[2], t)),
    ]
    const toRgb = (c: [number, number, number]) => `rgb(${c[0]}, ${c[1]}, ${c[2]})`
    const BRONZE: [number, number, number] = [126, 80, 0]    // #7E5000
    const AMBER: [number, number, number] = [204, 138, 13]   // #CC8A0D
    const GOLD: [number, number, number] = [255, 212, 59]    // #FFD43B
    const HI_SOFT: [number, number, number] = [255, 234, 143] // #FFEA8F
    const HI_WET: [number, number, number] = [255, 249, 214]  // #FFF9D6

    for (let i = 0; i < segCount; i++) {
      const a = spinePts[i]
      const b = spinePts[i + 1]
      const mx = (a.x + b.x) * 0.5
      const my = (a.y + b.y) * 0.5
      const nmag = Math.hypot(a.nx + b.nx, a.ny + b.ny) || 1
      const nx = (a.nx + b.nx) / nmag
      const ny = (a.ny + b.ny) / nmag
      const mr = (a.r + b.r) * 0.5

      // Self-shadow right where the neck folds inward over the inner coil
      if (a.u > 0.85) {
        ctx.beginPath()
        ctx.moveTo(a.x + 1.5, a.y + 4.5)
        ctx.lineTo(b.x + 1.5, b.y + 4.5)
        ctx.strokeStyle = `rgba(10, 10, 12, ${(0.52 * smoothstep(0.85, 0.94, a.u)).toFixed(3)})`
        ctx.lineWidth = mr * 2.3
        ctx.lineCap = 'round'
        ctx.stroke()
      }

      // Continuous directional light factor [0..1] — never flips sign across 0!
      const lightSide = clamp(nx * lightX + ny * lightY, -1, 1)
      const lit01 = lightSide * 0.5 + 0.5
      const sheenDist = Math.abs(a.u - sheenCenter)
      const sheenBoost = sheenDist < 0.14 ? Math.pow(1 - sheenDist / 0.14, 2) * 0.65 : 0
      const hiColor = toRgb(mixRgb(HI_SOFT, HI_WET, sheenBoost))

      const grad = ctx.createLinearGradient(
        mx - nx * mr, my - ny * mr,
        mx + nx * mr, my + ny * mr,
      )
      const edgeNegRgb = mixRgb(AMBER, BRONZE, lit01)
      const edgePosRgb = mixRgb(BRONZE, AMBER, lit01)
      const hiStop = lerp(0.24, 0.76, lit01)
      grad.addColorStop(0.0, toRgb(edgeNegRgb))
      grad.addColorStop(clamp(hiStop - 0.18, 0.04, 0.85), toRgb(mixRgb(edgeNegRgb, GOLD, 0.85)))
      grad.addColorStop(hiStop, hiColor)
      grad.addColorStop(clamp(hiStop + 0.22, 0.15, 0.96), toRgb(mixRgb(GOLD, edgePosRgb, 0.45)))
      grad.addColorStop(1.0, toRgb(edgePosRgb))

      // Smooth overlap eliminates sub-pixel hairline seams along bends
      const ov = 1.65
      ctx.beginPath()
      ctx.moveTo(a.x - a.tx * ov - a.nx * a.r, a.y - a.ty * ov - a.ny * a.r)
      ctx.lineTo(b.x + b.tx * ov - b.nx * b.r, b.y + b.ty * ov - b.ny * b.r)
      ctx.lineTo(b.x + b.tx * ov + b.nx * b.r, b.y + b.ty * ov + b.ny * b.r)
      ctx.lineTo(a.x - a.tx * ov + a.nx * a.r, a.y - a.ty * ov + a.ny * a.r)
      ctx.closePath()
      ctx.fillStyle = grad
      ctx.fill()

      // Fine interlocking dorsal micro-scales moving in material space
      if (i > 6 && i < segCount - 4 && i % 3 === 0) {
        const sr = mr * 0.62
        const scX = mx + nx * (lightSide * mr * 0.14)
        const scY = my + ny * (lightSide * mr * 0.14)
        ctx.beginPath()
        ctx.moveTo(scX + a.tx * sr * 0.9, scY + a.ty * sr * 0.9)
        ctx.lineTo(scX + nx * sr * 0.88, scY + ny * sr * 0.88)
        ctx.lineTo(scX - a.tx * sr * 0.65, scY - a.ty * sr * 0.65)
        ctx.lineTo(scX - nx * sr * 0.88, scY - ny * sr * 0.88)
        ctx.closePath()
        ctx.strokeStyle = 'rgba(102, 62, 0, 0.24)'
        ctx.lineWidth = 0.85
        ctx.stroke()

        if (sheenBoost > 0.04) {
          ctx.fillStyle = `rgba(255, 248, 200, ${(sheenBoost * 0.8).toFixed(3)})`
          ctx.fill()
        }
      }
    }

    // Smooth rounded tail cap
    const tail = spinePts[0]
    ctx.beginPath()
    ctx.arc(tail.x, tail.y, tail.r, 0, Math.PI * 2)
    ctx.fillStyle = '#E3A310'
    ctx.fill()

    // 3. Signature dark Entertrainer diamond saddles along the coiled back
    for (const pos of SADDLE_POSITIONS) {
      const idx = Math.round(pos * segCount)
      const pt = spinePts[clamp(idx, 2, segCount - 2)]
      const sizeScale = smoothstep(0.05, 0.28, pos) * (0.55 + 0.45 * smoothstep(0.15, 0.5, travelP))
      const halfL = pt.r * 0.95 * sizeScale
      const halfW = pt.r * 0.48 * sizeScale
      if (halfL < 2) continue
      ctx.save()
      ctx.translate(pt.x, pt.y)
      ctx.rotate(Math.atan2(pt.ty, pt.tx))
      ctx.beginPath()
      ctx.moveTo(halfL, 0)
      ctx.lineTo(0, halfW)
      ctx.lineTo(-halfL, 0)
      ctx.lineTo(0, -halfW)
      ctx.closePath()
      ctx.fillStyle = 'rgba(22, 22, 24, 0.78)'
      ctx.fill()
      ctx.strokeStyle = 'rgba(255, 232, 138, 0.24)'
      ctx.lineWidth = 0.8
      ctx.stroke()
      ctx.restore()
    }

    // 4. Sculpted Snake Head + Organic Double-Flick Forked Tongue
    const head = spinePts[segCount]
    const headAngle = Math.atan2(head.ty, head.tx)
    const swayAngle = waveDecay * 0.14 * Math.sin(el * 0.014)
    const headScale = 0.68 + 0.34 * easeOutQuint(travelP)
    const tongue = tongueState(el)

    // Blink right after the first calm settle moment
    const blinkAmt = el >= 1710 && el <= 1830
      ? Math.sin(((el - 1710) / 120) * Math.PI)
      : 0

    ctx.save()
    ctx.translate(head.x, head.y)
    ctx.rotate(headAngle + swayAngle)
    ctx.scale(headScale, headScale)

    // Forked undulating ember tongue (#E8542A) beneath snout
    if (tongue.ext > 0.02) {
      const len = 34 * tongue.ext
      const w = tongue.whip * tongue.ext
      ctx.save()
      ctx.strokeStyle = '#E8542A'
      ctx.lineWidth = 2.6
      ctx.lineCap = 'round'
      ctx.lineJoin = 'round'
      ctx.shadowColor = 'rgba(232, 84, 42, 0.45)'
      ctx.shadowBlur = 5

      // Main sinuous stem
      const midX = 16 + len * 0.48
      const tipX = 16 + len
      const midY = w * 0.55
      const tipY = w
      ctx.beginPath()
      ctx.moveTo(14, 0)
      ctx.quadraticCurveTo(midX, midY, tipX, tipY)
      ctx.stroke()

      // Curved forked tips
      const forkLen = 9.5 * clamp(tongue.ext * 1.15, 0, 1)
      const spread = 4.8 * clamp(tongue.ext, 0, 1)
      ctx.lineWidth = 2.1
      ctx.beginPath()
      ctx.moveTo(tipX, tipY)
      ctx.quadraticCurveTo(tipX + forkLen * 0.45, tipY - spread * 0.7, tipX + forkLen, tipY - spread * 1.25)
      ctx.moveTo(tipX, tipY)
      ctx.quadraticCurveTo(tipX + forkLen * 0.45, tipY + spread * 0.7, tipX + forkLen, tipY + spread * 1.25)
      ctx.stroke()
      ctx.restore()
    }

    // Contact shadow beneath head
    ctx.save()
    ctx.translate(1.5, 5)
    ctx.beginPath()
    ctx.moveTo(-18, 0)
    ctx.bezierCurveTo(-12, -16, 8, -17, 21, -4.5)
    ctx.bezierCurveTo(25, -1, 25, 1, 21, 4.5)
    ctx.bezierCurveTo(8, 17, -12, 16, -18, 0)
    ctx.closePath()
    ctx.fillStyle = 'rgba(0, 0, 0, 0.48)'
    ctx.fill()
    ctx.restore()

    // Main sculpted head silhouette
    const headGrad = ctx.createLinearGradient(-14, -15, 18, 15)
    headGrad.addColorStop(0.0, '#FFF1A8')
    headGrad.addColorStop(0.35, '#FFD43B')
    headGrad.addColorStop(0.75, '#E29E12')
    headGrad.addColorStop(1.0, '#8A5600')

    ctx.beginPath()
    ctx.moveTo(-19, 0)
    ctx.bezierCurveTo(-14, -14.5, 5, -16.5, 20.5, -4.8)
    ctx.bezierCurveTo(25, -1.2, 25, 1.2, 20.5, 4.8)
    ctx.bezierCurveTo(5, 16.5, -14, 14.5, -19, 0)
    ctx.closePath()
    ctx.fillStyle = headGrad
    ctx.fill()

    // Subtle specular brow crest along the head midline
    ctx.beginPath()
    ctx.moveTo(-12, -1)
    ctx.quadraticCurveTo(3, -8.5, 17, -2.2)
    ctx.strokeStyle = 'rgba(255, 249, 214, 0.52)'
    ctx.lineWidth = 2.0
    ctx.lineCap = 'round'
    ctx.stroke()

    // Crown diamond mark on the forehead
    ctx.beginPath()
    ctx.moveTo(0, -1.2)
    ctx.lineTo(-5.5, -4.2)
    ctx.lineTo(-10.5, -0.5)
    ctx.lineTo(-5.5, 3.2)
    ctx.closePath()
    ctx.fillStyle = 'rgba(22, 22, 24, 0.24)'
    ctx.fill()

    // Nostril pits near the snout
    ctx.fillStyle = 'rgba(22, 22, 24, 0.65)'
    ctx.beginPath()
    ctx.ellipse(17.5, -2.4, 1.25, 0.85, -0.25, 0, Math.PI * 2)
    ctx.fill()

    // Obsidian eye with golden rim & sharp specular catchlight (supports blink)
    ctx.save()
    ctx.translate(6.8, -5.6)
    ctx.scale(1, Math.max(0.14, 1 - blinkAmt))
    ctx.beginPath()
    ctx.arc(0, 0, 4.4, 0, Math.PI * 2)
    ctx.fillStyle = '#9E6500'
    ctx.fill()
    ctx.beginPath()
    ctx.arc(0, 0, 3.4, 0, Math.PI * 2)
    ctx.fillStyle = '#161618'
    ctx.fill()
    // Alive catchlight glint
    ctx.beginPath()
    ctx.arc(1.1, -1.1, 1.15, 0, Math.PI * 2)
    ctx.fillStyle = '#FFF9D6'
    ctx.fill()
    ctx.restore()

    ctx.restore() // end head
    ctx.restore() // end global transform

    if (el < 2080) {
      raf = requestAnimationFrame(drawFrame)
    }
  }

  raf = requestAnimationFrame(drawFrame)
}

onMounted(() => {
  const reduced = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'
  if (!reduced) {
    canvasActive.value = true
    nextTick(() => startAnimation())
  }
  t1 = setTimeout(finish, reduced ? 240 : 1940)
  // Safety: whatever else happens, never sit on the home page.
  t3 = setTimeout(finish, 2900)
})

onBeforeUnmount(() => {
  clearTimeout(t1)
  clearTimeout(t2)
  clearTimeout(t3)
  cancelAnimationFrame(raf)
})
</script>

<template>
  <div class="preloader" :class="{ 'is-leaving': leaving }" aria-hidden="true">
    <div class="pl__stage">
      <!-- Live 60/120fps procedural Canvas2D snake -->
      <canvas
        v-show="canvasActive"
        ref="canvasEl"
        class="pl__canvas"
        width="480"
        height="480"
      />
      <!-- Crisp static SVG fallback for SSR, no-JS, and reduced motion -->
      <svg
        v-show="!canvasActive"
        class="pl__snake"
        viewBox="0 0 480 480"
        role="presentation"
      >
        <defs>
          <linearGradient id="pl-gold" x1="0" y1="0" x2="1" y2="1">
            <stop offset="0" stop-color="#FFE27A" />
            <stop offset="0.55" stop-color="#FFD43B" />
            <stop offset="1" stop-color="#F7B733" />
          </linearGradient>
        </defs>
        <g transform="translate(17.5 -14.8)">
          <path
            fill="url(#pl-gold)"
            d="M 219.0 403.5 L 211.4 402.9 L 203.9 401.6 L 196.6 399.8 L 189.4 397.5 L 182.4 394.8 L 175.5 391.8 L 168.8 388.4 L 162.2 384.8 L 155.7 381.0 L 149.4 377.1 L 143.4 372.7 L 137.7 367.8 L 132.3 362.6 L 127.3 357.1 L 122.6 351.3 L 118.1 345.3 L 113.9 339.1 L 110.0 332.7 L 106.2 326.2 L 102.7 319.7 L 99.7 312.9 L 97.3 305.9 L 95.2 298.7 L 93.6 291.5 L 92.4 284.1 L 91.6 276.8 L 91.0 269.3 L 90.6 261.9 L 90.5 254.5 L 90.6 247.1 L 91.0 239.8 L 91.8 232.5 L 93.0 225.3 L 94.5 218.1 L 96.4 211.0 L 98.6 204.1 L 101.2 197.3 L 104.1 190.6 L 107.3 184.1 L 110.9 177.8 L 114.7 171.7 L 118.9 165.8 L 123.4 160.1 L 128.1 154.8 L 133.1 149.6 L 138.3 144.8 L 143.8 140.3 L 149.5 136.0 L 155.4 132.1 L 161.4 128.5 L 167.7 125.2 L 174.1 122.3 L 180.6 119.7 L 187.3 117.5 L 194.1 115.7 L 200.9 114.2 L 207.8 113.1 L 214.8 112.3 L 221.7 112.0 L 228.7 112.0 L 235.7 112.4 L 242.7 113.2 L 249.6 114.4 L 256.4 115.9 L 263.1 117.8 L 269.8 120.1 L 276.3 122.8 L 282.6 125.8 L 288.8 129.2 L 294.8 132.9 L 300.6 137.0 L 306.1 141.4 L 311.3 146.2 L 316.2 151.4 L 320.8 156.8 L 325.2 162.4 L 329.2 168.4 L 332.8 174.5 L 336.2 180.8 L 339.2 187.3 L 341.9 193.9 L 344.2 200.6 L 346.2 207.4 L 348.0 214.3 L 349.4 221.3 L 350.4 228.4 L 351.2 235.4 L 351.8 242.5 L 352.0 249.6 L 351.9 256.5 L 351.3 263.4 L 350.1 270.1 L 348.5 276.7 L 346.4 283.2 L 343.9 289.5 L 341.0 295.6 L 337.8 301.5 L 334.2 307.1 L 330.3 312.5 L 326.2 317.6 L 321.9 322.5 L 317.4 327.1 L 312.7 331.4 L 307.8 335.6 L 302.9 339.5 L 297.8 343.3 L 292.7 346.9 L 287.4 350.3 L 282.2 353.6 L 277.1 356.5 L 272.0 358.9 L 266.7 360.8 L 261.2 362.3 L 255.7 363.3 L 250.0 363.9 L 244.4 364.0 L 238.8 363.8 L 233.3 363.2 L 227.8 362.2 L 222.3 361.0 L 217.0 359.4 L 211.8 357.6 L 206.7 355.6 L 201.7 353.4 L 196.8 351.0 L 192.0 348.5 L 187.2 345.8 L 182.5 343.1 L 177.8 340.4 L 173.5 337.7 L 169.7 334.8 L 166.1 331.6 L 162.8 328.0 L 159.7 324.2 L 156.9 320.2 L 154.3 315.9 L 152.0 311.5 L 150.0 306.9 L 148.3 302.2 L 146.8 297.5 L 145.6 292.7 L 144.6 287.8 L 143.8 283.0 L 143.1 278.1 L 142.7 273.2 L 142.4 268.3 L 142.2 263.5 L 142.0 258.6 L 142.0 253.7 L 142.1 249.0 L 142.3 244.5 L 142.8 240.0 L 143.6 235.5 L 144.5 231.1 L 145.7 226.7 L 147.1 222.4 L 148.7 218.3 L 150.6 214.2 L 152.6 210.2 L 154.8 206.3 L 157.2 202.6 L 159.8 199.0 L 162.5 195.6 L 165.5 192.3 L 168.5 189.2 L 171.8 186.2 L 175.1 183.5 L 178.6 180.9 L 182.2 178.5 L 186.0 176.3 L 189.8 174.2 L 193.8 172.3 L 197.8 170.7 L 201.9 169.2 L 206.1 167.9 L 210.3 166.9 L 214.5 166.1 L 218.8 165.5 L 223.1 165.1 L 227.4 165.0 L 231.7 165.1 L 236.0 165.4 L 240.3 166.0 L 244.5 166.9 L 248.7 167.9 L 252.8 169.3 L 256.8 170.8 L 260.7 172.7 L 264.6 174.7 L 268.4 177.1 L 272.1 179.6 L 275.8 182.3 L 279.3 185.2 L 282.7 188.3 L 285.9 191.6 L 289.0 195.0 L 291.9 198.5 L 294.6 202.3 L 297.2 206.1 L 299.5 210.1 L 301.7 214.3 L 303.6 218.5 L 305.3 222.9 L 306.8 227.3 L 308.0 231.8 L 309.0 236.4 L 309.8 241.1 L 310.3 245.7 L 324.2 261.5 L 337.4 242.2 L 323.6 227.1 L 302.0 225.0 L 261.5 227.0 L 207.6 229.0 L 208.4 251.0 L 262.5 249.0 L 302.0 247.0 L 316.4 248.9 L 314.6 245.8 L 319.7 238.9 L 333.2 244.0 L 332.5 238.0 L 331.5 232.1 L 330.2 226.3 L 328.6 220.5 L 326.7 214.9 L 324.4 209.5 L 321.9 204.2 L 319.2 199.0 L 316.1 194.1 L 312.9 189.3 L 309.4 184.7 L 305.8 180.4 L 301.9 176.2 L 297.9 172.2 L 293.7 168.5 L 289.4 165.0 L 284.9 161.7 L 280.3 158.6 L 275.5 155.6 L 270.5 153.0 L 265.3 150.6 L 260.0 148.6 L 254.7 146.9 L 249.2 145.6 L 243.7 144.5 L 238.2 143.8 L 232.7 143.5 L 227.1 143.4 L 221.7 143.7 L 216.2 144.2 L 210.8 145.1 L 205.5 146.2 L 200.3 147.5 L 195.1 149.2 L 190.1 151.0 L 185.2 153.1 L 180.4 155.4 L 175.6 158.0 L 171.0 160.7 L 166.5 163.7 L 162.1 167.0 L 158.0 170.5 L 154.0 174.2 L 150.2 178.1 L 146.6 182.3 L 143.2 186.6 L 140.1 191.1 L 137.2 195.8 L 134.5 200.6 L 132.1 205.5 L 129.9 210.6 L 128.0 215.8 L 126.3 221.1 L 124.9 226.4 L 123.8 231.8 L 123.0 237.3 L 122.4 242.8 L 122.1 248.3 L 122.0 253.7 L 122.0 258.9 L 122.2 264.1 L 122.4 269.4 L 122.7 274.8 L 123.3 280.3 L 124.0 285.9 L 124.9 291.5 L 126.1 297.2 L 127.6 303.0 L 129.4 308.7 L 131.5 314.4 L 134.0 320.1 L 136.8 325.6 L 140.1 331.0 L 143.7 336.2 L 147.8 341.2 L 152.2 345.9 L 157.0 350.2 L 162.2 354.1 L 167.4 357.4 L 172.4 360.4 L 177.5 363.3 L 182.7 366.0 L 188.1 368.7 L 193.6 371.3 L 199.4 373.7 L 205.3 375.9 L 211.4 377.8 L 217.8 379.5 L 224.2 380.8 L 230.9 381.8 L 237.6 382.4 L 244.5 382.5 L 251.4 382.2 L 258.4 381.4 L 265.3 380.0 L 272.2 378.1 L 278.9 375.6 L 285.4 372.5 L 291.5 369.0 L 297.2 365.4 L 302.8 361.7 L 308.3 357.7 L 313.8 353.5 L 319.2 349.1 L 324.5 344.4 L 329.6 339.4 L 334.6 334.1 L 339.4 328.5 L 343.9 322.6 L 348.2 316.4 L 352.2 309.8 L 355.8 303.0 L 359.0 295.9 L 361.8 288.6 L 364.1 281.0 L 365.9 273.3 L 367.2 265.4 L 367.9 257.4 L 368.0 249.4 L 367.7 241.6 L 367.1 233.9 L 366.1 226.2 L 364.8 218.5 L 363.2 210.8 L 361.2 203.2 L 358.8 195.7 L 356.1 188.3 L 353.0 181.1 L 349.5 174.0 L 345.6 167.1 L 341.4 160.4 L 336.9 153.9 L 332.0 147.6 L 326.7 141.7 L 321.1 136.0 L 315.2 130.7 L 309.1 125.8 L 302.6 121.2 L 295.9 117.1 L 289.0 113.3 L 281.9 110.0 L 274.6 107.1 L 267.3 104.6 L 259.8 102.5 L 252.2 100.8 L 244.5 99.6 L 236.8 98.8 L 229.1 98.4 L 221.4 98.5 L 213.6 99.0 L 206.0 99.8 L 198.4 101.1 L 190.9 102.9 L 183.4 105.0 L 176.1 107.4 L 169.0 110.3 L 162.0 113.5 L 155.1 117.1 L 148.4 121.1 L 142.0 125.4 L 135.7 130.1 L 129.8 135.2 L 124.1 140.6 L 118.7 146.2 L 113.7 152.2 L 108.9 158.5 L 104.5 165.0 L 100.4 171.7 L 96.7 178.6 L 93.3 185.7 L 90.3 193.0 L 87.7 200.4 L 85.4 207.9 L 83.5 215.6 L 82.0 223.3 L 80.8 231.1 L 80.0 238.9 L 79.6 246.8 L 79.5 254.6 L 79.7 262.4 L 80.3 270.2 L 81.1 278.0 L 82.4 285.8 L 84.0 293.5 L 86.0 301.3 L 88.4 308.9 L 91.3 316.3 L 94.6 323.6 L 98.4 330.6 L 102.4 337.4 L 106.8 343.9 L 111.5 350.2 L 116.6 356.3 L 121.9 362.1 L 127.5 367.6 L 133.4 372.8 L 139.6 377.6 L 146.0 382.1 L 152.7 386.2 L 159.5 389.9 L 166.4 393.2 L 173.6 396.2 L 180.9 398.8 L 188.3 400.9 L 195.9 402.7 L 203.5 404.1 L 211.2 405.0 L 218.8 405.5 Z"
          />
          <g class="pl__scales">
            <polygon points="6,0 0,3 -6,0 0,-3" transform="translate(86 277) rotate(260)" />
            <polygon points="6,0 0,3 -6,0 0,-3" transform="translate(125 149) rotate(315)" />
            <polygon points="6,0 0,3 -6,0 0,-3" transform="translate(260 110) rotate(375)" />
            <polygon points="6,0 0,3 -6,0 0,-3" transform="translate(356 215) rotate(435)" />
            <polygon points="6,0 0,3 -6,0 0,-3" transform="translate(187 357) rotate(560)" />
            <polygon points="6,0 0,3 -6,0 0,-3" transform="translate(138 219) rotate(650)" />
            <polygon points="6,0 0,3 -6,0 0,-3" transform="translate(240 155) rotate(730)" />
          </g>
          <g transform="translate(208 240) rotate(180)">
            <g transform="translate(-6 0)">
              <path d="M 18 0 L 29 0 M 29 0 L 36 -5 M 29 0 L 36 5" fill="none" stroke="#FF4D2A" stroke-width="4.2" stroke-linecap="round" stroke-linejoin="round" />
              <path fill="url(#pl-gold)" d="M -22 0 C -14 -13, 6 -15, 20 -4 C 24 -1, 24 1, 20 4 C 6 15, -14 13, -22 0 Z" />
              <circle cx="8" cy="-5" r="3.2" fill="#111114" />
            </g>
          </g>
        </g>
      </svg>
    </div>
  </div>
</template>

<style scoped>
.preloader {
  position: fixed;
  inset: 0;
  z-index: 9999;
  background: #09090B;
  display: grid;
  place-items: center;
  transition: opacity 0.42s cubic-bezier(0.22, 1, 0.36, 1), transform 0.42s cubic-bezier(0.22, 1, 0.36, 1);
  animation: pl-failsafe 300ms ease 4200ms forwards;
}
.preloader.is-leaving {
  opacity: 0;
  transform: scale(1.045);
  pointer-events: none;
}
@keyframes pl-failsafe {
  to { opacity: 0; pointer-events: none; visibility: hidden; }
}
.pl__stage {
  display: grid;
  place-items: center;
}
.pl__canvas,
.pl__snake {
  width: clamp(164px, 34vw, 224px);
  height: clamp(164px, 34vw, 224px);
  display: block;
}
.pl__canvas {
  filter: drop-shadow(0 0 28px rgba(255, 212, 59, 0.16));
}
.pl__snake {
  filter: drop-shadow(0 0 24px rgba(255, 212, 59, 0.16));
}
.pl__scales polygon { fill: #111114; opacity: 0.78; }

@media (prefers-reduced-motion: reduce) {
  .preloader { transition-duration: 1ms; animation-delay: 900ms; }
}
html[data-reduce-motion="on"] .preloader { transition-duration: 1ms; animation-delay: 900ms; }
</style>
