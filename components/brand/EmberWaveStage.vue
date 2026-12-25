<script setup lang="ts">
/**
 * EmberWaveStage — Full-bleed molten orange/obsidian 3D fluid wave terrain shader.
 * GPU-accelerated displaced surface reacting to pointer/touch drag and theme polarity.
 */
import * as THREE from 'three'

const props = withDefaults(defineProps<{
  intensity?: number
  variant?: 'ember' | 'cobalt'
}>(), {
  intensity: 1,
  variant: 'ember'
})

const host = ref<HTMLElement | null>(null)
const canvas = ref<HTMLCanvasElement | null>(null)
const failed = ref(false)

let renderer: THREE.WebGLRenderer | null = null
let scene: THREE.Scene | null = null
let camera: THREE.PerspectiveCamera | null = null
let mat: THREE.ShaderMaterial | null = null
let raf = 0
let ro: ResizeObserver | null = null
let io: IntersectionObserver | null = null
let inView = true
let disposed = false
const pointer = { x: 0, y: 0, tx: 0, ty: 0 }

const reducedMotion = () =>
  typeof window !== 'undefined' && (
    window.matchMedia('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'
  )

function init() {
  if (!host.value || !canvas.value) return
  try {
    const isMobile = window.innerWidth < 768
    const w = host.value.clientWidth || window.innerWidth
    const h = host.value.clientHeight || 560

    renderer = new THREE.WebGLRenderer({
      canvas: canvas.value,
      antialias: !isMobile,
      alpha: false,
      powerPreference: 'high-performance'
    })
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, isMobile ? 1.5 : 2))
    renderer.setSize(w, h, false)
    renderer.setClearColor('#070709', 1)

    scene = new THREE.Scene()
    camera = new THREE.PerspectiveCamera(48, w / h, 0.1, 60)
    camera.position.set(0, 3.6, 7.2)
    camera.lookAt(0, -0.4, 0)

    const segX = isMobile ? 74 : 148
    const segY = isMobile ? 48 : 96
    const geo = new THREE.PlaneGeometry(24, 16, segX, segY)
    geo.rotateX(-Math.PI * 0.44)

    mat = new THREE.ShaderMaterial({
      uniforms: {
        uTime: { value: 0 },
        uIntensity: { value: props.intensity },
        uPointer: { value: new THREE.Vector2(0, 0) },
        uDeep: { value: new THREE.Color(props.variant === 'cobalt' ? '#050814' : '#080506') },
        uMid: { value: new THREE.Color(props.variant === 'cobalt' ? '#1331A8' : '#A81800') },
        uHot: { value: new THREE.Color(props.variant === 'cobalt' ? '#2E5BFF' : '#FF3800') },
        uPeak: { value: new THREE.Color(props.variant === 'cobalt' ? '#8EC5FF' : '#FFB830') }
      },
      vertexShader: /* glsl */ `
        uniform float uTime;
        uniform float uIntensity;
        uniform vec2 uPointer;
        varying float vH;
        varying vec2 vUv;
        varying vec3 vPos;

        float waveFn(vec2 p, float t) {
          float w = sin(p.x * 0.62 + t * 0.72) * 0.48;
          w += cos(p.y * 0.85 - t * 0.58 + p.x * 0.35) * 0.42;
          w += sin((p.x + p.y) * 1.15 + t * 0.92) * 0.22;
          w += cos(length(p - vec2(uPointer.x * 5.0, -uPointer.y * 3.0)) * 1.65 - t * 1.8) * 0.26;
          return w * uIntensity;
        }

        void main() {
          vUv = uv;
          vec3 p = position;
          float h = waveFn(p.xz, uTime);
          p.y += h;
          vH = h;
          vPos = p;
          gl_Position = projectionMatrix * modelViewMatrix * vec4(p, 1.0);
        }
      `,
      fragmentShader: /* glsl */ `
        uniform vec3 uDeep;
        uniform vec3 uMid;
        uniform vec3 uHot;
        uniform vec3 uPeak;
        uniform float uTime;
        varying float vH;
        varying vec2 vUv;
        varying vec3 vPos;

        void main() {
          // Derivative normals for razor-sharp molten liquid reflections
          vec3 dx = dFdx(vPos);
          vec3 dy = dFdy(vPos);
          vec3 N = normalize(cross(dx, dy));
          vec3 V = normalize(cameraPosition - vPos);
          vec3 L = normalize(vec3(0.4, 0.9, 0.6));

          float fres = pow(1.0 - max(dot(N, V), 0.0), 2.8);
          float spec = pow(max(dot(reflect(-L, N), V), 0.0), 26.0);
          float crest = smoothstep(-0.75, 0.85, vH);

          vec3 col = mix(uDeep, uMid, smoothstep(0.08, 0.52, crest));
          col = mix(col, uHot, smoothstep(0.42, 0.86, crest + fres * 0.35));
          col = mix(col, uPeak, smoothstep(0.75, 1.08, crest + spec * 0.85));

          // Delicate editorial depth fog at top & bottom edges
          float fog = smoothstep(0.0, 0.26, vUv.y) * (1.0 - smoothstep(0.76, 1.0, vUv.y));
          float sideFade = smoothstep(0.0, 0.14, vUv.x) * (1.0 - smoothstep(0.86, 1.0, vUv.x));
          col = mix(vec3(0.025, 0.022, 0.028), col, (0.35 + 0.65 * fog) * (0.65 + 0.35 * sideFade));

          gl_FragColor = vec4(col, 1.0);
        }
      `
    })

    const mesh = new THREE.Mesh(geo, mat)
    mesh.position.y = -0.35
    scene.add(mesh)

    ro = new ResizeObserver(resize)
    ro.observe(host.value)
    io = new IntersectionObserver((entries) => { inView = entries[0]?.isIntersecting ?? true }, { threshold: 0.01 })
    io.observe(host.value)

    if (reducedMotion()) {
      mat.uniforms.uTime!.value = 1.6
      renderer.render(scene, camera)
    } else {
      loop(performance.now())
    }
  } catch {
    failed.value = true
  }
}

function resize() {
  if (!host.value || !renderer || !camera) return
  const w = host.value.clientWidth || window.innerWidth
  const h = host.value.clientHeight || 560
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, w < 768 ? 1.5 : 2))
  renderer.setSize(w, h, false)
  camera.aspect = w / h
  camera.updateProjectionMatrix()
}

function loop(now: number) {
  if (disposed) return
  raf = requestAnimationFrame(loop)
  if (!inView || document.hidden || !renderer || !scene || !camera || !mat) return
  pointer.x += (pointer.tx - pointer.x) * 0.05
  pointer.y += (pointer.ty - pointer.y) * 0.05
  mat.uniforms.uTime!.value = now * 0.001
  mat.uniforms.uPointer!.value.set(pointer.x, pointer.y)
  renderer.render(scene, camera)
}

function onPointer(e: PointerEvent) {
  if (!host.value) return
  const rect = host.value.getBoundingClientRect()
  pointer.tx = ((e.clientX - rect.left) / Math.max(1, rect.width)) * 2 - 1
  pointer.ty = -(((e.clientY - rect.top) / Math.max(1, rect.height)) * 2 - 1)
}

onMounted(() => {
  init()
  window.addEventListener('pointermove', onPointer, { passive: true })
})

onBeforeUnmount(() => {
  disposed = true
  cancelAnimationFrame(raf)
  window.removeEventListener('pointermove', onPointer)
  ro?.disconnect()
  io?.disconnect()
  scene?.traverse((o) => {
    const m = o as THREE.Mesh
    m.geometry?.dispose?.()
    if (Array.isArray(m.material)) m.material.forEach((x) => x.dispose())
    else m.material?.dispose?.()
  })
  renderer?.dispose()
})
</script>

<template>
  <div ref="host" class="ew" aria-hidden="true">
    <canvas v-if="!failed" ref="canvas" class="ew__canvas" />
    <div v-else class="ew__fallback" :class="`ew__fallback--${variant}`" />
  </div>
</template>

<style scoped>
.ew {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  overflow: hidden;
  pointer-events: none;
}

.ew__canvas {
  display: block;
  width: 100%;
  height: 100%;
}

.ew__fallback {
  width: 100%;
  height: 100%;
  background: radial-gradient(circle at 60% 70%, #ff3800 0%, #7c1200 42%, #070709 100%);
}
.ew__fallback--cobalt {
  background: radial-gradient(circle at 60% 70%, #2e5bff 0%, #0d1d66 44%, #070709 100%);
}
</style>
