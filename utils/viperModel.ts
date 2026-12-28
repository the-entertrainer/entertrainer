/**
 * A sleeping, polished-metal snake coiled into the Entertrainer `e`.
 * The spine is derived from SNAKE_BODY_PATH (utils/brandMark.ts), so the 3D
 * animal and the flat mark always share one silhouette. Scales, closed lids
 * and all motion are generated here (no model download).
 */
import type * as THREE_NS from 'three'
import { SNAKE_BODY_PATH } from '~/utils/brandMark'

type Three = typeof THREE_NS

export interface Viper {
  group: THREE_NS.Group
  /** Low-poly stand-in used for pointer hit testing. */
  hit: THREE_NS.Mesh
  setTheme: (light: boolean) => void
  /** t in seconds, amp 0..1 motion strength, stir 0..1 when disturbed in its sleep */
  update: (t: number, amp: number, stir: number) => void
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

  a.fillStyle = '#8e9098'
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
      let tone = 196 + rand() * 40
      let warm = 1
      if (d < 0.7 && x < headX) { tone = 150 + rand() * 30; warm = 1.05 }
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
      a.strokeStyle = 'rgba(40,44,56,0.22)'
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

export function createViper(THREE: Three): Viper {
  const curve = brandSpine(THREE)
  const group = new THREE.Group()
  const SEG = 760
  const RAD = 96
  const UP = new THREE.Vector3(0, 0, 1)

  // The head is laid to rest on the coil beneath it.
  const centre = (u: number) => {
    const p = curve.getPointAt(u)
    p.z += smooth(0.82, 0.96, u) * 0.27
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
    const w = ramp([[0, 0.64], [0.2, 0.9], [0.42, 1.04], [0.66, 0.9], [0.86, 0.68], [1, 0.58]], t)
    const h = ramp([[0, 0.576], [0.36, 0.7], [0.62, 0.62], [0.86, 0.48], [1, 0.42]], t)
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
    const s = Math.sin(th)
    const c = Math.cos(th)
    const onHead = u > HEAD_FROM
    let up = c * h * (c < 0 ? 0.72 : 1)
    let across = s * w
    if (onHead) {
      // Soft domes where the eyes are shut.
      const t = headT(u)
      const lid = Math.exp(-(((t - 0.6) / 0.11) ** 2) - (((Math.abs(th) - 0.6) / 0.28) ** 2))
      up += lid * 0.016
      across *= 1 + lid * 0.05
    } else {
      up += Math.exp(-((Math.atan2(Math.sin(th), c) / 0.28) ** 2)) * h * 0.05
    }
    return f.p.clone().addScaledVector(f.side, across).addScaledVector(f.up, up)
  }

  const count = (SEG + 1) * (RAD + 1)
  const pos = new Float32Array(count * 3)
  const ctr = new Float32Array(count * 3)
  const uv = new Float32Array(count * 2)
  const sides = new Float32Array(count * 3)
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
      sides.set([f.side.x, f.side.y, f.side.z], k * 3)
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
  geo.setAttribute('aSide', new THREE.BufferAttribute(sides, 3))
  geo.setIndex(index)
  geo.computeVertexNormals()

  const { map, normalMap } = scaleTextures(THREE)
  const uniforms = {
    uTime: { value: 0 },
    uAmp: { value: 0 },
    uStir: { value: 0 },
    uHead: { value: new THREE.Vector3() }
  }
  const skin = new THREE.MeshPhysicalMaterial({
    map,
    normalMap,
    normalScale: new THREE.Vector2(0.45, 0.45),
    metalness: 1,
    roughness: 0.2,
    clearcoat: 1,
    clearcoatRoughness: 0.08,
    iridescence: 0.12,
    iridescenceIOR: 1.6
  })
  skin.onBeforeCompile = (shader) => {
    Object.assign(shader.uniforms, uniforms)
    shader.vertexShader = shader.vertexShader
      .replace('#include <common>', `#include <common>
        attribute vec3 aCentre; attribute vec3 aSide; attribute float aU;
        uniform float uTime; uniform float uAmp; uniform float uStir; uniform vec3 uHead;`)
      .replace('#include <begin_vertex>', `#include <begin_vertex>
        // Slow sleeping breath that rolls from the chest toward the tail.
        float phase = uTime * 1.25 - (1.0 - aU) * 2.2;
        float breath = sin(phase + 0.55 * sin(phase));
        float chest = smoothstep(0.12, 0.5, aU) * (1.0 - smoothstep(0.62, 0.86, aU));
        float ripple = pow(max(0.0, sin(aU * 17.0 - uTime * 0.7)), 6.0);
        transformed += (position - aCentre) * (breath * 0.11 * chest + ripple * 0.07 * chest) * uAmp;
        // Muscles shifting the coil as it sleeps.
        float free = smoothstep(0.02, 0.14, aU) * (1.0 - smoothstep(0.72, 0.84, aU));
        float slide = sin(aU * 19.0 - uTime * 0.8) * 0.02 + sin(aU * 8.0 + uTime * 0.45) * 0.014;
        transformed += aSide * (slide + sin(aU * 34.0 - uTime * 6.0) * 0.03 * uStir) * free * uAmp;
        // The tail tip curls and twitches now and then.
        float tail = 1.0 - smoothstep(0.02, 0.26, aU);
        float twitch = pow(max(0.0, sin(uTime * 0.55)), 14.0);
        transformed += aSide * sin(uTime * 7.0 - aU * 30.0) * 0.07 * tail * tail * twitch * uAmp;
        transformed += aSide * sin(uTime * 0.9 + aU * 24.0) * 0.045 * tail * uAmp;
        transformed += uHead * smoothstep(0.8, ${HEAD_FROM.toFixed(3)}, aU);`)
  }
  const body = new THREE.Mesh(geo, skin)
  body.frustumCulled = false
  body.castShadow = true
  body.receiveShadow = true
  group.add(body)

  // Lids and nostrils ride in one group that follows the head.
  const head = new THREE.Group()
  group.add(head)

  const lidMat = new THREE.MeshStandardMaterial({ color: 0x0b0c10, metalness: 0.6, roughness: 0.5 })
  const lidGeos: THREE_NS.BufferGeometry[] = []
  for (const sign of [-1, 1]) {
    // A shut eye: one gentle downturned seam across each dome.
    const pts = Array.from({ length: 12 }, (_, i) => {
      const a = i / 11
      const t = 0.5 + 0.22 * a
      const u = HEAD_FROM + (1 - HEAD_FROM) * t
      const th = sign * (0.48 + 0.26 * 4 * a * (1 - a))
      const f = frame(u)
      const q = surface(u, th, f)
      return q.addScaledVector(q.clone().sub(f.p).normalize(), 0.009)
    })
    const lidGeo = new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts), 24, 0.0095, 8, false)
    lidGeos.push(lidGeo)
    head.add(new THREE.Mesh(lidGeo, lidMat))
  }

  const nostrilGeo = new THREE.SphereGeometry(0.011, 10, 8)
  const nostrilMat = new THREE.MeshBasicMaterial({ color: 0x020203 })
  const snoutU = HEAD_FROM + (1 - HEAD_FROM) * 0.87
  for (const sign of [-1, 1]) {
    const n = new THREE.Mesh(nostrilGeo, nostrilMat)
    n.position.copy(surface(snoutU, sign * 0.72))
    head.add(n)
  }

  const hitGeo = new THREE.TubeGeometry(curve, 90, BODY_RADIUS * 1.15, 8, false)
  const hit = new THREE.Mesh(hitGeo, new THREE.MeshBasicMaterial())
  hit.visible = false
  group.add(hit)

  return {
    group,
    hit,
    setTheme(light) {
      skin.color.setHex(light ? 0xc4c8d2 : 0xffffff)
      skin.envMapIntensity = light ? 1.1 : 1.35
    },
    update(t, amp, stir) {
      uniforms.uTime.value = t
      uniforms.uAmp.value = amp
      uniforms.uStir.value = stir
      // The head rises with each breath, and every so often it nuzzles and resettles.
      const breath = Math.sin(t * 1.25 + 0.55 * Math.sin(t * 1.25))
      const nuzzle = Math.pow(Math.max(0, Math.sin(t * 0.29)), 8)
      const offset = uniforms.uHead.value
      offset.set(
        (Math.sin(t * 0.37) * 0.012 + Math.sin(t * 1.9) * 0.02 * nuzzle) * amp,
        (breath * 0.012 + Math.sin(t * 0.9) * 0.03 * nuzzle + stir * 0.05) * amp,
        (breath * 0.022 + nuzzle * 0.03 + stir * 0.08) * amp
      )
      head.position.copy(offset)
    },
    dispose() {
      for (const g of [geo, nostrilGeo, hitGeo, ...lidGeos]) g.dispose()
      for (const m of [skin, lidMat, nostrilMat, hit.material as THREE_NS.Material]) m.dispose()
      for (const t of [map, normalMap]) t.dispose()
    }
  }
}
