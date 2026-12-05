<script setup lang="ts">
import * as THREE from 'three'

/**
 * Full-Viewport Three.js WebGL 3D Folding-Paper Page-Turn Overlay.
 *
 * Triggered on every route navigation: bends a real vertex-displaced 3D
 * newsprint sheet across the viewport with directional crease lighting,
 * mimicking a physical broadsheet turn in real time.
 */
const active = ref(false)
const canvasRef = ref<HTMLCanvasElement | null>(null)

let renderer: THREE.WebGLRenderer | null = null
let rafId = 0

onMounted(() => {
  const router = useRouter()
  const canvas = canvasRef.value
  if (!canvas) return

  const reduced = () =>
    window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'

  try {
    renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true })
  } catch {
    return
  }

  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2))
  const scene = new THREE.Scene()
  const camera = new THREE.PerspectiveCamera(42, window.innerWidth / window.innerHeight, 0.1, 60)
  camera.position.set(0, 0, 7.6)

  const amb = new THREE.AmbientLight(0xffffff, 1.05)
  scene.add(amb)
  const dir = new THREE.DirectionalLight(0xfff5d6, 1.65)
  dir.position.set(3.5, 4.5, 6.0)
  scene.add(dir)

  const geo = new THREE.PlaneGeometry(14, 9, 44, 24)
  const base = new Float32Array(geo.attributes.position.array)
  const mat = new THREE.MeshStandardMaterial({
    color: 0xeeeae3,
    roughness: 0.86,
    metalness: 0.04,
    side: THREE.DoubleSide
  })
  const mesh = new THREE.Mesh(geo, mat)
  scene.add(mesh)

  function resize() {
    if (!renderer) return
    const w = window.innerWidth
    const h = window.innerHeight
    renderer.setSize(w, h, false)
    camera.aspect = w / h
    camera.updateProjectionMatrix()
  }
  resize()
  window.addEventListener('resize', resize, { passive: true })

  function runFoldTurn() {
    if (reduced() || !renderer) return
    const dark = document.documentElement.getAttribute('data-theme') === 'dark'
    mat.color.setHex(dark ? 0x1b1916 : 0xeeeae3)
    active.value = true
    cancelAnimationFrame(rafId)

    const start = performance.now()
    const dur = 640

    function step(now: number) {
      const p = Math.min(1, (now - start) / dur)
      // Smooth bell-curve fold peak at p=0.45 then unfolds out of view
      const ease = p < 0.5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2
      const pos = geo.attributes.position

      // Fold the 3D paper sheet upward/across with realistic cylindrical curl
      const curl = Math.sin(p * Math.PI) * 2.2
      for (let i = 0; i < pos.count; i++) {
        const bx = base[i * 3]
        const by = base[i * 3 + 1]
        // Horizontal crease bend + gentle roll wave
        const bend = Math.sin((bx + 7) / 14 * Math.PI) * curl
        const foldY = by * Math.cos(ease * Math.PI * 0.92)
        const foldZ = Math.sin(ease * Math.PI) * (1.8 + bend * 0.45) - Math.abs(by) * Math.sin(p * Math.PI) * 0.25
        pos.setXYZ(i, bx, foldY + (ease - 0.5) * 4.5, foldZ)
      }
      pos.needsUpdate = true
      geo.computeVertexNormals()
      mesh.rotation.x = -ease * Math.PI * 0.65
      mesh.position.y = (ease - 0.35) * 6.5

      renderer!.render(scene, camera)

      if (p < 1) {
        rafId = requestAnimationFrame(step)
      } else {
        active.value = false
      }
    }
    rafId = requestAnimationFrame(step)
  }

  router.afterEach((to, from) => {
    if (from.name && to.path !== from.path) {
      runFoldTurn()
    }
  })

  onBeforeUnmount(() => {
    cancelAnimationFrame(rafId)
    window.removeEventListener('resize', resize)
    geo.dispose()
    mat.dispose()
    renderer?.dispose()
    renderer = null
  })
})
</script>

<template>
  <div class="wpt" :class="{ 'is-active': active }" aria-hidden="true">
    <canvas ref="canvasRef" class="wpt__canvas" />
  </div>
</template>

<style scoped>
.wpt {
  position: fixed;
  inset: 0;
  z-index: 8800;
  pointer-events: none;
  opacity: 0;
  transition: opacity 0.16s ease;
}
.wpt.is-active {
  opacity: 1;
}
.wpt__canvas {
  display: block;
  width: 100%;
  height: 100%;
}
</style>
