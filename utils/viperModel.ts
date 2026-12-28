/**
 * Procedural pit viper coiled into the Entertrainer `e`.
 * The spine is derived from SNAKE_BODY_PATH (utils/brandMark.ts), so the 3D
 * animal and the flat mark always share one silhouette. Scales, saddle
 * pattern, eyes and tongue are all generated here (no model download).
 */
import type * as THREE_NS from 'three'
import { SNAKE_BODY_PATH } from '~/utils/brandMark'

type Three = typeof THREE_NS

export interface Viper {
  group: THREE_NS.Group
  /** Low-poly stand-in used for pointer hit testing. */
  hit: THREE_NS.Mesh
  setTheme: (light: boolean) => void
  /** t in seconds, amp 0..1 motion strength, look -1..1, flick 0..1 */
  update: (t: number, amp: number, lookX: number, lookY: number, flick: number) => void
  dispose: () => void
}

const BODY_RADIUS = 0.163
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

/** Midline of the two edges of the brand outline, ordered tail to head. */
function brandSpine(THREE: Three) {
  const nums = (SNAKE_BODY_PATH.match(/-?\d+(\.\d+)?/g) ?? []).map(Number)
  const pts: Array<[number, number]> = []
  for (let i = 0; i + 1 < nums.length; i += 2) pts.push([nums[i]!, nums[i + 1]!])
  // The outline runs out along one edge to the tail tip (lowest point), then back.
  let tip = 0
  for (let i = 1; i < pts.length; i++) if (pts[i]![1] > pts[tip]![1]) tip = i
  const edgeA = pts.slice(0, tip + 1)
  const edgeB = pts.slice(tip + 1)
  const mid = edgeA.map(([ax, ay]) => {
    let best = Infinity
    let bx = ax
    let by = ay
    for (let i = 0; i + 1 < edgeB.length; i++) {
      const [px, py] = edgeB[i]!
      const [qx, qy] = edgeB[i + 1]!
      const dx = qx - px
      const dy = qy - py
      const k = Math.min(1, Math.max(0, ((ax - px) * dx + (ay - py) * dy) / (dx * dx + dy * dy || 1)))
      const cx = px + dx * k
      const cy = py + dy * k
      const d = (ax - cx) ** 2 + (ay - cy) ** 2
      if (d < best) { best = d; bx = cx; by = cy }
    }
    return [(ax + bx) / 2, (ay + by) / 2] as [number, number]
  })
  for (let pass = 0; pass < 6; pass++) {
    for (let i = 1; i < mid.length - 1; i++) {
      mid[i] = [
        (mid[i - 1]![0] + mid[i]![0] * 2 + mid[i + 1]![0]) / 4,
        (mid[i - 1]![1] + mid[i]![1] * 2 + mid[i + 1]![1]) / 4
      ]
    }
  }
  const v = mid.reverse().map(([x, y]) => new THREE.Vector3((x - 111) / 70, (121 - y) / 70, 0))
  // Head end: carry on past the crossbar toward the left.
  const head = v[v.length - 1]!
  v.push(new THREE.Vector3(head.x - 0.13, head.y, 0), new THREE.Vector3(head.x - 0.27, head.y - 0.02, 0))
  return new THREE.CatmullRomCurve3(v, false, 'centripetal')
}

function seeded(seed: number) {
  return () => {
    seed = (seed * 16807) % 2147483647
    return seed / 2147483647
  }
}

/** Albedo and normal maps: keeled dorsal scales, saddle blotches, belly scutes. */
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

  a.fillStyle = '#101113'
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
      let tone = 74 + rand() * 30
      if (d < 0.66) tone = 24 + rand() * 16
      else if (d < 0.86) tone = 150 + rand() * 46
      else if (across > 0.56 && rand() > 0.6) tone = 34
      if (x > headX) {
        // Dark eye stripe and pale lip scales on the head.
        const side = Math.abs(y / TEX_H - 0.5)
        tone = 56 + rand() * 34
        if (side > 0.2 && side < 0.27) tone = 18
        else if (side >= 0.27) tone = 168 + rand() * 40
        else if (side < 0.05) tone *= 0.75
      }
      const shape = (ctx: CanvasRenderingContext2D) => {
        ctx.beginPath()
        ctx.moveTo(x - cellW * 0.66, y)
        ctx.quadraticCurveTo(x - cellW * 0.2, y - cellH * 0.82, x + cellW * 0.66, y)
        ctx.quadraticCurveTo(x - cellW * 0.2, y + cellH * 0.82, x - cellW * 0.66, y)
        ctx.closePath()
      }
      shape(a)
      a.fillStyle = `rgb(${tone | 0},${tone | 0},${(tone * 1.04) | 0})`
      a.fill()
      a.lineWidth = 1.4
      a.strokeStyle = 'rgba(0,0,0,0.75)'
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
      h.strokeStyle = '#fff'
      h.lineWidth = 1.8
      h.stroke()
    }
  }

  // Ventral scutes: broad pale plates across the underside.
  const bellyH = TEX_H * 0.13
  for (let x = 0; x < TEX_W; x += 21) {
    for (const top of [0, TEX_H - bellyH]) {
      const tone = 122 + rand() * 26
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

function eyeTexture(THREE: Three) {
  const c = document.createElement('canvas')
  c.width = c.height = 128
  const x = c.getContext('2d')!
  const g = x.createRadialGradient(64, 64, 4, 64, 64, 64)
  g.addColorStop(0, '#ffe27a')
  g.addColorStop(0.55, '#d99a0c')
  g.addColorStop(1, '#3a2602')
  x.fillStyle = g
  x.fillRect(0, 0, 128, 128)
  x.fillStyle = '#050403'
  x.beginPath()
  x.ellipse(64, 64, 9, 46, 0, 0, Math.PI * 2)
  x.fill()
  x.fillStyle = 'rgba(255,255,255,0.92)'
  x.beginPath()
  x.arc(48, 42, 8, 0, Math.PI * 2)
  x.fill()
  const t = new THREE.CanvasTexture(c)
  t.colorSpace = THREE.SRGBColorSpace
  return t
}

export function createViper(THREE: Three): Viper {
  const curve = brandSpine(THREE)
  const group = new THREE.Group()
  const SEG = 760
  const RAD = 96
  const UP = new THREE.Vector3(0, 0, 1)

  // Raise the head off the coil toward the viewer.
  const centre = (u: number) => {
    const p = curve.getPointAt(u)
    p.z += smooth(0.82, 0.96, u) * 0.42
    p.z += Math.sin(u * 22) * 0.012 - (1 - u) * 0.06
    return p
  }

  const headT = (u: number) => (u - HEAD_FROM) / (1 - HEAD_FROM)

  // Half width and half height of the cross-section along the body.
  const size = (u: number): [number, number] => {
    if (u <= HEAD_FROM) {
      const r = BODY_RADIUS * ramp([[0, 0.03], [0.1, 0.28], [0.34, 0.86], [0.56, 1], [0.76, 0.86], [0.87, 0.62], [HEAD_FROM, 0.64]], u)
      return [r, r * 0.9]
    }
    const t = headT(u)
    const round = t > 0.86 ? Math.sqrt(Math.max(0, 1 - ((t - 0.86) / 0.14) ** 2)) : 1
    const w = ramp([[0, 0.64], [0.16, 1.02], [0.36, 1.34], [0.62, 0.92], [0.86, 0.6], [1, 0.52]], t)
    const h = ramp([[0, 0.576], [0.36, 0.72], [0.62, 0.58], [0.86, 0.42], [1, 0.38]], t)
    return [BODY_RADIUS * w * round, BODY_RADIUS * h * round]
  }

  const frame = (u: number) => {
    const e = 0.0015
    const tangent = centre(Math.min(1, u + e)).sub(centre(Math.max(0, u - e))).normalize()
    const side = new THREE.Vector3().crossVectors(tangent, UP).normalize()
    const up = new THREE.Vector3().crossVectors(side, tangent).normalize()
    return { p: centre(u), side, up, tangent }
  }

  /** Surface point at spine position u and angle th (0 = top of the back). */
  const surface = (u: number, th: number, f = frame(u)) => {
    const [w, h] = size(u)
    let s = Math.sin(th)
    let c = Math.cos(th)
    // Vipers have a flat belly and a flat crown.
    const onHead = u > HEAD_FROM
    let up = c * h * (c < 0 ? 0.72 : 1)
    if (onHead && c > 0) {
      up = Math.sign(c) * Math.pow(c, 1.35) * h
      s = Math.sign(s) * Math.pow(Math.abs(s), 0.82)
    }
    let across = s * w
    if (onHead) {
      // Brow ridge shading each eye.
      const t = headT(u)
      const brow = Math.exp(-(((t - 0.6) / 0.13) ** 2) - (((Math.abs(th) - 0.3) / 0.18) ** 2))
      up += brow * 0.03
      across *= 1 + brow * 0.08
    } else {
      up += Math.exp(-((Math.atan2(Math.sin(th), c) / 0.28) ** 2)) * h * 0.07
    }
    return f.p.clone().addScaledVector(f.side, across).addScaledVector(f.up, up)
  }

  const count = (SEG + 1) * (RAD + 1)
  const pos = new Float32Array(count * 3)
  const ctr = new Float32Array(count * 3)
  const uv = new Float32Array(count * 2)
  const along = new Float32Array(count)
  const index: number[] = []
  let k = 0
  for (let i = 0; i <= SEG; i++) {
    const u = i / SEG
    const f = frame(u)
    for (let j = 0; j <= RAD; j++) {
      const th = (j / RAD - 0.5) * Math.PI * 2
      const p = surface(u, th, f)
      pos.set([p.x, p.y, p.z], k * 3)
      ctr.set([f.p.x, f.p.y, f.p.z], k * 3)
      uv.set([u, j / RAD], k * 2)
      along[k] = u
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
  geo.setAttribute('aCentre', new THREE.BufferAttribute(ctr, 3))
  geo.setAttribute('aU', new THREE.BufferAttribute(along, 1))
  geo.setIndex(index)
  geo.computeVertexNormals()

  const { map, normalMap } = scaleTextures(THREE)
  const uniforms = {
    uTime: { value: 0 },
    uAmp: { value: 0 },
    uHead: { value: new THREE.Vector3() }
  }
  const skin = new THREE.MeshPhysicalMaterial({
    map,
    normalMap,
    normalScale: new THREE.Vector2(1.1, 1.1),
    roughness: 0.46,
    metalness: 0.08,
    clearcoat: 0.35,
    clearcoatRoughness: 0.38
  })
  skin.onBeforeCompile = (shader) => {
    Object.assign(shader.uniforms, uniforms)
    shader.vertexShader = shader.vertexShader
      .replace('#include <common>', `#include <common>
        attribute vec3 aCentre; attribute float aU;
        uniform float uTime; uniform float uAmp; uniform vec3 uHead;`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>
        float belly = smoothstep(0.2, 0.5, aU) * (1.0 - smoothstep(0.6, 0.85, aU));
        transformed += (position - aCentre) * sin(uTime * 1.5) * 0.045 * belly * uAmp;
        float tail = 1.0 - smoothstep(0.02, 0.3, aU);
        transformed.xy += vec2(sin(uTime * 1.3 + aU * 26.0), cos(uTime * 1.1 + aU * 21.0)) * 0.035 * tail * uAmp;
        transformed.z += sin(uTime * 1.7 - aU * 40.0) * 0.012 * uAmp * (1.0 - smoothstep(0.8, 0.9, aU));
        transformed += uHead * smoothstep(0.8, ${HEAD_FROM.toFixed(3)}, aU);`)
  }
  const body = new THREE.Mesh(geo, skin)
  body.frustumCulled = false
  body.castShadow = true
  body.receiveShadow = true
  group.add(body)

  // Eyes and tongue ride in one group that follows the head offset.
  const head = new THREE.Group()
  group.add(head)

  const iris = eyeTexture(THREE)
  const eyeMat = new THREE.MeshPhysicalMaterial({
    map: iris,
    emissiveMap: iris,
    emissive: 0xffffff,
    emissiveIntensity: 0.4,
    roughness: 0.06,
    clearcoat: 1
  })
  const eyeGeo = new THREE.SphereGeometry(0.033, 32, 24)
  const eyeU = HEAD_FROM + (1 - HEAD_FROM) * 0.6
  const eyeFrame = frame(eyeU)
  for (const sign of [-1, 1]) {
    const eye = new THREE.Mesh(eyeGeo, eyeMat)
    const p = surface(eyeU, sign * 0.72, eyeFrame)
    const out = p.clone().sub(eyeFrame.p).normalize()
    eye.position.copy(p).addScaledVector(out, 0.012)
    // Turn the iris (centred on +X of the sphere's UVs) outward and a touch toward the viewer.
    const gaze = out.clone().multiplyScalar(0.55).addScaledVector(UP, 0.75).addScaledVector(eyeFrame.tangent, 0.25).normalize()
    const right = new THREE.Vector3().crossVectors(gaze, eyeFrame.tangent).normalize()
    const top = new THREE.Vector3().crossVectors(right, gaze).normalize()
    eye.quaternion.setFromRotationMatrix(new THREE.Matrix4().makeBasis(gaze, right, top.negate()))
    head.add(eye)
  }

  const nostrilGeo = new THREE.SphereGeometry(0.011, 10, 8)
  const nostrilMat = new THREE.MeshBasicMaterial({ color: 0x020203 })
  const snoutU = HEAD_FROM + (1 - HEAD_FROM) * 0.87
  for (const sign of [-1, 1]) {
    const n = new THREE.Mesh(nostrilGeo, nostrilMat)
    n.position.copy(surface(snoutU, sign * 0.72))
    head.add(n)
  }

  const tip = frame(1)
  const tongueMat = new THREE.MeshStandardMaterial({ color: 0xff4d2a, roughness: 0.35, emissive: 0x3a0a02 })
  const tongue = new THREE.Group()
  const stemCurve = new THREE.LineCurve3(new THREE.Vector3(0, 0, 0), new THREE.Vector3(0.2, 0, 0))
  const stemGeo = new THREE.TubeGeometry(stemCurve, 4, 0.011, 8, false)
  tongue.add(new THREE.Mesh(stemGeo, tongueMat))
  const forkGeos: THREE_NS.BufferGeometry[] = []
  for (const sign of [-1, 1]) {
    const fork = new THREE.TubeGeometry(
      new THREE.QuadraticBezierCurve3(
        new THREE.Vector3(0.2, 0, 0),
        new THREE.Vector3(0.25, sign * 0.012, 0),
        new THREE.Vector3(0.3, sign * 0.055, 0)
      ), 10, 0.0075, 6, false)
    forkGeos.push(fork)
    tongue.add(new THREE.Mesh(fork, tongueMat))
  }
  tongue.position.copy(tip.p).addScaledVector(tip.tangent, -0.03)
  tongue.quaternion.setFromUnitVectors(new THREE.Vector3(1, 0, 0), tip.tangent)
  head.add(tongue)

  const hitGeo = new THREE.TubeGeometry(curve, 90, BODY_RADIUS * 1.15, 8, false)
  const hit = new THREE.Mesh(hitGeo, new THREE.MeshBasicMaterial())
  hit.visible = false
  group.add(hit)

  return {
    group,
    hit,
    setTheme(light) {
      skin.color.setHex(light ? 0xb9bcc4 : 0xffffff)
      skin.envMapIntensity = light ? 0.8 : 1.15
    },
    update(t, amp, lookX, lookY, flick) {
      uniforms.uTime.value = t
      uniforms.uAmp.value = amp
      const offset = uniforms.uHead.value
      offset.set(
        (lookX * 0.05 + Math.sin(t * 0.6) * 0.012) * amp,
        (lookY * 0.045 + Math.sin(t * 0.83) * 0.016) * amp,
        Math.sin(t * 0.47) * 0.03 * amp
      )
      head.position.copy(offset)
      // The tongue rests just inside the snout and darts out on flick.
      const out = Math.max(0.001, flick)
      tongue.scale.set(out, 1, 1)
      tongue.visible = flick > 0.02
    },
    dispose() {
      for (const g of [geo, eyeGeo, nostrilGeo, stemGeo, hitGeo, ...forkGeos]) g.dispose()
      for (const m of [skin, eyeMat, nostrilMat, tongueMat, hit.material as THREE_NS.Material]) m.dispose()
      for (const t of [map, normalMap, iris]) t.dispose()
    }
  }
}
