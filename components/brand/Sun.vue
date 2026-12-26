<script setup lang="ts">
/**
 * Photorealistic burning sun — real 3D (Three.js WebGL).
 * A sphere with a custom GLSL photosphere: animated fbm granulation,
 * sunspots, limb darkening, fresnel corona shell, ember particles.
 * Falls back to a CSS disc if WebGL is unavailable.
 */
const props = withDefaults(defineProps<{ compact?: boolean; paused?: boolean }>(), {
  compact: false,
  paused: false
})
const host = ref<HTMLElement | null>(null)
const failed = ref(false)
let cleanup: (() => void) | null = null
let disposed = false

onMounted(async () => {
  if (!host.value) return
  try {
    const THREE = await import('three')
    if (disposed || !host.value) return
    const el = host.value
    const size = () => Math.max(1, Math.min(el.clientWidth || 420, 560))
    const renderer = new THREE.WebGLRenderer({ alpha: true, antialias: true })
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2))
    renderer.setSize(size(), size())
    el.appendChild(renderer.domElement)
    const scene = new THREE.Scene()
    const camera = new THREE.PerspectiveCamera(38, 1, 0.1, 100)
    camera.position.z = 6.4

    const uniforms = { uTime: { value: 0 }, uScroll: { value: 0 } }
    const sunGeo = new THREE.SphereGeometry(1.32, 96, 96)
    const sunMat = new THREE.ShaderMaterial({
      uniforms,
      vertexShader: `
        varying vec3 vPos; varying vec3 vNormal; varying vec3 vView;
        void main() {
          vPos = position;
          vNormal = normalize(normalMatrix * normal);
          vec4 mv = modelViewMatrix * vec4(position, 1.0);
          vView = normalize(-mv.xyz);
          gl_Position = projectionMatrix * mv;
        }`,
      fragmentShader: `
        varying vec3 vPos; varying vec3 vNormal; varying vec3 vView;
        uniform float uTime;
        uniform float uScroll;
        float hash(vec3 p){ p = fract(p*0.3183099 + vec3(0.1,0.17,0.13)); p *= 17.0; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
        float noise(vec3 x){
          vec3 i = floor(x); vec3 f = fract(x); f = f*f*(3.0-2.0*f);
          return mix(mix(mix(hash(i+vec3(0,0,0)),hash(i+vec3(1,0,0)),f.x),
                         mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x),f.y),
                     mix(mix(hash(i+vec3(0,0,1)),hash(i+vec3(1,0,1)),f.x),
                         mix(hash(i+vec3(0,1,1)),hash(i+vec3(1,1,1)),f.x),f.y),f.z);
        }
        float fbm(vec3 p){
          float v = 0.0; float a = 0.55;
          for(int i=0;i<6;i++){ v += a*noise(p); p = p*2.03 + vec3(1.7); a *= 0.55; }
          return v;
        }
        void main(){
          vec3 p = normalize(vPos);
          float t = uTime * 0.14 + uScroll * 1.4;
          float gran = fbm(p*7.0 + vec3(t, t*0.65, -t*0.8));
          float cells = fbm(p*22.0 - vec3(t*1.6));
          float spot = smoothstep(0.68, 0.8, fbm(p*3.2 + vec3(4.7)));
          float heat = clamp(gran*1.0 + cells*0.7 - 0.12 + uScroll*0.14, 0.0, 1.45);
          vec3 deep = vec3(0.72, 0.24, 0.015);
          vec3 mid = vec3(1.0, 0.55, 0.05);
          vec3 hot = vec3(1.0, 0.86, 0.38);
          vec3 white = vec3(1.0, 0.98, 0.88);
          vec3 col = mix(deep, mid, smoothstep(0.15, 0.62, heat));
          col = mix(col, hot, smoothstep(0.62, 0.95, heat));
          col = mix(col, white, smoothstep(0.98, 1.25, heat));
          col = mix(col, vec3(0.35,0.12,0.02), spot*0.55);
          float mu = clamp(dot(normalize(vNormal), normalize(vView)), 0.0, 1.0);
          float limb = pow(mu, 0.55);
          col *= mix(0.42, 1.12 + uScroll*0.08, limb);
          col += vec3(1.0, 0.45 + uScroll*0.12, 0.05) * pow(1.0-mu, 2.8) * (0.55 + uScroll*0.35);
          gl_FragColor = vec4(col, 1.0);
        }`
    })
    const sun = new THREE.Mesh(sunGeo, sunMat)
    scene.add(sun)

    const coronaGeo = new THREE.SphereGeometry(1.62, 64, 64)
    const coronaMat = new THREE.ShaderMaterial({
      uniforms,
      transparent: true,
      depthWrite: false,
      blending: THREE.AdditiveBlending,
      side: THREE.BackSide,
      vertexShader: `
        varying vec3 vNormal; varying vec3 vView; varying vec3 vPos;
        void main(){
          vPos = position;
          vNormal = normalize(normalMatrix * normal);
          vec4 mv = modelViewMatrix * vec4(position, 1.0);
          vView = normalize(-mv.xyz);
          gl_Position = projectionMatrix * mv;
        }`,
      fragmentShader: `
        varying vec3 vNormal; varying vec3 vView; varying vec3 vPos;
        uniform float uTime;
        uniform float uScroll;
        float hash(vec3 p){ p = fract(p*0.3183099 + vec3(0.1,0.17,0.13)); p *= 17.0; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
        float noise(vec3 x){
          vec3 i = floor(x); vec3 f = fract(x); f = f*f*(3.0-2.0*f);
          return mix(mix(mix(hash(i),hash(i+vec3(1,0,0)),f.x),mix(hash(i+vec3(0,1,0)),hash(i+vec3(1,1,0)),f.x),f.y),
                     mix(mix(hash(i+vec3(0,0,1)),hash(i+vec3(1,0,1)),f.x),mix(hash(i+vec3(0,1,1)),hash(i+vec3(1,1,1)),f.x),f.y),f.z);
        }
        void main(){
          float rim = pow(1.0 - abs(dot(normalize(vNormal), normalize(vView))), 2.6);
          float flicker = 0.75 + 0.45 * noise(normalize(vPos)*5.0 + uTime*0.16 + uScroll*1.8);
          vec3 col = mix(vec3(1.0,0.42,0.04), vec3(1.0,0.76,0.22), rim);
          gl_FragColor = vec4(col, rim * flicker * (0.95 + uScroll * 0.25));
        }`
    })
    const corona = new THREE.Mesh(coronaGeo, coronaMat)
    scene.add(corona)

    const count = 420
    const pos = new Float32Array(count * 3)
    for (let i = 0; i < count; i++) {
      const r = 1.45 + Math.random() * 0.85
      const th = Math.random() * Math.PI * 2
      const ph = Math.acos(2 * Math.random() - 1)
      pos[i*3] = r * Math.sin(ph) * Math.cos(th)
      pos[i*3+1] = r * Math.cos(ph)
      pos[i*3+2] = r * Math.sin(ph) * Math.sin(th)
    }
    const pgeo = new THREE.BufferGeometry()
    pgeo.setAttribute('position', new THREE.BufferAttribute(pos, 3))
    const pmat = new THREE.PointsMaterial({
      color: 0xffb03a, size: 0.05, transparent: true, opacity: 1,
      blending: THREE.AdditiveBlending, depthWrite: false
    })
    const embers = new THREE.Points(pgeo, pmat)
    scene.add(embers)

    const isReduced = () =>
      window.matchMedia('(prefers-reduced-motion: reduce)').matches ||
      document.documentElement.getAttribute('data-reduce-motion') === 'on'

    const getTargetScroll = () => {
      const max = Math.max(420, window.innerHeight * 0.85)
      return Math.max(0, Math.min(1, window.scrollY / max))
    }

    let scrollSmooth = getTargetScroll()
    let raf = 0
    let inView = true
    const clock = new THREE.Clock()

    const applyVisuals = (t: number, p: number) => {
      uniforms.uTime.value = t
      uniforms.uScroll.value = p
      const breathe = 1 + Math.sin(t * 0.85) * 0.016
      sun.scale.setScalar(breathe * (1 - p * 0.1))
      corona.scale.setScalar(1 + Math.sin(t * 1.1) * 0.025 + p * 0.14)
      sun.rotation.y = t * 0.06 + p * 1.35
      sun.rotation.x = Math.sin(t * 0.18) * 0.08 + p * 0.32
      embers.scale.setScalar(1 + p * 0.24)
      embers.rotation.y = t * 0.04 - p * 0.9
      embers.rotation.x = Math.sin(t * 0.14) * 0.1 + p * 0.22
      embers.rotation.z = p * 0.35
      pmat.opacity = 1 - p * 0.22
      el.style.setProperty('--sun-y', `${(p * -42).toFixed(2)}px`)
      el.style.setProperty('--sun-scale', `${(1 - p * 0.1).toFixed(4)}`)
    }

    const renderOnce = () => renderer.render(scene, camera)
    const shouldAnimate = () => !disposed && !props.paused && inView && !document.hidden && !isReduced()
    const stopLoop = () => {
      if (raf) { cancelAnimationFrame(raf); raf = 0 }
    }
    const tick = () => {
      raf = 0
      if (!shouldAnimate()) return
      const target = getTargetScroll()
      scrollSmooth += (target - scrollSmooth) * 0.1
      const t = clock.getElapsedTime()
      applyVisuals(t, scrollSmooth)
      renderOnce()
      raf = requestAnimationFrame(tick)
    }
    const syncLoop = () => {
      if (shouldAnimate()) {
        if (!raf) raf = requestAnimationFrame(tick)
      } else {
        stopLoop()
        if (isReduced()) {
          applyVisuals(0, 0)
          renderOnce()
        }
      }
    }

    const onScroll = () => {
      if (isReduced() || props.paused) return
      if (!raf && inView && !document.hidden) raf = requestAnimationFrame(tick)
    }

    applyVisuals(0, isReduced() ? 0 : scrollSmooth)
    renderOnce()
    syncLoop()

    const stopWatchPaused = watch(() => props.paused, () => syncLoop())

    const io = new IntersectionObserver(([entry]) => {
      inView = !!entry?.isIntersecting
      syncLoop()
    }, { threshold: 0.01 })
    io.observe(el)

    const ro = new ResizeObserver(() => {
      renderer.setSize(size(), size())
      renderOnce()
    })
    ro.observe(el)

    const mo = new MutationObserver(() => syncLoop())
    mo.observe(document.documentElement, { attributes: true, attributeFilter: ['data-reduce-motion'] })

    const onVis = () => syncLoop()
    document.addEventListener('visibilitychange', onVis)
    window.addEventListener('scroll', onScroll, { passive: true })
    const mq = window.matchMedia('(prefers-reduced-motion: reduce)')
    mq.addEventListener?.('change', onVis)

    cleanup = () => {
      stopWatchPaused()
      stopLoop()
      io.disconnect()
      ro.disconnect()
      mo.disconnect()
      document.removeEventListener('visibilitychange', onVis)
      window.removeEventListener('scroll', onScroll)
      mq.removeEventListener?.('change', onVis)
      sunGeo.dispose()
      sunMat.dispose()
      coronaGeo.dispose()
      coronaMat.dispose()
      pgeo.dispose()
      pmat.dispose()
      renderer.dispose()
      el.innerHTML = ''
    }
  } catch {
    failed.value = true
  }
})
onBeforeUnmount(() => { disposed = true; cleanup?.() })
</script>

<template>
  <div ref="host" class="sun3d" :class="{ 'sun3d--compact': compact }" aria-hidden="true">
    <div v-if="failed" class="sun3d__fallback" />
  </div>
</template>

<style scoped>
.sun3d {
  position: relative;
  width: min(clamp(228px, 64vw, 456px), 47svh);
  margin-inline: auto;
  justify-self: center;
  aspect-ratio: 1;
  display: grid;
  place-items: center;
  pointer-events: none;
  transform: translate3d(0, var(--sun-y, 0px), 0) scale(var(--sun-scale, 1));
  will-change: transform;
}
.sun3d--compact {
  width: clamp(148px, 16vw, 212px);
  transform: none;
}
@media (max-width: 760px) {
  .sun3d--compact { width: 118px; }
}
.sun3d :deep(canvas) { display: block; margin-inline: auto; width: 100% !important; height: auto !important; aspect-ratio: 1; }
.sun3d__fallback {
  width: 72%;
  aspect-ratio: 1;
  border-radius: 50%;
  background: radial-gradient(circle at 42% 38%, #FFF3C4, #FFD94D 38%, #FFAA1E 68%, #D95404 100%);
  box-shadow: 0 0 80px rgba(255, 170, 30, 0.55);
  animation: sun-breathe 5.5s ease-in-out infinite;
}
@keyframes sun-breathe {
  0%, 100% { transform: scale(1); }
  50% { transform: scale(1.035); }
}
@media (prefers-reduced-motion: reduce) {
  .sun3d { transform: none; }
  .sun3d__fallback { animation: none; }
}
html[data-reduce-motion="on"] .sun3d { transform: none; }
html[data-reduce-motion="on"] .sun3d__fallback { animation: none; }
</style>
