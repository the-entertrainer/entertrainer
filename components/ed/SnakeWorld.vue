<script setup lang="ts">
/**
 * The whole site is the serpent. It is so large that you only ever see a part
 * of it: you are in the hollow of its coils, and you travel along its body.
 * Eight films hang beside it, each mirrored in the scales around it, and the
 * journey ends at its eye, where Naveen's portrait looks back at you.
 * Scroll, swipe, use the arrow keys, or pick a scale at the foot of the page.
 *
 * Motion rules: every move starts and ends at rest, the horizon never tilts,
 * and on a long jump the body passes in front of you instead of racing.
 */
import type * as THREE_NS from 'three'
import { ELEVATE_VIDEOS } from '~/content/elevate-videos'
import { useContentStore } from '~/stores/content'
import { EYE_RADIUS, FIRST, GIRTH, LEG, createColossus, createPath, createScreen, smooth, touchBody } from '~/utils/colossus'

const props = withDefaults(defineProps<{
  /** Film to arrive at, when a film page is open. */
  slug?: string
  /** A page is open on top: hide the words and stop taking input. */
  veiled?: boolean
  /** Light the scales even while veiled, for the 404. */
  lit?: boolean
}>(), { slug: undefined, veiled: false, lit: false })
const emit = defineEmits<{ ready: [] }>()

const LAST = ELEVATE_VIDEOS.length + 1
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
const atEye = computed(() => at.value === LAST)
const placeName = (i: number) => (i === 0 ? 'Start' : i === LAST ? 'Naveen Jose' : ELEVATE_VIDEOS[i - 1]!.title)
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
  const camera = new THREE.PerspectiveCamera(46, 1, 0.3, 400)
  const V = (x: number, y: number, z: number) => new THREE.Vector3(x, y, z)
  // Nothing hovers on a touch screen, and phones get lighter scales.
  const touch = window.matchMedia('(hover: none)').matches

  /* ── The body, its eye, and the films beside it ──────────── */
  /** How high around the body you float at each stop, 0 is level with it. */
  const RISE = [0.3, 0.12, -0.28, 0.38, -0.1, 0.3, -0.3, 0.2, 0.34, 0.08]
  const EYE_S = FIRST + LEG * LAST
  const path = createPath(THREE, EYE_S + 240)
  const outAt = (s: number, rise: number, out: THREE_NS.Vector3) => {
    const along = path.tangent(s, V(0, 0, 0))
    path.inward(s, out)
    const over = along.cross(out).multiplyScalar(-1)
    if (over.y < 0) over.negate()
    return out.multiplyScalar(Math.cos(rise)).addScaledVector(over, Math.sin(rise))
  }
  const eyeOut = outAt(EYE_S, RISE[LAST]!, V(0, 0, 0))
  const back = path.back(EYE_S, V(0, 0, 0))
  const eyeTurn = Math.atan2(eyeOut.dot(path.tangent(EYE_S, V(0, 0, 0)).cross(back)), eyeOut.dot(back))
  const serpent = createColossus(THREE, scene, path, EYE_S, eyeTurn, touch)
  const skin = serpent.uniforms

  const W = 8
  const H = W * 9 / 16
  /** Films hang to the right and left in turn, and the words take the other side. */
  const sideOf = (i: number) => (i % 2 ? 1 : -1)
  const loader = new THREE.TextureLoader()
  const screens = ELEVATE_VIDEOS.map((v) => {
    const still = loader.load(v.poster, (tex) => { if (!dead) renderer.initTexture(tex) })
    // Colour is decoded in the shader, the same way for stills and film.
    still.colorSpace = THREE.NoColorSpace
    still.anisotropy = 4
    const screen = createScreen(THREE, W, H, still)
    scene.add(screen.mesh)
    return { ...screen, hang: V(0, 0, 0) }
  })
  const face = loader.load('/brand/naveen-jose.webp', (tex) => { if (!dead) renderer.initTexture(tex) })
  face.colorSpace = THREE.NoColorSpace
  serpent.eye.uniforms.uFace.value = face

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
  /** Distance to the skin, the shift of the picture, and where it falls dark. */
  interface Shot { away: number; right: number; up: number; shade: THREE_NS.Vector4 }
  const shots: Shot[] = []
  let ratio = 1
  let tall = false
  let wideK = 1
  let highK = 1
  function frameShots() {
    const w = el.clientWidth
    const h = el.clientHeight
    if (!w || !h) return
    tall = w < h
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2) * ratio)
    renderer.setSize(w, h, false)
    renderer.getDrawingBufferSize(skin.uView.value)
    camera.aspect = w / h
    camera.fov = tall ? 60 : 50
    camera.updateProjectionMatrix()
    highK = Math.tan((camera.fov * Math.PI) / 360) * 2
    wideK = highK * camera.aspect
    for (let i = 0; i <= LAST; i++) {
      if (i === 0) {
        shots[0] = { away: tall ? 12 : 10.5, right: 0, up: tall ? -1.5 : -2.2, shade: new THREE.Vector4(0, -1, -0.12, 0.62) }
        continue
      }
      const s = sideOf(i)
      if (i === LAST) {
        const eye = EYE_RADIUS * 2.6
        const d = Math.max(eye / (wideK * (tall ? 0.98 : 0.5)), eye / (highK * (tall ? 0.52 : 0.94)))
        shots[i] = { away: d - 2, right: tall ? 0 : -d * wideK * 0.2, up: tall ? -d * highK * 0.19 : 0, shade: tall ? new THREE.Vector4(0, -1, -0.05, 0.42) : new THREE.Vector4(-1, 0, -0.12, 0.42) }
        continue
      }
      const near = W / (wideK * (tall ? 0.88 : 0.47))
      const away = near + (tall ? 5.5 : 5) + (i % 3) * 0.9
      shots[i] = { away, right: 0, up: 0, shade: tall ? new THREE.Vector4(0, -1, 0.0, 0.5) : new THREE.Vector4(-s, 0, -0.3, 0.4) }
      // Where it hangs, seen from the camera at rest.
      screens[i - 1]!.hang.set(tall ? 0 : s * near * wideK * 0.2, tall ? near * highK * 0.17 : near * highK * 0.03, -near)
    }
  }
  frameShots()
  const ro = new ResizeObserver(frameShots)
  ro.observe(el)

  /** Put the camera beside the body. `ahead` turns it to look along the skin. */
  const spot = V(0, 0, 0)
  const outward = V(0, 0, 0)
  const lookM = new THREE.Matrix4()
  const turnBy = new THREE.Quaternion()
  const lean = new THREE.Euler(0, 0, 0, 'YXZ')
  const UP = V(0, 1, 0)
  function stand(into: THREE_NS.Object3D, s: number, rise: number, away: number, right: number, up: number, ahead: number, tip: number) {
    path.at(s, spot)
    outAt(s, rise, outward)
    lookM.lookAt(outward, V(0, 0, 0), UP)
    into.quaternion.setFromRotationMatrix(lookM)
    into.position.set(right, up, 0).applyQuaternion(into.quaternion).add(spot).addScaledVector(outward, GIRTH + away)
    into.quaternion.multiply(turnBy.setFromEuler(lean.set(tip, -ahead, 0)))
  }

  /* ── One calm clock ──────────────────────────────────────── */
  const PACE = 2.3
  let lead = goal
  let leadV = 0
  let pos = goal
  let posV = 0
  let pull = 0
  let pullTo = 0
  let px = 0
  let py = 0
  let wantX = 0
  let wantY = 0
  let t = 0
  let slide = 0
  let glide = 0
  let heading = 1
  let wake = reduced.value ? 1 : 0
  /** 0 hanging beside the body, 1 filling the film page's own player. */
  let open = props.slug ? 1 : 0
  let openV = 0
  let openFor = 0
  let see = 0
  let before = performance.now()
  let raf = 0
  let slow = 0
  let frames = 0
  let hand = 0
  let ringAge = 9
  const touchAt = V(0, 0, 0)
  const touchTo = V(0, 0, 0)
  const pointer = new THREE.Vector2()
  let pointed = false
  const ray = new THREE.Raycaster()
  const rest = new THREE.Object3D()
  const filmAt = V(0, 0, 0)
  const filmTo = V(0, 0, 0)
  /** The player's place on screen, in the camera's own space. */
  const into = V(0, 0, -8)
  const last = { shade: new THREE.Vector4() }

  // Neighbours are flown to. For anything further the body passes in front.
  let cutting: ReturnType<typeof setTimeout> | undefined
  let passing = 0
  let passed = false
  jump = (to) => {
    const near = Math.abs(to - pos) < 1.4
    goal = to
    settled.value = false
    if (reduced.value) {
      dissolve.value = true
      clearTimeout(cutting)
      cutting = setTimeout(() => { pos = lead = goal; posV = leadV = 0; dissolve.value = false }, 320)
      return
    }
    if (near && !passing) return
    if (!passing) { passing = 0.0001; passed = false }
  }

  function frame(now: number) {
    raf = requestAnimationFrame(frame)
    const raw = now - before
    before = now
    const dt = Math.min(0.05, raw / 1000)
    // A film page is open and everything has come to rest: save the battery.
    if (props.veiled && props.slug && frames > 30 && openFor > 1.6 && Math.abs(goal - pos) < 0.002) { stopFilm(); return }
    // Slow device: trade a little sharpness for smoothness, never the reverse.
    if (++frames > 40 && raw < 200) {
      slow = slow * 0.95 + raw * 0.05
      if (slow > 25 && ratio > 0.5) { ratio *= 0.82; slow = 14; frames = 0; frameShots() }
    }
    const live = !reduced.value && !paused.value
    if (live) t += dt
    if (reduced.value) {
      if (!dissolve.value) pos = lead = goal
    } else if (passing && !passed) {
      // Lean into the jump while the scales close.
      passing = Math.min(1, passing + dt / 0.72)
      if (passing >= 1) {
        passed = true
        pos = lead = goal + (goal === 0 ? 0.3 : -0.3)
        posV = leadV = 0
      }
    } else {
      if (passing) { passing += dt / 0.85; if (passing >= 2) passing = 0 }
      // Two critically damped springs in a row: it leaves softly and lands softly.
      for (let n = 0; n < 4; n++) {
        const h = dt / 4
        leadV += (PACE * PACE * (goal + pull - lead) - 2 * PACE * leadV) * h
        lead += leadV * h
        posV += (PACE * PACE * (lead - pos) - 2 * PACE * posV) * h
        pos += posV * h
      }
    }
    serpent.pass(passing)
    pull += (pullTo - pull) * Math.min(1, dt * 7)
    px += (wantX - px) * Math.min(1, dt * 1.8)
    py += (wantY - py) * Math.min(1, dt * 1.8)

    const p = Math.min(LAST, Math.max(0, pos))
    const i = Math.min(LAST - 1, Math.floor(p))
    const f = p - i
    const a = shots[i]!
    const b = shots[i + 1]!
    const mix = (x: number, y: number) => x + (y - x) * f
    const here = Math.round(p)
    const calm = Math.abs(goal - pos) < 0.07 && !dissolve.value && !(passing && passing < 1.45)

    // Between stops you sweep in close and look along the skin as it runs by.
    const sweep = reduced.value ? 0 : smooth(0.05, 0.5, f) * smooth(0.95, 0.5, f)
    heading += (Math.sign(goal - pos || heading) - heading) * Math.min(1, dt * 1.6)
    const s = FIRST + LEG * p
    const amp = live ? 1 : 0
    // The serpent is always on its way somewhere, except when it looks at you.
    glide += ((live ? 0.55 + Math.min(3, Math.abs(posV) * 3) : 0) - glide) * Math.min(1, dt * 1.4)
    slide += glide * dt * (1 - smooth(LAST - 0.95, LAST - 0.6, p))
    serpent.show(s, slide)

    if (!props.veiled || props.slug || props.lit) wake += (1 - wake) * Math.min(1, dt * 0.9)
    const page = !!(props.slug && props.veiled)
    openFor = page ? openFor + dt : 0
    if (reduced.value) open = page ? 1 : 0
    else {
      openV += (30 * ((page ? 1 : 0) - open) - 2 * Math.sqrt(30) * openV) * dt
      open += openV * dt
    }

    const away = mix(a.away, b.away) * (1 - 0.42 * sweep) - open * 1.4
    const rise = mix(RISE[i]!, RISE[i + 1]!)
    stand(camera, s, rise, away,
      mix(a.right, b.right) * (1 - sweep) + px * (tall ? 0.15 : 0.55) + Math.sin(t * 0.15) * 0.25 * amp,
      mix(a.up, b.up) * (1 - sweep) + py * 0.35 + Math.sin(t * 0.19) * 0.18 * amp,
      sweep * 0.72 * heading + px * (tall ? 0.01 : 0.035), sweep * 0.06 - py * 0.02)
    camera.updateMatrixWorld()

    skin.uTime.value = t
    skin.uWake.value = wake * wake
    skin.uLean.value.set(px, py)
    const looking = camera.getWorldDirection(V(0, 0, 0))
    skin.uTurn.value = Math.atan2(-looking.x, -looking.z)
    skin.uPulse.value = sweep * 0.8
    skin.uDim.value = 1 - 0.93 * Math.min(1, Math.max(0, open))
    last.shade.lerpVectors(a.shade, b.shade, smooth(0.25, 0.75, f))
    // The dark side only gathers once there are words to read on it.
    skin.uShade.value.set(last.shade.x, last.shade.y, last.shade.z + sweep * 1.1, last.shade.w + sweep * 1.3)

    // Your hand on the scales.
    if (pointed && live && !props.veiled) {
      ray.setFromCamera(pointer, camera)
      pointed = touchBody(path, s, ray.ray.origin, ray.ray.direction, touchTo)
      if (hand < 0.02) touchAt.copy(touchTo)
    }
    touchAt.lerp(touchTo, Math.min(1, dt * 6))
    hand += ((pointed && live && !props.veiled && !pointing.value ? 1 : 0) - hand) * Math.min(1, dt * 3.2)
    skin.uTouch.value.copy(touchAt)
    skin.uTouchOn.value = hand
    ringAge += dt
    skin.uRing.value = ringAge * 13
    skin.uRingOn.value = live ? smooth(0, 0.1, ringAge) * Math.exp(-ringAge * 1.5) : 0

    // The eye finds you, and its pupil opens on the portrait.
    see += ((p > LAST - 0.12 && calm ? 1 : 0) - see) * (reduced.value ? 1 : Math.min(1, dt * (p > LAST - 0.12 ? 1.5 : 3)))
    const eye = serpent.eye.uniforms
    eye.uPupil.value = 1.15 + 2.25 * smooth(0, 1, see) + 0.05 * Math.sin(t * 0.8) * amp
    eye.uSee.value = smooth(0.12, 0.8, see)
    eye.uGaze.value.set(px, py)

    let shown = 0
    screens.forEach((film_, n) => {
      const off = p - (n + 1)
      let show = 1 - smooth(0.1, 0.42, Math.abs(off))
      // Once the page's own player covers it, this one steps back.
      if (n + 1 === goal && openFor > 1.2) show = 0
      film_.mesh.visible = show > 0.002
      film_.uniforms.uShow.value = show
      const on = playing?.i === n + 1 && playing.live
      film_.uniforms.uMix.value += ((on ? 1 : 0) - film_.uniforms.uMix.value) * Math.min(1, dt * 4)
      if (!film_.mesh.visible) return
      const shot = shots[n + 1]!
      stand(rest, FIRST + LEG * (n + 1), RISE[n + 1]!, shot.away, shot.right, shot.up, 0, 0)
      filmAt.copy(film_.hang)
      filmAt.y += Math.sin(t * 0.5 + n) * 0.07 * amp
      filmAt.applyQuaternion(rest.quaternion).add(rest.position)
      film_.mesh.quaternion.copy(rest.quaternion)
      // It turns to you a little as you arrive.
      film_.mesh.rotateY((tall ? 0 : -sideOf(n + 1) * 0.1) - off * 0.9)
      const box = open > 0.001 && n + 1 === goal ? document.querySelector('.evp__stage')?.getBoundingClientRect() : null
      if (box?.width) {
        const d = (W * innerWidth) / (box.width * wideK)
        filmTo.set(((box.left + box.width / 2) / innerWidth - 0.5) * wideK * d, (0.5 - (box.top + box.height / 2) / innerHeight) * highK * d, -d)
        into.copy(filmTo)
      }
      if (open > 0.001 && n + 1 === goal) {
        // Flown in the camera's own space, so it lands exactly on the player.
        filmAt.sub(camera.position).applyQuaternion(turnBy.copy(camera.quaternion).invert()).lerp(into, open)
        filmAt.applyQuaternion(camera.quaternion).add(camera.position)
        film_.mesh.quaternion.slerp(camera.quaternion, open)
      }
      film_.mesh.position.copy(filmAt)
      if (show > shown) {
        shown = show
        skin.uStill.value = film_.uniforms.uStill.value
        skin.uFilm.value = film_.uniforms.uFilm.value
        skin.uMix.value = film_.uniforms.uMix.value
        skin.uFilmAt.value.copy(filmAt)
        skin.uFilmRight.value.set(1, 0, 0).applyQuaternion(film_.mesh.quaternion)
        skin.uFilmUp.value.set(0, 1, 0).applyQuaternion(film_.mesh.quaternion)
        skin.uFilmHalf.value.set(W / 2, H / 2)
      }
    })
    skin.uShow.value = shown

    if (calm) {
      if (at.value !== goal) at.value = goal
      if (paused.value || (props.veiled && !props.slug)) { if (playing) stopFilm() } else if (!props.veiled) playFilm(goal)
    } else if (playing && Math.abs(playing.i - p) > 0.42) stopFilm()
    // The words belong to the place you are in, or the one you are reaching.
    if (!calm && !passing && !dissolve.value && here === goal && at.value !== here) at.value = here
    // On the way back from a film page, the words wait until it has left their place.
    const still = calm && (page || open < 0.06)
    if (settled.value !== still) settled.value = still
    renderer.render(scene, camera)
  }

  // Compile and draw everything once behind the curtain, so nothing hitches later.
  screens.forEach((f) => { f.mesh.visible = true })
  serpent.pass(0.5)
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
  const under = (e: PointerEvent) => {
    const box = el.getBoundingClientRect()
    ray.setFromCamera(new THREE.Vector2(((e.clientX - box.left) / box.width) * 2 - 1, 1 - ((e.clientY - box.top) / box.height) * 2), camera)
    const here = screens[at.value - 1]
    return !!here && settled.value && at.value < LAST && ray.intersectObject(here.mesh, false).length > 0
  }
  const onDown = (e: PointerEvent) => {
    if (props.veiled || (e.target as HTMLElement).closest('button, a')) return
    down = { x: e.clientX, y: e.clientY, id: e.pointerId }
    pointer.set((e.clientX / innerWidth) * 2 - 1, 1 - (e.clientY / innerHeight) * 2)
    pointed = true
  }
  const onMove = (e: PointerEvent) => {
    if (props.veiled) return
    pointer.set((e.clientX / innerWidth) * 2 - 1, 1 - (e.clientY / innerHeight) * 2)
    if (e.pointerType === 'mouse') {
      pointed = true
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
    if (e.pointerType !== 'mouse') pointed = false
    if (e.type === 'pointercancel') return
    if (Math.abs(by) > 34) go(goal + Math.sign(by))
    else if (Math.abs(by) < 8) {
      if (under(e)) watchFilm()
      else {
        // A tap sends a ring through the scales.
        ray.setFromCamera(pointer, camera)
        if (touchBody(path, FIRST + LEG * pos, ray.ray.origin, ray.ray.direction, skin.uRingAt.value)) ringAge = 0
        if (at.value === 0) go(1)
      }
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
    face.dispose()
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

      <Transition name="say">
        <section v-if="settled && !veiled && at === 0" key="intro" class="w__intro">
          <h2 class="w__lead" aria-label="I make ideas stick.">
            <span v-for="(word, n) in words('I make ideas stick.')" :key="n" class="w__word" aria-hidden="true"><i :style="{ '--n': n }">{{ word }}</i></span>
          </h2>
          <button type="button" class="w__go w__late" @click="go(1)">
            <span>Follow the serpent</span>
            <EdSignalIcon name="chevron-down" />
          </button>
        </section>
        <section v-else-if="settled && !veiled && film" :key="film.slug" class="w__say" :class="{ 'is-right': at % 2 === 0 }">
          <h2 class="w__title" :aria-label="film.title">
            <span v-for="(word, n) in words(film.title)" :key="n" class="w__word" aria-hidden="true"><i :style="{ '--n': n }">{{ word }}</i></span>
          </h2>
          <p class="w__dek w__late">{{ film.dek }}</p>
          <button type="button" class="w__play w__late" :aria-label="`Watch ${film.title}, ${film.tracks.en.duration}`" @click="watchFilm">
            <span class="w__ring"><EdSignalIcon name="play" /></span>
            <span>Watch<small>{{ film.tracks.en.duration }}</small></span>
          </button>
        </section>
        <section v-else-if="settled && !veiled && atEye" key="me" class="w__say">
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

      <nav v-show="ready && !veiled" class="w__path" aria-label="Places along the serpent">
        <button type="button" class="w__step" aria-label="Back" :disabled="at === 0" @click="go(at - 1)"><EdSignalIcon name="chevron-down" /></button>
        <button
          v-for="n in LAST + 1" :key="n" type="button" class="w__scale"
          :aria-label="placeName(n - 1)" :aria-current="at === n - 1 ? 'step' : undefined" @click="go(n - 1)"
        ><span aria-hidden="true">{{ placeName(n - 1) }}</span></button>
        <button type="button" class="w__step is-next" aria-label="Next" :disabled="at === LAST" @click="go(at + 1)"><EdSignalIcon name="chevron-down" /></button>
      </nav>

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
  --fg: #f0eadb;
  --fg-soft: #c6cbcc;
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

/* ── Words ── */
.w__intro, .w__say { position: absolute; pointer-events: none; }
.w__intro { inset: auto 0 max(9vh, 84px); display: grid; justify-items: center; gap: clamp(12px, 2.4vh, 22px); padding: 0 20px; text-align: center; }
.w__say { left: 5.5vw; top: 50%; transform: translateY(-50%); width: min(33vw, 560px); display: grid; gap: clamp(16px, 2.6vh, 26px); justify-items: start; }
.w__say.is-right { left: auto; right: 5.5vw; }
.w__lead, .w__title {
  margin: 0;
  font-family: var(--font-display);
  font-weight: 400;
  font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0;
  letter-spacing: -0.032em;
  text-wrap: balance;
}
.w__lead { font-size: clamp(44px, 7.2vw, 124px); line-height: 0.95; }
.w__title { font-size: clamp(38px, 5vw, 88px); line-height: 0.96; }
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
.w__play { gap: 14px; min-height: 56px; font-variant-numeric: tabular-nums; padding: 0; text-align: left; }
.w__play small { margin-left: 10px; font: inherit; color: var(--fg-soft); }
.w__ring {
  position: relative;
  display: grid;
  place-items: center;
  width: 56px;
  height: 56px;
  border-radius: 50%;
  border: 1px solid color-mix(in srgb, var(--fg) 55%, transparent);
  overflow: hidden;
  transition: color 500ms var(--slow);
}
.w__ring::before { content: ''; position: absolute; inset: -1px; border-radius: 50%; background: var(--fg); transform: scale(0); transition: transform 600ms var(--slow); }
.w__ring :deep(.ps-icon) { position: relative; width: 19px; height: 19px; }
@media (hover: hover) {
  .w__play:hover .w__ring { color: #0a0f14; }
  .w__play:hover .w__ring::before { transform: scale(1.02); }
  .w__go:hover :deep(.ps-icon) { transform: translateY(5px); }
}
.w.is-pointing .w__ring { color: #0a0f14; }
.w.is-pointing .w__ring::before { transform: scale(1.02); }

/* The journey as a row of scales. Point at one to read where it leads. */
.w__path { position: absolute; left: 50%; bottom: max(12px, env(safe-area-inset-bottom, 0px)); transform: translateX(-50%); display: flex; align-items: center; }
.w__path button { position: relative; height: 48px; padding: 0; display: grid; place-items: center; border: 0; background: none; color: var(--fg); cursor: pointer; }
.w__scale { width: 32px; }
.w__scale::after { content: ''; width: 20px; height: 11px; background: currentColor; clip-path: path('M0 5.5C5 .6 15 .6 20 5.5 15 10.4 5 10.4 0 5.5Z'); opacity: 0.36; transform: scale(0.62); transition: transform 700ms var(--slow), opacity 400ms ease; }
.w__scale:hover::after { opacity: 0.9; transform: scale(0.95); }
.w__scale[aria-current]::after { opacity: 1; transform: scale(1.18); }
.w__scale span { position: absolute; bottom: 44px; left: 50%; white-space: nowrap; font: 500 14px/1 var(--font-ui); padding: 8px 11px; border-radius: 8px; background: #0a0f14; opacity: 0; transform: translate(-50%, 6px); transition: opacity 260ms ease, transform 500ms var(--slow); pointer-events: none; }
.w__scale:not([aria-current]):is(:hover, :focus-visible) span { opacity: 1; transform: translate(-50%, 0); }
.w__step { width: 48px; transition: opacity 400ms ease; }
.w__step :deep(.ps-icon) { width: 20px; height: 20px; transform: rotate(90deg); transition: transform 500ms var(--slow); }
.w__step.is-next :deep(.ps-icon) { transform: rotate(-90deg); }
.w__step:disabled { opacity: 0.25; cursor: default; }
@media (hover: hover) {
  .w__step:not(:disabled):hover :deep(.ps-icon) { transform: translateX(-4px) rotate(90deg); }
  .w__step.is-next:not(:disabled):hover :deep(.ps-icon) { transform: translateX(4px) rotate(-90deg); }
}
@media (hover: none) { .w__scale span { display: none; } }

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
  .w__say, .w__say.is-right { left: 24px; right: 24px; top: auto; bottom: max(80px, calc(68px + env(safe-area-inset-bottom, 0px))); width: auto; transform: none; gap: 14px; }
  .w__title { font-size: clamp(36px, 10.4vw, 64px); }
  .w__dek { font-size: 15.5px; line-height: 1.5; }
  .w__lead { font-size: clamp(48px, 14vw, 96px); }
  .w__scale { width: 26px; }
  .w__step { width: 44px; }
}
@media (orientation: landscape) and (max-height: 480px) {
  .w__title { font-size: 34px; }
  .w__lead { font-size: 36px; }
  .w__intro { bottom: 54px; gap: 4px; }
  .w__say { gap: 10px; width: 32vw; top: 46%; }
  .w__dek { font-size: 13.5px; line-height: 1.45; }
}
@media (prefers-reduced-motion: reduce) {
  .w__word i, .w__late { animation: w-fade 300ms ease both; }
  .w__ring::before, .w__scale::after, .w__scale span { transition: none; }
}
@keyframes w-fade { from { opacity: 0; } }
</style>
