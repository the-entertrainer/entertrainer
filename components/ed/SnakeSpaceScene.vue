<script setup lang="ts">
import type * as THREE_NS from 'three'
import { useThemeStore } from '~/stores/theme'
import { ELEVATE_VIDEOS, type ElevateVideo } from '~/content/elevate-videos'
import { playPress } from '~/utils/pressSound'
import { haptic } from '~/utils/haptic'
import { createViper, type Viper } from '~/utils/viperModel'

export type SpaceFilter = 'all' | 'mind-glitch' | 'shorts' | 'pages'

export interface SpaceFrontInfo {
  index: number
  total: number
  title: string
  meta: string
  kind: 'video' | 'page'
  to?: string
  action?: 'about' | 'search' | 'settings'
}

const props = withDefaults(defineProps<{
  filter?: SpaceFilter
}>(), { filter: 'all' })

const emit = defineEmits<{
  openAbout: []
  openSearch: []
  openSettings: []
  frontChange: [info: SpaceFrontInfo | null]
}>()

const theme = useThemeStore()
const router = useRouter()

type SpaceItem =
  | {
      kind: 'video'
      id: string
      group: 'mind-glitch' | 'shorts'
      title: string
      dek: string
      meta: string
      poster: string
      videoSrc: string
      to: string
    }
  | {
      kind: 'page'
      id: string
      group: 'pages'
      title: string
      dek: string
      meta: string
      icon: 'search' | 'settings' | 'info'
      action: 'about' | 'search' | 'settings'
    }

const allItems: SpaceItem[] = [
  ...ELEVATE_VIDEOS.map((v: ElevateVideo): SpaceItem => ({
    kind: 'video',
    id: v.slug,
    group: v.series,
    title: v.title,
    dek: v.dek,
    meta: `${v.tracks.en.duration}${v.tracks.hi ? ' · EN/HI' : ''}`,
    poster: v.poster,
    videoSrc: v.tracks.en.video,
    to: `/elevate/${v.slug}`
  })),
  {
    kind: 'page',
    id: 'page-about',
    group: 'pages',
    title: 'About',
    dek: 'Short psychology films and animated essays directed by Naveen Jose.',
    meta: 'Studio',
    icon: 'info',
    action: 'about'
  },
  {
    kind: 'page',
    id: 'page-search',
    group: 'pages',
    title: 'Search',
    dek: 'Jump directly to any film, chapter, or language edition.',
    meta: 'Ctrl K',
    icon: 'search',
    action: 'search'
  },
  {
    kind: 'page',
    id: 'page-settings',
    group: 'pages',
    title: 'Settings',
    dek: 'Tune motion intensity, monochrome theme, and tactile press sound.',
    meta: 'Motion',
    icon: 'settings',
    action: 'settings'
  }
]

const visibleItems = computed(() => {
  if (props.filter === 'all') return allItems
  return allItems.filter((it) => it.group === props.filter)
})

const QUOTES = [
  'Lead me from the unreal to the real, from darkness to light.',
  'Nothing in this world purifies like knowledge.',
  'Truth alone prevails, never falsehood.',
  'Knowledge is that which liberates.',
  'Arise, awake; seek out the wise and learn.',
  'May my mind hold only good and gentle resolve.',
  'From calm clarity, all sorrow quietly dissolves.',
  'Walk on, keep moving; fortune smiles on the one who keeps going.',
  'Evenness of mind is called yoga.',
  'Consciousness itself is boundless.',
  'Who truly knows where this creation came from?',
  'The earth is my mother; I am her child.'
]

const stageEl = ref<HTMLElement | null>(null)
const canvasEl = ref<HTMLCanvasElement | null>(null)
const ready = ref(false)
const failed = ref(false)
const reduced = ref(false)
const calm = ref(false)
const paused = ref(false)
const dragging = ref(false)
const overPanel = ref(false)
const hoveredId = ref<string | null>(null)
const focusedId = ref<string | null>(null)
const quoteIdx = ref(0)

const caption = computed(() => {
  const id = hoveredId.value ?? focusedId.value
  return visibleItems.value.find((it) => it.id === id)?.dek ?? QUOTES[quoteIdx.value]!
})

interface Panel {
  item: SpaceItem
  mesh: THREE_NS.Mesh<THREE_NS.PlaneGeometry, THREE_NS.MeshBasicMaterial>
  canvas: HTMLCanvasElement
  texture: THREE_NS.CanvasTexture
  poster: HTMLImageElement | null
  lift: number
}

const CARD_W = 640
const CARD_H = 468

let THREE: typeof THREE_NS
let renderer: THREE_NS.WebGLRenderer
let scene: THREE_NS.Scene
let camera: THREE_NS.PerspectiveCamera
let viper: Viper
let panels: Panel[] = []
let panelGeo: THREE_NS.PlaneGeometry
let stars: THREE_NS.LineSegments<THREE_NS.BufferGeometry, THREE_NS.LineBasicMaterial>
const STAR_COUNT = 700
const STAR_FAR = -34
const STAR_NEAR = 6
/** x, y, z, speed for every streak. */
const starData = new Float32Array(STAR_COUNT * 4)
let preview: { video: HTMLVideoElement; mesh: THREE_NS.Mesh; texture: THREE_NS.VideoTexture; id: string } | null = null
let previewTimer: ReturnType<typeof setTimeout> | undefined
const orbit = { rx: 3, ry: 1.3, rz: 1.5, card: 1.2 }

let angle = 0
let spin = 0
let goal: number | null = null
let raf = 0
let last = 0
let clock = 0
let quoteClock = 0
let stirAt = -9
let lookX = 0
let lookY = 0
let ptrX = 0
let ptrY = 0
let downX = 0
let downY = 0
let lastX = 0
let pointerDown = false
let dragMoved = false
let lastFront = ''
let disposed = false
let cleanup: Array<() => void> = []

function readMotionPrefs() {
  const os = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ?? false
  const html = document.documentElement
  reduced.value = os || html.getAttribute('data-reduce-motion') === 'on'
  calm.value = !reduced.value && html.getAttribute('data-motion') === 'calm'
}

/* ── Card artwork ─────────────────────────────────────────────── */

function fitText(x: CanvasRenderingContext2D, text: string, max: number) {
  if (x.measureText(text).width <= max) return text
  let t = text
  while (t.length > 1 && x.measureText(`${t}…`).width > max) t = t.slice(0, -1)
  return `${t.trimEnd()}…`
}

function drawCard(p: Panel) {
  const x = p.canvas.getContext('2d')!
  const light = theme.theme === 'light'
  const bg = light ? '#ffffff' : '#141417'
  const ink = light ? '#111114' : '#f5f2ea'
  const soft = light ? '#55555e' : '#a4a3a8'
  const line = light ? '#c9c7c0' : '#4a4a52'
  x.clearRect(0, 0, CARD_W, CARD_H)
  x.beginPath()
  x.roundRect(3, 3, CARD_W - 6, CARD_H - 6, 28)
  x.fillStyle = bg
  x.fill()
  x.lineWidth = 6
  x.strokeStyle = line
  x.stroke()

  if (p.item.kind === 'video') {
    x.save()
    x.beginPath()
    x.roundRect(16, 16, 608, 342, 16)
    x.clip()
    x.fillStyle = '#000'
    x.fillRect(16, 16, 608, 342)
    if (p.poster?.complete && p.poster.naturalWidth) {
      const k = Math.max(608 / p.poster.naturalWidth, 342 / p.poster.naturalHeight)
      const w = p.poster.naturalWidth * k
      const h = p.poster.naturalHeight * k
      x.drawImage(p.poster, 320 - w / 2, 187 - h / 2, w, h)
    }
    x.restore()
    x.textAlign = 'left'
    x.fillStyle = ink
    x.font = '600 42px Archivo, sans-serif'
    x.fillText(fitText(x, p.item.title, 596), 24, 406)
    x.fillStyle = soft
    x.font = '500 30px "IBM Plex Mono", monospace'
    x.fillText(p.item.meta, 24, 448)
  } else {
    x.textAlign = 'center'
    x.strokeStyle = ink
    x.lineWidth = 8
    x.lineCap = 'round'
    x.beginPath()
    if (p.item.icon === 'search') {
      x.arc(308, 148, 52, 0, Math.PI * 2)
      x.moveTo(346, 186)
      x.lineTo(388, 228)
    } else if (p.item.icon === 'settings') {
      for (const [y, knob] of [[112, 360], [164, 280], [216, 344]] as const) {
        x.moveTo(240, y)
        x.lineTo(400, y)
        x.moveTo(knob, y - 18)
        x.lineTo(knob, y + 18)
      }
    } else {
      x.arc(320, 164, 72, 0, Math.PI * 2)
      x.moveTo(320, 156)
      x.lineTo(320, 202)
      x.moveTo(320, 124)
      x.lineTo(320, 126)
    }
    x.stroke()
    x.fillStyle = ink
    x.font = '600 56px Archivo, sans-serif'
    x.fillText(p.item.title, 320, 338)
    x.fillStyle = soft
    x.font = '500 30px "IBM Plex Mono", monospace'
    x.fillText(p.item.meta, 320, 396)
  }
  p.texture.needsUpdate = true
}

function makePanel(item: SpaceItem): Panel {
  const canvas = document.createElement('canvas')
  canvas.width = CARD_W
  canvas.height = CARD_H
  const texture = new THREE.CanvasTexture(canvas)
  texture.colorSpace = THREE.SRGBColorSpace
  texture.anisotropy = 8
  const material = new THREE.MeshBasicMaterial({ map: texture, alphaTest: 0.5, toneMapped: false, side: THREE.DoubleSide })
  const mesh = new THREE.Mesh(panelGeo, material)
  const panel: Panel = { item, mesh, canvas, texture, poster: null, lift: 0 }
  if (item.kind === 'video') {
    const img = new Image()
    img.onload = () => { drawCard(panel); requestFrame() }
    img.src = item.poster
    panel.poster = img
  }
  drawCard(panel)
  return panel
}

/* ── Muted film preview on the hovered card ───────────────────── */

function stopPreview() {
  clearTimeout(previewTimer)
  if (!preview) return
  preview.video.pause()
  preview.video.removeAttribute('src')
  preview.video.load()
  preview.mesh.removeFromParent()
  ;(preview.mesh.material as THREE_NS.Material).dispose()
  preview.mesh.geometry.dispose()
  preview.texture.dispose()
  preview = null
}

watch(hoveredId, (id) => {
  stopPreview()
  if (!id || reduced.value) return
  previewTimer = setTimeout(() => {
    const p = panels.find((q) => q.item.id === id)
    if (!p || p.item.kind !== 'video') return
    const video = document.createElement('video')
    video.muted = true
    video.loop = true
    video.playsInline = true
    video.src = p.item.videoSrc
    video.addEventListener('playing', () => {
      if (preview?.video !== video) return
      p.mesh.add(preview.mesh)
    }, { once: true })
    const texture = new THREE.VideoTexture(video)
    texture.colorSpace = THREE.SRGBColorSpace
    // Sits exactly over the poster area of the card.
    const k = 1 / CARD_W
    const mesh = new THREE.Mesh(
      new THREE.PlaneGeometry(608 * k, 342 * k),
      new THREE.MeshBasicMaterial({ map: texture, toneMapped: false })
    )
    mesh.position.set(0, (CARD_H / 2 - 187) * k, 0.004)
    preview = { video, mesh, texture, id }
    void video.play().catch(() => {})
  }, 260)
})

/* ── Hyperspace ───────────────────────────────────────────────── */

function makeStars() {
  for (let i = 0; i < STAR_COUNT; i++) {
    const a = Math.random() * Math.PI * 2
    // A clear tube down the middle keeps streaks off the snake's head.
    const r = 1.9 + Math.pow(Math.random(), 0.7) * 9
    starData.set([
      Math.cos(a) * r,
      Math.sin(a) * r,
      STAR_FAR + Math.random() * (STAR_NEAR - STAR_FAR),
      0.6 + Math.random() * 0.8
    ], i * 4)
  }
  const geo = new THREE.BufferGeometry()
  geo.setAttribute('position', new THREE.BufferAttribute(new Float32Array(STAR_COUNT * 6), 3))
  geo.setAttribute('color', new THREE.BufferAttribute(new Float32Array(STAR_COUNT * 6), 3))
  const mat = new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, depthWrite: false })
  stars = new THREE.LineSegments(geo, mat)
  stars.frustumCulled = false
}

function moveStars(dt: number) {
  const pos = stars.geometry.attributes.position!.array as Float32Array
  const col = stars.geometry.attributes.color!.array as Float32Array
  const light = theme.theme === 'light'
  const moving = !reduced.value && !paused.value
  // Spinning the cards throws the studio into a faster jump.
  const speed = moving ? (calm.value ? 1.2 : 4) + Math.min(14, Math.abs(spin) * 260) : 0
  for (let i = 0; i < STAR_COUNT; i++) {
    const k = i * 4
    let z = starData[k + 2]! + speed * starData[k + 3]! * dt
    if (z > STAR_NEAR) z -= STAR_NEAR - STAR_FAR
    starData[k + 2] = z
    const x = starData[k]!
    const y = starData[k + 1]!
    const tail = 0.05 + speed * starData[k + 3]! * 0.16
    pos.set([x, y, z, x, y, z - tail], i * 6)
    // Fade in from the far end. The vertex colour blends into the page ground.
    const glow = Math.min(1, (z - STAR_FAR) / 16)
    const head = light ? 1 - glow * 0.55 : glow * 0.6
    const end = light ? 1 : 0
    col.set([head, head, head, end, end, end], i * 6)
  }
  stars.geometry.attributes.position!.needsUpdate = true
  stars.geometry.attributes.color!.needsUpdate = true
}

/* ── Layout and frame loop ────────────────────────────────────── */

function resize() {
  const stage = stageEl.value
  if (!stage || !renderer) return
  const w = Math.max(1, stage.clientWidth)
  const h = Math.max(1, stage.clientHeight)
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2))
  renderer.setSize(w, h, false)
  const aspect = w / h
  // World units visible at the snake's depth: tall screens are width bound.
  const tall = aspect < 1
  const viewH = tall ? Math.max(4.9, 3.25 / aspect) : 4.55
  const viewW = viewH * aspect
  camera.aspect = aspect
  camera.position.set(0, 0, viewH / 2 / Math.tan((camera.fov * Math.PI) / 360))
  camera.updateProjectionMatrix()
  orbit.card = tall ? Math.min(1.3, viewW * 0.36) : Math.min(1.22, viewW * 0.17)
  orbit.rx = tall ? viewW * 0.43 : Math.min(3.55, viewW / 2 - orbit.card * 0.72)
  orbit.ry = tall ? Math.min(2.35, viewH / 2 / 1.18 - orbit.card * 0.42) : Math.min(1.38, viewH / 2 / 1.3 - orbit.card * 0.45)
  orbit.rz = tall ? 1.25 : 1.55
  viper?.layout(viewW / 2, viewH / 2)
  requestFrame()
}

const wrapAngle = (a: number) => Math.atan2(Math.sin(a), Math.cos(a))

function place(dt: number) {
  const n = panels.length || 1
  let front = 0
  let best = -Infinity
  panels.forEach((p, i) => {
    const a = angle + (i / n) * Math.PI * 2
    const cos = Math.cos(a)
    const sin = Math.sin(a)
    if (cos > best) { best = cos; front = i }
    const active = p.item.id === hoveredId.value || p.item.id === focusedId.value
    const want = active ? 1 : 0
    p.lift = reduced.value ? want : p.lift + (want - p.lift) * Math.min(1, dt * 9)
    // Each card has its own altitude and wander; only the one arriving at the
    // front settles into the reading spot below the snake.
    const t = reduced.value ? 0 : clock
    const lane = ((i * 0.618034) % 1) * 2 - 1
    const dock = Math.min(1, Math.max(0, (cos - 0.35) / 0.6))
    const settle = dock * dock * (3 - 2 * dock)
    const drift = 1 - settle * 0.85
    const reach = 1 + Math.sin(i * 2.4) * 0.1 * (1 - settle)
    const x = sin * orbit.rx * reach * (cos < 0 ? 1 - cos * 0.22 : 1) + Math.sin(t * 0.37 + i * 2.1) * 0.16 * drift
    const high = lane * orbit.ry * 1.12
    const y = high + (-orbit.ry - high) * settle + Math.sin(t * 0.53 + i * 1.7) * 0.17 * drift
    // The far side falls away much deeper than the near side comes forward.
    const z = cos * orbit.rz * (cos < 0 ? 2.3 : 1) + Math.sin(t * 0.29 + i * 3.3) * 0.45 * drift
    p.mesh.position.set(x, y, z + p.lift * 0.3)
    const free = (1 - p.lift) * drift
    p.mesh.rotation.set(
      (lane * 0.22 + Math.sin(t * 0.41 + i) * 0.12) * free,
      -sin * 0.6 * (1 - p.lift) + Math.sin(t * 0.33 + i * 1.3) * 0.16 * free,
      (-sin * 0.07 + Math.sin(t * 0.27 + i * 2.7) * 0.1) * free
    )
    p.mesh.scale.setScalar(orbit.card * (1 + p.lift * 0.12))
    const depth = (cos + 1) / 2
    const shade = active ? 1 : 0.34 + depth * 0.66
    p.mesh.material.color.setScalar(shade)
    if (preview && preview.id === p.item.id) (preview.mesh.material as THREE_NS.MeshBasicMaterial).color.setScalar(shade)
  })
  emitFront(front)
}

function emitFront(index: number) {
  const item = panels[index]?.item
  if (!item) return
  const key = `${item.id}:${panels.length}`
  if (key === lastFront) return
  lastFront = key
  emit('frontChange', {
    index,
    total: panels.length,
    title: item.title,
    meta: item.meta,
    kind: item.kind,
    to: item.kind === 'video' ? item.to : undefined,
    action: item.kind === 'page' ? item.action : undefined
  })
}

function draw(dt: number) {
  const amp = reduced.value ? 0 : calm.value ? 0.4 : 1
  lookX += (ptrX - lookX) * 0.05
  lookY += (ptrY - lookY) * 0.05
  // A tap makes the sleeper stir, then settle again.
  const since = clock - stirAt
  const stir = reduced.value || since < 0 || since > 2.4 ? 0 : Math.sin((since / 2.4) * Math.PI) ** 2
  viper.update(clock, paused.value ? 0 : dt, calm.value ? 0.5 : 1, amp, stir)
  // A light parallax only: the route already spans the whole screen.
  viper.group.rotation.set(-lookY * 0.035 * amp, lookX * 0.05 * amp, 0)
  place(dt)
  moveStars(dt)
  renderer.render(scene, camera)
}

function frame(now: number) {
  raf = 0
  if (disposed) return
  const dt = Math.min(0.05, Math.max(0, (now - last) / 1000))
  last = now
  const still = reduced.value || paused.value
  if (!still) {
    clock += dt
    quoteClock += dt
    if (quoteClock > 9) { quoteClock = 0; quoteIdx.value = (quoteIdx.value + 1) % QUOTES.length }
  }
  if (!pointerDown) {
    if (goal !== null) {
      const d = wrapAngle(goal - angle)
      angle += reduced.value ? d : d * Math.min(1, dt * 6)
      if (Math.abs(d) < 0.003) goal = null
    } else {
      angle += spin
      spin *= Math.pow(0.04, dt)
      if (!still && !hoveredId.value && !focusedId.value) angle += dt * (calm.value ? 0.035 : 0.1)
    }
  }
  draw(dt)
  // Under reduced motion or pause, frames are only drawn on demand.
  if (!still || goal !== null || Math.abs(spin) > 0.0002 || pointerDown) requestFrame()
}

function requestFrame() {
  if (raf || disposed || !ready.value) return
  raf = requestAnimationFrame(frame)
}

/* ── Input ────────────────────────────────────────────────────── */

function pick(e: PointerEvent): { panel: Panel | null; snake: boolean } {
  const r = stageEl.value!.getBoundingClientRect()
  const ndc = new THREE.Vector2(((e.clientX - r.left) / r.width) * 2 - 1, -((e.clientY - r.top) / r.height) * 2 + 1)
  const ray = new THREE.Raycaster()
  ray.setFromCamera(ndc, camera)
  const card = ray.intersectObjects(panels.map((p) => p.mesh), false)[0]
  const body = viper.hit(ray.ray)
  if (card && card.distance < body) {
    return { panel: panels.find((p) => p.mesh === card.object) ?? null, snake: false }
  }
  return { panel: null, snake: body < Infinity }
}

function onPointerDown(e: PointerEvent) {
  if (!ready.value || e.button !== 0 || (e.target as HTMLElement).closest('button')) return
  pointerDown = true
  dragMoved = false
  downX = lastX = e.clientX
  downY = e.clientY
  spin = 0
  goal = null
  try { stageEl.value?.setPointerCapture(e.pointerId) } catch { /* synthetic pointer */ }
  requestFrame()
}

function onPointerMove(e: PointerEvent) {
  if (!ready.value) return
  const r = stageEl.value!.getBoundingClientRect()
  ptrX = ((e.clientX - r.left) / r.width) * 2 - 1
  ptrY = -(((e.clientY - r.top) / r.height) * 2 - 1)
  if (pointerDown) {
    const step = (e.clientX - lastX) * 0.0055
    lastX = e.clientX
    if (Math.hypot(e.clientX - downX, e.clientY - downY) > 8) { dragMoved = true; dragging.value = true }
    if (dragMoved) {
      angle += step
      spin = step * 0.7
      hoveredId.value = null
    }
    requestFrame()
  } else if (e.pointerType === 'mouse') {
    const hit = pick(e)
    hoveredId.value = hit.panel?.item.id ?? null
    overPanel.value = Boolean(hit.panel) || hit.snake
    requestFrame()
  }
}

function onPointerUp(e: PointerEvent) {
  if (!pointerDown) return
  pointerDown = false
  dragging.value = false
  if (!dragMoved && e.type === 'pointerup') {
    const hit = pick(e)
    if (hit.panel) activate(hit.panel.item)
    else if (hit.snake) {
      stirAt = clock
      playPress('tap')
      haptic(10)
    }
  }
  requestFrame()
}

function onPointerLeave() {
  if (pointerDown) return
  hoveredId.value = null
  overPanel.value = false
  ptrX = ptrY = 0
  requestFrame()
}

function onWheel(e: WheelEvent) {
  if (!ready.value || e.ctrlKey) return
  e.preventDefault()
  const delta = Math.abs(e.deltaX) > Math.abs(e.deltaY) ? e.deltaX : e.deltaY
  goal = null
  if (reduced.value || paused.value) angle += delta * 0.002
  else spin = Math.max(-0.12, Math.min(0.12, spin + delta * 0.00012))
  requestFrame()
}

function bringToFront(id: string) {
  const i = panels.findIndex((p) => p.item.id === id)
  if (i < 0) return
  spin = 0
  goal = -(i / panels.length) * Math.PI * 2
  requestFrame()
}

function onItemFocus(id: string) {
  focusedId.value = id
  bringToFront(id)
}
function onItemBlur() {
  focusedId.value = null
  requestFrame()
}

function step(dir: number) {
  const n = panels.length
  if (!n) return
  const current = Math.round((-(goal ?? angle) / (Math.PI * 2)) * n)
  const next = (((current + dir) % n) + n) % n
  bringToFront(panels[next]!.item.id)
  playPress('tap')
  haptic(6)
}

function onKeydown(e: KeyboardEvent) {
  if (document.querySelector('[data-overlay-open="true"]')) return
  const tag = (document.activeElement?.tagName || '').toLowerCase()
  if (tag === 'input' || tag === 'textarea' || tag === 'select') return
  if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') {
    e.preventDefault()
    step(e.key === 'ArrowRight' ? 1 : -1)
  }
}

function togglePause() {
  paused.value = !paused.value
  playPress('toggle')
  requestFrame()
}

function activate(item: SpaceItem) {
  playPress(item.kind === 'video' ? 'page' : 'tap')
  haptic(10)
  stopPreview()
  hoveredId.value = null
  if (item.kind === 'video') void router.push(item.to)
  else if (item.action === 'about') emit('openAbout')
  else if (item.action === 'search') emit('openSearch')
  else emit('openSettings')
}

/* ── Scene ────────────────────────────────────────────────────── */

function buildPanels() {
  stopPreview()
  for (const p of panels) {
    scene.remove(p.mesh)
    p.mesh.material.dispose()
    p.texture.dispose()
  }
  panels = visibleItems.value.map(makePanel)
  for (const p of panels) scene.add(p.mesh)
  angle = 0
  spin = 0
  goal = null
  lastFront = ''
  hoveredId.value = null
  place(1)
  requestFrame()
}

async function initScene() {
  THREE = await import('three')
  if (disposed || !canvasEl.value) return
  renderer = new THREE.WebGLRenderer({ canvas: canvasEl.value, alpha: true, antialias: true })
  renderer.outputColorSpace = THREE.SRGBColorSpace
  renderer.toneMapping = THREE.ACESFilmicToneMapping
  renderer.shadowMap.enabled = true
  renderer.shadowMap.type = THREE.PCFSoftShadowMap
  scene = new THREE.Scene()
  camera = new THREE.PerspectiveCamera(32, 1, 0.1, 60)

  // Studio softboxes baked into an environment map for the wet-scale highlights.
  const pmrem = new THREE.PMREMGenerator(renderer)
  const env = new THREE.Scene()
  env.background = new THREE.Color(0x050506)
  const box = new THREE.PlaneGeometry(1, 1)
  const softbox = (w: number, h: number, x: number, y: number, z: number, power: number) => {
    const m = new THREE.Mesh(box, new THREE.MeshBasicMaterial({ color: new THREE.Color(power, power, power), side: THREE.DoubleSide }))
    m.scale.set(w, h, 1)
    m.position.set(x, y, z)
    m.lookAt(0, 0, 0)
    env.add(m)
  }
  softbox(12, 2.2, -1, 6, 3, 3.4)
  softbox(1.2, 10, -6.5, 0.5, 1, 4)
  softbox(1.4, 9, 6.5, -1, 1.5, 2.2)
  softbox(8, 2, 0, -5.5, 4, 0.9)
  softbox(7, 3, 2, 3.5, 7, 1.1)
  softbox(2.5, 6, -4, -1, 6, 0.7)
  softbox(10, 1, 0, 1.5, -7, 1.6)
  const envTarget = pmrem.fromScene(env, 0.04)
  scene.environment = envTarget.texture

  const hemi = new THREE.HemisphereLight(0xf2f4f8, 0x0b0b0e, 0.55)
  const key = new THREE.DirectionalLight(0xffffff, 2.7)
  key.position.set(-2.4, 3, 4.5)
  key.castShadow = true
  key.shadow.mapSize.set(2048, 2048)
  Object.assign(key.shadow.camera, { left: -2, right: 2, top: 2, bottom: -2, near: 1, far: 12 })
  key.shadow.bias = -0.0004
  key.shadow.normalBias = 0.015
  const rim = new THREE.DirectionalLight(0xdfe6ff, 2.6)
  rim.position.set(3, 1.5, -1.2)
  const warm = new THREE.DirectionalLight(0xffd43b, 0.9)
  warm.position.set(1, -3, 1.5)
  scene.add(hemi, key, rim, warm)

  makeStars()
  scene.add(stars)
  cleanup.push(() => { stars.geometry.dispose(); stars.material.dispose() })

  viper = createViper(THREE)
  scene.add(viper.group)
  panelGeo = new THREE.PlaneGeometry(1, CARD_H / CARD_W)

  const applyTheme = () => {
    const light = theme.theme === 'light'
    renderer.toneMappingExposure = light ? 1.0 : 1.2
    viper.setTheme(light)
    panels.forEach(drawCard)
    requestFrame()
  }
  cleanup.push(watch(() => theme.theme, applyTheme))

  cleanup.push(() => {
    viper.dispose()
    panels.forEach((p) => { p.mesh.material.dispose(); p.texture.dispose() })
    panelGeo.dispose()
    box.dispose()
    env.traverse((o) => { const m = (o as THREE_NS.Mesh).material as THREE_NS.Material | undefined; m?.dispose() })
    envTarget.dispose()
    pmrem.dispose()
    renderer.dispose()
  })

  await document.fonts?.ready
  if (disposed) return
  buildPanels()
  applyTheme()
  ready.value = true
  last = performance.now()
  resize()
}

watch(() => props.filter, () => { if (ready.value) buildPanels() })

onMounted(() => {
  readMotionPrefs()
  const media = window.matchMedia('(prefers-reduced-motion: reduce)')
  const onPrefs = () => { readMotionPrefs(); last = performance.now(); requestFrame() }
  media.addEventListener?.('change', onPrefs)
  const mo = new MutationObserver(onPrefs)
  mo.observe(document.documentElement, { attributes: true, attributeFilter: ['data-reduce-motion', 'data-motion'] })
  const ro = new ResizeObserver(resize)
  if (stageEl.value) {
    ro.observe(stageEl.value)
    stageEl.value.addEventListener('wheel', onWheel, { passive: false })
  }
  window.addEventListener('keydown', onKeydown)
  cleanup.push(() => {
    media.removeEventListener?.('change', onPrefs)
    mo.disconnect()
    ro.disconnect()
    stageEl.value?.removeEventListener('wheel', onWheel)
    window.removeEventListener('keydown', onKeydown)
  })
  initScene().catch((err) => {
    console.warn('3D studio unavailable', err)
    failed.value = true
    emit('frontChange', null)
  })
})

onBeforeUnmount(() => {
  disposed = true
  cancelAnimationFrame(raf)
  stopPreview()
  cleanup.forEach((fn) => fn())
  cleanup = []
})
</script>

<template>
  <div
    ref="stageEl"
    class="studio"
    :class="{ 'is-dragging': dragging, 'is-over': overPanel }"
    @pointerdown="onPointerDown"
    @pointermove="onPointerMove"
    @pointerup="onPointerUp"
    @pointercancel="onPointerUp"
    @pointerleave="onPointerLeave"
  >
    <div class="studio__glow" aria-hidden="true" />

    <canvas v-show="!failed" ref="canvasEl" class="studio__canvas" :class="{ 'is-ready': ready }" aria-hidden="true" />

    <p class="studio__caption" aria-hidden="true">
      <Transition name="cap" mode="out-in">
        <span :key="caption">{{ caption }}</span>
      </Transition>
    </p>

    <p v-if="!ready && !failed" class="studio__loading" role="status">Settling in</p>

    <!-- Keyboard and screen reader path to every flying panel. -->
    <ul v-if="!failed" class="dp-sr" aria-label="Films and pages">
      <li v-for="item in visibleItems" :key="item.id">
        <button type="button" @focus="onItemFocus(item.id)" @blur="onItemBlur" @click="activate(item)">
          {{ item.kind === 'video' ? `Watch ${item.title}, ${item.meta}` : `Open ${item.title}` }}
        </button>
      </li>
    </ul>

    <!-- Plain grid when WebGL cannot start. -->
    <ul v-else class="studio__grid">
      <li v-for="item in visibleItems" :key="item.id">
        <button type="button" class="studio__card" @click="activate(item)">
          <img v-if="item.kind === 'video'" :src="item.poster" alt="" width="320" height="180" loading="lazy" />
          <span>{{ item.title }}</span>
          <small>{{ item.meta }}</small>
        </button>
      </li>
    </ul>

    <button v-if="ready && !reduced" type="button" class="studio__pause" :aria-pressed="paused" :aria-label="paused ? 'Resume motion' : 'Pause motion'" @click="togglePause">
      <EdSignalIcon :name="paused ? 'play' : 'pause'" />
    </button>
  </div>
</template>

<style scoped>
.studio {
  position: absolute;
  inset: 0;
  overflow: hidden;
  cursor: grab;
  touch-action: pan-y;
  user-select: none;
}
.studio.is-over { cursor: pointer; }
.studio.is-dragging { cursor: grabbing; }

/* A soft core of light where the hyperspace streaks converge. */
.studio__glow {
  position: absolute;
  inset: 0;
  pointer-events: none;
  background: radial-gradient(ellipse 56% 62% at 50% 46%, color-mix(in srgb, var(--ink) 10%, transparent), transparent 72%);
}

.studio__canvas {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  opacity: 0;
  transition: opacity 500ms var(--ts-ease-enter);
}
.studio__canvas.is-ready { opacity: 1; }

.studio__caption {
  position: absolute;
  left: 50%;
  top: clamp(10px, 3vh, 28px);
  transform: translateX(-50%);
  width: min(92%, 640px);
  margin: 0;
  text-align: center;
  font: italic 500 clamp(14px, 1.5vw, 19px)/1.4 var(--font-display);
  color: var(--ink-soft);
  pointer-events: none;
}
.cap-enter-active, .cap-leave-active { transition: opacity 260ms ease; }
.cap-enter-from, .cap-leave-to { opacity: 0; }

.studio__loading {
  position: absolute;
  inset: auto 0 45%;
  margin: 0;
  text-align: center;
  font: 500 11px/1 var(--font-mono);
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--muted);
}

.studio__pause {
  position: absolute;
  right: 12px;
  bottom: 12px;
  width: 44px;
  height: 44px;
  display: grid;
  place-items: center;
  border-radius: 50%;
  border: 1px solid var(--line-strong);
  background: var(--surface-elevated);
  color: var(--ink);
  cursor: pointer;
}
.studio__pause:hover { border-color: var(--ink); }
.studio__pause :deep(.ps-icon) { width: 15px; height: 15px; }

.studio__grid {
  position: absolute;
  inset: 0;
  overflow-y: auto;
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(200px, 1fr));
  align-content: start;
  gap: 12px;
  margin: 0;
  padding: 72px 18px 18px;
  list-style: none;
  cursor: default;
  touch-action: pan-y;
}
.studio__card {
  width: 100%;
  display: grid;
  gap: 6px;
  padding: 8px;
  text-align: left;
  border-radius: 12px;
  border: 1px solid var(--line-strong);
  background: var(--surface-elevated);
  color: var(--ink);
  cursor: pointer;
}
.studio__card img { width: 100%; height: auto; aspect-ratio: 16 / 9; object-fit: cover; border-radius: 8px; }
.studio__card small { color: var(--muted); }
</style>
