<script setup lang="ts">
/**
 * AuroraField — Lightweight full-bleed GLSL caustic ribbon shader for sub-page headers.
 */
import * as THREE from 'three'

const props = withDefaults(defineProps<{
  tone?: 'solar' | 'cobalt' | 'ember'
}>(), {
  tone: 'solar'
})

const host = ref<HTMLElement | null>(null)
const canvas = ref<HTMLCanvasElement | null>(null)
const failed = ref(false)

let renderer: THREE.WebGLRenderer | null = null
let scene: THREE.Scene | null = null
let camera: THREE.OrthographicCamera | null = null
let mat: THREE.ShaderMaterial | null = null
let raf = 0
let ro: ResizeObserver | null = null
let disposed = false
const ptr = { x: 0.5, y: 0.5, tx: 0.5, ty: 0.5 }

const PALETTES = {
  solar: ['#09090B', '#3E2200', '#FF7A00', '#FFD43B'],
  cobalt: ['#060812', '#10246E', '#2E5BFF', '#78A6FF'],
  ember: ['#080506', '#690E00', '#FF2E00', '#FFA828']
}

const reduced = () =>
  typeof window !== 'undefined' && (
    window.matchMedia('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'
  )

onMounted(() => {
  if (!host.value || !canvas.value) return
  try {
    const w = host.value.clientWidth || window.innerWidth
    const h = host.value.clientHeight || 360
    renderer = new THREE.WebGLRenderer({ canvas: canvas.value, antialias: false, alpha: false, powerPreference: 'low-power' })
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 1.5))
    renderer.setSize(w, h, false)
    scene = new THREE.Scene()
    camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1)

    const pal = PALETTES[props.tone]
    mat = new THREE.ShaderMaterial({
      uniforms: {
        uTime: { value: 1.5 },
        uRes: { value: new THREE.Vector2(w, h) },
        uPtr: { value: new THREE.Vector2(0.5, 0.5) },
        uC0: { value: new THREE.Color(pal[0]) },
        uC1: { value: new THREE.Color(pal[1]) },
        uC2: { value: new THREE.Color(pal[2]) },
        uC3: { value: new THREE.Color(pal[3]) }
      },
      vertexShader: `varying vec2 vUv; void main() { vUv = uv; gl_Position = vec4(position, 1.0); }`,
      fragmentShader: /* glsl */ `
        uniform float uTime;
        uniform vec2 uRes;
        uniform vec2 uPtr;
        uniform vec3 uC0, uC1, uC2, uC3;
        varying vec2 vUv;

        void main() {
          vec2 p = (vUv - 0.5) * vec2(uRes.x / max(uRes.y, 1.0), 1.0) * 2.2;
          vec2 m = (uPtr - 0.5) * 1.1;
          float t = uTime * 0.28;

          float f = 0.0;
          vec2 q = p - m * 0.35;
          for (int i = 0; i < 4; i++) {
            float fi = float(i + 1);
            q += vec2(sin(q.y * 1.6 * fi + t * 1.2) * 0.24 / fi, cos(q.x * 1.4 * fi - t) * 0.24 / fi);
            f += sin(q.x * 2.1 + q.y * 1.5 + t * fi) * (0.28 / fi);
          }

          float band = smoothstep(-0.45, 0.55, f);
          float glow = exp(-length(p - m) * 1.35) * 0.42;
          vec3 col = mix(uC0, uC1, band);
          col = mix(col, uC2, smoothstep(0.45, 0.92, band + glow));
          col = mix(col, uC3, pow(max(band + glow - 0.55, 0.0), 2.1) * 1.4);

          // Vignette grounding
          float vig = smoothstep(1.35, 0.15, length(vUv - vec2(0.5, 0.45)));
          col = mix(uC0, col, 0.35 + 0.65 * vig);
          gl_FragColor = vec4(col, 1.0);
        }
      `
    })

    scene.add(new THREE.Mesh(new THREE.PlaneGeometry(2, 2), mat))
    ro = new ResizeObserver(() => {
      if (!host.value || !renderer || !mat) return
      const nw = host.value.clientWidth || window.innerWidth
      const nh = host.value.clientHeight || 360
      renderer.setSize(nw, nh, false)
      mat.uniforms.uRes!.value.set(nw, nh)
    })
    ro.observe(host.value)

    if (reduced()) {
      renderer.render(scene, camera)
    } else {
      const loop = (now: number) => {
        if (disposed) return
        raf = requestAnimationFrame(loop)
        if (document.hidden || !renderer || !scene || !camera || !mat) return
        ptr.x += (ptr.tx - ptr.x) * 0.05
        ptr.y += (ptr.ty - ptr.y) * 0.05
        mat.uniforms.uTime!.value = now * 0.001
        mat.uniforms.uPtr!.value.set(ptr.x, ptr.y)
        renderer.render(scene, camera)
      }
      raf = requestAnimationFrame(loop)
    }
    window.addEventListener('pointermove', onPtr, { passive: true })
  } catch {
    failed.value = true
  }
})

function onPtr(e: PointerEvent) {
  if (!host.value) return
  const r = host.value.getBoundingClientRect()
  ptr.tx = (e.clientX - r.left) / Math.max(1, r.width)
  ptr.ty = 1 - (e.clientY - r.top) / Math.max(1, r.height)
}

onBeforeUnmount(() => {
  disposed = true
  cancelAnimationFrame(raf)
  window.removeEventListener('pointermove', onPtr)
  ro?.disconnect()
  mat?.dispose()
  renderer?.dispose()
})
</script>

<template>
  <div ref="host" class="af" aria-hidden="true">
    <canvas v-if="!failed" ref="canvas" class="af__canvas" />
    <div v-else class="af__fallback" />
  </div>
</template>

<style scoped>
.af { position: absolute; inset: 0; overflow: hidden; pointer-events: none; }
.af__canvas { display: block; width: 100%; height: 100%; }
.af__fallback {
  width: 100%; height: 100%;
  background: radial-gradient(circle at 68% 35%, rgba(255, 122, 0, 0.36), transparent 60%), #09090b;
}
</style>
