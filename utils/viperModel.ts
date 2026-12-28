/**
 * A polished steel snake, eyes shut, that forever glides through a small pocket
 * of space and returns to coil into the Entertrainer `e`.
 * The spine is derived from SNAKE_BODY_PATH (utils/brandMark.ts), so the 3D
 * animal and the flat mark always share one silhouette. Scales, closed lids
 * and all motion are generated here (no model download).
 */
import type * as THREE_NS from 'three'
import { brandCentreline } from '~/utils/brandSpine'

type Three = typeof THREE_NS

export interface Viper {
  group: THREE_NS.Group
  /** Distance along the ray to the body, or Infinity. */
  hit: (ray: THREE_NS.Ray) => number
  setTheme: (light: boolean) => void
  /** Swap the looping route for an open one of your own. Returns its length. */
  follow: (curve: THREE_NS.Curve<THREE_NS.Vector3>) => number
  /** Put the head at `dist` along the followed route. */
  ride: (dist: number, t: number, amp: number) => void
  /** The `e` resting coil, tail to head, for building routes that start there. */
  coil: () => THREE_NS.Vector3[]
  length: number
  /** t and dt in seconds, pace of travel, amp 0..1 motion strength, stir 0..1 */
  update: (t: number, dt: number, pace: number, amp: number, stir: number) => void
  dispose: () => void
}

const BODY_RADIUS = 0.175
/** At scale 1 the body never leaves this radius around the screen centre. */
export const VIPER_REACH = 1.74
/** Half extent of the pocket the route winds through. */
const POCKET = 1.45
const TEX_W = 4096
const TEX_H = 512
/** Fraction of the spine occupied by the head. */
const HEAD_FROM = 0.925

const smooth = (a: number, b: number, x: number) => {
  const t = Math.min(1, Math.max(0, (x - a) / (b - a)))
  return t * t * (3 - 2 * t)
}

/** Piecewise linear lookup through [position, value] pairs. */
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

/** The `e` as a 3D spine, ordered tail to head. */
function brandSpine(THREE: Three) {
  const v = brandCentreline().map(([x, y]) => new THREE.Vector3((x - 120) / 74, (120 - y) / 74, 0))
  return new THREE.CatmullRomCurve3(v, false, 'centripetal')
}

function seeded(seed: number) {
  return () => {
    seed = (seed * 16807) % 2147483647
    return seed / 2147483647
  }
}

/** Albedo and normal maps: smooth overlapping scales and belly scutes. */
function scaleTextures(THREE: Three) {
  const make = () => {
    const c = document.createElement('canvas')
    c.width = TEX_W
    c.height = TEX_H
    return c
  }
  const albedo = make()
  const height = make()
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
  const headX = HEAD_FROM * TEX_W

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
      if (d < 0.7 && x < headX) tone = 208 + rand() * 10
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

  // Sobel pass turns the height canvas into a tangent-space normal map.
  const src = h.getImageData(0, 0, TEX_W, TEX_H).data
  const normal = make()
  const nctx = normal.getContext('2d')!
  const out = nctx.createImageData(TEX_W, TEX_H)
  const at = (x: number, y: number) => src[(((y + TEX_H) % TEX_H) * TEX_W + ((x + TEX_W) % TEX_W)) * 4]! / 255
  for (let y = 0; y < TEX_H; y++) {
    for (let x = 0; x < TEX_W; x++) {
      const dx = (at(x + 1, y) - at(x - 1, y)) * 1.7
      const dy = (at(x, y + 1) - at(x, y - 1)) * 1.7
      const len = Math.hypot(dx, dy, 1)
      const i = (y * TEX_W + x) * 4
      out.data[i] = (-dx / len * 0.5 + 0.5) * 255
      out.data[i + 1] = (dy / len * 0.5 + 0.5) * 255
      out.data[i + 2] = (1 / len * 0.5 + 0.5) * 255
      out.data[i + 3] = 255
    }
  }
  nctx.putImageData(out, 0, 0)

  const map = new THREE.CanvasTexture(albedo)
  map.colorSpace = THREE.SRGBColorSpace
  const normalMap = new THREE.CanvasTexture(normal)
  for (const t of [map, normalMap]) {
    t.anisotropy = 8
    t.wrapS = THREE.ClampToEdgeWrapping
    t.wrapT = THREE.RepeatWrapping
  }
  return { map, normalMap }
}

/**
 * The studio the steel mirrors: bright sky, a crisp horizon, a dark floor and
 * a few long softboxes. Reflections of these are what read as polished metal.
 */
function studio(THREE: Three, renderer: THREE_NS.WebGLRenderer, light: boolean) {
  const c = document.createElement('canvas')
  c.width = 1024
  c.height = 512
  const x = c.getContext('2d')!
  const sky = x.createLinearGradient(0, 0, 0, 512)
  const stops: Array<[number, string]> = light
    ? [[0, '#f7f2e4'], [0.3, '#c3d4df'], [0.49, '#eef1f2'], [0.53, '#2a333f'], [0.72, '#4a5663'], [0.88, '#b69a80'], [1, '#e8e1cf']]
    : [[0, '#8fa9ba'], [0.3, '#2c3a47'], [0.49, '#d3dde4'], [0.53, '#090b0e'], [0.72, '#1b2129'], [0.88, '#6b4c38'], [1, '#17181b']]
  for (const [at, color] of stops) sky.addColorStop(at, color)
  x.fillStyle = sky
  x.fillRect(0, 0, 1024, 512)
  x.filter = 'blur(5px)'
  x.fillStyle = '#ffffff'
  for (const [left, top, w, h] of [[90, 70, 46, 190], [360, 40, 230, 34], [700, 95, 30, 170], [830, 120, 110, 46], [560, 318, 200, 10]] as const) {
    x.fillRect(left, top, w, h)
  }
  x.fillStyle = light ? '#1c232d' : '#000000'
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

export function createViper(THREE: Three, renderer: THREE_NS.WebGLRenderer): Viper {
  const brand = brandSpine(THREE)
  /** Body length: exactly the `e` spine, so the coil closes on the brand mark. */
  const LENGTH = brand.getLength()
  const group = new THREE.Group()
  const SEG = 760
  const RAD = 72

  const headT = (u: number) => (u - HEAD_FROM) / (1 - HEAD_FROM)

  // Half width and half height of the cross-section along the body.
  const size = (u: number): [number, number] => {
    if (u <= HEAD_FROM) {
      const r = BODY_RADIUS * ramp([[0, 0.03], [0.1, 0.28], [0.34, 0.86], [0.56, 1], [0.76, 0.86], [0.87, 0.62], [HEAD_FROM, 0.64]], u)
      return [r, r * 0.9]
    }
    const t = headT(u)
    const round = t > 0.86 ? Math.sqrt(Math.max(0, 1 - ((t - 0.86) / 0.14) ** 2)) : 1
    const w = ramp([[0, 0.64], [0.2, 0.9], [0.42, 1.04], [0.66, 0.9], [0.86, 0.68], [1, 0.58]], t)
    const h = ramp([[0, 0.576], [0.36, 0.7], [0.62, 0.62], [0.86, 0.48], [1, 0.42]], t)
    return [BODY_RADIUS * w * round, BODY_RADIUS * h * round]
  }

  /**
   * Surface point of a perfectly straight snake: x across, y up, z = -length
   * travelled from the tail. The vertex shader bends this along the path.
   */
  const surface = (u: number, th: number) => {
    const [w, h] = size(u)
    const s = Math.sin(th)
    const c = Math.cos(th)
    let up = c * h * (c < 0 ? 0.72 : 1)
    let across = s * w
    if (u > HEAD_FROM) {
      // Soft domes where the eyes are shut.
      const t = headT(u)
      const lid = Math.exp(-(((t - 0.6) / 0.11) ** 2) - (((Math.abs(th) - 0.6) / 0.28) ** 2))
      up += lid * 0.016
      across *= 1 + lid * 0.05
    } else {
      up += Math.exp(-((Math.atan2(s, c) / 0.28) ** 2)) * h * 0.05
    }
    return new THREE.Vector3(across, up, -u * LENGTH)
  }

  const count = (SEG + 1) * (RAD + 1)
  const pos = new Float32Array(count * 3)
  const uv = new Float32Array(count * 2)
  const index: number[] = []
  let k = 0
  for (let i = 0; i <= SEG; i++) {
    const u = i / SEG
    for (let j = 0; j <= RAD; j++) {
      const p = surface(u, (j / RAD - 0.5) * Math.PI * 2)
      pos.set([p.x, p.y, p.z], k * 3)
      uv.set([u, j / RAD], k * 2)
      k++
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

  /* ── The winding route ─────────────────────────────────────── */

  const SAMPLES = 4096
  const data = new Float32Array(SAMPLES * 3 * 4)
  const pathTex = new THREE.DataTexture(data, SAMPLES, 3, THREE.RGBAFormat, THREE.FloatType)
  const UP = new THREE.Vector3(0, 0, 1)
  let loop = LENGTH * 3
  let travelled = LENGTH

  const uniforms = {
    uPath: { value: pathTex },
    uHead: { value: 0 },
    uBody: { value: 0 },
    uLength: { value: LENGTH },
    uTime: { value: 0 },
    uAmp: { value: 0 },
    uStir: { value: 0 },
    uRise: { value: -1 }
  }

  /**
   * One closed route: the brand `e`, then up out of its heart, a slow loop
   * through depth inside the pocket, and back in at the tail to coil again.
   */
  function layout() {
    const e = brand.getSpacedPoints(120)
    e.forEach((p, i) => { p.z = smooth(0.82, 1, i / 120) * 0.3 })
    const at = (x: number, y: number, z: number) => new THREE.Vector3(x * POCKET, y * POCKET, z)
    const heart = e[e.length - 1]!
    const route = new THREE.CatmullRomCurve3([
      ...e,
      new THREE.Vector3(heart.x - 0.5, heart.y - 0.1, 0.65),
      at(-0.78, -0.08, 0.95),
      at(-0.82, 0.46, 0.35),
      at(-0.42, 0.82, -0.6),
      at(0.22, 0.86, -1.15),
      at(0.76, 0.48, -0.75),
      at(0.9, -0.1, 0.25),
      at(0.7, -0.6, 0.85),
      at(0.3, -0.9, 0.35),
      new THREE.Vector3(0.3, -1.4, -0.06)
    ], true, 'centripetal')
    route.arcLengthDivisions = 3000
    const points = route.getSpacedPoints(SAMPLES).slice(0, SAMPLES)
    loop = route.getLength()

    // Round off joins in the route: a polished body shows any change of slope.
    const ease = (axis: 'x' | 'y' | 'z', reach: number) => {
      for (let pass = 0; pass < 3; pass++) {
        const was = points.map((p) => p[axis])
        for (let i = 0; i < SAMPLES; i++) {
          let sum = 0
          for (let o = -reach; o <= reach; o++) sum += was[(i + o + SAMPLES) % SAMPLES]!
          points[i]![axis] = sum / (reach * 2 + 1)
        }
      }
    }
    ease('x', 6)
    ease('y', 6)
    ease('z', 28)

    // The S-curves live in the route, so the body follows its head through them.
    const bent = points.map((p, i) => {
      const d = (i / SAMPLES) * loop
      const free = smooth(LENGTH + 0.2, LENGTH + 1.6, d) * (1 - smooth(loop - 1.8, loop - 0.5, d))
      const t = points[(i + 1) % SAMPLES]!.clone().sub(points[(i + SAMPLES - 1) % SAMPLES]!).normalize()
      const side = new THREE.Vector3().crossVectors(t, UP).normalize()
      return p.clone().addScaledVector(side, Math.sin(d * 3) * 0.06 * free)
    })
    for (let i = 0; i < SAMPLES; i++) {
      const p = bent[i]!
      const t = bent[(i + 1) % SAMPLES]!.clone().sub(bent[(i + SAMPLES - 1) % SAMPLES]!).normalize()
      const side = new THREE.Vector3().crossVectors(t, UP).normalize()
      const up = new THREE.Vector3().crossVectors(side, t).normalize()
      data.set([p.x, p.y, p.z, 1], i * 4)
      data.set([side.x, side.y, side.z, 0], (SAMPLES + i) * 4)
      data.set([up.x, up.y, up.z, 0], (SAMPLES * 2 + i) * 4)
    }
    pathTex.needsUpdate = true
    uniforms.uBody.value = LENGTH / loop
  }

  /** Bends any geometry authored in straight-snake space along the route. */
  const bend = <T extends THREE_NS.Material>(material: T, glow: boolean) => {
    material.onBeforeCompile = (shader) => {
      Object.assign(shader.uniforms, uniforms)
      shader.vertexShader = shader.vertexShader
        .replace('#include <common>', `#include <common>
          uniform highp sampler2D uPath;
          uniform float uHead, uBody, uLength, uTime, uAmp, uStir;
          varying float vAlong;
          vec3 pathRow(float s, int row) {
            float x = fract(s) * ${SAMPLES}.0;
            int i = int(x);
            float f = fract(x);
            vec3 a = texelFetch(uPath, ivec2((i + ${SAMPLES} - 1) % ${SAMPLES}, row), 0).xyz;
            vec3 b = texelFetch(uPath, ivec2(i, row), 0).xyz;
            vec3 c = texelFetch(uPath, ivec2((i + 1) % ${SAMPLES}, row), 0).xyz;
            vec3 d = texelFetch(uPath, ivec2((i + 2) % ${SAMPLES}, row), 0).xyz;
            return b + 0.5 * f * (c - a + f * (2.0 * a - 5.0 * b + 4.0 * c - d + f * (3.0 * (b - c) + d - a)));
          }`)
        .replace('#include <beginnormal_vertex>', `
          float aU = clamp(-position.z / uLength, 0.0, 1.0);
          float s = uHead - (1.0 - aU) * uBody;
          vec3 side = normalize(pathRow(s, 1));
          vec3 up = normalize(pathRow(s, 2));
          vec3 ahead = cross(up, side);
          vec3 objectNormal = side * normal.x + up * normal.y - ahead * normal.z;`)
        .replace('#include <begin_vertex>', `
          // Slow breath that rolls from the chest toward the tail.
          float phase = uTime * 1.25 - (1.0 - aU) * 2.2;
          float breath = sin(phase + 0.55 * sin(phase));
          float chest = smoothstep(0.12, 0.5, aU) * (1.0 - smoothstep(0.62, 0.86, aU));
          float ripple = pow(max(0.0, sin(aU * 17.0 - uTime * 0.7)), 6.0);
          vec2 ring = position.xy * (1.0 + (breath * 0.1 * chest + ripple * 0.06 * chest) * uAmp);
          float free = smoothstep(0.02, 0.14, aU) * (1.0 - smoothstep(0.72, 0.84, aU));
          float shift = sin(aU * 19.0 - uTime * 0.8) * 0.014 + sin(aU * 34.0 - uTime * 6.0) * 0.035 * uStir;
          float tail = 1.0 - smoothstep(0.02, 0.26, aU);
          shift = shift * free + sin(uTime * 1.6 - aU * 30.0) * 0.055 * tail * tail;
          vec3 transformed = pathRow(s, 0) + side * (ring.x + shift * uAmp) + up * ring.y;
          // The raised crown lifts a little with each breath.
          transformed.z += (breath * 0.018 + uStir * 0.07) * uAmp * smoothstep(0.8, ${HEAD_FROM.toFixed(3)}, aU);
          vAlong = aU;`)
      if (!glow) return
      // A quiet light that climbs from the root of the spine to the crown,
      // passing through seven colours on the way.
      shader.fragmentShader = shader.fragmentShader
        .replace('#include <common>', `#include <common>
          uniform float uRise;
          varying float vAlong;
          vec3 seven(float x) {
            vec3 c[7] = vec3[7](vec3(1.0, 0.08, 0.05), vec3(1.0, 0.4, 0.02), vec3(1.0, 0.82, 0.08),
              vec3(0.1, 0.85, 0.3), vec3(0.05, 0.55, 1.0), vec3(0.22, 0.2, 1.0), vec3(0.65, 0.25, 1.0));
            float f = clamp(x, 0.0, 1.0) * 6.0;
            int i = int(min(f, 5.0));
            return mix(c[i], c[i + 1], f - float(i));
          }`)
        .replace('#include <opaque_fragment>', `
          float band = exp(-pow((vAlong - uRise) / 0.075, 2.0));
          outgoingLight = mix(outgoingLight, seven(vAlong), band * 0.14);
          #include <opaque_fragment>`)
    }
    return material
  }

  const { map, normalMap } = scaleTextures(THREE)
  // Polished steel: a true mirror metal that takes its colour from the studio.
  const day = studio(THREE, renderer, true)
  const night = studio(THREE, renderer, false)
  const skin = bend(new THREE.MeshPhysicalMaterial({
    color: 0xd3dae2,
    metalness: 1,
    roughness: 0.17,
    clearcoat: 0.7,
    clearcoatRoughness: 0.08,
    map,
    normalMap,
    normalScale: new THREE.Vector2(0.22, 0.22),
    envMap: day.texture,
    envMapIntensity: 1.15
  }), true)
  const lidMat = bend(new THREE.MeshLambertMaterial({ color: 0x000000, emissive: 0x15181d, toneMapped: false }), false)

  const parts: THREE_NS.BufferGeometry[] = [geo]
  const addPart = (g: THREE_NS.BufferGeometry, m: THREE_NS.Material) => {
    const mesh = new THREE.Mesh(g, m)
    mesh.frustumCulled = false
    group.add(mesh)
  }
  addPart(geo, skin)

  for (const sign of [-1, 1]) {
    // A shut eye: one gentle downturned seam across each dome.
    const seam = Array.from({ length: 12 }, (_, i) => {
      const a = i / 11
      const u = HEAD_FROM + (1 - HEAD_FROM) * (0.5 + 0.22 * a)
      const q = surface(u, sign * (0.48 + 0.26 * 4 * a * (1 - a)))
      return q.add(new THREE.Vector3(q.x, q.y, 0).normalize().multiplyScalar(0.009))
    })
    const lid = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(seam), 24, 0.0095, 8, false)
    const n = surface(HEAD_FROM + (1 - HEAD_FROM) * 0.87, sign * 0.72)
    const nostril = new THREE.SphereGeometry(0.011, 10, 8).translate(n.x, n.y, n.z)
    for (const g of [lid, nostril]) {
      parts.push(g)
      addPart(g, lidMat)
    }
  }

  layout()

  const probe = new THREE.Vector3()

  return {
    group,
    hit(ray) {
      let best = Infinity
      for (let i = 0; i <= 70; i++) {
        const u = i / 70
        const d = travelled - (1 - u) * LENGTH
        const s = Math.floor(((((d / loop) % 1) + 1) % 1) * SAMPLES)
        probe.set(data[s * 4]!, data[s * 4 + 1]!, data[s * 4 + 2]!).applyMatrix4(group.matrixWorld)
        const reach = Math.max(0.07, size(u)[0] * 1.4) * group.scale.x
        if (ray.distanceSqToPoint(probe) < reach * reach) best = Math.min(best, ray.origin.distanceTo(probe))
      }
      return best
    },
    length: LENGTH,
    coil: () => brand.getSpacedPoints(90),
    follow(curve) {
      const points = curve.getSpacedPoints(SAMPLES - 1)
      loop = curve.getLength()
      // Carry the back of the snake along the route without ever flipping it.
      const up = new THREE.Vector3(0, 0, 1)
      const sky = new THREE.Vector3(0, 1, 0)
      for (let i = 0; i < SAMPLES; i++) {
        const t = points[Math.min(SAMPLES - 1, i + 1)]!.clone().sub(points[Math.max(0, i - 1)]!).normalize()
        const d = (i / (SAMPLES - 1)) * loop
        up.lerp(sky, smooth(LENGTH, LENGTH + 8, d) * 0.06)
        up.addScaledVector(t, -up.dot(t)).normalize()
        const side = new THREE.Vector3().crossVectors(t, up).normalize()
        const p = points[i]!
        data.set([p.x, p.y, p.z, 1], i * 4)
        data.set([side.x, side.y, side.z, 0], (SAMPLES + i) * 4)
        data.set([up.x, up.y, up.z, 0], (SAMPLES * 2 + i) * 4)
      }
      pathTex.needsUpdate = true
      uniforms.uBody.value = LENGTH / loop
      return loop
    },
    ride(dist, t, amp) {
      travelled = Math.min(loop - 0.05, Math.max(LENGTH + (loop / SAMPLES) * 3, dist))
      uniforms.uHead.value = travelled / loop
      uniforms.uTime.value = t
      uniforms.uAmp.value = amp
      uniforms.uStir.value = 0
      const climb = (t + 9) % 14
      uniforms.uRise.value = amp > 0 && climb < 6 ? -0.15 + (climb / 6) * 1.3 : -1
    },
    setTheme(light) {
      skin.envMap = light ? day.texture : night.texture
    },
    update(t, dt, pace, amp, stir) {
      // Never still: it creeps while coiled as the `e`, then glides out.
      if (amp === 0) travelled = LENGTH
      else {
        const gap = Math.abs(((((travelled - LENGTH) % loop) + loop * 1.5) % loop) - loop / 2)
        travelled = (travelled + dt * pace * (0.06 + 0.2 * smooth(0, 3, gap))) % loop
      }
      uniforms.uHead.value = travelled / loop
      uniforms.uTime.value = t
      uniforms.uAmp.value = amp
      uniforms.uStir.value = stir
      // Every fourteen seconds the light makes one unhurried ascent.
      const climb = (t + 9) % 14
      uniforms.uRise.value = amp > 0 && climb < 6 ? -0.15 + (climb / 6) * 1.3 : -1
    },
    dispose() {
      for (const g of parts) g.dispose()
      for (const m of [skin, lidMat]) m.dispose()
      for (const t of [map, normalMap, pathTex, day, night]) t.dispose()
    }
  }
}
