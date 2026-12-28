<script setup lang="ts">
/**
 * A flight through ink-dark space. The snake uncoils from the brand `e` and
 * leads you past each film, a great screen that plays as you arrive.
 * Scroll, swipe or use the arrow keys.
 */
import type * as THREE_NS from 'three'
import { ELEVATE_VIDEOS } from '~/content/elevate-videos'
import { createViper } from '~/utils/viperModel'

const LAST = ELEVATE_VIDEOS.length + 1
const linkedin = 'https://linkedin.com/in/entertrainer'

const stage = ref<HTMLElement | null>(null)
const canvas = ref<HTMLCanvasElement | null>(null)
const at = ref(0)
const settled = ref(true)
const ready = ref(false)
const failed = ref(false)
const watching = ref<number | null>(null)
const film = computed(() => (at.value > 0 && at.value < LAST ? ELEVATE_VIDEOS[at.value - 1]! : null))

let goal = 0
let pos = 0
let cleanup: Array<() => void> = []
let dead = false

const go = (i: number) => { goal = Math.min(LAST, Math.max(0, i)) }
const watch_ = () => { watching.value = at.value - 1 }
const close = () => { watching.value = null }

async function start() {
  const THREE = await import('three')
  const [{ EffectComposer }, { RenderPass }, { UnrealBloomPass }, { OutputPass }] = await Promise.all([
    import('three/examples/jsm/postprocessing/EffectComposer.js'),
    import('three/examples/jsm/postprocessing/RenderPass.js'),
    import('three/examples/jsm/postprocessing/UnrealBloomPass.js'),
    import('three/examples/jsm/postprocessing/OutputPass.js')
  ])
  await document.fonts?.ready
  if (dead || !canvas.value) return
  const still = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  const renderer = new THREE.WebGLRenderer({ canvas: canvas.value, antialias: true, powerPreference: 'high-performance' })
  const scene = new THREE.Scene()
  const DEEP = new THREE.Color(0x0b0d12)
  scene.fog = new THREE.FogExp2(DEEP, 0.022)
  const camera = new THREE.PerspectiveCamera(50, 1, 0.1, 400)
  const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z)

  /* ── Sky: slow ink clouds with a warm glow ahead ─────────── */
  const sky = new THREE.Mesh(
    new THREE.SphereGeometry(180, 48, 32),
    new THREE.ShaderMaterial({
      side: THREE.BackSide,
      depthWrite: false,
      fog: false,
      uniforms: { uTime: { value: 0 }, uTint: { value: new THREE.Color(0x3f627b) } },
      vertexShader: 'varying vec3 v; void main(){ v = normalize(position); gl_Position = projectionMatrix * modelViewMatrix * vec4(position,1.0); }',
      fragmentShader: `
        varying vec3 v; uniform float uTime; uniform vec3 uTint;
        float h(vec3 p){ return fract(sin(dot(p, vec3(17.1, 113.5, 61.7))) * 43758.5453); }
        float n(vec3 p){ vec3 i = floor(p), f = fract(p); f = f*f*(3.0-2.0*f);
          return mix(mix(mix(h(i), h(i+vec3(1,0,0)), f.x), mix(h(i+vec3(0,1,0)), h(i+vec3(1,1,0)), f.x), f.y),
                     mix(mix(h(i+vec3(0,0,1)), h(i+vec3(1,0,1)), f.x), mix(h(i+vec3(0,1,1)), h(i+vec3(1,1,1)), f.x), f.y), f.z); }
        float fbm(vec3 p){ float s = 0.0, a = 0.5; for(int i=0;i<5;i++){ s += a*n(p); p *= 2.03; a *= 0.5; } return s; }
        void main(){
          vec3 p = v * 2.6 + vec3(0.0, uTime * 0.012, uTime * 0.008);
          float c = fbm(p + fbm(p * 1.4) * 1.6);
          vec3 col = vec3(0.0035, 0.0046, 0.0075);
          col += uTint * pow(c, 3.0) * 0.55;
          col += vec3(0.085, 0.045, 0.028) * pow(max(0.0, dot(v, normalize(vec3(0.35,-0.15,-1.0)))), 5.0) * (0.35 + c);
          gl_FragColor = vec4(col, 1.0);
        }`
    })
  )
  scene.add(sky)

  /* ── The snake and its route ─────────────────────────────── */
  const viper = createViper(THREE, renderer)
  viper.setTheme(false)
  viper.group.traverse((o) => { o.frustumCulled = false })
  // Grown large for this world: routes are authored in world units and shrunk to fit.
  const BIG = 2
  viper.group.scale.setScalar(BIG)
  scene.add(viper.group)

  const W = 12
  const H = W * 9 / 16
  // One place for each stop: 0 the coil, 1..n the films, last the portrait.
  const place = Array.from({ length: LAST + 1 }, (_, i) =>
    i === 0 ? V(0, 0, 0) : V((i % 2 ? 1 : -1) * 5, Math.sin(i * 1.9) * 3, -i * 36))
  const way: THREE_NS.Vector3[] = viper.coil().map((p) => p.multiplyScalar(BIG))
  way.push(V(-3.2, -0.4, 2), V(-7, -3, -4), V(-4, -6, -16))
  const anchors: number[] = []
  for (let i = 1; i <= LAST; i++) {
    const p = place[i]!
    const s = i % 2 ? 1 : -1
    const half = i === LAST ? H * 0.625 : W / 2
    const tall = i === LAST ? H * 0.625 : H / 2
    const round = (x: number, y: number, z: number) => way.push(p.clone().add(V(s * x * half, y * tall, z)))
    // In from below, once around the frame, to rest its head along the foot.
    round(-1.5, -0.8, -3)
    round(-1.3, 0.4, 0.8)
    round(-0.7, 1.36, 0.9)
    round(0.2, 1.3, 0.4)
    round(0.98, 1.2, 0.8)
    round(1.3, 0.2, 1.2)
    round(1.05, -1.1, 1.6)
    round(0.35, -1.38, 2.2)
    anchors.push(way.length - 1)
    round(-0.5, -1.45, 2.4)
    round(-1.35, -1.1, 0)
    round(-0.9, -1.5, -9)
  }
  const end = place[LAST]!
  way.push(end.clone().add(V(0, -12, -40)), end.clone().add(V(0, -14, -90)))
  const route = new THREE.CatmullRomCurve3(way, false, 'centripetal')
  route.arcLengthDivisions = 8000
  const lengths = route.getLengths(8000)
  const distAt = (k: number) => lengths[Math.round((k / (way.length - 1)) * 8000)]!
  const local = new THREE.CatmullRomCurve3(way.map((p) => p.clone().divideScalar(BIG)), false, 'centripetal')
  local.arcLengthDivisions = 8000
  viper.follow(local)
  const headAt = [viper.length * BIG + 0.1, ...anchors.map(distAt)]

  /* ── Screens ─────────────────────────────────────────────── */
  const screens: THREE_NS.Mesh<THREE_NS.PlaneGeometry, THREE_NS.MeshBasicMaterial>[] = []
  const posters: THREE_NS.Texture[] = []
  const loader = new THREE.TextureLoader()
  for (let i = 1; i <= LAST; i++) {
    const last = i === LAST
    const tex = loader.load(last ? '/brand/naveen-jose.webp' : ELEVATE_VIDEOS[i - 1]!.poster)
    tex.colorSpace = THREE.SRGBColorSpace
    posters.push(tex)
    const mesh = new THREE.Mesh(
      new THREE.PlaneGeometry(last ? H * 1.25 : W, last ? H * 1.25 : H),
      new THREE.MeshBasicMaterial({ map: tex, toneMapped: false, color: 0xd9d9d9 })
    )
    mesh.position.copy(place[i]!)
    mesh.rotation.y = (i % 2 ? -1 : 1) * 0.16
    mesh.userData.index = i
    const rim = new THREE.LineSegments(
      new THREE.EdgesGeometry(new THREE.PlaneGeometry((last ? H * 1.25 : W) + 0.35, (last ? H * 1.25 : H) + 0.35)),
      new THREE.LineBasicMaterial({ color: 0xf2ecdd, transparent: true, opacity: 0.7 })
    )
    mesh.add(rim)
    scene.add(mesh)
    screens.push(mesh)
  }

  /* ── Gates of light and drifting motes ───────────────────── */
  const gateGeo = new THREE.TorusGeometry(5.2, 0.025, 8, 160)
  const gates: THREE_NS.Mesh[] = []
  for (let i = 0; i < LAST; i++) {
    for (let j = 0; j < 3; j++) {
      const g = new THREE.Mesh(gateGeo, new THREE.MeshBasicMaterial({
        color: j === 1 ? 0xffc48a : 0x8fbdd6, transparent: true, opacity: 0.55
      }))
      const u = (distAt(anchors[i]!) - 52 - j * 4) / lengths[lengths.length - 1]!
      g.position.copy(route.getPointAt(Math.max(0, u)))
      g.lookAt(g.position.clone().add(route.getTangentAt(Math.max(0, u))))
      g.scale.setScalar(0.7 + j * 0.18)
      g.userData.stop = i + 1
      gates.push(g)
      scene.add(g)
    }
  }
  const COUNT = innerWidth < 700 ? 3500 : 8000
  const motes = new Float32Array(COUNT * 3)
  for (let i = 0; i < COUNT; i++) {
    motes.set([(Math.random() - 0.5) * 70, (Math.random() - 0.5) * 44, 20 - Math.random() * (LAST * 34 + 60)], i * 3)
  }
  const dot = document.createElement('canvas')
  dot.width = dot.height = 64
  const dx = dot.getContext('2d')!
  const fade = dx.createRadialGradient(32, 32, 0, 32, 32, 32)
  fade.addColorStop(0, '#fff')
  fade.addColorStop(1, 'rgba(255,255,255,0)')
  dx.fillStyle = fade
  dx.fillRect(0, 0, 64, 64)
  const moteGeo = new THREE.BufferGeometry()
  moteGeo.setAttribute('position', new THREE.BufferAttribute(motes, 3))
  const dust = new THREE.Points(moteGeo, new THREE.PointsMaterial({
    map: new THREE.CanvasTexture(dot), color: 0xcfe2ee, size: 0.16, transparent: true,
    depthWrite: false, blending: THREE.AdditiveBlending
  }))
  scene.add(dust)

  /* ── Film playing on the screen you have reached ─────────── */
  let playing: { i: number; video: HTMLVideoElement; tex: THREE_NS.VideoTexture } | null = null
  function stopFilm() {
    if (!playing) return
    const m = screens[playing.i - 1]!.material
    m.map = posters[playing.i - 1]!
    m.needsUpdate = true
    playing.video.pause()
    playing.video.removeAttribute('src')
    playing.video.load()
    playing.tex.dispose()
    playing = null
  }
  function playFilm(i: number) {
    if (playing?.i === i) return
    stopFilm()
    if (still || i < 1 || i >= LAST) return
    const video = document.createElement('video')
    Object.assign(video, { muted: true, loop: true, playsInline: true, src: ELEVATE_VIDEOS[i - 1]!.tracks.en.video })
    const tex = new THREE.VideoTexture(video)
    tex.colorSpace = THREE.SRGBColorSpace
    playing = { i, video, tex }
    video.addEventListener('playing', () => {
      if (playing?.video !== video) return
      const m = screens[i - 1]!.material
      m.map = tex
      m.needsUpdate = true
    }, { once: true })
    void video.play().catch(() => {})
  }

  /* ── Camera ──────────────────────────────────────────────── */
  const composer = new EffectComposer(renderer)
  composer.addPass(new RenderPass(scene, camera))
  const bloom = new UnrealBloomPass(new THREE.Vector2(256, 256), 0.6, 0.55, 0.72)
  composer.addPass(bloom)
  composer.addPass(new OutputPass())
  const eye: THREE_NS.Vector3[] = []
  const aim: THREE_NS.Vector3[] = []
  function frameShots() {
    const w = stage.value!.clientWidth
    const h = stage.value!.clientHeight
    const tall = w < h
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, tall ? 1.6 : 1.8))
    renderer.setSize(w, h, false)
    composer.setPixelRatio(renderer.getPixelRatio())
    composer.setSize(w, h)
    camera.aspect = w / h
    camera.fov = tall ? 62 : 46
    camera.updateProjectionMatrix()
    const k = Math.tan((camera.fov * Math.PI) / 360)
    // The coil: the brand mark, face on.
    const far = Math.max(11 / (2 * k), 7 / (2 * k * camera.aspect))
    const lift = -2 * k * far * (tall ? 0.1 : 0.13)
    eye[0] = V(0, lift, far)
    aim[0] = V(0, lift, 0)
    for (let i = 1; i <= LAST; i++) {
      const size = i === LAST ? H * 1.25 : W
      // Near enough that the screen fills 92% of a phone, 56% of a desktop.
      const d = Math.max(size / (2 * k * camera.aspect * (tall ? 0.74 : 0.5)), 15)
      const seen = 2 * k * d
      const shift = tall ? V(0, -seen * 0.13, 0) : V(-seen * camera.aspect * 0.19, -seen * 0.02, 0)
      aim[i] = place[i]!.clone().add(shift)
      eye[i] = aim[i]!.clone().add(V((i % 2 ? -1 : 1) * 1.2, 0.3, d))
    }
  }
  frameShots()

  const look = V(0, 0, 0)
  const from = V(0, 0, 0)
  let px = 0
  let py = 0
  let t = 0
  let before = performance.now()
  let raf = 0
  function frame(now: number) {
    raf = requestAnimationFrame(frame)
    const dt = Math.min(0.05, (now - before) / 1000)
    before = now
    if (watching.value !== null) return
    t += dt
    pos = still ? goal : pos + Math.max(-dt * 1.4, Math.min(dt * 1.4, (goal - pos) * Math.min(1, dt * 3)))
    const i = Math.min(LAST - 1, Math.floor(pos))
    const f = pos - i
    const e = f * f * f * (f * (f * 6 - 15) + 10)
    const arc = Math.sin(Math.PI * e)
    from.lerpVectors(eye[i]!, eye[i + 1]!, e)
    look.lerpVectors(aim[i]!, aim[i + 1]!, e)
    // Swing wide between stops and dip after the snake.
    from.x += arc * (i % 2 ? -7 : 7)
    from.y += arc * 2.5
    look.y -= arc * 3
    const amp = still ? 0 : 1
    camera.position.copy(from).add(V((px * 0.9 + Math.sin(t * 0.21) * 0.25) * amp, (py * 0.6 + Math.sin(t * 0.17) * 0.18) * amp, 0))
    camera.lookAt(look)
    camera.rotateZ(arc * (i % 2 ? 0.09 : -0.09) * amp)
    viper.ride((headAt[i]! + (headAt[i + 1]! - headAt[i]!) * e) / BIG, t, amp)
    sky.position.copy(camera.position)
    ;(sky.material as THREE_NS.ShaderMaterial).uniforms.uTime!.value = t
    dust.position.y = Math.sin(t * 0.1) * 0.6
    gates.forEach((g, n) => {
      g.rotation.z = t * (n % 2 ? 0.12 : -0.09)
      const flying = Math.sin(Math.PI * f)
      ;(g.material as THREE_NS.MeshBasicMaterial).opacity = 0.6 * flying
      g.visible = flying > 0.04 && Math.abs((g.userData.stop as number) - pos) < 1.1
    })
    screens.forEach((m, n) => { m.visible = pos > 0.12 && Math.abs(n + 1 - pos) < 1.7 })
    const near = Math.round(pos)
    const arrived = Math.abs(pos - near) < 0.06
    if (at.value !== near) at.value = near
    if (settled.value !== arrived) settled.value = arrived
    if (arrived) playFilm(near)
    composer.render()
  }
  raf = requestAnimationFrame(frame)
  ready.value = true

  /* ── Input ───────────────────────────────────────────────── */
  const el = stage.value!
  let idle: ReturnType<typeof setTimeout> | undefined
  const settle = () => { clearTimeout(idle); idle = setTimeout(() => go(Math.round(goal)), 160) }
  const push = (by: number) => { goal = Math.min(LAST, Math.max(0, goal + by)); settle() }
  const wheel = (e: WheelEvent) => { if (watching.value === null) { e.preventDefault(); push(Math.max(-0.25, Math.min(0.25, e.deltaY * 0.0016))) } }
  let downY = 0
  let lastY = 0
  let down = false
  let swipe = 0
  const pdown = (e: PointerEvent) => {
    if ((e.target as HTMLElement).closest('button, a') || watching.value !== null) return
    down = true
    downY = lastY = e.clientY
    swipe = Math.round(goal)
  }
  const pmove = (e: PointerEvent) => {
    px = (e.clientX / innerWidth) * 2 - 1
    py = 1 - (e.clientY / innerHeight) * 2
    if (!down) return
    push(((lastY - e.clientY) / innerHeight) * 1.6)
    lastY = e.clientY
  }
  const pup = (e: PointerEvent) => {
    if (!down) return
    down = false
    const moved = downY - e.clientY
    if (Math.abs(moved) > 40) return go(swipe + Math.sign(moved) * Math.max(1, Math.round(Math.abs(moved) / innerHeight)))
    if (Math.abs(moved) > 8) return
    const ray = new THREE.Raycaster()
    ray.setFromCamera(new THREE.Vector2((e.clientX / innerWidth) * 2 - 1, 1 - (e.clientY / innerHeight) * 2), camera)
    const hit = ray.intersectObjects(screens, false)[0]
    const n = hit?.object.userData.index as number | undefined
    if (n === undefined) return go(Math.round(goal) + (at.value === 0 ? 1 : 0))
    if (n === at.value && n < LAST) watch_()
    else go(n)
  }
  const key = (e: KeyboardEvent) => {
    if (e.key === 'Escape') return close()
    if (watching.value !== null) return
    if (['ArrowDown', 'ArrowRight', 'PageDown', ' '].includes(e.key)) { e.preventDefault(); go(Math.round(goal) + 1) }
    if (['ArrowUp', 'ArrowLeft', 'PageUp'].includes(e.key)) { e.preventDefault(); go(Math.round(goal) - 1) }
  }
  el.addEventListener('wheel', wheel, { passive: false })
  el.addEventListener('pointerdown', pdown)
  window.addEventListener('pointermove', pmove)
  window.addEventListener('pointerup', pup)
  window.addEventListener('keydown', key)
  const ro = new ResizeObserver(frameShots)
  ro.observe(el)
  cleanup.push(() => {
    cancelAnimationFrame(raf)
    clearTimeout(idle)
    stopFilm()
    ro.disconnect()
    el.removeEventListener('wheel', wheel)
    el.removeEventListener('pointerdown', pdown)
    window.removeEventListener('pointermove', pmove)
    window.removeEventListener('pointerup', pup)
    window.removeEventListener('keydown', key)
    viper.dispose()
    composer.dispose()
    renderer.dispose()
  })
}

onMounted(() => {
  start().catch((err) => { console.warn('Journey unavailable', err); failed.value = true })
})
onBeforeUnmount(() => { dead = true; cleanup.forEach((f) => f()) })
</script>

<template>
  <div ref="stage" class="jr">
    <canvas ref="canvas" class="jr__canvas" :class="{ 'is-ready': ready }" aria-hidden="true" />
    <p v-if="failed" class="jr__fail">This flight needs 3D graphics. <NuxtLink to="/">Go to the films</NuxtLink></p>

    <Transition name="jr" mode="out-in">
      <section v-if="settled && at === 0" key="intro" class="jr__intro">
        <p class="jr__brand">entertrainer</p>
        <h1 class="jr__lead">I make ideas stick.</h1>
        <button type="button" class="jr__btn" @click="go(1)">Follow the snake</button>
      </section>
      <section v-else-if="settled && film" :key="film.slug" class="jr__film">
        <p class="jr__tag">{{ film.seriesLabel }} · {{ film.tracks.en.duration }}</p>
        <h2 class="jr__title">{{ film.title }}</h2>
        <p class="jr__dek">{{ film.dek }}</p>
        <button type="button" class="jr__btn" @click="watch_">Watch with sound</button>
      </section>
      <section v-else-if="settled && at === LAST" key="me" class="jr__film">
        <p class="jr__tag">Naveen Jose</p>
        <h2 class="jr__title">I make ideas stick.</h2>
        <p class="jr__dek">I design learning and make short films about how your mind works. If it can't hold your attention, it can't teach you a thing.</p>
        <a class="jr__btn" :href="linkedin" target="_blank" rel="noopener noreferrer">Find me on LinkedIn</a>
      </section>
    </Transition>

    <nav class="jr__dots" aria-label="Stops">
      <button
        v-for="n in LAST + 1" :key="n" type="button" :class="{ on: at === n - 1 }"
        :aria-label="n === 1 ? 'Start' : n - 1 === LAST ? 'About me' : ELEVATE_VIDEOS[n - 2]!.title"
        :aria-current="at === n - 1 || undefined" @click="go(n - 1)"
      />
    </nav>

    <div v-if="watching !== null" class="jr__player" role="dialog" aria-modal="true" :aria-label="ELEVATE_VIDEOS[watching]!.title">
      <button type="button" class="jr__close" aria-label="Close the film" @click="close"><EdSignalIcon name="close" /></button>
      <div class="jr__player-in"><EdElevateVideoPlayer :video="ELEVATE_VIDEOS[watching]!" autoplay /></div>
    </div>
  </div>
</template>

<style scoped>
.jr { position: fixed; inset: 0; background: #0b0d12; color: #f2ecdd; overflow: hidden; touch-action: none; user-select: none; }
.jr__canvas { position: absolute; inset: 0; width: 100%; height: 100%; opacity: 0; transition: opacity 1.2s ease; }
.jr__canvas.is-ready { opacity: 1; }
.jr__intro, .jr__film { position: absolute; pointer-events: none; text-shadow: 0 2px 24px #000c; }
.jr__intro { inset: auto 0 6vh; display: grid; justify-items: center; gap: 14px; text-align: center; padding: 0 20px; }
.jr__film { left: 5vw; bottom: 10vh; width: min(34vw, 480px); display: grid; gap: 14px; justify-items: start; }
.jr__brand, .jr__tag { margin: 0; font: 600 12px/1 var(--font-mono); letter-spacing: 0.24em; text-transform: uppercase; color: #9db8c6; }
.jr__lead { margin: 0; font: 600 clamp(38px, 6vw, 84px)/0.95 var(--font-display); letter-spacing: -0.035em; }
.jr__title { margin: 0; font: 600 clamp(34px, 4.6vw, 72px)/0.96 var(--font-display); letter-spacing: -0.035em; }
.jr__dek { margin: 0; font: 400 16px/1.55 var(--font-ui); color: #d8d2c2; }
.jr__btn { pointer-events: auto; display: inline-flex; align-items: center; min-height: 48px; padding: 0 26px; border-radius: 999px; border: 0; background: #f2ecdd; color: #17181b; font: 700 14px/1 var(--font-ui); text-decoration: none; text-shadow: none; cursor: pointer; }
.jr__dots { position: absolute; right: 8px; top: 50%; transform: translateY(-50%); display: grid; }
.jr__dots button { width: 28px; height: 24px; display: grid; place-items: center; background: none; border: 0; cursor: pointer; }
.jr__dots button::after { content: ''; width: 6px; height: 6px; border-radius: 9px; background: #f2ecdd66; transition: height 0.3s ease; }
.jr__dots button.on::after { height: 18px; background: #f2ecdd; }
.jr__player { position: absolute; inset: 0; display: grid; place-items: center; padding: 72px 16px 24px; background: #07080bf2; overflow-y: auto; }
.jr__player-in { width: min(100%, 1100px, max(320px, (100svh - 180px) * 16 / 9)); }
.jr__close { position: fixed; top: 14px; right: 14px; width: 44px; height: 44px; border-radius: 50%; border: 1px solid #f2ecdd55; background: #17181b; color: #f2ecdd; display: grid; place-items: center; cursor: pointer; }
.jr__close :deep(.ps-icon) { width: 15px; height: 15px; }
.jr__fail { position: absolute; inset: 45% 0 auto; text-align: center; }
.jr__fail a { color: inherit; }
.jr-enter-active, .jr-leave-active { transition: opacity 0.45s ease, transform 0.6s var(--ts-ease-enter); }
.jr-enter-from { opacity: 0; transform: translateY(24px); }
.jr-leave-to { opacity: 0; }
@media (max-width: 760px), (orientation: portrait) {
  .jr__film { left: 22px; right: 36px; bottom: max(5vh, env(safe-area-inset-bottom, 0px)); width: auto; gap: 10px; }
  .jr__dek { font-size: 14.5px; }
}
</style>
