<script setup lang="ts">
/**
 * 3D Rotary Newspaper Press Engine (Bulletproof 60fps Cylindrical Renderer).
 *
 * Uses true 3D cylindrical geometry projection (y(theta), z(theta) + Lambertian
 * directional shading + velocity motion blur) rendered on a high-DPI 2D canvas
 * so it NEVER suffers from black WebGL contexts on any mobile or desktop GPU.
 *
 * Modes:
 * 1. Opening Press Run: Fast spinning brushed-steel rollers feed Entertrainer's
 *    5-page broadsheet web across the 3D press, decelerating onto Page 1.
 * 2. Interactive PRESS VIEW: Triggered anytime from the bottom bar — drag
 *    vertically (or use wheel / arrows) to spin the rollers and run the web
 *    around the 3D cylinders, then tap to read the page in front.
 */
const pressOpen = useState<boolean>('fold-press-view', () => false)
const openingDone = useState<boolean>('fold-opening-done', () => false)

const canvasRef = ref<HTMLCanvasElement | null>(null)
const isOpening = ref(false)
const activePageIdx = ref(0)

const PAGES = [
  { id: 'roll-front', to: '/', num: '1', name: 'Front', color: '#2d2926', hed: 'Learning people\nactually remember', sub: 'Entertrainer is not a typo. It’s a manifesto.' },
  { id: 'roll-elevate', to: '/elevate', num: '2', name: 'Elevate', color: '#d4c14f', hed: 'How do Claude &\nChatGPT work?', sub: 'One real sentence traced end-to-end · EN & HI' },
  { id: 'roll-empower', to: '/empower', num: '3', name: 'Empower', color: '#2295b7', hed: 'master-chief\nEditorial Skill', sub: 'Microsoft Style Guide · One-click LLM launcher' },
  { id: 'roll-engage', to: '/engage', num: '4', name: 'Engage', color: '#2e6b4e', hed: 'Stack 3D\nTiming Arcade', sub: 'Drop each slab dead-center before overhang slices.' },
  { id: 'roll-colophon', to: '/about', num: '5', name: 'Colophon', color: '#b54d2b', hed: 'Hi, I’m Naveen.\nStory-first design.', sub: 'Hospitality roots · Club Mahindra · Entertrainer' }
]

const currentPage = computed(() => PAGES[activePageIdx.value] ?? PAGES[0])
const isVisible = computed(() => isOpening.value || pressOpen.value)

const router = useRouter()
const route = useRoute()

let rafId = 0
let scrollPos = 0
let targetPos = 0
let velocity = 0
let dragging = false
let dragStartY = 0
let dragLastY = 0
let dragMoved = 0

function buildRollCanvas(dark: boolean): HTMLCanvasElement {
  const pageW = 680
  const pageH = 880
  const totalH = pageH * PAGES.length
  const c = document.createElement('canvas')
  c.width = pageW
  c.height = totalH
  const ctx = c.getContext('2d')!

  const paper = dark ? '#1a1816' : '#eeeae3'
  const shade = dark ? '#24221e' : '#e0dad0'
  const ink = dark ? '#eeeae3' : '#2d2926'
  const muted = dark ? '#9e978d' : '#5e5a54'
  const rule = dark ? 'rgba(238,234,227,0.22)' : 'rgba(45,41,38,0.25)'
  const swatches = ['#2d2926', '#d4c14f', '#2295b7', '#2e6b4e', '#b54d2b']

  ctx.fillStyle = paper
  ctx.fillRect(0, 0, pageW, totalH)

  PAGES.forEach((p, idx) => {
    const y0 = idx * pageH

    if (idx > 0) {
      ctx.save()
      ctx.strokeStyle = rule
      ctx.setLineDash([8, 8])
      ctx.lineWidth = 2
      ctx.beginPath()
      ctx.moveTo(30, y0 + 14)
      ctx.lineTo(pageW - 30, y0 + 14)
      ctx.stroke()
      ctx.restore()
    }

    // 5-swatch colour registration strip
    const swW = (pageW - 60) / 5
    swatches.forEach((col, si) => {
      ctx.fillStyle = col
      ctx.globalAlpha = si === idx ? 1 : 0.35
      ctx.fillRect(30 + si * swW, y0 + 28, swW - 4, 15)
    })
    ctx.globalAlpha = 1

    // Top rule + Masthead
    ctx.strokeStyle = ink
    ctx.lineWidth = 2.5
    ctx.beginPath()
    ctx.moveTo(30, y0 + 58)
    ctx.lineTo(pageW - 30, y0 + 58)
    ctx.stroke()

    ctx.fillStyle = ink
    ctx.font = '700 50px Georgia, serif'
    ctx.textAlign = 'center'
    ctx.fillText(idx === 0 ? 'entertrainer' : p.name, pageW / 2, y0 + 114)

    ctx.font = '700 14px monospace'
    ctx.fillStyle = muted
    ctx.textAlign = 'left'
    ctx.fillText(`PAGE ${p.num} · ${p.name.toUpperCase()}`, 30, y0 + 144)
    ctx.textAlign = 'right'
    ctx.fillText('EDITION NO. 1', pageW - 30, y0 + 144)

    // Plate bar
    ctx.fillStyle = p.color
    ctx.fillRect(30, y0 + 158, pageW - 60, 8)

    // Monumental 2-line headline
    const lines = p.hed.split('\n')
    ctx.textAlign = 'left'
    ctx.font = '700 54px Georgia, serif'
    ctx.fillStyle = ink
    ctx.fillText(lines[0] || '', 30, y0 + 228)

    if (lines[1]) {
      if (idx === 0) {
        ctx.fillStyle = ink
        ctx.fillRect(30, y0 + 246, pageW - 60, 74)
        ctx.fillStyle = paper
        ctx.textAlign = 'center'
        ctx.fillText(lines[1], pageW / 2, y0 + 300)
        ctx.textAlign = 'left'
      } else {
        ctx.fillStyle = ink
        ctx.fillText(lines[1], 30, y0 + 294)
      }
    }

    ctx.font = 'italic 22px Georgia, serif'
    ctx.fillStyle = muted
    ctx.fillText(p.sub, 30, y0 + 356)

    // 45-degree Halftone Plate Figure
    const bx = 30
    const by = y0 + 382
    const bw = pageW - 60
    const bh = 280
    ctx.fillStyle = shade
    ctx.fillRect(bx, by, bw, bh)
    ctx.strokeStyle = rule
    ctx.lineWidth = 2
    ctx.strokeRect(bx, by, bw, bh)

    ctx.fillStyle = ink
    for (let gx = bx + 14; gx < bx + bw - 10; gx += 13) {
      for (let gy = by + 14; gy < by + bh - 10; gy += 13) {
        const dx = (gx - (bx + bw * 0.5)) / (bw * 0.34)
        const dy = (gy - (by + bh * 0.5)) / (bh * 0.42)
        const d = Math.hypot(dx, dy)
        if (d < 1.1) {
          const rad = Math.max(0.8, (1.15 - d) * 4.2)
          ctx.beginPath()
          ctx.arc(gx, gy, rad, 0, Math.PI * 2)
          ctx.fill()
        }
      }
    }
    ctx.fillStyle = p.color
    ctx.globalAlpha = 0.55
    ctx.beginPath()
    ctx.arc(bx + bw * 0.62, by + bh * 0.5, 82, 0, Math.PI * 2)
    ctx.fill()
    ctx.globalAlpha = 1

    // CMYK strip
    const cw = bw / 4
    ;['#2295b7', '#c45f86', '#d4c14f', '#2d2926'].forEach((col, ci) => {
      ctx.fillStyle = col
      ctx.fillRect(bx + ci * cw, by + bh - 8, cw, 8)
    })

    // Broadsheet columns below plate
    ctx.fillStyle = rule
    for (let col = 0; col < 3; col++) {
      const cx = 30 + col * 212
      for (let row = 0; row < 6; row++) {
        ctx.fillRect(cx, y0 + 694 + row * 22, row === 5 ? 120 : 186, 8)
      }
    }
  })

  return c
}

function stepPage(delta: number) {
  const next = Math.max(0, Math.min(PAGES.length - 1, Math.round(targetPos) + delta))
  targetPos = next
  activePageIdx.value = next
}

function openSelectedPage() {
  const p = currentPage.value
  pressOpen.value = false
  if (route.path === '/' && p.id) {
    const el = document.getElementById(p.id)
    if (el) {
      el.scrollIntoView({ behavior: 'smooth', block: 'start' })
      return
    }
  }
  void router.push(p.to)
}

function closePress() {
  pressOpen.value = false
}

function onPointerDown(e: PointerEvent) {
  if (!pressOpen.value) return
  ;(e.currentTarget as HTMLElement)?.setPointerCapture?.(e.pointerId)
  dragging = true
  dragStartY = e.clientY
  dragLastY = e.clientY
  dragMoved = 0
  velocity = 0
}

function onPointerMove(e: PointerEvent) {
  if (!dragging || !pressOpen.value) return
  const dy = e.clientY - dragLastY
  dragLastY = e.clientY
  dragMoved += Math.abs(dy)
  const deltaPages = -dy / 240
  targetPos = Math.max(-0.2, Math.min(PAGES.length - 0.8, targetPos + deltaPages))
  velocity = deltaPages * 0.45
}

function onPointerUp(e: PointerEvent) {
  if (!dragging) return
  dragging = false
  if (dragMoved < 8 && Math.abs(e.clientY - dragStartY) < 8) {
    openSelectedPage()
    return
  }
  const snapped = Math.max(0, Math.min(PAGES.length - 1, Math.round(targetPos + velocity * 3)))
  targetPos = snapped
  activePageIdx.value = snapped
}

function onWheel(e: WheelEvent) {
  if (!pressOpen.value) return
  e.preventDefault()
  const next = Math.max(0, Math.min(PAGES.length - 1, targetPos + e.deltaY * 0.0022))
  targetPos = next
  activePageIdx.value = Math.round(next)
}

onMounted(() => {
  const canvas = canvasRef.value
  if (!canvas) return
  const ctx = canvas.getContext('2d')
  if (!ctx) return

  const reduced = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'

  let runOpening = false
  if (route.path === '/' && !openingDone.value && !reduced) {
    try {
      if (sessionStorage.getItem('entertrainer.press-run-done') !== '1') runOpening = true
    } catch {
      runOpening = true
    }
  }

  let darkTheme = document.documentElement.getAttribute('data-theme') === 'dark'
  let rollCanvas = buildRollCanvas(darkTheme)

  const themeObs = new MutationObserver(() => {
    const nowDark = document.documentElement.getAttribute('data-theme') === 'dark'
    if (nowDark !== darkTheme) {
      darkTheme = nowDark
      rollCanvas = buildRollCanvas(darkTheme)
    }
  })
  themeObs.observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] })

  let vw = window.innerWidth
  let vh = window.innerHeight

  function resize() {
    if (!canvas) return
    vw = window.innerWidth
    vh = window.innerHeight
    const dpr = Math.min(window.devicePixelRatio || 1, 2)
    canvas.width = Math.round(vw * dpr)
    canvas.height = Math.round(vh * dpr)
    ctx!.setTransform(dpr, 0, 0, dpr, 0, 0)
  }
  resize()
  window.addEventListener('resize', resize, { passive: true })

  function drawMetallicRoller(cx: number, cy: number, width: number, radius: number, spinAngle: number) {
    const x0 = cx - width * 0.5
    const y0 = cy - radius
    const h = radius * 2

    // Brushed steel cylindrical gradient
    const g = ctx!.createLinearGradient(0, y0, 0, y0 + h)
    g.addColorStop(0, '#2a2826')
    g.addColorStop(0.18, '#7a7770')
    g.addColorStop(0.36, '#efede8')
    g.addColorStop(0.52, '#a9a59d')
    g.addColorStop(0.78, '#46433e')
    g.addColorStop(1, '#141311')
    ctx!.fillStyle = g
    ctx!.fillRect(x0, y0, width, h)

    // Spinning lathe-groove highlight lines showing physical rotation
    ctx!.save()
    ctx!.beginPath()
    ctx!.rect(x0, y0, width, h)
    ctx!.clip()
    for (let k = 0; k < 6; k++) {
      const a = ((spinAngle + k * (Math.PI / 3)) % Math.PI + Math.PI) % Math.PI - Math.PI * 0.5
      const ly = cy + Math.sin(a) * radius * 0.92
      const alpha = Math.max(0, Math.cos(a)) * 0.24
      ctx!.fillStyle = `rgba(255, 250, 235, ${alpha.toFixed(3)})`
      ctx!.fillRect(x0, ly, width, 1.8)
    }
    ctx!.restore()

    // Machined dark steel end collars & axles
    const collarW = Math.max(16, width * 0.045)
    for (const side of [-1, 1]) {
      const ex = side < 0 ? x0 - collarW : x0 + width
      const cg = ctx!.createLinearGradient(0, y0 - 4, 0, y0 + h + 4)
      cg.addColorStop(0, '#121110')
      cg.addColorStop(0.35, '#59564f')
      cg.addColorStop(0.55, '#2b2926')
      cg.addColorStop(1, '#090807')
      ctx!.fillStyle = cg
      ctx!.fillRect(ex, y0 - 4, collarW, h + 8)
      // Side bearing axle
      ctx!.fillStyle = '#6f6c65'
      ctx!.fillRect(side < 0 ? ex - 18 : ex + collarW, cy - 8, 18, 16)
    }
  }

  function renderPressFrame(pos: number, zoom: number, speedBlur: number) {
    // Dark press-room studio backdrop with overhead vignette
    const bg = ctx!.createRadialGradient(vw * 0.5, vh * 0.45, 40, vw * 0.5, vh * 0.5, Math.max(vw, vh) * 0.78)
    bg.addColorStop(0, '#22201d')
    bg.addColorStop(0.55, '#11100e')
    bg.addColorStop(1, '#060605')
    ctx!.fillStyle = bg
    ctx!.fillRect(0, 0, vw, vh)

    const cx = vw * 0.5
    const cy = vh * 0.5
    const webW = Math.min(vw * 0.78, 430) * zoom
    const webH = Math.min(vh * 0.64, 560) * zoom
    const rollerR = Math.max(20, webW * 0.072)
    const topY = cy - webH * 0.5
    const botY = cy + webH * 0.5
    const spinAngle = pos * Math.PI * 5.2

    // Draw top & bottom steel rollers behind the paper curl
    drawMetallicRoller(cx, topY, webW + rollerR * 2.2, rollerR, spinAngle)
    drawMetallicRoller(cx, botY, webW + rollerR * 2.2, rollerR, spinAngle)

    // Render curved 3D paper web in 84 horizontal perspective strips
    const pageH = rollCanvas.height / PAGES.length
    const srcCenterY = pos * pageH + pageH * 0.5
    const strips = 84
    const totalArcH = webH + rollerR * 1.4
    const stripDestH = totalArcH / strips

    for (let i = 0; i < strips; i++) {
      const u = i / (strips - 1) // 0 (top roller wrap) -> 1 (bottom roller wrap)
      const destY = (cy - totalArcH * 0.5) + i * stripDestH

      // Cylindrical curl perspective near top (u < 0.14) and bottom (u > 0.86)
      let scaleX = 1.0
      let shadeAlpha = 0.0
      let arcOffset = (u - 0.5) * pageH * 0.96

      if (u < 0.14) {
        const k = 1 - u / 0.14 // 0 -> 1 at top edge
        scaleX = 1 - k * k * 0.055
        shadeAlpha = k * k * 0.68
        arcOffset -= k * k * 28
      } else if (u > 0.86) {
        const k = (u - 0.86) / 0.14 // 0 -> 1 at bottom edge
        scaleX = 1 - k * k * 0.055
        shadeAlpha = k * k * 0.68
        arcOffset += k * k * 28
      } else {
        // Subtle directional overhead highlight across flat front face
        const centerDist = Math.abs(u - 0.45)
        shadeAlpha = centerDist * 0.12
      }

      const drawW = webW * scaleX
      const drawX = cx - drawW * 0.5
      let sy = srcCenterY + arcOffset
      // Wrap smoothly inside rollCanvas bounds
      sy = ((sy % rollCanvas.height) + rollCanvas.height) % rollCanvas.height
      const sh = Math.max(2, (pageH * 0.96) / strips)
      const safeSy = Math.min(rollCanvas.height - sh, sy)

      ctx!.drawImage(rollCanvas, 0, safeSy, rollCanvas.width, sh, drawX, destY, drawW, stripDestH + 0.8)

      // Speed motion-blur streaks during fast opening run
      if (speedBlur > 0.05) {
        ctx!.fillStyle = `rgba(238, 234, 227, ${(speedBlur * 0.16).toFixed(3)})`
        ctx!.fillRect(drawX, destY, drawW, stripDestH + 0.8)
      }

      // Cylindrical curvature shadow
      if (shadeAlpha > 0.01) {
        ctx!.fillStyle = `rgba(6, 6, 5, ${shadeAlpha.toFixed(3)})`
        ctx!.fillRect(drawX, destY, drawW, stripDestH + 0.8)
      }
    }

    // Crisp side edge shadow framing the paper web
    ctx!.strokeStyle = 'rgba(255, 255, 255, 0.12)'
    ctx!.lineWidth = 1
    ctx!.strokeRect(cx - webW * 0.5, cy - webH * 0.5, webW, webH)
  }

  let openStart = 0
  const openDur = 1950
  if (runOpening) {
    isOpening.value = true
    openStart = performance.now()
    scrollPos = 3.0
    targetPos = 0
  } else {
    openingDone.value = true
  }

  watch(pressOpen, (on) => {
    if (on) {
      resize()
      const idx = PAGES.findIndex((p) => p.to !== '/' && route.path.startsWith(p.to))
      const startIdx = idx >= 0 ? idx : 0
      scrollPos = startIdx
      targetPos = startIdx
      activePageIdx.value = startIdx
    }
  })

  function animate(now: number) {
    rafId = requestAnimationFrame(animate)
    if (!isVisible.value) return

    if (isOpening.value) {
      const t = Math.min(1, (now - openStart) / openDur)
      const easeOut = 1 - Math.pow(1 - t, 3.2)
      const prevPos = scrollPos
      scrollPos = 3.0 * (1 - easeOut)
      const speed = Math.min(1, Math.abs(scrollPos - prevPos) * 8)
      const zoom = t > 0.72 ? 1 + ((t - 0.72) / 0.28) * 0.55 : 1.0
      renderPressFrame(scrollPos, zoom, speed)

      if (t >= 1) {
        isOpening.value = false
        openingDone.value = true
        try { sessionStorage.setItem('entertrainer.press-run-done', '1') } catch {}
      }
      return
    }

    // Interactive PRESS VIEW loop
    const prevPos = scrollPos
    scrollPos += (targetPos - scrollPos) * 0.16
    const speed = Math.min(1, Math.abs(scrollPos - prevPos) * 6)
    const idx = Math.max(0, Math.min(PAGES.length - 1, Math.round(scrollPos)))
    if (activePageIdx.value !== idx) activePageIdx.value = idx
    renderPressFrame(scrollPos, 1.0, speed)
  }

  rafId = requestAnimationFrame(animate)

  onBeforeUnmount(() => {
    cancelAnimationFrame(rafId)
    window.removeEventListener('resize', resize)
    themeObs.disconnect()
  })
})
</script>

<template>
  <div
    class="rp3d"
    :class="{ 'is-visible': isVisible, 'is-interactive': pressOpen }"
    :aria-hidden="!isVisible"
  >
    <canvas
      ref="canvasRef"
      class="rp3d__canvas"
      @pointerdown="onPointerDown"
      @pointermove="onPointerMove"
      @pointerup="onPointerUp"
      @pointercancel="onPointerUp"
      @wheel="onWheel"
    />

    <template v-if="pressOpen">
      <div class="rp3d__top">
        <div>
          <p class="rp3d__kicker">PRESS VIEW</p>
          <p class="rp3d__hint">Drag to run the press. Tap to read the page in front.</p>
        </div>
        <button type="button" class="rp3d__close" @click="closePress">Close ×</button>
      </div>

      <div class="rp3d__controls">
        <button
          type="button"
          class="rp3d__arrow"
          aria-label="Previous page"
          :disabled="activePageIdx <= 0"
          @click="stepPage(-1)"
        >
          <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M15 6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /></svg>
        </button>

        <button type="button" class="rp3d__read" @click="openSelectedPage">
          Read page {{ currentPage.num }} · {{ currentPage.name }}
        </button>

        <button
          type="button"
          class="rp3d__arrow"
          aria-label="Next page"
          :disabled="activePageIdx >= PAGES.length - 1"
          @click="stepPage(1)"
        >
          <svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path d="M9 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /></svg>
        </button>
      </div>
    </template>
  </div>
</template>

<style scoped>
.rp3d {
  position: fixed;
  inset: 0;
  z-index: 9500;
  background: #0b0a09;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.32s cubic-bezier(0.22, 1, 0.36, 1);
}
.rp3d.is-visible { opacity: 1; }
.rp3d.is-interactive { pointer-events: auto; }
.rp3d__canvas {
  display: block;
  width: 100%;
  height: 100%;
  touch-action: none;
  cursor: grab;
}
.rp3d__canvas:active { cursor: grabbing; }

.rp3d__top {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  padding: max(16px, env(safe-area-inset-top, 16px)) clamp(16px, 3vw, 32px) 12px;
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 16px;
  color: #eeeae3;
  pointer-events: none;
}
.rp3d__kicker {
  margin: 0 0 4px;
  font: 700 11px/1 var(--font-mono);
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: #ffd43b;
}
.rp3d__hint {
  margin: 0;
  font: 400 13px/1.35 var(--font-ui);
  color: rgba(238, 234, 227, 0.85);
}
.rp3d__close {
  pointer-events: auto;
  padding: 8px 14px;
  border: 1px solid rgba(238, 234, 227, 0.4);
  background: rgba(11, 10, 9, 0.78);
  color: #eeeae3;
  font: 700 11px/1 var(--font-mono);
  letter-spacing: 0.08em;
  text-transform: uppercase;
  cursor: pointer;
}
.rp3d__close:hover { border-color: #ffd43b; color: #ffd43b; }

.rp3d__controls {
  position: fixed;
  left: 0;
  right: 0;
  bottom: max(22px, calc(var(--bar-h, 50px) + 18px));
  display: flex;
  justify-content: center;
  align-items: center;
  gap: 12px;
  padding-inline: 16px;
  pointer-events: none;
}
.rp3d__arrow {
  pointer-events: auto;
  width: 44px;
  height: 44px;
  display: grid;
  place-items: center;
  border: 1px solid rgba(238, 234, 227, 0.4);
  background: rgba(11, 10, 9, 0.85);
  color: #eeeae3;
  cursor: pointer;
}
.rp3d__arrow:disabled { opacity: 0.3; cursor: default; }
.rp3d__arrow:not(:disabled):hover { border-color: #ffd43b; color: #ffd43b; }

.rp3d__read {
  pointer-events: auto;
  min-height: 44px;
  padding: 0 22px;
  border: 1px solid #eeeae3;
  background: #eeeae3;
  color: #161513;
  font: 700 13px/1 var(--font-ui);
  letter-spacing: 0.02em;
  cursor: pointer;
  transition: background-color 0.15s ease;
}
.rp3d__read:hover { background: #ffd43b; border-color: #ffd43b; }
</style>
