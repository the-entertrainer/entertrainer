<script setup lang="ts">
import * as THREE from 'three'

/**
 * Interactive 3D WebGL Kinetic Fold Stage (Three.js).
 *
 * Features:
 * 1. Sculpted 3D Golden Coiled Snake-'e' Ribbon Monolith tracing the exact
 *    symbolic lowercase 'e' + extended coiled tail in 3D space with PBR
 *    metallic Sacred Yellow (#FFD43B) shading and sculpted viper head.
 * 2. Live vertex-displaced 3D Folding Paper-Grid Plane behind the emblem that
 *    physically folds along its central crease and ripples smoothly with
 *    pointer movement and scroll progress.
 * 3. Orbiting geometric editorial rings catching key + rim light.
 * 4. Automatically pauses via IntersectionObserver when offscreen and degrades
 *    gracefully on reduced-motion or non-WebGL devices.
 */
const host = ref<HTMLElement | null>(null)
const canvasRef = ref<HTMLCanvasElement | null>(null)
const webglReady = ref(false)

let rafId = 0
let renderer: THREE.WebGLRenderer | null = null
let io: IntersectionObserver | null = null
let visible = true

onMounted(() => {
  const container = host.value
  const canvas = canvasRef.value
  if (!container || !canvas) return

  const reduced = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'

  try {
    renderer = new THREE.WebGLRenderer({
      canvas,
      antialias: true,
      alpha: true,
      powerPreference: 'high-performance'
    })
  } catch {
    return
  }

  webglReady.value = true
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2))
  renderer.toneMapping = THREE.ACESFilmicToneMapping
  renderer.toneMappingExposure = 1.12

  const scene = new THREE.Scene()
  const camera = new THREE.PerspectiveCamera(38, 1, 0.1, 100)
  camera.position.set(0, 0.15, 9.8)

  // ── Studio Three-Point Lighting ──────────────────────────────────────────
  const ambient = new THREE.AmbientLight(0xffffff, 0.9)
  scene.add(ambient)

  const keyLight = new THREE.DirectionalLight(0xfff6dc, 2.2)
  keyLight.position.set(4.5, 6.0, 7.5)
  scene.add(keyLight)

  const rimLight = new THREE.DirectionalLight(0xffd43b, 1.8)
  rimLight.position.set(-6.0, -3.5, 4.0)
  scene.add(rimLight)

  const fillLight = new THREE.PointLight(0xe8542a, 0.9, 18)
  fillLight.position.set(-2.4, 1.8, 3.8)
  scene.add(fillLight)

  // ── 1. Vertex-Displaced 3D Folding Architectural Sheet ───────────────────
  const sheetGeo = new THREE.PlaneGeometry(18, 12, 42, 28)
  const basePos = new Float32Array(sheetGeo.attributes.position.array)
  const sheetMat = new THREE.MeshStandardMaterial({
    color: 0xf4f4f6,
    roughness: 0.78,
    metalness: 0.06,
    wireframe: false,
    transparent: true,
    opacity: 0.55,
    side: THREE.DoubleSide
  })
  const sheetMesh = new THREE.Mesh(sheetGeo, sheetMat)
  sheetMesh.position.set(0, 0, -2.6)
  scene.add(sheetMesh)

  // Crisp subtle hairline wireframe overlay on the folding sheet
  const wireMat = new THREE.MeshBasicMaterial({
    color: 0x161618,
    wireframe: true,
    transparent: true,
    opacity: 0.065
  })
  const wireMesh = new THREE.Mesh(sheetGeo, wireMat)
  wireMesh.position.set(0, 0, -2.56)
  scene.add(wireMesh)

  // ── 2. Sculpted 3D Coiled Snake-'e' Monolith ─────────────────────────────
  const emblemGroup = new THREE.Group()
  scene.add(emblemGroup)

  // Trace the exact symbolic lowercase 'e' + extended coiled tail in 3D coordinates
  const snakePts: THREE.Vector3[] = []
  const scale = 0.0285
  const toWorld = (x: number, y: number, z: number) =>
    new THREE.Vector3((x - 120) * scale, -(y - 120) * scale, z)

  // Crossbar: inner-left (104, 122) -> right (152, 122), slight forward Z relief
  for (let k = 0; k < 10; k++) {
    const u = k / 9
    snakePts.push(toWorld(104 + u * 48, 122, 0.34 - u * 0.08))
  }
  // Upper arch + left wall + lower bowl of 'e'
  const ex = 123
  const ey = 122
  for (let k = 1; k <= 57; k++) {
    const u = k / 57
    const a = -u * (1.74 * Math.PI)
    let extra = 0
    if (a < -1.35 * Math.PI) {
      const w = (-1.35 * Math.PI - a) / (0.39 * Math.PI)
      extra = 16 * Math.pow(w, 1.6)
    }
    const rx = 36 + extra
    const ry = 38 + extra * 0.9
    const z = 0.24 * Math.cos(u * Math.PI * 1.1)
    snakePts.push(toWorld(ex + rx * Math.cos(a), ey + ry * Math.sin(a), z))
  }
  // Extended coiled outer tail sweeping smoothly around the 'e'
  const last = snakePts[snakePts.length - 1]
  const lx = last.x / scale + 120
  const ly = -last.y / scale + 120
  const a0 = Math.atan2(ly - 120, lx - 120)
  const r0 = Math.hypot(lx - 120, ly - 120)
  for (let k = 1; k <= 70; k++) {
    const u = k / 70
    const ang = a0 - u * (1.72 * Math.PI)
    const rad = r0 + (94 - r0) * (1 - Math.pow(1 - u, 2.3))
    const z = -0.18 - u * 0.32 + Math.sin(u * Math.PI) * 0.22
    snakePts.push(toWorld(120 + rad * Math.cos(ang), 120 + rad * Math.sin(ang), z))
  }

  const curve = new THREE.CatmullRomCurve3(snakePts)
  // Build tapered 3D tube geometry (bold 'e' body tapering smoothly to sharp tail tip)
  const tubularSegs = 160
  const radialSegs = 16
  const tubeGeo = new THREE.TubeGeometry(curve, tubularSegs, 0.24, radialSegs, false)
  const posAttr = tubeGeo.attributes.position
  const frames = curve.computeFrenetFrames(tubularSegs, false)

  for (let i = 0; i <= tubularSegs; i++) {
    const t = i / tubularSegs
    const center = curve.getPointAt(t)
    let radScale = 1.0
    if (t < 0.12) {
      const u = t / 0.12
      radScale = 0.72 + 0.28 * (0.5 - 0.5 * Math.cos(Math.PI * u))
    } else if (t > 0.44) {
      const u = (t - 0.44) / 0.56
      radScale = Math.max(0.08, 1.0 - 0.92 * Math.pow(u, 1.25))
    }
    const N = frames.normals[i]
    const B = frames.binormals[i]
    for (let j = 0; j <= radialSegs; j++) {
      const idx = i * (radialSegs + 1) + j
      const vx = posAttr.getX(idx) - center.x
      const vy = posAttr.getY(idx) - center.y
      const vz = posAttr.getZ(idx) - center.z
      // Project onto N,B and rescale smoothly
      const dn = vx * N.x + vy * N.y + vz * N.z
      const db = vx * B.x + vy * B.y + vz * B.z
      posAttr.setXYZ(
        idx,
        center.x + (N.x * dn + B.x * db) * radScale,
        center.y + (N.y * dn + B.y * db) * radScale,
        center.z + (N.z * dn + B.z * db) * radScale
      )
    }
  }
  tubeGeo.computeVertexNormals()

  const snakeMat = new THREE.MeshStandardMaterial({
    color: 0xffd43b,
    roughness: 0.24,
    metalness: 0.42
  })
  const snakeMesh = new THREE.Mesh(tubeGeo, snakeMat)
  emblemGroup.add(snakeMesh)

  // Sculpted 3D Viper Head at curve start (facing left along crossbar)
  const headGeo = new THREE.ConeGeometry(0.28, 0.62, 6)
  headGeo.rotateZ(Math.PI / 2)
  headGeo.scale(1.0, 0.72, 0.85)
  const headMesh = new THREE.Mesh(headGeo, snakeMat)
  const headPos = curve.getPointAt(0)
  headMesh.position.set(headPos.x - 0.2, headPos.y, headPos.z)
  emblemGroup.add(headMesh)

  // Crisp obsidian eye + ember tongue accent
  const eyeMat = new THREE.MeshStandardMaterial({ color: 0x161618, roughness: 0.15, metalness: 0.8 })
  const eyeMesh = new THREE.Mesh(new THREE.SphereGeometry(0.068, 12, 12), eyeMat)
  eyeMesh.position.set(headPos.x - 0.22, headPos.y + 0.08, headPos.z + 0.18)
  emblemGroup.add(eyeMesh)

  const tongueMat = new THREE.MeshBasicMaterial({ color: 0xe8542a })
  const tongueGeo = new THREE.BoxGeometry(0.24, 0.036, 0.036)
  const tongueMesh = new THREE.Mesh(tongueGeo, tongueMat)
  tongueMesh.position.set(headPos.x - 0.56, headPos.y, headPos.z)
  emblemGroup.add(tongueMesh)

  // Subtle orbiting architectural rings around the monolith
  const ringMat = new THREE.MeshStandardMaterial({
    color: 0x161618,
    roughness: 0.4,
    metalness: 0.6,
    transparent: true,
    opacity: 0.18
  })
  const outerRing = new THREE.Mesh(new THREE.TorusGeometry(3.25, 0.012, 8, 96), ringMat)
  outerRing.rotation.x = 0.42
  emblemGroup.add(outerRing)

  const innerRing = new THREE.Mesh(
    new THREE.TorusGeometry(3.65, 0.008, 8, 96),
    new THREE.MeshBasicMaterial({ color: 0xffd43b, transparent: true, opacity: 0.34 })
  )
  innerRing.rotation.y = 0.55
  emblemGroup.add(innerRing)

  // Dark-theme reactivity
  function syncTheme() {
    const dark = document.documentElement.getAttribute('data-theme') === 'dark'
    sheetMat.color.setHex(dark ? 0x1a1a1e : 0xf4f4f6)
    sheetMat.opacity = dark ? 0.42 : 0.52
    wireMat.color.setHex(dark ? 0xffd43b : 0x161618)
    wireMat.opacity = dark ? 0.09 : 0.065
    ringMat.color.setHex(dark ? 0xffffff : 0x161618)
  }
  syncTheme()
  const themeObs = new MutationObserver(syncTheme)
  themeObs.observe(document.documentElement, { attributes: true, attributeFilter: ['data-theme'] })

  // Sizing
  function resize() {
    if (!renderer || !container) return
    const w = container.clientWidth || window.innerWidth
    const h = container.clientHeight || window.innerHeight
    renderer.setSize(w, h, false)
    camera.aspect = w / h
    // Pull camera back slightly on narrow mobile portraits so the 3D snake-'e' fits cleanly
    camera.position.z = w < 640 ? 12.2 : 9.6
    camera.updateProjectionMatrix()
  }
  resize()
  window.addEventListener('resize', resize, { passive: true })

  // Pointer & scroll tracking
  let targetPx = 0
  let targetPy = 0
  let curPx = 0
  let curPy = 0
  let scrollProgress = 0

  function onPointerMove(e: PointerEvent) {
    if (e.pointerType !== 'mouse') return
    targetPx = (e.clientX / window.innerWidth - 0.5) * 2
    targetPy = (e.clientY / window.innerHeight - 0.5) * 2
  }
  function onScroll() {
    const vh = window.innerHeight || 800
    scrollProgress = Math.max(0, Math.min(1.5, window.scrollY / (vh * 1.15)))
  }
  window.addEventListener('pointermove', onPointerMove, { passive: true })
  window.addEventListener('scroll', onScroll, { passive: true })
  onScroll()

  io = new IntersectionObserver((entries) => {
    visible = entries[0]?.isIntersecting ?? true
  }, { threshold: 0.01 })
  io.observe(container)

  const clock = new THREE.Clock()

  function animate() {
    rafId = requestAnimationFrame(animate)
    if (!visible || !renderer) return

    const t = clock.getElapsedTime()
    curPx += (targetPx - curPx) * 0.06
    curPy += (targetPy - curPy) * 0.06

    // 1. Live 3D folding & rippling paper sheet behind the emblem
    const pArr = sheetGeo.attributes.position
    const foldBend = 0.22 + scrollProgress * 0.65
    for (let i = 0; i < pArr.count; i++) {
      const bx = basePos[i * 3]
      const by = basePos[i * 3 + 1]
      // Central horizontal fold crease along y = 0 + gentle organic wave
      const crease = Math.abs(by) * foldBend * 0.24
      const wave = reduced ? 0 : Math.sin(bx * 0.42 + t * 0.9) * Math.cos(by * 0.36 + t * 0.65) * 0.22
      const pointerBump = Math.exp(-((bx - curPx * 4) ** 2 + (by + curPy * 3) ** 2) * 0.08) * 0.55
      pArr.setZ(i, crease + wave + pointerBump)
    }
    pArr.needsUpdate = true
    sheetGeo.computeVertexNormals()

    // 2. Emblem smooth 3D parallax + scroll-linked unfold rotation
    const idleY = reduced ? 0 : Math.sin(t * 0.95) * 0.12
    const idleRotY = reduced ? 0 : Math.sin(t * 0.55) * 0.14
    emblemGroup.position.y = idleY + scrollProgress * 1.35
    emblemGroup.rotation.y = curPx * 0.42 + idleRotY + scrollProgress * 0.65
    emblemGroup.rotation.x = curPy * 0.28 + scrollProgress * 0.38
    emblemGroup.scale.setScalar(1 + scrollProgress * 0.14)

    // Rings gentle orbital precession
    if (!reduced) {
      outerRing.rotation.z = t * 0.14
      innerRing.rotation.x = 0.6 + Math.sin(t * 0.35) * 0.22
      innerRing.rotation.z = -t * 0.18
    }

    renderer.render(scene, camera)
  }

  animate()

  onBeforeUnmount(() => {
    cancelAnimationFrame(rafId)
    window.removeEventListener('resize', resize)
    window.removeEventListener('pointermove', onPointerMove)
    window.removeEventListener('scroll', onScroll)
    themeObs.disconnect()
    io?.disconnect()
    sheetGeo.dispose()
    sheetMat.dispose()
    wireMat.dispose()
    tubeGeo.dispose()
    snakeMat.dispose()
    headGeo.dispose()
    eyeMat.dispose()
    tongueGeo.dispose()
    tongueMat.dispose()
    ringMat.dispose()
    renderer?.dispose()
    renderer = null
  })
})
</script>

<template>
  <div ref="host" class="fs3d" :class="{ 'is-ready': webglReady }" aria-hidden="true">
    <canvas ref="canvasRef" class="fs3d__canvas" />
  </div>
</template>

<style scoped>
.fs3d {
  position: absolute;
  inset: 0;
  z-index: 0;
  pointer-events: none;
  overflow: hidden;
  opacity: 0;
  transition: opacity 0.6s cubic-bezier(0.22, 1, 0.36, 1);
}
.fs3d.is-ready {
  opacity: 1;
}
.fs3d__canvas {
  display: block;
  width: 100%;
  height: 100%;
}
</style>
