<script setup lang="ts">
/**
 * SolarisCore — Full-viewport procedural 3D hero monument.
 * Fuses a molten fBm plasma core, sculpted metallic ouroboros torus knot,
 * radiating fibrous neural filaments, and orbiting synapse particles.
 * Adapts smoothly to light/dark theme, pointer/touch velocity, and scroll depth.
 */
import * as THREE from 'three'
import { useThemeStore } from '~/stores/theme'

const props = withDefaults(defineProps<{
  energy?: number
  scrollProgress?: number
}>(), {
  energy: 0.45,
  scrollProgress: 0
})

const emit = defineEmits<{
  ready: [fps: number]
}>()

const theme = useThemeStore()
const host = ref<HTMLElement | null>(null)
const canvas = ref<HTMLCanvasElement | null>(null)
const webglFailed = ref(false)

let renderer: THREE.WebGLRenderer | null = null
let scene: THREE.Scene | null = null
let camera: THREE.PerspectiveCamera | null = null
let raf = 0
let ro: ResizeObserver | null = null
let io: IntersectionObserver | null = null
let disposed = false
let inView = true
let lastTime = 0
let frameCount = 0
let fpsAccum = 0

let coreMat: THREE.ShaderMaterial | null = null
let coronaMat: THREE.ShaderMaterial | null = null
let filamentMat: THREE.ShaderMaterial | null = null
let particleMat: THREE.ShaderMaterial | null = null
let torusMat: THREE.ShaderMaterial | null = null
let torusGroup: THREE.Group | null = null
let filamentGroup: THREE.Group | null = null
let particlePoints: THREE.Points | null = null

const pointer = { x: 0, y: 0, tx: 0, ty: 0 }
const smoothScroll = { v: 0 }
const smoothEnergy = { v: props.energy }

const reducedMotion = () =>
  typeof window !== 'undefined' && (
    window.matchMedia('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'
  )

const NOISE_GLSL = /* glsl */ `
vec3 mod289(vec3 x) { return x - floor(x * (1.0 / 289.0)) * 289.0; }
vec4 mod289(vec4 x) { return x - floor(x * (1.0 / 289.0)) * 289.0; }
vec4 permute(vec4 x) { return mod289(((x * 34.0) + 1.0) * x); }
vec4 taylorInvSqrt(vec4 r) { return 1.79284291400159 - 0.85373472095314 * r; }

float snoise(vec3 v) {
  const vec2 C = vec2(1.0 / 6.0, 1.0 / 3.0);
  const vec4 D = vec4(0.0, 0.5, 1.0, 2.0);
  vec3 i = floor(v + dot(v, C.yyy));
  vec3 x0 = v - i + dot(i, C.xxx);
  vec3 g = step(x0.yzx, x0.xyz);
  vec3 l = 1.0 - g;
  vec3 i1 = min(g.xyz, l.zxy);
  vec3 i2 = max(g.xyz, l.zxy);
  vec3 x1 = x0 - i1 + C.xxx;
  vec3 x2 = x0 - i2 + C.yyy;
  vec3 x3 = x0 - D.yyy;
  i = mod289(i);
  vec4 p = permute(permute(permute(
    i.z + vec4(0.0, i1.z, i2.z, 1.0))
    + i.y + vec4(0.0, i1.y, i2.y, 1.0))
    + i.x + vec4(0.0, i1.x, i2.x, 1.0));
  float n_ = 0.142857142857;
  vec3 ns = n_ * D.wyz - D.xzx;
  vec4 j = p - 49.0 * floor(p * ns.z * ns.z);
  vec4 x_ = floor(j * ns.z);
  vec4 y_ = floor(j - 7.0 * x_);
  vec4 x = x_ * ns.x + ns.yyyy;
  vec4 y = y_ * ns.x + ns.yyyy;
  vec4 h = 1.0 - abs(x) - abs(y);
  vec4 b0 = vec4(x.xy, y.xy);
  vec4 b1 = vec4(x.zw, y.zw);
  vec4 s0 = floor(b0) * 2.0 + 1.0;
  vec4 s1 = floor(b1) * 2.0 + 1.0;
  vec4 sh = -step(h, vec4(0.0));
  vec4 a0 = b0.xzyw + s0.xzyw * sh.xxyy;
  vec4 a1 = b1.xzyw + s1.xzyw * sh.zzww;
  vec3 p0 = vec3(a0.xy, h.x);
  vec3 p1 = vec3(a0.zw, h.y);
  vec3 p2 = vec3(a1.xy, h.z);
  vec3 p3 = vec3(a1.zw, h.w);
  vec4 norm = taylorInvSqrt(vec4(dot(p0, p0), dot(p1, p1), dot(p2, p2), dot(p3, p3)));
  p0 *= norm.x; p1 *= norm.y; p2 *= norm.z; p3 *= norm.w;
  vec4 m = max(0.6 - vec4(dot(x0, x0), dot(x1, x1), dot(x2, x2), dot(x3, x3)), 0.0);
  m = m * m;
  return 42.0 * dot(m * m, vec4(dot(p0, x0), dot(p1, x1), dot(p2, x2), dot(p3, x3)));
}

float fbm(vec3 p) {
  float v = 0.0;
  float a = 0.5;
  for (int i = 0; i < 4; i++) {
    v += a * snoise(p);
    p = p * 2.05 + vec3(1.7, 9.2, 4.1);
    a *= 0.5;
  }
  return v;
}
`

function buildFibrousFilaments(isMobile: boolean): { geo: THREE.BufferGeometry; mat: THREE.ShaderMaterial } {
  const strandCount = isMobile ? 220 : 440
  const segs = isMobile ? 14 : 20
  const positions: number[] = []
  const progressArr: number[] = []
  const seedArr: number[] = []

  // Deterministic pseudo-random generator for stable sculpted balance
  let seed = 42071
  const rand = () => {
    seed = (seed * 1664525 + 1013904223) >>> 0
    return seed / 4294967296
  }

  for (let i = 0; i < strandCount; i++) {
    // Fibonacci sphere distribution for lush radial symmetry
    const phi = Math.acos(1 - (2 * (i + 0.5)) / strandCount)
    const theta = Math.PI * (1 + Math.sqrt(5)) * i
    const dx = Math.sin(phi) * Math.cos(theta)
    const dy = Math.cos(phi)
    const dz = Math.sin(phi) * Math.sin(theta)
    const dir = new THREE.Vector3(dx, dy, dz).normalize()
    const tangent = new THREE.Vector3(-dz, 0.25 * dy, dx).normalize()
    if (tangent.lengthSq() < 0.01) tangent.set(0, 1, 0)
    const bitangent = new THREE.Vector3().crossVectors(dir, tangent).normalize()

    const rStart = 0.72 + rand() * 0.18
    const len = 1.25 + rand() * 1.45
    const swirl = (rand() - 0.5) * 1.85
    const wave = (rand() - 0.5) * 0.85
    const s = rand()

    let prev = dir.clone().multiplyScalar(rStart)
    for (let j = 1; j <= segs; j++) {
      const t = j / segs
      const r = rStart + t * len
      const curl = Math.sin(t * 3.8 + s * 6.28) * 0.34 * t
      const twist = swirl * t * t * 0.85
      const p = dir
        .clone()
        .multiplyScalar(r)
        .addScaledVector(tangent, curl + twist * 0.45)
        .addScaledVector(bitangent, Math.cos(t * 3.2 + s * 5.0) * wave * t)

      positions.push(prev.x, prev.y, prev.z, p.x, p.y, p.z)
      progressArr.push((j - 1) / segs, t)
      seedArr.push(s, s)
      prev = p
    }
  }

  const geo = new THREE.BufferGeometry()
  geo.setAttribute('position', new THREE.Float32BufferAttribute(positions, 3))
  geo.setAttribute('aProgress', new THREE.Float32BufferAttribute(progressArr, 1))
  geo.setAttribute('aSeed', new THREE.Float32BufferAttribute(seedArr, 1))

  const mat = new THREE.ShaderMaterial({
    transparent: true,
    depthWrite: false,
    blending: THREE.NormalBlending,
    uniforms: {
      uTime: { value: 0 },
      uEnergy: { value: props.energy },
      uScroll: { value: 0 },
      uPointer: { value: new THREE.Vector2(0, 0) },
      uDark: { value: theme.theme === 'dark' ? 1 : 0 },
      uCoreColor: { value: new THREE.Color('#FF6B00') },
      uTipColor: { value: new THREE.Color('#FFD43B') },
      uSilverColor: { value: new THREE.Color('#D4D2CC') },
      uInkColor: { value: new THREE.Color('#27272B') }
    },
    vertexShader: /* glsl */ `
      attribute float aProgress;
      attribute float aSeed;
      uniform float uTime;
      uniform float uEnergy;
      uniform float uScroll;
      uniform vec2 uPointer;
      varying float vProgress;
      varying float vSeed;

      void main() {
        vProgress = aProgress;
        vSeed = aSeed;
        vec3 p = position;
        float t = uTime * (0.42 + uEnergy * 0.55);
        float bend = aProgress * aProgress;
        float wave = sin(t * 1.4 + aSeed * 18.0 + aProgress * 4.5);
        float sway = cos(t * 1.1 + aSeed * 11.0 + aProgress * 3.1);

        // Radial bloom + pointer magnetic flow + gentle spiral twist on scroll
        float angle = uScroll * 1.15 * bend + wave * 0.08 * bend;
        float ca = cos(angle);
        float sa = sin(angle);
        p.xz = mat2(ca, -sa, sa, ca) * p.xz;

        p *= 1.0 + uScroll * 0.24 * bend + sin(t + aSeed * 9.0) * 0.045 * bend;
        p.x += (sway * 0.14 + uPointer.x * 0.28) * bend;
        p.y += (wave * 0.14 + uPointer.y * 0.22) * bend;

        gl_Position = projectionMatrix * modelViewMatrix * vec4(p, 1.0);
      }
    `,
    fragmentShader: /* glsl */ `
      uniform float uDark;
      uniform float uEnergy;
      uniform vec3 uCoreColor;
      uniform vec3 uTipColor;
      uniform vec3 uSilverColor;
      uniform vec3 uInkColor;
      varying float vProgress;
      varying float vSeed;

      void main() {
        vec3 lightPalette = mix(uCoreColor, mix(uSilverColor, uInkColor, step(0.62, vSeed)), smoothstep(0.05, 0.72, vProgress));
        vec3 darkPalette = mix(uTipColor, mix(uCoreColor, uSilverColor, smoothstep(0.45, 1.0, vProgress)), smoothstep(0.02, 0.85, vProgress));
        vec3 col = mix(lightPalette, darkPalette, uDark);

        float alphaCore = (1.0 - smoothstep(0.62, 1.0, vProgress));
        float shimmer = 0.75 + 0.25 * sin(vSeed * 43.0 + vProgress * 9.0);
        float alpha = alphaCore * shimmer * mix(0.58, 0.72, uDark) * (0.72 + uEnergy * 0.35);
        gl_FragColor = vec4(col, alpha);
      }
    `
  })

  return { geo, mat }
}

function initScene() {
  if (!canvas.value || !host.value) return
  try {
    const isMobile = window.innerWidth < 768
    const width = host.value.clientWidth || window.innerWidth
    const height = host.value.clientHeight || window.innerHeight

    renderer = new THREE.WebGLRenderer({
      canvas: canvas.value,
      antialias: !isMobile,
      alpha: true,
      powerPreference: 'high-performance'
    })
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, isMobile ? 1.5 : 2))
    renderer.setSize(width, height, false)
    renderer.toneMapping = THREE.ACESFilmicToneMapping
    renderer.toneMappingExposure = 1.15

    scene = new THREE.Scene()
    camera = new THREE.PerspectiveCamera(42, width / height, 0.1, 60)
    camera.position.set(0, 0.1, isMobile ? 7.6 : 6.1)

    // Studio three-point lighting for the sculpted obsidian-gold coiled torus
    const keyLight = new THREE.DirectionalLight('#FFD88A', 2.4)
    keyLight.position.set(4, 5, 6)
    scene.add(keyLight)

    const emberRim = new THREE.PointLight('#FF3B00', 8.5, 18, 1.6)
    emberRim.position.set(-2.5, -1.6, 3.2)
    scene.add(emberRim)

    const coolRim = new THREE.DirectionalLight('#7AA2FF', 1.35)
    coolRim.position.set(-5, 3, -4)
    scene.add(coolRim)

    const amb = new THREE.AmbientLight('#FFFFFF', 0.45)
    scene.add(amb)

    // 1. Molten Plasma Core (glowing amber/orange core inspired by Short 1)
    coreMat = new THREE.ShaderMaterial({
      uniforms: {
        uTime: { value: 0 },
        uEnergy: { value: props.energy },
        uDark: { value: theme.theme === 'dark' ? 1 : 0 }
      },
      vertexShader: /* glsl */ `
        ${NOISE_GLSL}
        uniform float uTime;
        uniform float uEnergy;
        varying vec3 vNormal;
        varying vec3 vViewPos;
        varying float vDisp;
        void main() {
          float n = fbm(position * 2.1 + vec3(uTime * 0.28, -uTime * 0.22, uTime * 0.18));
          vDisp = n;
          vec3 displaced = position + normal * (n * (0.09 + uEnergy * 0.08));
          vec4 mv = modelViewMatrix * vec4(displaced, 1.0);
          vNormal = normalize(normalMatrix * normal);
          vViewPos = -mv.xyz;
          gl_Position = projectionMatrix * mv;
        }
      `,
      fragmentShader: /* glsl */ `
        uniform float uTime;
        uniform float uEnergy;
        uniform float uDark;
        varying vec3 vNormal;
        varying vec3 vViewPos;
        varying float vDisp;
        void main() {
          vec3 V = normalize(vViewPos);
          float fres = pow(1.0 - max(dot(normalize(vNormal), V), 0.0), 2.4);
          float heat = smoothstep(-0.45, 0.55, vDisp + 0.15 * sin(uTime * 1.4));
          vec3 deepEmber = vec3(0.72, 0.11, 0.01);
          vec3 flame = vec3(1.0, 0.36, 0.03);
          vec3 gold = vec3(1.0, 0.83, 0.24);
          vec3 whiteHot = vec3(1.0, 0.96, 0.82);

          vec3 col = mix(deepEmber, flame, heat);
          col = mix(col, gold, smoothstep(0.45, 0.95, heat + fres * 0.45));
          col = mix(col, whiteHot, pow(fres, 2.2) * (0.45 + 0.35 * uEnergy));
          col *= mix(1.05, 1.25, uDark);
          gl_FragColor = vec4(col, 1.0);
        }
      `
    })
    const coreMesh = new THREE.Mesh(new THREE.IcosahedronGeometry(0.82, isMobile ? 4 : 5), coreMat)
    scene.add(coreMesh)

    // 2. Soft Volumetric Corona Halo
    coronaMat = new THREE.ShaderMaterial({
      transparent: true,
      depthWrite: false,
      blending: THREE.AdditiveBlending,
      side: THREE.BackSide,
      uniforms: {
        uTime: { value: 0 },
        uDark: { value: theme.theme === 'dark' ? 1 : 0 }
      },
      vertexShader: /* glsl */ `
        varying vec3 vN;
        varying vec3 vV;
        void main() {
          vec4 mv = modelViewMatrix * vec4(position, 1.0);
          vN = normalize(normalMatrix * normal);
          vV = normalize(-mv.xyz);
          gl_Position = projectionMatrix * mv;
        }
      `,
      fragmentShader: /* glsl */ `
        uniform float uDark;
        varying vec3 vN;
        varying vec3 vV;
        void main() {
          float rim = pow(clamp(0.65 - dot(-vN, vV), 0.0, 1.0), 3.2);
          vec3 col = mix(vec3(1.0, 0.48, 0.08), vec3(1.0, 0.26, 0.02), rim);
          gl_FragColor = vec4(col, rim * mix(0.28, 0.72, uDark));
        }
      `
    })
    const corona = new THREE.Mesh(new THREE.SphereGeometry(1.75, 32, 32), coronaMat)
    scene.add(corona)

    // 3. Sculpted Ouroboros Torus-Knot Sculpture (homage to Short 2's sculpted ring + coiled snake!)
    torusGroup = new THREE.Group()
    torusMat = new THREE.ShaderMaterial({
      uniforms: {
        uTime: { value: 0 },
        uDark: { value: theme.theme === 'dark' ? 1 : 0 }
      },
      vertexShader: /* glsl */ `
        varying vec3 vNormal;
        varying vec3 vViewPos;
        varying vec3 vWorldPos;
        void main() {
          vec4 wp = modelMatrix * vec4(position, 1.0);
          vWorldPos = wp.xyz;
          vec4 mv = viewMatrix * wp;
          vNormal = normalize(normalMatrix * normal);
          vViewPos = -mv.xyz;
          gl_Position = projectionMatrix * mv;
        }
      `,
      fragmentShader: /* glsl */ `
        uniform float uTime;
        uniform float uDark;
        varying vec3 vNormal;
        varying vec3 vViewPos;
        varying vec3 vWorldPos;
        void main() {
          vec3 N = normalize(vNormal);
          vec3 V = normalize(vViewPos);
          vec3 L1 = normalize(vec3(3.0, 4.0, 5.0));
          vec3 L2 = normalize(vec3(-3.0, -2.0, 2.0));
          float fres = pow(1.0 - max(dot(N, V), 0.0), 3.0);
          float spec1 = pow(max(dot(reflect(-L1, N), V), 0.0), 42.0);
          float spec2 = pow(max(dot(reflect(-L2, N), V), 0.0), 28.0);
          float band = 0.5 + 0.5 * sin(vWorldPos.y * 5.0 + vWorldPos.x * 2.5 - uTime * 1.1);

          vec3 obsidian = vec3(0.055, 0.055, 0.068);
          vec3 graphite = vec3(0.18, 0.18, 0.21);
          vec3 base = mix(graphite, obsidian, uDark);

          vec3 goldRim = vec3(1.0, 0.81, 0.25);
          vec3 emberRim = vec3(1.0, 0.24, 0.03);
          vec3 rimCol = mix(emberRim, goldRim, band);

          vec3 col = base
            + rimCol * fres * mix(0.65, 1.25, uDark)
            + goldRim * spec1 * 0.9
            + emberRim * spec2 * 0.7;

          gl_FragColor = vec4(col, 1.0);
        }
      `
    })

    const knotGeo = new THREE.TorusKnotGeometry(1.42, 0.135, isMobile ? 140 : 220, isMobile ? 16 : 24, 2, 3)
    const knotMesh = new THREE.Mesh(knotGeo, torusMat)
    torusGroup.add(knotMesh)

    const outerRingGeo = new THREE.TorusGeometry(2.05, 0.014, 12, isMobile ? 96 : 160)
    const outerRingMat = new THREE.MeshBasicMaterial({
      color: theme.theme === 'dark' ? '#FFD43B' : '#111114',
      transparent: true,
      opacity: theme.theme === 'dark' ? 0.36 : 0.18
    })
    const outerRing = new THREE.Mesh(outerRingGeo, outerRingMat)
    outerRing.rotation.x = Math.PI * 0.38
    outerRing.rotation.y = Math.PI * 0.12
    torusGroup.add(outerRing)
    torusGroup.rotation.set(0.32, -0.45, 0.18)
    scene.add(torusGroup)

    // 4. Radiating Fibrous Neural Filaments (Short 1 centerpiece!)
    filamentGroup = new THREE.Group()
    const { geo: fGeo, mat: fMat } = buildFibrousFilaments(isMobile)
    filamentMat = fMat
    const lines = new THREE.LineSegments(fGeo, fMat)
    filamentGroup.add(lines)
    scene.add(filamentGroup)

    // 5. Shimmering Solar-Synapse Particles
    const pCount = isMobile ? 900 : 2200
    const pPos = new Float32Array(pCount * 3)
    const pScale = new Float32Array(pCount)
    const pPhase = new Float32Array(pCount)
    for (let i = 0; i < pCount; i++) {
      const r = 1.6 + Math.pow(Math.random(), 0.72) * 3.8
      const theta = Math.random() * Math.PI * 2
      const phi = Math.acos(2 * Math.random() - 1)
      pPos[i * 3] = r * Math.sin(phi) * Math.cos(theta)
      pPos[i * 3 + 1] = r * Math.cos(phi) * 0.85
      pPos[i * 3 + 2] = r * Math.sin(phi) * Math.sin(theta)
      pScale[i] = 0.6 + Math.random() * 2.1
      pPhase[i] = Math.random() * Math.PI * 2
    }
    const pGeo = new THREE.BufferGeometry()
    pGeo.setAttribute('position', new THREE.BufferAttribute(pPos, 3))
    pGeo.setAttribute('aScale', new THREE.BufferAttribute(pScale, 1))
    pGeo.setAttribute('aPhase', new THREE.BufferAttribute(pPhase, 1))

    particleMat = new THREE.ShaderMaterial({
      transparent: true,
      depthWrite: false,
      blending: THREE.NormalBlending,
      uniforms: {
        uTime: { value: 0 },
        uPixelRatio: { value: renderer.getPixelRatio() },
        uDark: { value: theme.theme === 'dark' ? 1 : 0 }
      },
      vertexShader: /* glsl */ `
        attribute float aScale;
        attribute float aPhase;
        uniform float uTime;
        uniform float uPixelRatio;
        varying float vAlpha;
        varying float vPhase;
        void main() {
          vPhase = aPhase;
          vec3 p = position;
          float ang = uTime * 0.08 + aPhase * 0.06;
          p.xz = mat2(cos(ang), -sin(ang), sin(ang), cos(ang)) * p.xz;
          p.y += sin(uTime * 0.65 + aPhase) * 0.09;
          vec4 mv = modelViewMatrix * vec4(p, 1.0);
          gl_Position = projectionMatrix * mv;
          gl_PointSize = aScale * uPixelRatio * (18.0 / max(-mv.z, 1.2));
          vAlpha = 0.25 + 0.75 * (0.5 + 0.5 * sin(uTime * 1.8 + aPhase * 3.0));
        }
      `,
      fragmentShader: /* glsl */ `
        uniform float uDark;
        varying float vAlpha;
        varying float vPhase;
        void main() {
          float d = length(gl_PointCoord - vec2(0.5));
          if (d > 0.5) discard;
          float glow = smoothstep(0.5, 0.05, d);
          vec3 gold = vec3(1.0, 0.78, 0.20);
          vec3 ember = vec3(1.0, 0.30, 0.04);
          vec3 slate = vec3(0.28, 0.28, 0.32);
          vec3 darkCol = mix(ember, gold, step(0.38, fract(vPhase)));
          vec3 lightCol = mix(ember, slate, step(0.45, fract(vPhase)));
          vec3 col = mix(lightCol, darkCol, uDark);
          gl_FragColor = vec4(col, glow * vAlpha * mix(0.48, 0.78, uDark));
        }
      `
    })
    particlePoints = new THREE.Points(pGeo, particleMat)
    scene.add(particlePoints)

    ro = new ResizeObserver(handleResize)
    ro.observe(host.value)

    io = new IntersectionObserver(
      (entries) => { inView = entries[0]?.isIntersecting ?? true },
      { threshold: 0.02 }
    )
    io.observe(host.value)

    lastTime = performance.now()
    if (reducedMotion()) {
      renderFrame(2.4)
    } else {
      loop(lastTime)
    }
  } catch {
    webglFailed.value = true
  }
}

function handleResize() {
  if (!renderer || !camera || !host.value) return
  const width = host.value.clientWidth || window.innerWidth
  const height = host.value.clientHeight || window.innerHeight
  const isMobile = width < 768
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, isMobile ? 1.5 : 2))
  renderer.setSize(width, height, false)
  camera.aspect = width / height
  camera.position.z = isMobile ? 8.3 : 6.1
  camera.updateProjectionMatrix()
  if (particleMat) particleMat.uniforms.uPixelRatio!.value = renderer.getPixelRatio()
  if (reducedMotion()) renderFrame(2.4)
}

function renderFrame(t: number) {
  if (!renderer || !scene || !camera) return
  const isDark = theme.theme === 'dark' ? 1 : 0
  pointer.x += (pointer.tx - pointer.x) * 0.06
  pointer.y += (pointer.ty - pointer.y) * 0.06
  smoothScroll.v += (props.scrollProgress - smoothScroll.v) * 0.08
  smoothEnergy.v += (props.energy - smoothEnergy.v) * 0.08

  if (coreMat) {
    coreMat.uniforms.uTime!.value = t
    coreMat.uniforms.uEnergy!.value = smoothEnergy.v
    coreMat.uniforms.uDark!.value = isDark
  }
  if (coronaMat) {
    coronaMat.uniforms.uTime!.value = t
    coronaMat.uniforms.uDark!.value = isDark
  }
  if (torusMat) {
    torusMat.uniforms.uTime!.value = t
    torusMat.uniforms.uDark!.value = isDark
  }
  if (filamentMat) {
    filamentMat.uniforms.uTime!.value = t
    filamentMat.uniforms.uEnergy!.value = smoothEnergy.v
    filamentMat.uniforms.uScroll!.value = smoothScroll.v
    filamentMat.uniforms.uPointer!.value.set(pointer.x, pointer.y)
    filamentMat.uniforms.uDark!.value = isDark
  }
  if (particleMat) {
    particleMat.uniforms.uTime!.value = t
    particleMat.uniforms.uDark!.value = isDark
  }

  if (torusGroup) {
    torusGroup.rotation.y = -0.45 + t * 0.14 + smoothScroll.v * 1.65 + pointer.x * 0.38
    torusGroup.rotation.x = 0.32 + Math.sin(t * 0.25) * 0.12 + smoothScroll.v * 0.45 - pointer.y * 0.28
    torusGroup.scale.setScalar(1 + smoothScroll.v * 0.18)
  }
  if (filamentGroup) {
    filamentGroup.rotation.y = t * 0.055 + pointer.x * 0.22
    filamentGroup.rotation.x = Math.sin(t * 0.18) * 0.08 - pointer.y * 0.16
  }
  if (particlePoints) {
    particlePoints.rotation.y = -t * 0.025 + pointer.x * 0.1
  }

  camera.position.x = pointer.x * 0.35
  camera.position.y = 0.1 + pointer.y * 0.25 - smoothScroll.v * 0.35
  camera.lookAt(0, 0, 0)

  renderer.render(scene, camera)
}

function loop(now: number) {
  if (disposed) return
  raf = requestAnimationFrame(loop)
  const dt = Math.min(0.05, (now - lastTime) / 1000)
  lastTime = now
  if (!inView || document.hidden || reducedMotion()) return

  frameCount++
  fpsAccum += dt
  if (fpsAccum >= 1.2) {
    emit('ready', Math.round(frameCount / fpsAccum))
    frameCount = 0
    fpsAccum = 0
  }
  renderFrame(now * 0.001)
}

function onPointerMove(e: PointerEvent) {
  pointer.tx = (e.clientX / Math.max(1, window.innerWidth)) * 2 - 1
  pointer.ty = -((e.clientY / Math.max(1, window.innerHeight)) * 2 - 1)
}

watch(() => theme.theme, () => {
  if (reducedMotion()) renderFrame(2.4)
})

onMounted(() => {
  initScene()
  window.addEventListener('pointermove', onPointerMove, { passive: true })
})

onBeforeUnmount(() => {
  disposed = true
  cancelAnimationFrame(raf)
  window.removeEventListener('pointermove', onPointerMove)
  ro?.disconnect()
  io?.disconnect()
  scene?.traverse((obj) => {
    const m = obj as THREE.Mesh
    m.geometry?.dispose?.()
    if (Array.isArray(m.material)) m.material.forEach((x) => x.dispose())
    else m.material?.dispose?.()
  })
  renderer?.dispose()
  renderer = null
})
</script>

<template>
  <div ref="host" class="solaris" :class="{ 'is-fallback': webglFailed }" aria-hidden="true">
    <canvas v-if="!webglFailed" ref="canvas" class="solaris__canvas" />
    <div v-else class="solaris__fallback" />
  </div>
</template>

<style scoped>
.solaris {
  position: relative;
  width: 100%;
  height: 100%;
  pointer-events: none;
  overflow: hidden;
}

.solaris__canvas {
  display: block;
  width: 100%;
  height: 100%;
}

.solaris__fallback {
  position: absolute;
  inset: 0;
  background:
    radial-gradient(circle at 50% 48%, rgba(255, 212, 59, 0.85) 0%, rgba(255, 92, 0, 0.55) 18%, rgba(255, 42, 0, 0.14) 38%, transparent 62%);
}
</style>
