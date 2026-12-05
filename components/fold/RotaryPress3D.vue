<script setup lang="ts">
import * as THREE from 'three'

/**
 * Three.js 3D Rotary Newspaper Press Engine (Original Nuxt 3 Implementation).
 *
 * Powers two seamless physical modes:
 * 1. Opening Press Run: Fast spinning steel rollers feed Entertrainer's
 *    5-page broadsheet web across the 3D cylinders, decelerating onto Page 1.
 * 2. Interactive PRESS VIEW: Triggered anytime from the bottom Press Bar —
 *    drag vertically (or use arrows) to physically spin the rollers and run
 *    the entire website web around the 3D cylinders, then tap to read.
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

let renderer: THREE.WebGLRenderer | null = null
let rafId = 0
let scrollPos = 0       // 0 .. PAGES.length - 1
let targetPos = 0
let velocity = 0
let dragging = false
let dragStartY = 0
let dragLastY = 0
let dragMoved = 0

function buildBroadsheetTexture(dark: boolean): THREE.CanvasTexture {
  const pageW = 768
  const pageH = 980
  const totalH = pageH * PAGES.length
  const c = document.createElement('canvas')
  c.width = pageW
  c.height = totalH
  const ctx = c.getContext('2d')!

  const paper = dark ? '#181715' : '#eeeae3'
  const shade = dark ? '#22201d' : '#e0dad0'
  const ink = dark ? '#eeeae3' : '#2d2926'
  const muted = dark ? '#9c968d' : '#5e5a54'
  const rule = dark ? 'rgba(238,234,227,0.22)' : 'rgba(45,41,38,0.25)'

  ctx.fillStyle = paper
  ctx.fillRect(0, 0, pageW, totalH)

  const swatches = ['#2d2926', '#d4c14f', '#2295b7', '#2e6b4e', '#b54d2b']

  PAGES.forEach((p, idx) => {
    const y0 = idx * pageH

    // Dashed CUT line between sheets
    if (idx > 0) {
      ctx.save()
      ctx.strokeStyle = rule
      ctx.setLineDash([8, 8])
      ctx.lineWidth = 2
      ctx.beginPath()
      ctx.moveTo(36, y0 + 18)
      ctx.lineTo(pageW - 36, y0 + 18)
      ctx.stroke()
      ctx.restore()
    }

    // Top 5-swatch colour registration strip
    const swW = (pageW - 72) / 5
    swatches.forEach((col, si) => {
      ctx.fillStyle = col
      ctx.globalAlpha = si === idx ? 1 : 0.35
      ctx.fillRect(36 + si * swW, y0 + 36, swW - 4, 16)
    })
    ctx.globalAlpha = 1

    // Masthead / Page Flag
    ctx.strokeStyle = ink
    ctx.lineWidth = 3
    ctx.beginPath()
    ctx.moveTo(36, y0 + 70)
    ctx.lineTo(pageW - 36, y0 + 70)
    ctx.stroke()

    ctx.fillStyle = ink
    ctx.font = '800 54px Georgia, serif'
    ctx.textAlign = 'center'
    ctx.fillText(idx === 0 ? 'entertrainer' : p.name, pageW / 2, y0 + 132)

    ctx.font = '700 16px monospace'
    ctx.fillStyle = muted
    ctx.textAlign = 'left'
    ctx.fillText(`PAGE ${p.num} · ${p.name.toUpperCase()}`, 36, y0 + 166)
    ctx.textAlign = 'right'
    ctx.fillText('EDITION NO. 1', pageW - 36, y0 + 166)

    // Plate accent bar
    ctx.fillStyle = p.color
    ctx.fillRect(36, y0 + 184, pageW - 72, 10)

    // Two-line monumental headline (second line inverted on Page 1)
    const lines = p.hed.split('\n')
    ctx.textAlign = 'left'
    ctx.font = '800 62px Georgia, serif'
    ctx.fillStyle = ink
    ctx.fillText(lines[0] || '', 36, y0 + 266)

    if (lines[1]) {
      if (idx === 0) {
        ctx.fillStyle = ink
        ctx.fillRect(36, y0 + 286, pageW - 72, 82)
        ctx.fillStyle = paper
        ctx.fillText(lines[1], 52, y0 + 346)
      } else {
        ctx.fillStyle = ink
        ctx.fillText(lines[1], 36, y0 + 338)
      }
    }

    // Subheadline
    ctx.font = 'italic 24px Georgia, serif'
    ctx.fillStyle = muted
    ctx.fillText(p.sub, 36, y0 + 408)

    // Halftone Plate Illustration Box
    const bx = 36
    const by = y0 + 438
    const bw = pageW - 72
    const bh = 310
    ctx.fillStyle = shade
    ctx.fillRect(bx, by, bw, bh)
    ctx.strokeStyle = rule
    ctx.lineWidth = 2
    ctx.strokeRect(bx, by, bw, bh)

    // 45-degree halftone dots inside plate
    ctx.fillStyle = ink
    for (let gx = bx + 16; gx < bx + bw - 12; gx += 14) {
      for (let gy = by + 16; gy < by + bh - 12; gy += 14) {
        const dx = (gx - (bx + bw * 0.5)) / (bw * 0.36)
        const dy = (gy - (by + bh * 0.5)) / (bh * 0.42)
        const d = Math.hypot(dx, dy)
        const rad = Math.max(0.8, (1.15 - d) * 4.4)
        if (d < 1.1) {
          ctx.beginPath()
          ctx.arc(gx, gy, rad, 0, Math.PI * 2)
          ctx.fill()
        }
      }
    }
    // Duotone accent circle on plate
    ctx.fillStyle = p.color
    ctx.globalAlpha = 0.52
    ctx.beginPath()
    ctx.arc(bx + bw * 0.62, by + bh * 0.5, 92, 0, Math.PI * 2)
    ctx.fill()
    ctx.globalAlpha = 1

    // Editorial column copy rules below plate
    ctx.fillStyle = rule
    for (let col = 0; col < 3; col++) {
      const cx = 36 + col * 240
      for (let row = 0; row < 6; row++) {
        ctx.fillRect(cx, y0 + 784 + row * 22, row === 5 ? 140 : 210, 8)
      }
    }
  })

  const tex = new THREE.CanvasTexture(c)
  tex.wrapS = THREE.ClampToEdgeWrapping
  tex.wrapT = THREE.RepeatWrapping
  tex.anisotropy = 8
  tex.colorSpace = THREE.SRGBColorSpace
  return tex
}

function stepPage(delta: number) {
  targetPos = Math.max(0, Math.min(PAGES.length - 1, Math.round(targetPos) + delta))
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
  // Dragging UP advances the paper roll downward -> next page
  const deltaPages = -dy / 260
  targetPos = Math.max(-0.2, Math.min(PAGES.length - 0.8, targetPos + deltaPages))
  velocity = deltaPages * 0.4
}

function onPointerUp(e: PointerEvent) {
  if (!dragging) return
  dragging = false
  // Short tap on center web opens the page in front!
  if (dragMoved < 10 && Math.abs(e.clientY - dragStartY) < 10) {
    openSelectedPage()
    return
  }
  // Snap cleanly to nearest page with flywheel coast
  targetPos = Math.max(0, Math.min(PAGES.length - 1, Math.round(targetPos + velocity * 3)))
}

function onWheel(e: WheelEvent) {
  if (!pressOpen.value) return
  e.preventDefault()
  targetPos = Math.max(0, Math.min(PAGES.length - 1, targetPos + e.deltaY * 0.0022))
}

onMounted(() => {
  const canvas = canvasRef.value
  if (!canvas) return

  const reduced = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'

  // Determine whether to run the 3D Opening Press Run (home route, once per tab session)
  let runOpening = false
  if (route.path === '/' && !openingDone.value && !reduced) {
    try {
      if (sessionStorage.getItem('entertrainer.press-run-done') !== '1') {
        runOpening = true
      }
    } catch {
      runOpening = true
    }
  }

  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false, powerPreference: 'high-performance' })
  } catch {
    openingDone.value = true
    return
  }

  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2))
  renderer.toneMapping = THREE.ACESFilmicToneMapping
  renderer.toneMappingExposure = 1.15

  const scene = new THREE.Scene()
  scene.background = new THREE.Color(0x0b0a09)
  scene.fog = new THREE.Fog(0x0b0a09, 7.5, 19)

  const camera = new THREE.PerspectiveCamera(40, window.innerWidth / window.innerHeight, 0.1, 50)
  camera.position.set(0, 0, 7.6)

  // Dramatic press-room studio lighting
  scene.add(new THREE.AmbientLight(0xfff8eb, 0.72))

  const overhead = new THREE.DirectionalLight(0xfff4d6, 2.2)
  overhead.position.set(0.8, 5.5, 6.2)
  scene.add(overhead)

  const rimLeft = new THREE.DirectionalLight(0xd4c14f, 1.1)
  rimLeft.position.set(-5.0, 1.5, 3.0)
  scene.add(rimLeft)

  const rimRight = new THREE.DirectionalLight(0x2295b7, 0.85)
  rimRight.position.set(5.0, -2.0, 3.5)
  scene.add(rimRight)

  // Press Assembly Group
  const pressGroup = new THREE.Group()
  scene.add(pressGroup)

  const webW = 3.4
  const webH = 4.6
  const rollerR = 0.44
  const rollerLen = webW + 0.9

  // Brushed Steel Rollers (top & bottom) with machined end collars
  const steelMat = new THREE.MeshStandardMaterial({
    color: 0xd8d5ce,
    metalness: 0.88,
    roughness: 0.24
  })
  const collarMat = new THREE.MeshStandardMaterial({
    color: 0x2b2926,
    metalness: 0.75,
    roughness: 0.35
  })

  function makeRoller(yPos: number) {
    const g = new THREE.Group()
    g.position.set(0, yPos, -rollerR)
    const cyl = new THREE.Mesh(new THREE.CylinderGeometry(rollerR, rollerR, rollerLen, 36), steelMat)
    cyl.rotation.z = Math.PI / 2
    g.add(cyl)
    for (const side of [-1, 1]) {
      const collar = new THREE.Mesh(new THREE.CylinderGeometry(rollerR * 1.12, rollerR * 1.12, 0.18, 28), collarMat)
      collar.rotation.z = Math.PI / 2
      collar.position.x = side * (webW * 0.5 + 0.24)
      g.add(collar)
      // End bearing axle
      const axle = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.14, 0.42, 18), steelMat)
      axle.rotation.z = Math.PI / 2
      axle.position.x = side * (webW * 0.5 + 0.46)
      g.add(axle)
    }
    return g
  }

  const topRoller = makeRoller(webH * 0.5)
  const botRoller = makeRoller(-webH * 0.5)
  pressGroup.add(topRoller, botRoller)

  // Curved 3D Continuous Paper Web wrapping smoothly over top & bottom rollers!
  const segX = 24
  const segY = 72
  const webGeo = new THREE.PlaneGeometry(webW, webH + rollerR * Math.PI, segX, segY)
  const posAttr = webGeo.attributes.position
  const halfFlat = webH * 0.5
  const arcLen = rollerR * Math.PI * 0.55

  for (let i = 0; i < posAttr.count; i++) {
    const x = posAttr.getX(i)
    const y = posAttr.getY(i)
    let ny = y
    let nz = 0
    if (y > halfFlat) {
      // Wrap smoothly over TOP cylinder
      const s = Math.min(arcLen, y - halfFlat)
      const a = s / rollerR
      ny = halfFlat + Math.sin(a) * rollerR
      nz = -rollerR + Math.cos(a) * rollerR
    } else if (y < -halfFlat) {
      // Wrap smoothly under BOTTOM cylinder
      const s = Math.min(arcLen, -halfFlat - y)
      const a = s / rollerR
      ny = -halfFlat - Math.sin(a) * rollerR
      nz = -rollerR + Math.cos(a) * rollerR
    } else {
      // Subtle paper tension bow across the front face
      const u = y / halfFlat
      nz = (1 - u * u) * 0.06
    }
    posAttr.setXYZ(i, x, ny, nz + 0.02)
  }
  webGeo.computeVertexNormals()

  let darkTheme = document.documentElement.getAttribute('data-theme') === 'dark'
  let paperTex = buildBroadsheetTexture(darkTheme)
  // Show 1 page height at a time on the front web face
  paperTex.repeat.set(1, 1 / PAGES.length)

  const paperMat = new THREE.MeshStandardMaterial({
    map: paperTex,
    roughness: 0.78,
    metalness: 0.04
  })
  const webMesh = new THREE.Mesh(webGeo, paperMat)
  pressGroup.add(webMesh)

  // Rebuild texture if user switches Day / Night edition
  const themeObs = new MutationObserver(() => {
    const nowDark = document.documentElement.getAttribute('data-theme') === 'dark'
    if (nowDark !== darkTheme) {
      darkTheme = nowDark
      paperTex.dispose()
      paperTex = buildBroadsheetTexture(darkTheme)
      paperTex.repeat.set(1, 1 / PAGES.length)
      paperMat.map = paperTex
      paperMat.needsUpdate = true
    }
  })
  themeObs.observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] })

  function resize() {
    if (!renderer) return
    const w = window.innerWidth
    const h = window.innerHeight
    renderer.setSize(w, h, false)
    camera.aspect = w / h
    camera.position.z = w < 640 ? 9.4 : 7.8
    camera.updateProjectionMatrix()
  }
  resize()
  window.addEventListener('resize', resize, { passive: true })

  // Opening Run State
  let openStart = 0
  const openDur = 2150
  if (runOpening) {
    isOpening.value = true
    openStart = performance.now()
    scrollPos = 3.2 // starts speeding through Pages 4 -> 3 -> 2 -> 1!
    targetPos = 0
  } else {
    openingDone.value = true
  }

  // Sync Press View to current route when opened
  watch(pressOpen, (on) => {
    if (on) {
      const idx = PAGES.findIndex((p) => p.to !== '/' && route.path.startsWith(p.to))
      const startIdx = idx >= 0 ? idx : 0
      scrollPos = startIdx
      targetPos = startIdx
      activePageIdx.value = startIdx
    }
  })

  function animate(now: number) {
    rafId = requestAnimationFrame(animate)
    if (!renderer || !isVisible.value) return

    if (isOpening.value) {
      const t = Math.min(1, (now - openStart) / openDur)
      // Heavy rotary press deceleration curve (cubic ease-out)
      const easeOut = 1 - Math.pow(1 - t, 3.2)
      scrollPos = 3.2 * (1 - easeOut)

      // Camera starts angled low looking up the fast-moving web, then levels & zooms into Page 1
      const camEase = 1 - Math.pow(1 - t, 2.5)
      const baseZ = window.innerWidth < 640 ? 9.4 : 7.8
      camera.position.y = -1.6 * (1 - camEase)
      camera.position.z = baseZ - (t > 0.72 ? ((t - 0.72) / 0.28) * 3.4 : 0)
      camera.lookAt(0, 0, 0)
      pressGroup.rotation.x = 0.32 * (1 - camEase)

      // Spin steel rollers in lockstep with paper web velocity
      const rot = scrollPos * Math.PI * 2.8
      topRoller.rotation.x = rot
      botRoller.rotation.x = rot

      // Map scrollPos (0 = Page 1 top) to Three.js UV offset.y (1 - 1/N = Page 1)
      paperTex.offset.y = ((PAGES.length - 1) - scrollPos) / PAGES.length
      renderer.render(scene, camera)

      if (t >= 1) {
        isOpening.value = false
        openingDone.value = true
        camera.position.set(0, 0, baseZ)
        camera.lookAt(0, 0, 0)
        pressGroup.rotation.x = 0
        try { sessionStorage.setItem('entertrainer.press-run-done', '1') } catch {}
      }
      return
    }

    // Interactive PRESS VIEW loop
    scrollPos += (targetPos - scrollPos) * 0.14
    const clampedIdx = Math.max(0, Math.min(PAGES.length - 1, Math.round(scrollPos)))
    if (activePageIdx.value !== clampedIdx) activePageIdx.value = clampedIdx

    const rot = scrollPos * Math.PI * 2.6
    topRoller.rotation.x = rot
    botRoller.rotation.x = rot
    paperTex.offset.y = ((PAGES.length - 1) - scrollPos) / PAGES.length

    // Subtle press-room camera presence
    pressGroup.rotation.x = 0.08
    pressGroup.rotation.y = Math.sin(now * 0.0005) * 0.04
    renderer.render(scene, camera)
  }

  rafId = requestAnimationFrame(animate)

  onBeforeUnmount(() => {
    cancelAnimationFrame(rafId)
    window.removeEventListener('resize', resize)
    themeObs.disconnect()
    paperTex.dispose()
    webGeo.dispose()
    paperMat.dispose()
    steelMat.dispose()
    collarMat.dispose()
    renderer?.dispose()
    renderer = null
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

    <!-- PRESS VIEW Interactive HUD (matches thefold.news 00:22-00:28) -->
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
  transition: opacity 0.36s cubic-bezier(0.22, 1, 0.36, 1);
}
.rp3d.is-visible {
  opacity: 1;
}
.rp3d.is-interactive {
  pointer-events: auto;
}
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
  color: rgba(238, 234, 227, 0.82);
}
.rp3d__close {
  pointer-events: auto;
  padding: 8px 14px;
  border: 1px solid rgba(238, 234, 227, 0.35);
  background: rgba(11, 10, 9, 0.72);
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
  border: 1px solid rgba(238, 234, 227, 0.35);
  background: rgba(11, 10, 9, 0.8);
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
.rp3d__read:hover {
  background: #ffd43b;
  border-color: #ffd43b;
}
</style>
