/**
 * The serpent, built the way a snake is built.
 *
 * Skeleton: one rigid skull on a chain of 180 vertebrae, one for each belly
 * plate. Links never stretch, no joint bends past its limit, and the skull is a
 * separate solid object, so the head cannot deform. The body follows the path
 * its own head took, belly to the surface it climbs. Only the neck is posed on
 * top of that: a few degrees per joint, to lift and turn the head.
 *
 * Skin: 25 rows of smooth scales over a single row of wide belly plates; nine
 * crown shields and seven lip plates a side; round pupils under a clear
 * spectacle (snakes have no eyelids); a forked tongue through a closed mouth;
 * a hood that spreads on the neck ribs, as in Naja naja.
 */
import type * as THREE_NS from 'three'

type Three = typeof THREE_NS

export interface Pose {
  /** Radians the neck rises, and turns to its left. */
  lift: number
  turn: number
  /** 0 asleep to 1 awake: shine of the metal and light in the eyes. */
  awake: number
  /** 0..1 spread of the hood. */
  hood: number
}

export interface Serpent {
  group: THREE_NS.Group
  /** Lay the path, as evenly spaced points with the direction the back faces. */
  follow: (points: THREE_NS.Vector3[], backs: THREE_NS.Vector3[], length: number) => void
  /** Put the head `dist` along the path. `amp` 0 holds everything still. */
  ride: (dist: number, t: number, amp: number, pose: Pose) => void
  /** Studio reflections, shared with the pillar. */
  studio: THREE_NS.Texture
  dispose: () => void
}

export const GIRTH = 0.52
export const SERPENT_LENGTH = 41
const HEAD_LENGTH = 1.72
const BONES = 181
/** Vertebrae the neck may pose with, and the most any one joint may add. */
const NECK = 30
const JOINT_LIMIT = 0.12

const TEX_W = 4096
const TEX_H = 512

const smooth = (a: number, b: number, x: number) => {
  const t = Math.min(1, Math.max(0, (x - a) / (b - a)))
  return t * t * (3 - 2 * t)
}

/** Smooth lookup through [position, value] pairs. */
function ramp(stops: Array<[number, number]>, x: number) {
  if (x <= stops[0]![0]) return stops[0]![1]
  for (let i = 1; i < stops.length; i++) {
    const [x1, y1] = stops[i]!
    if (x <= x1) {
      const [x0, y0] = stops[i - 1]!
      return y0 + (y1 - y0) * smooth(x0, x1, x)
    }
  }
  return stops[stops.length - 1]![1]
}

function sheet(w: number, h: number) {
  const c = document.createElement('canvas')
  c.width = w
  c.height = h
  return c
}

/** Turns a height drawing into a normal map and wraps both as textures. */
function finish(THREE: Three, albedo: HTMLCanvasElement, height: HTMLCanvasElement) {
  const W = height.width
  const H = height.height
  const src = height.getContext('2d')!.getImageData(0, 0, W, H).data
  const normal = sheet(W, H)
  const nctx = normal.getContext('2d')!
  const out = nctx.createImageData(W, H)
  const at = (x: number, y: number) => src[(((y + H) % H) * W + ((x + W) % W)) * 4]! / 255
  for (let y = 0; y < H; y++) {
    for (let x = 0; x < W; x++) {
      const dx = (at(x + 1, y) - at(x - 1, y)) * 1.7
      const dy = (at(x, y + 1) - at(x, y - 1)) * 1.7
      const l = Math.hypot(dx, dy, 1)
      const i = (y * W + x) * 4
      out.data[i] = (-dx / l * 0.5 + 0.5) * 255
      out.data[i + 1] = (dy / l * 0.5 + 0.5) * 255
      out.data[i + 2] = (1 / l * 0.5 + 0.5) * 255
      out.data[i + 3] = 255
    }
  }
  nctx.putImageData(out, 0, 0)
  const map = new THREE.CanvasTexture(albedo)
  map.colorSpace = THREE.SRGBColorSpace
  const normalMap = new THREE.CanvasTexture(normal)
  for (const t of [map, normalMap]) {
    t.anisotropy = 8
    t.wrapT = THREE.RepeatWrapping
  }
  return { map, normalMap }
}

function seeded(seed: number) {
  return () => {
    seed = (seed * 16807) % 2147483647
    return seed / 2147483647
  }
}

/** Albedo and normal maps: smooth overlapping scales and belly scutes. */
function skinTextures(THREE: Three) {
  const albedo = sheet(TEX_W, TEX_H)
  const height = sheet(TEX_W, TEX_H)
  const a = albedo.getContext('2d')!
  const h = height.getContext('2d', { willReadFrequently: true })!
  const rand = seeded(7919)

  a.fillStyle = '#d6dade'
  a.fillRect(0, 0, TEX_W, TEX_H)
  h.fillStyle = '#000'
  h.fillRect(0, 0, TEX_W, TEX_H)

  const rows = 34
  const cellH = TEX_H / rows
  const cellW = cellH * 1.5
  const cols = Math.ceil(TEX_W / cellW) + 1

  // v = 0.5 is the spine; 0 and 1 meet under the belly.
  const saddle = (x: number, y: number) => {
    const period = 250
    const local = Math.abs(((x % period) / period) - 0.5) * 2
    const across = Math.abs(y / TEX_H - 0.5) * 2
    return local * 0.75 + across * 1.55
  }

  for (let col = cols; col >= -1; col--) {
    for (let row = 0; row < rows; row++) {
      const x = col * cellW + (row % 2) * cellW * 0.5
      const y = row * cellH + cellH * 0.5
      const across = Math.abs(y / TEX_H - 0.5) * 2
      if (across > 0.74) continue
      const d = saddle(x, y)
      // Polished silver with faint champagne saddles.
      let tone = 236 + rand() * 12
      const warm = 1
      if (d < 0.7) tone = 208 + rand() * 10
      const shape = (ctx: CanvasRenderingContext2D) => {
        ctx.beginPath()
        ctx.moveTo(x - cellW * 0.66, y)
        ctx.quadraticCurveTo(x - cellW * 0.2, y - cellH * 0.82, x + cellW * 0.66, y)
        ctx.quadraticCurveTo(x - cellW * 0.2, y + cellH * 0.82, x - cellW * 0.66, y)
        ctx.closePath()
      }
      shape(a)
      a.fillStyle = `rgb(${Math.min(255, tone * warm) | 0},${tone | 0},${Math.min(255, (tone * 1.05) / warm) | 0})`
      a.fill()
      a.lineWidth = 1.4
      a.strokeStyle = 'rgba(40,48,62,0.26)'
      a.stroke()

      shape(h)
      const g = h.createLinearGradient(x - cellW * 0.66, y, x + cellW * 0.66, y)
      g.addColorStop(0, '#222')
      g.addColorStop(0.55, '#c8c8c8')
      g.addColorStop(1, '#666')
      h.fillStyle = g
      h.fill()
      h.strokeStyle = '#000'
      h.lineWidth = 2
      h.stroke()
      h.beginPath()
      h.moveTo(x - cellW * 0.3, y)
      h.lineTo(x + cellW * 0.5, y)
      h.strokeStyle = '#d8d8d8'
      h.lineWidth = 1.2
      h.stroke()
    }
  }

  // Ventral scutes: broad pale plates across the underside.
  const bellyH = TEX_H * 0.13
  for (let x = 0; x < TEX_W; x += 21) {
    for (const top of [0, TEX_H - bellyH]) {
      const tone = 190 + rand() * 30
      a.fillStyle = `rgb(${tone | 0},${(tone * 0.99) | 0},${(tone * 0.95) | 0})`
      a.fillRect(x, top, 20, bellyH)
      const g = h.createLinearGradient(x, 0, x + 21, 0)
      g.addColorStop(0, '#333')
      g.addColorStop(0.8, '#bbb')
      g.addColorStop(1, '#000')
      h.fillStyle = g
      h.fillRect(x, top, 21, bellyH)
    }
  }

  return finish(THREE, albedo, height)
}

/**
 * The studio the steel mirrors: bright sky, a crisp horizon, a dark floor and
 * a few long softboxes. Reflections of these are what read as polished metal.
 */
function studio(THREE: Three, renderer: THREE_NS.WebGLRenderer) {
  const c = document.createElement('canvas')
  c.width = 1024
  c.height = 512
  const x = c.getContext('2d')!
  const sky = x.createLinearGradient(0, 0, 0, 512)
  const stops: Array<[number, string]> = [[0, '#f4f6f6'], [0.3, '#b4c1c9'], [0.49, '#e6ebed'], [0.53, '#1d242c'], [0.72, '#3f4a54'], [0.88, '#8c99a2'], [1, '#c8d0d4']]
  for (const [at, color] of stops) sky.addColorStop(at, color)
  x.fillStyle = sky
  x.fillRect(0, 0, 1024, 512)
  x.filter = 'blur(5px)'
  x.fillStyle = '#ffffff'
  for (const [left, top, w, h] of [[90, 70, 46, 190], [360, 40, 230, 34], [700, 95, 30, 170], [830, 120, 110, 46], [560, 318, 200, 10]] as const) {
    x.fillRect(left, top, w, h)
  }
  x.fillStyle = '#1c232d'
  for (const [left, width] of [[210, 60], [620, 36], [960, 50]] as const) x.fillRect(left, 130, width, 150)
  const source = new THREE.CanvasTexture(c)
  source.colorSpace = THREE.SRGBColorSpace
  source.mapping = THREE.EquirectangularReflectionMapping
  const pmrem = new THREE.PMREMGenerator(renderer)
  const target = pmrem.fromEquirectangular(source)
  pmrem.dispose()
  source.dispose()
  return target
}

/**
 * The shields of an elapid head. x runs from the nape (0) to the snout (1), y
 * around the head with the crown at the middle and the throat at both edges.
 */
function headTextures(THREE: Three) {
  const W = 1024
  const H = 1024
  const albedo = sheet(W, H)
  const height = sheet(W, H)
  const a = albedo.getContext('2d')!
  const h = height.getContext('2d', { willReadFrequently: true })!
  a.fillStyle = '#e4e8ec'
  a.fillRect(0, 0, W, H)
  h.fillStyle = '#b4b4b4'
  h.fillRect(0, 0, W, H)
  const plate = (pts: Array<[number, number]>, tone = 236) => {
    for (const side of [-1, 1]) {
      for (const c of [a, h]) {
        c.beginPath()
        pts.forEach(([x, y], i) => c[i ? 'lineTo' : 'moveTo'](x * W, (0.5 + side * y) * H))
        c.closePath()
        c.lineJoin = 'round'
      }
      a.fillStyle = `rgb(${tone},${tone + 2},${tone + 6})`
      a.fill()
      a.strokeStyle = 'rgba(30,38,50,0.5)'
      a.lineWidth = 3
      a.stroke()
      h.strokeStyle = '#1a1a1a'
      h.lineWidth = 5
      h.stroke()
    }
  }
  // Small scales of the nape and temples.
  for (let c = 0; c < 9; c++) for (let r = 0; r < 26; r++) {
    const x = c * 0.05 + (r % 2) * 0.025
    const y = r * 0.0145
    if (x > 0.44 || (x > 0.13 && y < 0.115)) continue
    plate([[x - 0.03, y], [x, y - 0.0145], [x + 0.03, y], [x, y + 0.0145]], 226 + ((r * 7 + c * 5) % 12))
  }
  plate([[0.16, 0], [0.13, 0.05], [0.2, 0.115], [0.42, 0.125], [0.47, 0.055], [0.45, 0]], 240) // parietals
  plate([[0.45, 0], [0.47, 0.055], [0.65, 0.05], [0.67, 0]], 246) // frontal
  plate([[0.47, 0.058], [0.42, 0.125], [0.5, 0.15], [0.66, 0.135], [0.66, 0.052]], 242) // supraoculars
  plate([[0.67, 0], [0.66, 0.052], [0.67, 0.13], [0.79, 0.15], [0.8, 0]], 240) // prefrontals
  plate([[0.8, 0], [0.79, 0.15], [0.9, 0.16], [0.91, 0]], 246) // internasals
  plate([[0.79, 0.155], [0.78, 0.235], [0.93, 0.235], [0.9, 0.16]], 238) // nasal
  plate([[0.67, 0.135], [0.69, 0.235], [0.78, 0.235], [0.79, 0.155]], 234) // preocular
  for (let i = 0; i < 3; i++) plate([[0.45, 0.15 + i * 0.03], [0.5, 0.15 + i * 0.03], [0.5, 0.18 + i * 0.03], [0.45, 0.18 + i * 0.03]], 234) // postoculars
  for (let i = 0; i < 7; i++) {
    const x = 0.33 + i * 0.087
    plate([[x, 0.238], [x + 0.087, 0.238], [x + 0.087, 0.3], [x, 0.3]], 244) // upper lip
    plate([[x, 0.306], [x + 0.087, 0.306], [x + 0.08, 0.36], [x - 0.007, 0.36]], 228) // lower lip
  }
  for (let i = 0; i < 11; i++) plate([[i * 0.055, 0.42], [i * 0.055 + 0.055, 0.42], [i * 0.055 + 0.055, 0.5], [i * 0.055, 0.5]], 222)
  // The closed mouth, with the slight upturn at its corner.
  for (const side of [-1, 1]) for (const [c, color, width] of [[a, 'rgba(14,18,24,0.92)', 7], [h, '#000', 12]] as const) {
    c.beginPath()
    c.moveTo(0.24 * W, (0.5 + side * 0.282) * H)
    c.quadraticCurveTo(0.36 * W, (0.5 + side * 0.312) * H, 0.55 * W, (0.5 + side * 0.303) * H)
    c.lineTo(W, (0.5 + side * 0.3) * H)
    c.strokeStyle = color
    c.lineWidth = width
    c.stroke()
    c.beginPath()
    c.ellipse(0.87 * W, (0.5 + side * 0.2) * H, 11, 15, 0, 0, 7)
    c.fillStyle = color
    c.fill()
  }
  return finish(THREE, albedo, height)
}

/** The solid skull with its eyes and tongue. Origin at the atlas, facing -z. */
function createHead(THREE: Three, skin: THREE_NS.MeshPhysicalMaterial) {
  const head = new THREE.Group()
  const RINGS = 72
  const AROUND = 96
  const wide = (t: number) => GIRTH * ramp([[0, 0.62], [0.16, 0.74], [0.36, 0.98], [0.55, 0.86], [0.74, 0.62], [0.9, 0.47], [1, 0.36]], t)
  const crown = (t: number) => GIRTH * ramp([[0, 0.55], [0.3, 0.62], [0.55, 0.6], [0.74, 0.45], [0.9, 0.33], [1, 0.24]], t)
  const throat = (t: number) => GIRTH * ramp([[0, 0.5], [0.3, 0.44], [0.6, 0.32], [0.88, 0.23], [1, 0.16]], t)
  const at = (t: number, th: number) => {
    const close = t > 0.9 ? Math.sqrt(Math.max(0, 1 - ((t - 0.9) / 0.1) ** 2)) : 1
    const s = Math.sin(th)
    const c = Math.cos(th)
    // Flat on top with a firm brow line, softer below; blends to round at the nape.
    const square = 0.34 * smooth(0.12, 0.4, t)
    const pow = (v: number) => Math.sign(v) * Math.abs(v) ** (1 - square)
    const brow = Math.exp(-(((t - 0.58) / 0.12) ** 2) - (((Math.abs(th) - 0.92) / 0.2) ** 2)) * 0.05
    const socket = Math.exp(-(((t - 0.585) / 0.07) ** 2) - (((Math.abs(th) - 1.36) / 0.17) ** 2)) * 0.05
    const x = (pow(s) * wide(t) + Math.sign(s) * (brow - socket)) * close
    const y = (pow(c) * (c > 0 ? crown(t) : throat(t)) + brow * 0.5) * close
    return new THREE.Vector3(x, y, -t * HEAD_LENGTH)
  }
  const pos: number[] = []
  const uv: number[] = []
  const index: number[] = []
  for (let i = 0; i <= RINGS; i++) {
    const f = i / RINGS
    // Rings gather at the snout, where the curve is tightest.
    const t = f < 0.7 ? (f / 0.7) * 0.9 : 0.9 + 0.1 * Math.sin(((f - 0.7) / 0.3) * Math.PI / 2)
    for (let j = 0; j <= AROUND; j++) {
      const p = at(t, (j / AROUND - 0.5) * Math.PI * 2)
      pos.push(p.x, p.y, p.z)
      uv.push(t, j / AROUND)
      if (i < RINGS && j < AROUND) {
        const a = i * (AROUND + 1) + j
        const b = a + AROUND + 1
        index.push(a, a + 1, b, b, a + 1, b + 1)
      }
    }
  }
  const geo = new THREE.BufferGeometry()
  geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3))
  geo.setAttribute('uv', new THREE.Float32BufferAttribute(uv, 2))
  geo.setIndex(index)
  geo.computeVertexNormals()
  head.add(new THREE.Mesh(geo, skin))

  const iris = new THREE.MeshStandardMaterial({ color: 0x5a3a16, emissive: 0xff9a3c, emissiveIntensity: 0, roughness: 0.5 })
  const pupil = new THREE.MeshBasicMaterial({ color: 0x050403 })
  const lens = new THREE.MeshPhysicalMaterial({ color: 0x000000, transparent: true, opacity: 0.25, roughness: 0.03, metalness: 0, clearcoat: 1, envMap: skin.envMap, envMapIntensity: 2.4, blending: THREE.AdditiveBlending, depthWrite: false })
  const rim = new THREE.MeshStandardMaterial({ color: 0x15181d, metalness: 0.9, roughness: 0.4 })
  for (const side of [-1, 1]) {
    const eye = new THREE.Group()
    const p = at(0.585, side * 1.36)
    eye.position.copy(p).multiply(new THREE.Vector3(0.95, 1, 1))
    // Eyes face outward, a little forward and up.
    eye.lookAt(p.clone().add(new THREE.Vector3(side, 0.22, -0.34)))
    const R = 0.105
    const ball = (r: number, cap: number, m: THREE_NS.Material) => {
      const g = new THREE.SphereGeometry(r, 32, 20, 0, Math.PI * 2, 0, cap).rotateX(Math.PI / 2)
      const mesh = new THREE.Mesh(g, m)
      eye.add(mesh)
      return mesh
    }
    ball(R, Math.PI, pupil)
    ball(R * 1.012, 1.02, iris)
    ball(R * 1.024, 0.56, pupil)
    ball(R * 1.06, 1.35, lens)
    eye.add(new THREE.Mesh(new THREE.TorusGeometry(R * 0.98, 0.02, 10, 40).translate(0, 0, 0.034), rim))
    head.add(eye)
  }

  const fork = new THREE.Shape()
  fork.moveTo(-0.022, 0)
  fork.lineTo(-0.02, 0.6)
  fork.quadraticCurveTo(-0.03, 0.8, -0.1, 1)
  fork.quadraticCurveTo(-0.03, 0.86, 0, 0.7)
  fork.quadraticCurveTo(0.03, 0.86, 0.1, 1)
  fork.quadraticCurveTo(0.03, 0.8, 0.02, 0.6)
  fork.lineTo(0.022, 0)
  const tongue = new THREE.Mesh(
    new THREE.ShapeGeometry(fork, 10).rotateX(-Math.PI / 2),
    new THREE.MeshStandardMaterial({ color: 0x3a0f14, roughness: 0.35, side: THREE.DoubleSide })
  )
  tongue.position.copy(at(0.985, Math.PI)).add(new THREE.Vector3(0, 0.03, 0.05))
  head.add(tongue)
  head.traverse((o) => { o.frustumCulled = false })
  return { head, iris, tongue }
}

export function createSerpent(THREE: Three, renderer: THREE_NS.WebGLRenderer): Serpent {
  const group = new THREE.Group()
  const BODY = SERPENT_LENGTH - HEAD_LENGTH
  const LINK = BODY / (BONES - 1)

  /* ── Skin of a perfectly straight snake, tail at z = 0 ─────── */
  const SEG = 900
  const RAD = 40
  const pos = new Float32Array((SEG + 1) * (RAD + 1) * 3)
  const uv = new Float32Array((SEG + 1) * (RAD + 1) * 2)
  const index: number[] = []
  for (let i = 0, k = 0; i <= SEG; i++) {
    const u = i / SEG
    // Slender tail, fullest past the middle, narrow neck.
    const r = GIRTH * ramp([[0, 0.02], [0.04, 0.16], [0.18, 0.5], [0.42, 0.92], [0.62, 1], [0.8, 0.86], [0.93, 0.64], [1, 0.62]], u)
    for (let j = 0; j <= RAD; j++, k++) {
      const th = (j / RAD - 0.5) * Math.PI * 2
      const c = Math.cos(th)
      // Slightly taller than round, with the flat keeled belly of a climber.
      const up = c < 0 ? c * 0.74 : c * (0.92 + 0.05 * Math.exp(-((th / 0.3) ** 2)))
      pos.set([Math.sin(th) * r, up * r * (u > 0.93 ? 1 - (u - 0.93) * 0.6 : 1), -u * BODY], k * 3)
      uv.set([u, j / RAD], k * 2)
      if (i < SEG && j < RAD) {
        const a = i * (RAD + 1) + j
        const b = a + RAD + 1
        index.push(a, a + 1, b, b, a + 1, b + 1)
      }
    }
  }
  const geo = new THREE.BufferGeometry()
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3))
  geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2))
  geo.setIndex(index)
  geo.computeVertexNormals()

  /* ── Skeleton ──────────────────────────────────────────────── */
  const data = new Float32Array(BONES * 3 * 4)
  const bones = new THREE.DataTexture(data, BONES, 3, THREE.RGBAFormat, THREE.FloatType)
  const uniforms = { uBones: { value: bones }, uTime: { value: 0 }, uAmp: { value: 0 }, uHood: { value: 0 }, uRise: { value: -1 } }

  const day = studio(THREE, renderer)
  const body = skinTextures(THREE)
  const face = headTextures(THREE)
  const metal = (maps: { map: THREE_NS.Texture; normalMap: THREE_NS.Texture }) => new THREE.MeshPhysicalMaterial({
    metalness: 1, roughness: 0.15, clearcoat: 0.8, clearcoatRoughness: 0.06,
    ...maps, normalScale: new THREE.Vector2(0.2, 0.2), envMap: day.texture, envMapIntensity: 1.35
  })
  const skin = metal(body)
  const headSkin = metal(face)
  skin.onBeforeCompile = (shader) => {
    Object.assign(shader.uniforms, uniforms)
    shader.vertexShader = shader.vertexShader
      .replace('#include <common>', `#include <common>
        uniform highp sampler2D uBones;
        uniform float uTime, uAmp, uHood;
        varying float vAlong;
        vec3 bone(int i, int row) { return texelFetch(uBones, ivec2(clamp(i, 0, ${BONES - 1}), row), 0).xyz; }
        vec3 between(float x, int row) {
          int i = int(x);
          float f = fract(x);
          vec3 a = bone(i - 1, row), b = bone(i, row), c = bone(i + 1, row), d = bone(i + 2, row);
          return b + 0.5 * f * (c - a + f * (2.0 * a - 5.0 * b + 4.0 * c - d + f * (3.0 * (b - c) + d - a)));
        }`)
      .replace('#include <beginnormal_vertex>', `
        float along = -position.z / ${LINK.toFixed(6)};
        vec3 side = normalize(between(along, 1));
        vec3 back = normalize(between(along, 2));
        vec3 ahead = cross(back, side);
        vec3 objectNormal = side * normal.x + back * normal.y - ahead * normal.z;
        // Long ribs swing out behind the head and press the neck flat.
        float behind = ${(BONES - 1).toFixed(1)} - along;
        float hood = uHood * smoothstep(0.5, 9.0, behind) * (1.0 - smoothstep(15.0, 32.0, behind));
        objectNormal = normalize(objectNormal + back * sign(normal.y) * hood * 1.4);`)
      .replace('#include <begin_vertex>', `
        // Breath: only the ribs over the lung open, and only by a little.
        float lung = smoothstep(0.55, 0.68, along / ${BONES}.0) * (1.0 - smoothstep(0.8, 0.92, along / ${BONES}.0));
        float girth = 1.0 + sin(uTime * 1.1) * 0.022 * lung * uAmp;
        float reach = position.x * girth * (1.0 + hood * 2.5);
        float rise = position.y * girth * (1.0 - hood * 0.42) - hood * position.x * position.x * 1.1;
        vec3 transformed = between(along, 0) + side * reach + back * rise;
        vAlong = along / ${(BONES - 1).toFixed(1)};`)
    shader.fragmentShader = shader.fragmentShader
      .replace('#include <common>', `#include <common>
        uniform float uRise;
        varying float vAlong;`)
      // Prana: a warm light that climbs the body from tail to crown.
      .replace('#include <opaque_fragment>', `
        outgoingLight += vec3(1.0, 0.6, 0.28) * exp(-pow((vAlong - uRise) / 0.05, 2.0)) * 0.1;
        #include <opaque_fragment>`)
  }
  const trunk = new THREE.Mesh(geo, skin)
  trunk.frustumCulled = false
  const { head, iris, tongue } = createHead(THREE, headSkin)
  head.matrixAutoUpdate = false
  group.add(trunk, head)

  /* ── Path ──────────────────────────────────────────────────── */
  let path: THREE_NS.Vector3[] = []
  let turns: THREE_NS.Quaternion[] = []
  let total = 1
  const m = new THREE.Matrix4()
  const V = () => new THREE.Vector3()
  const Q = () => new THREE.Quaternion()

  const spots = Array.from({ length: BONES }, V)
  const posed = Array.from({ length: BONES }, Q)
  const laid = Array.from({ length: BONES }, Q)
  const bend = Q()
  const euler = new THREE.Euler()
  const side = V()
  const back = V()
  const fwdA = V()
  const fwdB = V()
  const STEEL = new THREE.Color(0xc9d1d8)
  const SLEEP = new THREE.Color(0x8d979f)
  const limit = (v: number) => Math.max(-JOINT_LIMIT, Math.min(JOINT_LIMIT, v))

  return {
    group,
    studio: day.texture,
    follow(points, backs, length) {
      path = points
      total = length
      turns = points.map((_, i) => {
        const t = points[Math.min(points.length - 1, i + 1)]!.clone().sub(points[Math.max(0, i - 1)]!).normalize()
        const b = backs[i]!.clone().addScaledVector(t, -backs[i]!.dot(t)).normalize()
        return Q().setFromRotationMatrix(m.makeBasis(V().crossVectors(t, b), b, t.negate()))
      })
    },
    ride(dist, t, amp, pose) {
      const last = path.length - 1
      for (let j = 0; j < BONES; j++) {
        const x = Math.min(last - 1e-3, Math.max(0, ((dist - HEAD_LENGTH - (BONES - 1 - j) * LINK) / total) * last))
        const i = Math.floor(x)
        spots[j]!.lerpVectors(path[i]!, path[i + 1]!, x - i)
        laid[j]!.slerpQuaternions(turns[i]!, turns[i + 1]!, x - i)
        posed[j]!.copy(laid[j]!)
      }
      // Neck: forward kinematics from the last vertebra that still lies on the
      // path. It arches up, then levels off so the skull looks ahead.
      const from = BONES - 1 - NECK
      for (let j = from + 1; j < BONES; j++) {
        const f = (j - from) / NECK
        const arch = f < 0.55 ? 1.7 / (NECK * 0.55) : -0.95 / (NECK * 0.45)
        const sway = Math.sin(t * 0.42 - f * 1.4) * 0.05 * amp
        bend.setFromEuler(euler.set(limit(pose.lift * arch), limit((pose.turn + sway) / NECK), 0))
        posed[j]!.copy(laid[j - 1]!).invert().multiply(laid[j]!).premultiply(posed[j - 1]!).multiply(bend)
        fwdA.set(0, 0, -1).applyQuaternion(posed[j - 1]!)
        fwdB.set(0, 0, -1).applyQuaternion(posed[j]!)
        spots[j]!.copy(spots[j - 1]!).addScaledVector(fwdA.add(fwdB).normalize(), LINK)
      }
      for (let j = 0; j < BONES; j++) {
        const p = spots[j]!
        side.set(1, 0, 0).applyQuaternion(posed[j]!)
        back.set(0, 1, 0).applyQuaternion(posed[j]!)
        data.set([p.x, p.y, p.z, 1], j * 4)
        data.set([side.x, side.y, side.z, 0], (BONES + j) * 4)
        data.set([back.x, back.y, back.z, 0], (BONES * 2 + j) * 4)
      }
      bones.needsUpdate = true
      // The skull is carried whole by the last vertebra.
      head.matrix.compose(spots[BONES - 1]!, posed[BONES - 1]!, side.set(1, 1, 1))
      head.matrixWorldNeedsUpdate = true

      uniforms.uTime.value = t
      uniforms.uAmp.value = amp
      uniforms.uHood.value = pose.hood
      const climb = t % 16
      uniforms.uRise.value = amp > 0 && climb < 8 ? -0.2 + (climb / 8) * 1.4 : -1
      iris.emissiveIntensity = pose.awake * 0.85
      // A slow taste of the air now and then, once awake.
      const taste = (t + 5) % 9
      const out = amp * pose.awake * smooth(0, 0.35, taste) * (1 - smooth(1.2, 1.6, taste))
      tongue.visible = out > 0.02
      tongue.scale.set(0.8 + 0.2 * out, 1, 0.01 + 0.8 * out)
      tongue.rotation.x = Math.sin(taste * 11) * 0.22 * out
      for (const s of [skin, headSkin]) {
        s.color.lerpColors(SLEEP, STEEL, pose.awake)
      }
    },
    dispose() {
      group.traverse((o) => {
        const mesh = o as THREE_NS.Mesh
        mesh.geometry?.dispose()
        ;(mesh.material as THREE_NS.Material | undefined)?.dispose()
      })
      for (const x of [body.map, body.normalMap, face.map, face.normalMap, bones, day]) x.dispose()
    }
  }
}
