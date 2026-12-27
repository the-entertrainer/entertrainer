<script setup lang="ts">
/**
 * Sculpted, weight-painted 3D monochrome pit viper centerpiece (`viper-e.glb`)
 * rendered in real time with Three.js under dark, shining silhouette studio light.
 *
 * - Exact `e` silhouette matching `utils/brandMark.ts`, built in Blender 4.0.2
 *   as a single seamless continuous mesh with organic overlapping keeled scales,
 *   vertical-slit glossy eyes, physical eyelids, forked tongue, and a 35-bone rig.
 * - Custom procedural monochrome strip-softbox studio environment (`PMREMGenerator`)
 *   gives automotive/Leica silhouette reflections with zero external HDR downloads.
 * - Drives live bone animation: respiration, traveling serpentine wave, tail sway,
 *   pointer & hovered-panel gaze tracking, physical eyelid blink, and rare/click
 *   forked tongue flick.
 * - Writes SVG contour quote updates directly to DOM refs in RAF (no Vue churn).
 * - Respects OS `prefers-reduced-motion`, Settings -> Motion (`off` / `calm`),
 *   light/dark theme toggles, and falls back gracefully if WebGL is unavailable.
 */
import type * as THREE_NS from 'three'

export interface OrbitTelemetry {
  focusX: number
  focusY: number
  hasFocus: boolean
  velAngle: number
  pulse: number
}

const props = withDefaults(defineProps<{
  theme?: 'dark' | 'light'
  hoveredDek?: string | null
  orbitTelemetry?: OrbitTelemetry
}>(), {
  theme: 'dark',
  hoveredDek: null,
  orbitTelemetry: undefined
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

// Exact outer contour offset radially outward from utils/brandMark.ts
// inside a 1000x1000 SVG viewBox framing the centered 3D viper.
const CONTOUR_PATH =
  'M 490.6 809.1 Q 427.9 794.3 397.7 781.1 Q 367.5 767.9 340.6 748.5 ' +
  'Q 313.6 729.0 291.4 704.2 Q 269.1 679.4 252.7 650.3 Q 236.3 621.2 226.5 589.3 ' +
  'Q 216.7 557.4 213.9 524.0 Q 211.2 490.7 215.8 457.6 Q 220.4 424.5 231.9 393.3 ' +
  'Q 243.4 362.1 261.3 334.2 Q 279.2 306.4 302.6 283.1 Q 326.1 259.8 354.0 242.4 ' +
  'Q 381.8 224.9 412.5 214.0 Q 443.2 203.1 475.2 199.1 Q 507.2 195.2 539.0 198.4 ' +
  'Q 570.8 201.6 600.7 211.4 Q 630.6 221.3 657.2 237.4 Q 683.9 253.5 706.0 274.8 ' +
  'Q 728.1 296.0 744.5 321.1 Q 761.0 346.3 771.2 374.0 Q 781.4 401.6 785.0 430.3 ' +
  'Q 788.6 459.0 785.7 487.1 Q 782.7 515.2 773.5 541.1 Q 764.3 567.0 749.9 589.4 ' +
  'Q 735.5 611.8 716.1 629.8 Q 696.8 647.9 671.7 660.7 Q 646.6 673.5 618.5 679.1 ' +
  'Q 590.5 684.8 564.5 683.4 Q 538.5 682.0 516.5 675.8 Q 494.5 669.5 487.9 666.9 T 481.2 664.3'

const CYCLE_MS = 14000
const START_OFFSET_MIN = 8
const START_OFFSET_MAX = 46

const stageEl = ref<HTMLElement | null>(null)
const canvasEl = ref<HTMLCanvasElement | null>(null)
const quoteTextEl = ref<SVGTextElement | null>(null)
const quotePathEl = ref<SVGTextPathElement | null>(null)
const dekTextEl = ref<SVGTextElement | null>(null)
const glReady = ref(false)
const glFailed = ref(false)
const reduced = ref(false)
const calm = ref(false)
const displayQuote = ref(QUOTES[0]!)
const displayDek = computed(() => {
  const raw = props.hoveredDek?.trim()
  if (!raw) return ''
  return raw.length > 84 ? `${raw.slice(0, 81).trimEnd()}...` : raw
})

// Mutable animation state (never triggers Vue re-renders)
let targetPtrX = 0
let targetPtrY = 0
let ptrX = 0
let ptrY = 0
let flickStartSec = -99
let lastQuoteIdx = 0
let disposed = false
let raf = 0
let startTime = 0
let disposeScene: (() => void) | null = null
let motionObserver: MutationObserver | null = null
let osMedia: MediaQueryList | null = null
let applyThemeFn: ((mode: 'dark' | 'light') => void) | null = null

function triggerFlick() {
  if (reduced.value) return
  flickStartSec = (performance.now() - startTime) / 1000
}

defineExpose({ triggerFlick })

function readMotionPrefs() {
  let osRed = false
  try { osRed = window.matchMedia('(prefers-reduced-motion: reduce)').matches } catch { osRed = false }
  const html = document.documentElement
  reduced.value = osRed || html.getAttribute('data-reduce-motion') === 'on'
  calm.value = !reduced.value && html.getAttribute('data-motion') === 'calm'
}

function smoothFade(phase: number): number {
  if (phase < 0.04 || phase > 0.96) return 0
  if (phase < 0.22) {
    const t = (phase - 0.04) / 0.18
    return t * t * (3 - 2 * t)
  }
  if (phase > 0.74) {
    const t = (0.96 - phase) / 0.22
    return t * t * (3 - 2 * t)
  }
  return 1
}

function blinkEnvelope(sec: number): number {
  const period = calm.value ? 8.2 : 5.4
  const local = sec % period
  if (local >= 2.2 && local <= 2.42) {
    return Math.sin(((local - 2.2) / 0.22) * Math.PI)
  }
  if (!calm.value && Math.floor(sec / period) % 2 === 1 && local >= 2.55 && local <= 2.72) {
    return Math.sin(((local - 2.55) / 0.17) * Math.PI) * 0.88
  }
  return 0
}

function flickEnvelope(sec: number): number {
  // Manual click flick
  const dtManual = sec - flickStartSec
  if (dtManual >= 0 && dtManual <= 0.72) {
    const env = Math.sin((dtManual / 0.72) * Math.PI)
    const flutter = 0.68 + 0.32 * Math.sin(dtManual * 34)
    return env * flutter
  }
  // Rare ambient flick every ~13.5 seconds
  if (calm.value) return 0
  const period = 13.5
  const local = sec % period
  if (local >= 9.6 && local <= 10.22) {
    const dt = local - 9.6
    return Math.sin((dt / 0.62) * Math.PI) * (0.7 + 0.3 * Math.sin(dt * 36))
  }
  return 0
}

function onPointerMove(e: PointerEvent) {
  const w = Math.max(1, window.innerWidth)
  const h = Math.max(1, window.innerHeight)
  targetPtrX = Math.max(-1, Math.min(1, (e.clientX / w) * 2 - 1))
  targetPtrY = Math.max(-1, Math.min(1, (e.clientY / h) * 2 - 1))
}

function onDocLeave(e: MouseEvent) {
  if (!e.relatedTarget) {
    targetPtrX = 0
    targetPtrY = 0
  }
}

function onWinBlur() {
  targetPtrX = 0
  targetPtrY = 0
}

function updateContourQuote(elapsedMs: number) {
  const raw = elapsedMs / CYCLE_MS + 0.36
  const cycleIndex = Math.floor(raw)
  const phase = raw - cycleIndex
  const qIdx = cycleIndex % QUOTES.length
  if (qIdx !== lastQuoteIdx) {
    lastQuoteIdx = qIdx
    displayQuote.value = QUOTES[qIdx]!
  }
  const hasDek = Boolean(props.hoveredDek?.trim())
  const baseOp = smoothFade(phase) * (hasDek ? 0.0 : 0.88)
  if (quotePathEl.value) {
    quotePathEl.value.setAttribute('startOffset', `${(START_OFFSET_MIN + phase * (START_OFFSET_MAX - START_OFFSET_MIN)).toFixed(2)}%`)
  }
  if (quoteTextEl.value) {
    quoteTextEl.value.style.opacity = baseOp.toFixed(3)
  }
  if (dekTextEl.value) {
    dekTextEl.value.style.opacity = hasDek ? '0.94' : '0'
  }
}

async function initThree() {
  const canvas = canvasEl.value
  const stage = stageEl.value
  if (!canvas || !stage || disposed) return

  let THREE: typeof THREE_NS
  let GLTFLoaderCtor: typeof import('three/examples/jsm/loaders/GLTFLoader.js')['GLTFLoader']
  try {
    const [threeMod, loaderMod] = await Promise.all([
      import('three'),
      import('three/examples/jsm/loaders/GLTFLoader.js')
    ])
    THREE = threeMod
    GLTFLoaderCtor = loaderMod.GLTFLoader
  } catch {
    glFailed.value = true
    return
  }

  if (disposed) return

  let renderer: THREE_NS.WebGLRenderer
  try {
    renderer = new THREE.WebGLRenderer({
      canvas,
      alpha: true,
      antialias: true,
      powerPreference: 'high-performance'
    })
  } catch {
    glFailed.value = true
    return
  }

  const maxDpr = Math.min(window.devicePixelRatio || 1, 2)
  renderer.setPixelRatio(maxDpr)
  renderer.outputColorSpace = THREE.SRGBColorSpace
  renderer.toneMapping = THREE.ACESFilmicToneMapping
  renderer.toneMappingExposure = props.theme === 'light' ? 1.12 : 1.38
  renderer.shadowMap.enabled = true
  renderer.shadowMap.type = THREE.PCFSoftShadowMap

  const scene = new THREE.Scene()
  const camera = new THREE.PerspectiveCamera(31, 1, 0.1, 40)
  camera.position.set(0, 0.04, 5.55)
  camera.lookAt(0, 0, 0)

  // Procedural monochrome strip-softbox studio environment (automotive / Leica look)
  const pmrem = new THREE.PMREMGenerator(renderer)
  pmrem.compileEquirectangularShader()

  const envScene = new THREE.Scene()
  envScene.background = new THREE.Color(0x030305)

  const softboxDisposables: Array<THREE_NS.BufferGeometry | THREE_NS.Material> = []
  function addSoftbox(
    w: number,
    h: number,
    pos: [number, number, number],
    look: [number, number, number],
    hex: number,
    intensity: number
  ) {
    const geo = new THREE.PlaneGeometry(w, h)
    const mat = new THREE.MeshBasicMaterial({
      color: new THREE.Color(hex).multiplyScalar(intensity),
      side: THREE.DoubleSide
    })
    const m = new THREE.Mesh(geo, mat)
    m.position.set(pos[0], pos[1], pos[2])
    m.lookAt(look[0], look[1], look[2])
    envScene.add(m)
    softboxDisposables.push(geo, mat)
  }

  // Overhead hero strip softbox (carves broad luminous dorsal ridge)
  addSoftbox(14, 1.9, [-1.5, 6.5, 3.2], [0, 0, 0], 0xffffff, 3.6)
  // Razor-thin left silhouette rim strip
  addSoftbox(1.1, 11, [-6.8, 0.8, 1.2], [0, 0, 0], 0xffffff, 4.4)
  // Subtle cool right kicker strip
  addSoftbox(1.3, 10, [6.6, -1.2, 2.0], [0, 0, 0], 0xdfe4ee, 2.8)
  // Soft low front bounce card so shadows stay sculpted, never flat black
  addSoftbox(9, 2.4, [0, -5.8, 4.2], [0, 0, 0], 0xaeb3be, 1.25)
  // Crisp tiny catchlight square for the glossy viper eye
  addSoftbox(0.85, 0.85, [-1.8, 2.2, 5.2], [0, 0, 0], 0xffffff, 7.5)

  const envRT = pmrem.fromScene(envScene, 0.04)
  scene.environment = envRT.texture

  // 3-point monochrome studio light rig
  const hemi = new THREE.HemisphereLight(0xf2f4f8, 0x0b0b0e, 0.42)
  scene.add(hemi)

  const keyLight = new THREE.DirectionalLight(0xffffff, 2.85)
  keyLight.position.set(-2.6, 3.8, 4.8)
  keyLight.castShadow = true
  keyLight.shadow.mapSize.set(1024, 1024)
  keyLight.shadow.camera.near = 1.0
  keyLight.shadow.camera.far = 14.0
  keyLight.shadow.camera.left = -2.2
  keyLight.shadow.camera.right = 2.2
  keyLight.shadow.camera.top = 2.2
  keyLight.shadow.camera.bottom = -2.2
  keyLight.shadow.bias = -0.0005
  keyLight.shadow.normalBias = 0.02
  keyLight.shadow.radius = 4
  scene.add(keyLight)

  // Sweeping silhouette rim light (separates coils cleanly against void)
  const rimLight = new THREE.DirectionalLight(0xf6f8fc, 2.6)
  rimLight.position.set(3.2, -1.6, 1.1)
  scene.add(rimLight)

  // Moving subtle grazing specular light tracing the scales
  const sheenLight = new THREE.PointLight(0xffffff, 4.8, 9, 1.8)
  sheenLight.position.set(-1.5, 1.6, 2.1)
  scene.add(sheenLight)

  // Invisible shadow catcher right behind the lower coil so raised neck casts real shadow
  const shadowPlaneGeo = new THREE.PlaneGeometry(8, 8)
  const shadowPlaneMat = new THREE.ShadowMaterial({
    color: 0x000000,
    opacity: props.theme === 'light' ? 0.22 : 0.72,
    depthWrite: false
  })
  const shadowPlane = new THREE.Mesh(shadowPlaneGeo, shadowPlaneMat)
  shadowPlane.position.z = -0.14
  shadowPlane.receiveShadow = true
  scene.add(shadowPlane)

  // Wrapper pivoted +90deg around X so Blender's XY e-logo stands upright facing +Z camera!
  const heroGroup = new THREE.Group()
  scene.add(heroGroup)

  const orientGroup = new THREE.Group()
  orientGroup.rotation.x = Math.PI / 2
  heroGroup.add(orientGroup)

  interface BoneRest {
    bone: THREE_NS.Bone
    quat: THREE_NS.Quaternion
    pos: THREE_NS.Vector3
    scale: THREE_NS.Vector3
  }
  const spineRests: BoneRest[] = []
  let headRest: BoneRest | null = null
  let lidLRest: BoneRest | null = null
  let lidRRest: BoneRest | null = null
  let tongueRest: BoneRest | null = null
  const skinMats: THREE_NS.MeshStandardMaterial[] = []
  const eyeMats: THREE_NS.MeshStandardMaterial[] = []

  const applyTheme = (mode: 'dark' | 'light') => {
    const isLight = mode === 'light'
    renderer.toneMappingExposure = isLight ? 1.12 : 1.38
    hemi.intensity = isLight ? 0.56 : 0.38
    keyLight.intensity = isLight ? 2.45 : 2.95
    rimLight.intensity = isLight ? 2.1 : 2.75
    shadowPlaneMat.opacity = isLight ? 0.24 : 0.72
    envScene.background = new THREE.Color(isLight ? 0x16161b : 0x030305)
    for (const m of skinMats) {
      if (isLight) {
        m.color.setHex(0x888a90)
        m.roughness = 0.62
        m.metalness = 0.14
        m.envMapIntensity = 1.15
      } else {
        m.color.setHex(0xcbd0d8)
        m.roughness = 0.56
        m.metalness = 0.18
        m.envMapIntensity = 1.55
      }
      m.needsUpdate = true
    }
    for (const m of eyeMats) {
      m.envMapIntensity = isLight ? 2.0 : 2.6
      m.needsUpdate = true
    }
  }
  applyThemeFn = applyTheme

  const loader = new GLTFLoaderCtor()
  let loadedScene: THREE_NS.Object3D | null = null
  const tmpEuler = new THREE.Euler(0, 0, 0, 'XYZ')
  const tmpQuat = new THREE.Quaternion()

  const resize = () => {
    if (!stage) return
    const r = stage.getBoundingClientRect()
    const size = Math.max(180, Math.round(Math.min(r.width, r.height)))
    renderer.setSize(size, size, false)
    camera.aspect = 1
    camera.updateProjectionMatrix()
  }
  resize()

  let ro: ResizeObserver | null = null
  if (typeof ResizeObserver !== 'undefined') {
    ro = new ResizeObserver(resize)
    ro.observe(stage)
  }
  window.addEventListener('resize', resize)

  let modelReady = false

  loader.load(
    '/brand/viper-e.glb',
    (gltf) => {
      if (disposed) return
      loadedScene = gltf.scene

      loadedScene.traverse((obj) => {
        const mesh = obj as THREE_NS.Mesh
        if (mesh.isMesh) {
          mesh.castShadow = true
          mesh.receiveShadow = true
          mesh.frustumCulled = false
          const mats = Array.isArray(mesh.material) ? mesh.material : [mesh.material]
          for (const rawMat of mats) {
            const mat = rawMat as THREE_NS.MeshStandardMaterial
            if (mat?.name?.includes('Eye') || mesh.name.includes('Eye')) {
              mat.roughness = 0.04
              mat.metalness = 0.05
              mat.envMapIntensity = 2.6
              if ('clearcoat' in mat) {
                const pm = mat as THREE_NS.MeshPhysicalMaterial
                pm.clearcoat = 1.0
                pm.clearcoatRoughness = 0.02
              }
              eyeMats.push(mat)
            } else if (mat?.name?.includes('Skin') || mesh.name.includes('Body') || mesh.name.includes('Lid')) {
              if ('clearcoat' in mat) {
                const pm = mat as THREE_NS.MeshPhysicalMaterial
                pm.clearcoat = 0.28
                pm.clearcoatRoughness = 0.32
              }
              if (mat.normalScale) {
                mat.normalScale.set(1.22, 1.22)
              }
              skinMats.push(mat)
            }
          }
        }

        const bone = obj as THREE_NS.Bone
        if (bone.isBone) {
          const rest: BoneRest = {
            bone,
            quat: bone.quaternion.clone(),
            pos: bone.position.clone(),
            scale: bone.scale.clone()
          }
          if (bone.name.startsWith('spine_')) {
            spineRests.push(rest)
          } else if (bone.name === 'head') {
            headRest = rest
          } else if (bone.name === 'lid_L') {
            lidLRest = rest
          } else if (bone.name === 'lid_R') {
            lidRRest = rest
          } else if (bone.name === 'tongue') {
            tongueRest = rest
          }
        }
      })

      spineRests.sort((a, b) => a.bone.name.localeCompare(b.bone.name))
      orientGroup.add(loadedScene)

      // Center & normalize scale to sit cleanly inside the SVG outer contour ring
      orientGroup.updateMatrixWorld(true)
      const box = new THREE.Box3().setFromObject(orientGroup)
      const center = box.getCenter(new THREE.Vector3())
      const size = box.getSize(new THREE.Vector3())
      const maxDim = Math.max(size.x, size.y, 0.001)
      const targetSpan = 2.02
      const fitScale = targetSpan / maxDim
      orientGroup.scale.setScalar(fitScale)
      orientGroup.position.set(
        -center.x * fitScale - 0.04,
        -center.y * fitScale + 0.02,
        -center.z * fitScale
      )

      applyTheme(props.theme)
      modelReady = true
      glReady.value = true

      // Render one crisp initial frame immediately (handles reduced-motion static display)
      renderer.render(scene, camera)
    },
    undefined,
    () => {
      if (!disposed) glFailed.value = true
    }
  )

  const renderLoop = (now: number) => {
    if (disposed) return
    const elapsedMs = now - startTime
    const sec = elapsedMs / 1000

    updateContourQuote(elapsedMs)

    if (!reduced.value && modelReady) {
      const amp = calm.value ? 0.36 : 1.0
      const tel = props.orbitTelemetry

      // Gaze target: hovered 3D panel wins over free pointer
      const wantX = tel?.hasFocus ? tel.focusX : targetPtrX
      const wantY = tel?.hasFocus ? tel.focusY : targetPtrY
      ptrX += (wantX - ptrX) * 0.055
      ptrY += (wantY - ptrY) * 0.055

      // 1. Asymmetric calm living respiration
      const bp = (sec * (calm.value ? 0.11 : 0.175)) % 1
      const breath = Math.sin(bp * Math.PI * 2) * 0.55 + Math.sin(bp * Math.PI * 4) * 0.12

      // 2. Drive spine bones (tail whip sway + calm muscular coil wave + respiration)
      const nSpine = spineRests.length
      for (let i = 0; i < nSpine; i++) {
        const sr = spineRests[i]!
        const u = i / Math.max(1, nSpine - 1)
        // Whip tail gets fuller gentle motion; mid coil stays iconic so `e` never distorts
        const tailWeight = Math.pow(Math.max(0, 1 - u * 3.0), 1.6)
        const neckWeight = Math.pow(Math.max(0, (u - 0.72) / 0.28), 1.5)
        const wave = Math.sin(sec * 0.95 - u * 7.2) * (0.0085 + 0.028 * tailWeight) * amp
        const swayZ = Math.cos(sec * 0.68 - u * 5.0) * (0.004 + 0.018 * tailWeight) * amp
        const neckFollowYaw = neckWeight * ptrX * 0.048 * amp
        const neckFollowPitch = neckWeight * ptrY * 0.036 * amp

        tmpEuler.set(
          wave * 0.55 + neckFollowPitch,
          swayZ + neckFollowYaw,
          wave * 0.35
        )
        tmpQuat.setFromEuler(tmpEuler)
        sr.bone.quaternion.copy(sr.quat).multiply(tmpQuat)

        // Subtle mid-body ribcage breath swelling
        const ribMask = Math.sin(Math.min(1, Math.max(0, (u - 0.16) / 0.64)) * Math.PI)
        const expand = 1 + breath * 0.028 * ribMask * amp
        sr.bone.scale.set(sr.scale.x * expand, sr.scale.y, sr.scale.z * expand)
      }

      // 3. Poised head micro-motion & alert gaze toward hovered film / cursor
      if (headRest) {
        const idleYaw = Math.sin(sec * 0.54) * 0.032 * amp
        const idlePitch = Math.cos(sec * 0.43) * 0.022 * amp
        tmpEuler.set(
          idlePitch - ptrY * 0.09 * amp,
          idleYaw + ptrX * 0.14 * amp,
          Math.sin(sec * 0.37) * 0.024 * amp - (tel?.velAngle ?? 0) * 0.35
        )
        tmpQuat.setFromEuler(tmpEuler)
        headRest.bone.quaternion.copy(headRest.quat).multiply(tmpQuat)
      }

      // 4. Physical 3D eyelid blink
      const blink = blinkEnvelope(sec)
      if (lidLRest) {
        tmpEuler.set(blink * 1.48, 0, 0)
        tmpQuat.setFromEuler(tmpEuler)
        lidLRest.bone.quaternion.copy(lidLRest.quat).multiply(tmpQuat)
      }
      if (lidRRest) {
        tmpEuler.set(blink * 1.48, 0, 0)
        tmpQuat.setFromEuler(tmpEuler)
        lidRRest.bone.quaternion.copy(lidRRest.quat).multiply(tmpQuat)
      }

      // 5. Forked tongue quick subtle dart
      if (tongueRest) {
        const flick = flickEnvelope(sec)
        tongueRest.bone.position.set(
          tongueRest.pos.x,
          tongueRest.pos.y + flick * 0.14,
          tongueRest.pos.z + Math.sin(flick * Math.PI * 3) * 0.014 * flick
        )
      }

      // 6. Real 3D camera parallax tilt (reveals raised crossing neck & real shadow shift!)
      const dragSpin = Math.max(-0.18, Math.min(0.18, (tel?.velAngle ?? 0) * 2.4))
      const orbitTiltY = (ptrX * 0.19 + Math.sin(sec * 0.24) * 0.065 + dragSpin) * amp
      const orbitTiltX = (-ptrY * 0.13 + Math.cos(sec * 0.19) * 0.045) * amp
      heroGroup.rotation.y += (orbitTiltY - heroGroup.rotation.y) * 0.075
      heroGroup.rotation.x += (orbitTiltX - heroGroup.rotation.x) * 0.075

      // 7. Sweeping monochrome studio specular sheen across scales
      sheenLight.position.set(
        Math.sin(sec * 0.42) * 2.6 + ptrX * 1.4,
        Math.cos(sec * 0.31) * 1.8 - ptrY * 0.9,
        2.15 + Math.sin(sec * 0.55) * 0.4
      )
      const pulseBoost = tel?.pulse ? 1 + tel.pulse * 0.28 : 1
      sheenLight.intensity = (props.theme === 'light' ? 3.8 : 5.2) * pulseBoost
      rimLight.position.set(
        2.8 + Math.sin(sec * 0.26) * 1.4,
        -1.2 + Math.cos(sec * 0.22) * 1.2,
        1.15
      )

      renderer.render(scene, camera)
    }

    if (!reduced.value) {
      raf = requestAnimationFrame(renderLoop)
    }
  }

  if (!reduced.value) {
    raf = requestAnimationFrame(renderLoop)
  }

  disposeScene = () => {
    window.removeEventListener('resize', resize)
    if (ro) ro.disconnect()
    envRT.dispose()
    pmrem.dispose()
    for (const d of softboxDisposables) d.dispose()
    shadowPlaneGeo.dispose()
    shadowPlaneMat.dispose()
    if (loadedScene) {
      loadedScene.traverse((obj) => {
        const mesh = obj as THREE_NS.Mesh
        if (mesh.isMesh) {
          mesh.geometry?.dispose()
          const mats = Array.isArray(mesh.material) ? mesh.material : [mesh.material]
          for (const m of mats) {
            if (!m) continue
            const sm = m as THREE_NS.MeshStandardMaterial
            sm.map?.dispose()
            sm.normalMap?.dispose()
            sm.roughnessMap?.dispose()
            sm.metalnessMap?.dispose()
            sm.aoMap?.dispose()
            m.dispose()
          }
        }
      })
    }
    renderer.dispose()
  }
}

watch(() => props.theme, (next) => {
  applyThemeFn?.(next)
})

watch(() => props.hoveredDek, (val) => {
  if (dekTextEl.value) dekTextEl.value.style.opacity = val?.trim() ? '0.94' : '0'
  if (reduced.value && quoteTextEl.value) {
    quoteTextEl.value.style.opacity = val?.trim() ? '0' : '0.84'
  }
})

onMounted(() => {
  readMotionPrefs()
  startTime = performance.now()

  try {
    osMedia = window.matchMedia('(prefers-reduced-motion: reduce)')
    osMedia.addEventListener?.('change', readMotionPrefs)
  } catch { /* ignore */ }

  motionObserver = new MutationObserver(() => {
    const wasReduced = reduced.value
    readMotionPrefs()
    if (wasReduced && !reduced.value && !disposeScene && !glFailed.value) {
      void initThree()
    }
  })
  motionObserver.observe(document.documentElement, {
    attributes: true,
    attributeFilter: ['data-reduce-motion', 'data-motion']
  })

  window.addEventListener('pointermove', onPointerMove, { passive: true })
  document.addEventListener('mouseleave', onDocLeave)
  window.addEventListener('blur', onWinBlur)

  if (quoteTextEl.value) quoteTextEl.value.style.opacity = reduced.value ? '0.84' : '0.88'
  if (quotePathEl.value) quotePathEl.value.setAttribute('startOffset', '24%')

  void initThree()
})

onBeforeUnmount(() => {
  disposed = true
  cancelAnimationFrame(raf)
  motionObserver?.disconnect()
  osMedia?.removeEventListener?.('change', readMotionPrefs)
  window.removeEventListener('pointermove', onPointerMove)
  document.removeEventListener('mouseleave', onDocLeave)
  window.removeEventListener('blur', onWinBlur)
  disposeScene?.()
})
</script>

<template>
  <div
    ref="stageEl"
    class="v3d"
    aria-label="Entertrainer sculpted 3D monochrome pit viper emblem"
  >
    <div class="v3d__halo" aria-hidden="true" />

    <!-- Real-time Three.js sculpted 3D viper -->
    <canvas
      v-show="!glFailed"
      ref="canvasEl"
      class="v3d__canvas"
      :class="{ 'is-ready': glReady }"
      aria-hidden="true"
    />

    <!-- Crisp static fallback while .glb streams or if WebGL is unavailable -->
    <img
      v-if="!glReady || glFailed"
      src="/brand/snake-e-real-bw-cutout.png"
      alt="Entertrainer coiled black and white snake emblem"
      width="512"
      height="512"
      class="v3d__fallback"
    />

    <!-- Exact outer contour quote ring overlay -->
    <svg
      class="v3d__svg"
      viewBox="0 0 1000 1000"
      aria-hidden="true"
    >
      <defs>
        <path id="viper-contour-track" :d="CONTOUR_PATH" fill="none" />
      </defs>

      <path
        :d="CONTOUR_PATH"
        fill="none"
        stroke="currentColor"
        stroke-opacity="0.11"
        stroke-width="1.25"
        stroke-linecap="round"
      />

      <text ref="quoteTextEl" class="v3d__quote-text">
        <textPath
          ref="quotePathEl"
          href="#viper-contour-track"
          startOffset="24%"
          method="align"
          spacing="auto"
        >
          {{ displayQuote }}
        </textPath>
      </text>

      <text ref="dekTextEl" class="v3d__dek-text">
        <textPath
          href="#viper-contour-track"
          startOffset="50%"
          text-anchor="middle"
          method="align"
          spacing="auto"
        >
          {{ displayDek }}
        </textPath>
      </text>
    </svg>
  </div>
</template>

<style scoped>
.v3d {
  position: relative;
  width: min(88vw, calc(100dvh - 230px), 580px);
  aspect-ratio: 1;
  display: grid;
  place-items: center;
  color: var(--ink);
  user-select: none;
}

.v3d__halo {
  position: absolute;
  inset: 10%;
  border-radius: 50%;
  background: radial-gradient(
    circle,
    color-mix(in srgb, var(--ink) 12%, transparent) 0%,
    color-mix(in srgb, var(--ink) 3%, transparent) 46%,
    transparent 74%
  );
  pointer-events: none;
}

.v3d__canvas,
.v3d__fallback {
  position: absolute;
  left: 11%;
  top: 11%;
  width: 78%;
  height: 78%;
  display: block;
  pointer-events: none;
}

.v3d__canvas {
  opacity: 0;
  transition: opacity 420ms cubic-bezier(0.22, 1, 0.36, 1);
}
.v3d__canvas.is-ready {
  opacity: 1;
}

.v3d__fallback {
  left: 19%;
  top: 19%;
  width: 62%;
  height: 62%;
  object-fit: contain;
  filter: grayscale(1) contrast(1.08);
}
:global(html[data-theme="light"] .v3d__fallback) {
  filter: grayscale(1) contrast(1.20);
}

.v3d__svg {
  position: relative;
  z-index: 2;
  width: 100%;
  height: 100%;
  display: block;
  overflow: visible;
  pointer-events: none;
}

.v3d__quote-text,
.v3d__dek-text {
  fill: currentColor;
  font-family: var(--font-display);
  font-style: italic;
  font-weight: 500;
  font-size: 24px;
  letter-spacing: 0.03em;
  transition: opacity 280ms ease;
}

.v3d__dek-text {
  font-style: normal;
  font-family: var(--font-ui);
  font-size: 21px;
  font-weight: 500;
  letter-spacing: 0.015em;
  opacity: 0;
}

@media (max-width: 760px) {
  .v3d {
    width: min(86vw, calc(100dvh - 300px), 390px);
  }
  .v3d__quote-text { font-size: 26px; }
  .v3d__dek-text { font-size: 23px; }
}
</style>
