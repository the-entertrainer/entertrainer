<script setup lang="ts">
/**
 * The whole site is this one story. Kundalini, the serpent, sleeps in three and
 * a half coils at the foot of a pillar that hints at the spine of a timeless
 * being. You wake it and climb together, one film at each of eight centres.
 * Past the crown it is first light, and the serpent closes into a circle around
 * Naveen's portrait. Scroll, swipe or use the arrow keys.
 *
 * One subject, one colour of air, one light. If something can go, it goes.
 *
 * Motion rules: one thing leads at a time, every move starts and ends at rest,
 * the horizon never tilts, and long jumps dissolve instead of racing.
 */
import type * as THREE_NS from 'three'
import { ELEVATE_VIDEOS } from '~/content/elevate-videos'
import { useContentStore } from '~/stores/content'
import { SERPENT_LENGTH, createSerpent, type Pose } from '~/utils/serpentModel'
import { CENTRES, createPillar, pillarZ } from '~/utils/pillar'
import { createScreen, createWorld } from '~/utils/worldSky'

const props = withDefaults(defineProps<{
  /** Film to arrive at, when a film page is open. */
  slug?: string
  /** A page is open on top: hide the words and stop taking input. */
  veiled?: boolean
}>(), { slug: undefined, veiled: false })
const emit = defineEmits<{ ready: [] }>()

const LAST = ELEVATE_VIDEOS.length + 1
const smooth = (a: number, b: number, x: number) => {
  const f = Math.min(1, Math.max(0, (x - a) / (b - a)))
  return f * f * (3 - 2 * f)
}
const store = useContentStore()
const linkedin = computed(() => store.socialLinks.find((s) => s.platform === 'linkedin')?.url ?? 'https://linkedin.com/in/entertrainer')
const autoplay = useState<boolean>('et-play-now', () => false)

const stage = ref<HTMLElement | null>(null)
const canvas = ref<HTMLCanvasElement | null>(null)
const stopOf = (slug?: string) => Math.max(0, ELEVATE_VIDEOS.findIndex((v) => v.slug === slug) + 1)
const at = ref(stopOf(props.slug))
const settled = ref(false)
const ready = ref(false)
const failed = ref(false)
const paused = ref(false)
const reduced = ref(false)
const dissolve = ref(false)
const pointing = ref(false)
const film = computed(() => (at.value > 0 && at.value < LAST ? ELEVATE_VIDEOS[at.value - 1]! : null))
const dawn = computed(() => at.value === LAST)
const words = (s: string) => s.split(' ')

let goal = at.value
let jump: (i: number) => void = (i) => { goal = i }
let dead = false
const cleanup: Array<() => void> = []

function go(i: number) {
  const to = Math.min(LAST, Math.max(0, i))
  if (to !== goal) jump(to)
}
function watchFilm() {
  if (!film.value) return
  autoplay.value = true
  void navigateTo(`/elevate/${film.value.slug}`)
}
watch(() => props.slug, (slug) => { if (slug) go(stopOf(slug)) })

async function start() {
  const THREE = await import('three')
  await document.fonts?.ready
  if (dead || !canvas.value || !stage.value) return
  const el = stage.value
  const quiet = window.matchMedia('(prefers-reduced-motion: reduce)')
  reduced.value = quiet.matches || document.documentElement.getAttribute('data-reduce-motion') === 'on'
  const onQuiet = () => { reduced.value = quiet.matches }
  quiet.addEventListener('change', onQuiet)

  const renderer = new THREE.WebGLRenderer({ canvas: canvas.value, antialias: true, powerPreference: 'high-performance' })
  const scene = new THREE.Scene()
  const camera = new THREE.PerspectiveCamera(46, 1, 0.5, 600)
  const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z)
  const world = createWorld(THREE, scene)

  /* ── The serpent, the pillar, and the way up ──────────────── */
  const serpent = createSerpent(THREE, renderer)
  scene.add(serpent.group)
  const pillar = createPillar(THREE, scene, serpent.studio, world.mist)

  const W = 10
  const H = W * 9 / 16
  const FACE = 9.4
  /** Films hang to right and left of the pillar in turn. */
  const sideOf = (i: number) => (i % 2 ? 1 : -1)
  const DAWN = V(0, 96, 0)
  const RING = 6.4

  const { headAt } = (() => {
    const raw: THREE_NS.Vector3[] = []
    const backs: THREE_NS.Vector3[] = []
    const marks: number[] = []
    // Turn, radius, height. Turn 0 faces you. First the three and a half coils.
    const knots: Array<[number, number, number]> = [[-3.5, 2.75, 0.48], [0, 1.4, 3.2]]
    CENTRES.forEach((y, n) => {
      const r = n === 0 ? 2.5 : n < 5 ? 3 : n === 5 ? 2.5 : 2.1
      // At each stop the head comes to rest clear of the film.
      knots.push([n + 1 + (n % 2 ? 0.2 : -0.085), r, y + (n === 0 ? 1.3 : 0)])
    })
    const slope = (k: number, d: 1 | 2) => {
      if (k === 0 || k === knots.length - 1) { const [a, b] = k ? [k - 1, k] : [0, 1]; return (knots[b]![d] - knots[a]![d]) / (knots[b]![0] - knots[a]![0]) }
      const m0 = (knots[k]![d] - knots[k - 1]![d]) / (knots[k]![0] - knots[k - 1]![0])
      const m1 = (knots[k + 1]![d] - knots[k]![d]) / (knots[k + 1]![0] - knots[k]![0])
      return m0 * m1 <= 0 ? 0 : (2 * m0 * m1) / (m0 + m1)
    }
    for (let k = 1; k < knots.length; k++) {
      const [a, b] = [knots[k - 1]!, knots[k]!]
      const span = b[0] - a[0]
      const steps = Math.ceil(span * 160)
      for (let n = k === 1 ? 0 : 1; n <= steps; n++) {
        const f = n / steps
        const h = (d: 1 | 2) => {
          const f2 = f * f
          const f3 = f2 * f
          return (2 * f3 - 3 * f2 + 1) * a[d] + (f3 - 2 * f2 + f) * span * slope(k - 1, d) + (3 * f2 - 2 * f3) * b[d] + (f3 - f2) * span * slope(k, d)
        }
        const turn = (a[0] + span * f) * Math.PI * 2
        const y = h(2)
        const out = V(Math.sin(turn), 0, Math.cos(turn))
        raw.push(V(0, y, pillarZ(y)).addScaledVector(out, h(1)))
        // Belly to the ground while coiled, belly to the pillar while climbing.
        backs.push(out.clone().multiplyScalar(k === 1 ? 0.35 : 1).add(V(0, k === 1 ? 1 : k === 2 ? 1 - f : 0, 0)).normalize())
      }
      marks.push(raw.length - 1)
    }
    // Out through the crown, up into the light, and once around the portrait.
    const top = raw[raw.length - 1]!
    const before = raw[raw.length - 2]!
    const go_ = top.clone().sub(before).normalize()
    const rise = new THREE.CatmullRomCurve3([
      top.clone(), top.clone().addScaledVector(go_, 1.8), V(1.6, 57.5, 1.2), V(-1.4, 66, 1), V(1.6, 77, 0.6), V(5.6, 87.5, 0), V(RING, DAWN.y - 1.5, -0.4)
    ], false, 'centripetal').getSpacedPoints(700)
    const lastOut = backs[backs.length - 1]!.clone()
    rise.slice(1).forEach((p, n) => { raw.push(p); backs.push(lastOut.clone().lerp(V(1, 0, 0.15), Math.min(1, (n / 699) * 1.4)).normalize()) })
    const RINGS = 1.035
    for (let n = 1; n <= 420; n++) {
      const a = -0.23 + (n / 420) * (RINGS * Math.PI * 2 + 0.23)
      // The head comes to rest just above its own tail.
      raw.push(DAWN.clone().add(V(Math.cos(a) * RING, Math.sin(a) * RING, -0.4 + smooth(0.75, 1, n / 420) * 1.15)))
      backs.push(V(Math.cos(a), Math.sin(a), 0.15).normalize())
    }
    marks.push(raw.length - 1)
    const tail = raw[raw.length - 1]!.clone().sub(raw[raw.length - 2]!).normalize()
    for (let n = 1; n <= 60; n++) { raw.push(raw[raw.length - 1]!.clone().addScaledVector(tail, 0.08)); backs.push(backs[backs.length - 1]!.clone()) }

    // Even out every join: polished metal shows any sudden change of slope.
    for (const list of [raw, backs]) for (let pass = 0; pass < 4; pass++) {
      const was = list.map((p) => p.clone())
      for (let n = 6; n < list.length - 6; n++) {
        const sum = list[n]!.set(0, 0, 0)
        for (let o = -6; o <= 6; o++) sum.add(was[n + o]!)
        sum.divideScalar(13)
      }
    }
    const run = [0]
    for (let n = 1; n < raw.length; n++) run.push(run[n - 1]! + raw[n]!.distanceTo(raw[n - 1]!))
    const total = run[run.length - 1]!
    const EVEN = 7000
    const points: THREE_NS.Vector3[] = []
    const facing: THREE_NS.Vector3[] = []
    for (let n = 0, k = 0; n < EVEN; n++) {
      const d = (n / (EVEN - 1)) * total
      while (k < run.length - 2 && run[k + 1]! < d) k++
      const f = Math.min(1, (d - run[k]!) / (run[k + 1]! - run[k]!))
      points.push(raw[k]!.clone().lerp(raw[k + 1]!, f))
      facing.push(backs[k]!.clone().lerp(backs[k + 1]!, f).normalize())
    }
    serpent.follow(points, facing, total)
    const at_ = marks.map((n) => run[n]!)
    at_[0] = Math.max(at_[0]!, SERPENT_LENGTH + 0.05)
    return { headAt: at_ }
  })()

  /* ── Films and the portrait ──────────────────────────────── */
  const loader = new THREE.TextureLoader()
  const screens = Array.from({ length: LAST }, (_, n) => {
    const i = n + 1
    const last = i === LAST
    const still = loader.load(last ? '/brand/naveen-jose.webp' : ELEVATE_VIDEOS[n]!.poster, (tex) => { if (!dead) renderer.initTexture(tex) })
    // Colour is decoded in the shader, the same way for stills and film.
    still.colorSpace = THREE.NoColorSpace
    still.anisotropy = 4
    const screen = createScreen(THREE, last ? FACE : W, last ? FACE : H, still, last)
    screen.mesh.userData.index = i
    scene.add(screen.mesh)
    return screen
  })

  let playing: { i: number; video: HTMLVideoElement; tex: THREE_NS.VideoTexture; live: boolean } | null = null
  function stopFilm() {
    if (!playing) return
    const u = screens[playing.i - 1]!.uniforms
    u.uMix.value = 0
    u.uFilm.value = u.uStill.value
    playing.video.pause()
    playing.video.removeAttribute('src')
    playing.video.load()
    playing.tex.dispose()
    playing = null
  }
  function playFilm(i: number) {
    if (playing?.i === i) return
    stopFilm()
    if (reduced.value || i < 1 || i >= LAST) return
    const video = document.createElement('video')
    Object.assign(video, { muted: true, loop: true, playsInline: true, src: ELEVATE_VIDEOS[i - 1]!.tracks.en.video })
    const tex = new THREE.VideoTexture(video)
    tex.colorSpace = THREE.NoColorSpace
    const mine = { i, video, tex, live: false }
    playing = mine
    video.addEventListener('playing', () => {
      if (playing !== mine) return
      screens[i - 1]!.uniforms.uFilm.value = tex
      mine.live = true
    }, { once: true })
    void video.play().catch(() => {})
  }

  /* ── Framing ─────────────────────────────────────────────── */
  interface Shot { focus: THREE_NS.Vector3; away: number; yaw: number; pitch: number; right: number; up: number; light: THREE_NS.Vector3 }
  const shots: Shot[] = []
  let ratio = 1
  let tall = false
  function frameShots() {
    const w = el.clientWidth
    const h = el.clientHeight
    if (!w || !h) return
    tall = w < h
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2) * ratio)
    renderer.setSize(w, h, false)
    camera.aspect = w / h
    camera.fov = tall ? 52 : 38
    camera.updateProjectionMatrix()
    const k = Math.tan((camera.fov * Math.PI) / 360) * 2
    const wideK = k * camera.aspect
    // Asleep: only the coils and the foot of the pillar.
    const far = Math.max(15.5 / k, 10.5 / wideK)
    shots[0] = { focus: V(0, 2.4, pillarZ(2)), away: far, yaw: 0, pitch: -0.2, right: 0, up: -k * far * 0.1, light: V(0, k * 0.1, -1).normalize() }
    for (let i = 1; i <= LAST; i++) {
      const s = sideOf(i)
      const screen = screens[i - 1]!.mesh
      if (i === LAST) {
        const wide = FACE * (tall ? 1.62 : 1.5)
        const d = Math.max(wide / (wideK * (tall ? 0.94 : 0.5)), (FACE * 1.62) / (k * (tall ? 0.56 : 0.92)))
        shots[i] = { focus: DAWN.clone(), away: d, yaw: 0, pitch: 0, right: tall ? 0 : -d * wideK * 0.19, up: tall ? -d * k * 0.17 : 0, light: V(tall ? 0 : 0.19 * wideK, tall ? 0.17 * k : 0, -1).normalize() }
        screen.position.copy(DAWN)
        continue
      }
      // The serpent has one side to itself, the film the other.
      const y = CENTRES[i - 1]!
      const focus = V(0, y, pillarZ(y))
      const yaw = -s * 0.16
      const gap = tall ? 5.2 : 3
      const d = Math.max(W / (wideK * (tall ? 0.88 : 0.44)), 12) + gap
      const right = tall ? 0 : s * d * wideK * 0.235
      const up = tall ? -d * k * 0.25 : 0
      shots[i] = { focus, away: d, yaw, pitch: 0, right, up, light: V(tall ? 0 : -s * 0.235 * wideK, tall ? 0.25 * k : 0, -1).applyAxisAngle(V(0, 1, 0), yaw).normalize() }
      const near = d - gap
      screen.position.set(tall ? 0 : s * near * wideK * 0.17, (tall ? -0.03 : 0.05) * near * k, gap)
        .add(V(right, up, 0)).applyAxisAngle(V(0, 1, 0), yaw).add(focus)
      screen.rotation.y = yaw
    }
  }
  frameShots()
  const ro = new ResizeObserver(frameShots)
  ro.observe(el)

  /* ── One calm clock ──────────────────────────────────────── */
  const PACE = 2.1
  let lead = goal
  let leadV = 0
  let pos = goal
  let posV = 0
  let pull = 0
  let pullTo = 0
  let creep = 0
  let px = 0
  let py = 0
  let wantX = 0
  let wantY = 0
  let t = 0
  let before = performance.now()
  let raf = 0
  let slow = 0
  let frames = 0
  const focus = V(0, 0, 0)
  const offset = V(0, 0, 0)
  const light = V(0, 0, 0)
  const turnTo = new THREE.Euler(0, 0, 0, 'YXZ')
  let colour = 0
  // Nothing hovers on a touch screen, so films keep some of their own colour.
  const touch = window.matchMedia('(hover: none)').matches
  const pose: Pose = { lift: 0, turn: 0, awake: 0, hood: 0 }
  let raised = 0

  // Neighbours are flown to. Anything further dissolves, then arrives gently.
  let cutting: ReturnType<typeof setTimeout> | undefined
  jump = (to) => {
    const near = Math.abs(to - pos) < 1.3
    goal = to
    settled.value = false
    if (near && !reduced.value && !dissolve.value) return
    dissolve.value = true
    clearTimeout(cutting)
    cutting = setTimeout(() => {
      const back = reduced.value ? 0 : goal === 0 ? -0.12 : 0.12
      pos = lead = goal - back
      posV = leadV = 0
      creep = 0
      colour = 0
      dissolve.value = false
    }, 520)
  }

  function frame(now: number) {
    raf = requestAnimationFrame(frame)
    const raw = now - before
    before = now
    const dt = Math.min(0.05, raw / 1000)
    // A page is open and everything has come to rest: save the battery.
    if (props.veiled && props.slug && frames > 30 && Math.abs(goal - pos) < 0.002) { stopFilm(); return }
    // Slow device: trade a little sharpness for smoothness, never the reverse.
    if (++frames > 40 && raw < 200) {
      slow = slow * 0.95 + raw * 0.05
      if (slow > 25 && ratio > 0.55) { ratio *= 0.82; slow = 14; frames = 0; frameShots() }
    }
    const live = !reduced.value && !paused.value
    if (live) t += dt
    if (reduced.value) {
      if (!dissolve.value) pos = lead = goal
    } else {
      // Two critically damped springs in a row: it leaves softly and lands softly.
      for (let n = 0; n < 4; n++) {
        const h = dt / 4
        leadV += (PACE * PACE * (goal + pull - lead) - 2 * PACE * leadV) * h
        lead += leadV * h
        posV += (PACE * PACE * (lead - pos) - 2 * PACE * posV) * h
        pos += posV * h
      }
    }
    pull += (pullTo - pull) * Math.min(1, dt * 7)
    px += (wantX - px) * Math.min(1, dt * 1.6)
    py += (wantY - py) * Math.min(1, dt * 1.6)

    const p = Math.min(LAST, Math.max(0, pos))
    const i = Math.min(LAST - 1, Math.floor(p))
    const f = p - i
    const a = shots[i]!
    const b = shots[i + 1]!
    const mix = (x: number, y: number, by = f) => x + (y - x) * by
    // Closing in by ratio, not by distance, keeps a long zoom even to the eye.
    const away = a.away * (b.away / a.away) ** f
    const near = Math.abs(a.away - b.away) > 1 ? (a.away - away) / (a.away - b.away) : f
    const amp = live ? 1 : 0
    focus.lerpVectors(a.focus, b.focus, near)
    const yaw = mix(a.yaw, b.yaw) + px * 0.05 + Math.sin(t * 0.13) * 0.02 * amp
    offset.set(mix(a.right, b.right, near), mix(a.up, b.up, near) + py * away * 0.012 + Math.sin(t * 0.17) * 0.004 * away * amp, away)
    turnTo.set(mix(a.pitch, b.pitch, smooth(0, 1, f)), yaw, 0)
    camera.quaternion.setFromEuler(turnTo)
    camera.position.copy(offset.applyEuler(turnTo)).add(focus)

    const here = Math.round(p)
    const rest = Math.abs(goal - pos) < 0.09 && !dissolve.value
    // At rest the snake keeps easing forward, so it never looks frozen.
    if (live) creep += ((rest && here > 0 && here < LAST ? 0.9 : 0) - creep) * Math.min(1, dt * 0.25)
    // Awake a little more at each centre. The hood opens from the brow upward.
    const settle = 1 - Math.min(1, Math.abs(p - here) * 3.2)
    raised += ((here > 0 && here < LAST ? settle : 0) - raised) * (reduced.value ? 1 : Math.min(1, dt * 1.4))
    pose.awake = smooth(0.1, LAST - 1, p) * 0.75 + smooth(0.1, 0.8, p) * 0.25
    pose.lift = raised * (here % 2 ? 0.55 : 0.3)
    pose.turn = raised * 0.3
    pose.hood = smooth(5.3, 6, p) * 0.35 + smooth(7.2, 8, p) * 0.65 - smooth(8.2, 8.9, p)
    const head = headAt[i]! + (headAt[i + 1]! - headAt[i]!) * f + creep
    serpent.ride(head, t, reduced.value ? 0 : 1, pose)
    // The centres wake as the serpent reaches them.
    const reach = i === 0 ? 3.2 + 2.5 * f : mix(CENTRES[i - 1]!, CENTRES[Math.min(i, CENTRES.length - 1)]!) + 0.6
    pillar.update(p, reach, focus.y)
    light.lerpVectors(a.light, b.light, smooth(0, 1, f)).normalize()
    world.paint(camera.position, light, p / LAST, t, el.clientHeight * renderer.getPixelRatio() / 900)

    colour += ((pointing.value ? 1 : touch ? 0.6 : 0) - colour) * Math.min(1, dt * 3)
    screens.forEach((s, n) => {
      const off = p - (n + 1)
      // Ahead, films rise out of the mist; behind, they are gone before you pass.
      const show = off < 0 ? smooth(-0.62, -0.12, off) : 1 - smooth(0.05, 0.3, off)
      s.mesh.visible = show > 0.002
      s.uniforms.uShow.value = show
      if (n + 1 < LAST) s.uniforms.uColour.value = n + 1 === at.value ? colour : 0
      const live_ = playing?.i === n + 1 && playing.live
      s.uniforms.uMix.value += ((live_ ? 1 : 0) - s.uniforms.uMix.value) * Math.min(1, dt * 2.2)
    })
    if (rest) {
      if (at.value !== goal) at.value = goal
      if (props.veiled || paused.value) { if (playing) stopFilm() } else playFilm(goal)
    } else if (playing && Math.abs(playing.i - p) > 0.32) stopFilm()
    // The words belong to the place you are in, or the one you are reaching.
    if (!rest && !dissolve.value && here === goal && at.value !== here) at.value = here
    if (settled.value !== rest) settled.value = rest
    renderer.render(scene, camera)
  }

  // Compile and draw everything once behind the curtain, so nothing hitches later.
  screens.forEach((s) => { s.mesh.visible = true })
  renderer.compile(scene, camera)
  raf = requestAnimationFrame(frame)
  requestAnimationFrame(() => requestAnimationFrame(() => { ready.value = true; emit('ready') }))

  /* ── Input: one gesture, one step ────────────────────────── */
  let gathered = 0
  let locked = false
  let lockedAt = 0
  let hush: ReturnType<typeof setTimeout> | undefined
  const onWheel = (e: WheelEvent) => {
    if (props.veiled) return
    e.preventDefault()
    clearTimeout(hush)
    hush = setTimeout(() => { locked = false; gathered = 0 }, 160)
    // A long trackpad glide still counts once, then may step again later.
    if (locked && performance.now() - lockedAt < 1900) return
    const by = Math.abs(e.deltaY) > Math.abs(e.deltaX) ? e.deltaY : e.deltaX
    gathered += e.deltaMode === 1 ? by * 30 : by
    if (Math.abs(gathered) < 36) return
    locked = true
    lockedAt = performance.now()
    go(goal + Math.sign(gathered))
    gathered = 0
  }
  let down: { x: number; y: number; id: number } | null = null
  const ray = new THREE.Raycaster()
  const under = (e: PointerEvent) => {
    const box = el.getBoundingClientRect()
    ray.setFromCamera(new THREE.Vector2(((e.clientX - box.left) / box.width) * 2 - 1, 1 - ((e.clientY - box.top) / box.height) * 2), camera)
    const here = screens[at.value - 1]
    return !!here && settled.value && at.value < LAST && ray.intersectObject(here.mesh, false).length > 0
  }
  const onDown = (e: PointerEvent) => {
    if (props.veiled || (e.target as HTMLElement).closest('button, a')) return
    down = { x: e.clientX, y: e.clientY, id: e.pointerId }
  }
  const onMove = (e: PointerEvent) => {
    if (props.veiled) return
    if (e.pointerType === 'mouse') {
      wantX = (e.clientX / innerWidth) * 2 - 1
      wantY = 1 - (e.clientY / innerHeight) * 2
      if (!down) pointing.value = under(e) || !!(e.target as HTMLElement).closest?.('.w__play')
    }
    // The world leans with your finger before it lets go.
    if (down?.id === e.pointerId) pullTo = Math.max(-0.16, Math.min(0.16, ((down.y - e.clientY) / innerHeight) * 0.5))
  }
  const onUp = (e: PointerEvent) => {
    if (down?.id !== e.pointerId) return
    const dy = down.y - e.clientY
    const dx = down.x - e.clientX
    const by = Math.abs(dy) > Math.abs(dx) ? dy : dx
    down = null
    pullTo = 0
    if (e.type === 'pointercancel') return
    if (Math.abs(by) > 34) go(goal + Math.sign(by))
    else if (Math.abs(by) < 8) {
      if (at.value === 0) go(1)
      else if (under(e)) watchFilm()
    }
  }
  const onKey = (e: KeyboardEvent) => {
    if (props.veiled || e.altKey || e.ctrlKey || e.metaKey) return
    const onControl = (e.target as HTMLElement).closest?.('button, a')
    if (['ArrowDown', 'ArrowRight', 'PageDown'].includes(e.key) || (e.key === ' ' && !onControl)) { e.preventDefault(); go(goal + 1) }
    if (['ArrowUp', 'ArrowLeft', 'PageUp'].includes(e.key)) { e.preventDefault(); go(goal - 1) }
    if (e.key === 'Home') go(0)
    if (e.key === 'End') go(LAST)
  }
  el.addEventListener('wheel', onWheel, { passive: false })
  el.addEventListener('pointerdown', onDown)
  window.addEventListener('pointermove', onMove)
  window.addEventListener('pointerup', onUp)
  window.addEventListener('pointercancel', onUp)
  window.addEventListener('keydown', onKey)

  cleanup.push(() => {
    cancelAnimationFrame(raf)
    clearTimeout(hush)
    clearTimeout(cutting)
    stopFilm()
    ro.disconnect()
    quiet.removeEventListener('change', onQuiet)
    el.removeEventListener('wheel', onWheel)
    el.removeEventListener('pointerdown', onDown)
    window.removeEventListener('pointermove', onMove)
    window.removeEventListener('pointerup', onUp)
    window.removeEventListener('pointercancel', onUp)
    window.removeEventListener('keydown', onKey)
    screens.forEach((s) => {
      s.uniforms.uStill.value.dispose()
      s.mesh.geometry.dispose()
      s.mesh.material.dispose()
    })
    world.dispose()
    pillar.dispose()
    serpent.dispose()
    renderer.dispose()
  })
}

onMounted(() => {
  start().catch((err) => {
    console.warn('The 3D world could not start', err)
    failed.value = true
    emit('ready')
  })
})
onBeforeUnmount(() => { dead = true; cleanup.forEach((f) => f()) })
</script>

<template>
  <div ref="stage" class="w" :class="{ 'is-pointing': pointing && !veiled, 'is-veiled': veiled, 'is-list': failed }" :inert="veiled || undefined">
    <template v-if="!failed">
      <canvas ref="canvas" class="w__canvas" :class="{ 'is-ready': ready, 'is-dissolved': dissolve }" aria-hidden="true" />

      <div class="w__mist" :class="{ 'is-on': film && settled && !veiled }" aria-hidden="true" />
      <Transition name="say">
        <section v-if="settled && !veiled && at === 0" key="intro" class="w__intro">
          <h2 class="w__lead" aria-label="I make ideas stick.">
            <span v-for="(word, n) in words('I make ideas stick.')" :key="n" class="w__word" aria-hidden="true"><i :style="{ '--n': n }">{{ word }}</i></span>
          </h2>
          <button type="button" class="w__go w__late" @click="go(1)">
            <span>Wake the serpent</span>
            <EdSignalIcon name="chevron-down" />
          </button>
        </section>
        <section v-else-if="settled && !veiled && film" :key="film.slug" class="w__film" :class="{ 'is-left': at % 2 === 0 }">
          <h2 class="w__title" :aria-label="film.title">
            <span v-for="(word, n) in words(film.title)" :key="n" class="w__word" aria-hidden="true"><i :style="{ '--n': n }">{{ word }}</i></span>
          </h2>
          <button type="button" class="w__play w__late" :aria-label="`Watch ${film.title}, ${film.tracks.en.duration}`" @click="watchFilm">
            <span class="w__ring"><EdSignalIcon name="play" /></span>
            <span>{{ film.tracks.en.duration }}</span>
          </button>
        </section>
        <section v-else-if="settled && !veiled && dawn" key="me" class="w__say">
          <h2 class="w__title" aria-label="Naveen Jose">
            <span v-for="(word, n) in words('Naveen Jose')" :key="n" class="w__word" aria-hidden="true"><i :style="{ '--n': n }">{{ word }}</i></span>
          </h2>
          <p class="w__dek w__late">I design learning and make short films about how your mind works. If it can't hold your attention, it can't teach you a thing.</p>
          <a class="w__play w__late" :href="linkedin" target="_blank" rel="noopener noreferrer">
            <span class="w__ring"><EdSignalIcon name="external" /></span>
            <span>Find me on LinkedIn</span>
          </a>
        </section>
      </Transition>

      <div v-show="ready && !veiled" class="w__path" role="group" aria-label="Places on the journey">
        <button
          v-for="n in LAST + 1" :key="n" type="button"
          :aria-label="n === 1 ? 'Start' : n - 1 === LAST ? 'About Naveen Jose' : ELEVATE_VIDEOS[n - 2]!.title"
          :aria-current="at === n - 1 ? 'step' : undefined" @click="go(n - 1)"
        />
      </div>

      <!-- Plain links for search engines and link previews. -->
      <ul class="dp-sr" aria-hidden="true">
        <li v-for="v in ELEVATE_VIDEOS" :key="v.slug"><NuxtLink :to="`/elevate/${v.slug}`" tabindex="-1">{{ v.title }}</NuxtLink></li>
      </ul>

      <button v-if="ready && !reduced && !veiled" type="button" class="w__pause" :aria-pressed="paused" :aria-label="paused ? 'Resume motion' : 'Pause motion'" @click="paused = !paused">
        <EdSignalIcon :name="paused ? 'play' : 'pause'" />
      </button>
    </template>

    <!-- When 3D cannot start, the same films as a simple list. -->
    <div v-else-if="!veiled" class="w__list">
      <h2 class="w__lead">I make ideas stick.</h2>
      <ul>
        <li v-for="v in ELEVATE_VIDEOS" :key="v.slug">
          <NuxtLink :to="`/elevate/${v.slug}`">
            <img :src="v.poster" alt="" width="320" height="180" loading="lazy" />
            <span>{{ v.title }}</span>
          </NuxtLink>
        </li>
      </ul>
      <p class="w__dek">I'm Naveen Jose. I design learning and make short films about how your mind works. <a :href="linkedin" target="_blank" rel="noopener noreferrer">Find me on LinkedIn</a></p>
    </div>
  </div>
</template>

<style scoped>
.w {
  --fg: #17181b;
  --fg-soft: #33383d;
  --slow: cubic-bezier(0.22, 1, 0.36, 1);
  position: absolute;
  inset: 0;
  overflow: hidden;
  color: var(--fg);
  touch-action: none;
  user-select: none;
  -webkit-user-select: none;
}
.w.is-pointing { cursor: pointer; }
.w__canvas { position: absolute; inset: 0; width: 100%; height: 100%; opacity: 0; transition: opacity 500ms ease; }
.w__canvas.is-ready { opacity: 1; transition-duration: 1100ms; }
.w__canvas.is-ready.is-dissolved { opacity: 0; transition-duration: 480ms; }

/* On a phone the words sit below the film, so mist rises behind them. */
.w__mist { display: none; position: absolute; inset: calc(53svh + 24.75vw - 14px) 0 0; background: linear-gradient(transparent, #b9c5cb 44px); pointer-events: none; opacity: 0; transition: opacity 700ms ease; }
.w__mist.is-on { opacity: 1; }

/* ── Words ── */
.w__intro, .w__say { position: absolute; pointer-events: none; }
.w__intro { inset: auto 0 max(9vh, 84px); display: grid; justify-items: center; gap: clamp(12px, 2.4vh, 22px); padding: 0 20px; text-align: center; }
.w__say { left: 5.5vw; top: 50%; transform: translateY(-50%); width: min(25vw, 430px); display: grid; gap: clamp(16px, 2.6vh, 26px); justify-items: start; }
.w__say.is-right { left: auto; right: 5.5vw; }
.w__film {
  /* Under the film, on its own edges. SnakeWorld hangs it 44vw wide, centred at 67vw. */
  position: absolute;
  left: 45vw;
  top: calc(45svh + 12.375vw + 22px);
  width: 44vw;
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 24px;
  pointer-events: none;
}
.w__film.is-left { left: 11vw; }
.w__film .w__title { font-size: clamp(26px, 2.7vw, 48px); }
.w__lead, .w__title {
  margin: 0;
  font-family: var(--font-display);
  font-weight: 400;
  font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0;
  letter-spacing: -0.032em;
  text-wrap: balance;
}
.w__lead { font-size: clamp(38px, 4.4vw, 68px); line-height: 1; }
.w__title { font-size: clamp(36px, 3.9vw, 70px); line-height: 0.98; }
.w__dek { margin: 0; font: 400 clamp(15.5px, 1.2vw, 18px)/1.6 var(--font-ui); color: var(--fg-soft); max-width: 38ch; text-wrap: pretty; }

/* Each word rises from behind its own line, then rests. */
.w__word { display: inline-block; white-space: nowrap; overflow: hidden; padding: 0.06em 0.04em 0.2em; margin: -0.06em 0.17em -0.2em -0.04em; vertical-align: top; }
.w__word i { display: inline-block; font-style: normal; animation: w-rise 1.15s var(--slow) calc(var(--n) * 85ms) both; }
.w__late { animation: w-late 1.1s var(--slow) 0.34s both; }
.w__late + .w__late { animation-delay: 0.48s; }
@keyframes w-rise { from { transform: translateY(112%); } }
@keyframes w-late { from { opacity: 0; transform: translateY(14px); } }
.say-leave-active { transition: opacity 320ms ease; }
.say-leave-to { opacity: 0; }

/* ── Controls ── */
.w__go, .w__play {
  pointer-events: auto;
  display: inline-flex;
  align-items: center;
  border: 0;
  background: none;
  color: var(--fg);
  font: 500 15.5px/1.2 var(--font-ui);
  text-decoration: none;
  cursor: pointer;
}
.w__go { flex-direction: column; gap: 6px; min-height: 48px; padding: 4px 18px; }
.w__go :deep(.ps-icon) { width: 20px; height: 20px; transition: transform 600ms var(--slow); }
.w__play { gap: 12px; min-height: 48px; font-variant-numeric: tabular-nums; padding: 0; text-align: left; }
.w__ring {
  position: relative;
  display: grid;
  place-items: center;
  width: 48px;
  height: 48px;
  border-radius: 50%;
  border: 1px solid color-mix(in srgb, var(--fg) 55%, transparent);
  overflow: hidden;
  transition: color 500ms var(--slow);
}
.w__ring::before { content: ''; position: absolute; inset: -1px; border-radius: 50%; background: var(--fg); transform: scale(0); transition: transform 600ms var(--slow); }
.w__ring :deep(.ps-icon) { position: relative; width: 19px; height: 19px; }
@media (hover: hover) {
  .w__play:hover .w__ring { color: #f2ecdd; }
  .w__play:hover .w__ring::before { transform: scale(1.02); }
  .w__go:hover :deep(.ps-icon) { transform: translateY(5px); }
}
.w.is-pointing .w__ring { color: #f2ecdd; }
.w.is-pointing .w__ring::before { transform: scale(1.02); }

/* The journey as a row of fine marks. */
.w__path { position: absolute; left: 50%; bottom: max(14px, env(safe-area-inset-bottom, 0px)); transform: translateX(-50%); display: flex; }
.w__path button { width: 30px; height: 44px; padding: 0; display: grid; place-items: center; border: 0; background: none; color: var(--fg); cursor: pointer; }
.w__path button::after { content: ''; width: 20px; height: 1.5px; border-radius: 2px; background: currentColor; opacity: 0.34; transform: scaleX(0.4); transition: transform 900ms var(--slow), opacity 500ms ease, background-color 900ms ease; }
.w__path button:hover::after { opacity: 0.8; transform: scaleX(0.7); }
.w__path button[aria-current]::after { opacity: 1; transform: none; }

.w__pause { position: absolute; right: 14px; bottom: 14px; width: 44px; height: 44px; display: grid; place-items: center; border-radius: 50%; border: 1px solid var(--fg); background: #17181b; color: #f2ecdd; cursor: pointer; }
.w__pause:not(:focus-visible) { opacity: 0; pointer-events: none; }
.w__pause :deep(.ps-icon) { width: 15px; height: 15px; }
.w :is(button, a):focus-visible { outline: 2px solid var(--fg); outline-offset: 3px; border-radius: 12px; }

/* ── Without 3D ── */
.w.is-list { overflow-y: auto; touch-action: auto; }
.w__list { max-width: 1080px; margin: 0 auto; padding: 12vh 24px 60px; display: grid; gap: 40px; }
.w__list ul { list-style: none; margin: 0; padding: 0; display: grid; grid-template-columns: repeat(auto-fill, minmax(230px, 1fr)); gap: 28px; }
.w__list li a { display: grid; gap: 12px; color: inherit; text-decoration: none; font: 400 21px/1.15 var(--font-display); }
.w__list img { width: 100%; height: auto; border-radius: 10px; }
.w__list p a { color: var(--fg); }

@media (orientation: portrait), (max-width: 760px) {
  .w__say, .w__say.is-right { left: 24px; right: 24px; top: auto; bottom: max(76px, calc(62px + env(safe-area-inset-bottom, 0px))); width: auto; transform: none; gap: 14px; }
  .w__title { font-size: clamp(36px, 10.4vw, 64px); }
  .w__mist { display: block; }
  .w__film, .w__film.is-left { left: 6vw; width: 88vw; top: calc(53svh + 24.75vw + 20px); gap: 16px; }
  .w__film .w__title { font-size: clamp(28px, 7.6vw, 48px); }
  .w__dek { font-size: 15.5px; line-height: 1.5; }
}
@media (orientation: landscape) and (max-height: 480px) {
  .w__title { font-size: 34px; }
  .w__film .w__title { font-size: 20px; }
  .w__film { top: calc(45svh + 12.375vw + 8px); }
  .w__lead { font-size: 36px; }
  .w__intro { bottom: 54px; gap: 4px; }
  .w__say { gap: 10px; width: 32vw; top: 46%; }
  .w__dek { font-size: 13.5px; line-height: 1.45; }
}
@media (prefers-reduced-motion: reduce) {
  .w__word i, .w__late { animation: w-fade 300ms ease both; }
  .w__ring::before, .w__path button::after { transition: none; }
}
@keyframes w-fade { from { opacity: 0; } }
</style>
