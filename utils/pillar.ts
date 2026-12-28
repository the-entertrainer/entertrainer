/**
 * Meru-danda, the axis the serpent climbs. The timeless being is only ever
 * hinted at: 33 turned stones in the measure of a spine (4, 5, 5, 12, 7), on
 * the same four quiet curves, rising out of mist. A lamp between two stones
 * lights once the serpent has passed it, and one ring of light (chakra means
 * wheel) opens at the centre you have reached.
 */
import type * as THREE_NS from 'three'
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js'

type Three = typeof THREE_NS

/** Heights of the eight centres, root to crown, in the proportions of a spine. */
export const CENTRES = [5.2, 9.4, 15.6, 25.6, 35.4, 43, 47.6, 51.6] as const

const smooth = (a: number, b: number, x: number) => {
  const t = Math.min(1, Math.max(0, (x - a) / (b - a)))
  return t * t * (3 - 2 * t)
}

/** Depth of the pillar at each height: the four curves, seen from the side. */
const CURVE: Array<[number, number]> = [[-4, -2.2], [2, -2.3], [4.6, -2.7], [7.6, -4], [12.5, -2.1], [25, -4.4], [35.5, -1.7], [39, -1], [44, -0.4], [54, 0]]
export function pillarZ(y: number) {
  if (y <= CURVE[0]![0]) return CURVE[0]![1]
  for (let i = 1; i < CURVE.length; i++) {
    const [y1, z1] = CURVE[i]!
    if (y <= y1) return CURVE[i - 1]![1] + (z1 - CURVE[i - 1]![1]) * smooth(CURVE[i - 1]![0], y1, y)
  }
  return CURVE[CURVE.length - 1]![1]
}

/** The stones, with `aLamp` = 1 on the lamps between them. */
function stones(THREE: Three) {
  const parts: THREE_NS.BufferGeometry[] = []
  const put = (outline: Array<[number, number]>, y: number, lamp: number) => {
    const lean = Math.atan2(pillarZ(y + 0.3) - pillarZ(y - 0.3), 0.6)
    const curve = new THREE.CatmullRomCurve3(outline.map(([r, h]) => new THREE.Vector3(r, h, 0)), false, 'centripetal')
    const g = new THREE.LatheGeometry(curve.getPoints(28).map((q) => new THREE.Vector2(Math.max(0, q.x), q.y)), 72).toNonIndexed()
    g.deleteAttribute('uv')
    g.setAttribute('aLamp', new THREE.Float32BufferAttribute(new Float32Array(g.attributes.position!.count).fill(lamp), 1))
    parts.push(g.rotateX(lean).translate(0, y, pillarZ(y)))
  }
  for (const part of [
    { n: 4, from: 4.1, to: 6.3, r: [0.42, 0.95] },
    { n: 5, from: 6.3, to: 9.9, r: [1.12, 1.5] },
    { n: 5, from: 9.9, to: 18.2, r: [1.55, 1.36] },
    { n: 12, from: 18.2, to: 32.2, r: [1.32, 0.94] },
    { n: 7, from: 32.2, to: 39, r: [0.9, 0.6] }
  ]) {
    const step = (part.to - part.from) / part.n
    for (let i = 0; i < part.n; i++) {
      const y = part.from + step * (i + 0.5)
      const r = part.r[0]! + (part.r[1]! - part.r[0]!) * (i / (part.n - 1))
      const h = step * 0.42
      // River stones: full at the waist, worn smooth at the edge.
      put([[0, -h], [r * 0.7, -h * 0.98], [r * 0.95, -h * 0.6], [r * 1.02, 0], [r * 0.95, h * 0.6], [r * 0.7, h * 0.98], [0, h]], y, 0)
      put([[0, -step * 0.1], [r * 0.74, -step * 0.1], [r * 0.74, step * 0.1], [0, step * 0.1]], y + step * 0.5, 1)
    }
  }
  const all = mergeGeometries(parts)!
  parts.forEach((g) => g.dispose())
  return all
}

export function createPillar(THREE: Three, scene: THREE_NS.Scene, reflections: THREE_NS.Texture, mist: THREE_NS.Color) {
  const root = new THREE.Group()
  scene.add(root)
  const uniforms = { uLit: { value: 0 }, uFocus: { value: 0 }, uMist: { value: mist }, uShow: { value: 0 }, uGround: { value: 1 } }

  const stone = new THREE.MeshStandardMaterial({ color: 0xd6dcdf, metalness: 0, roughness: 0.5, envMap: reflections, envMapIntensity: 1.05 })
  stone.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, uniforms)
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float aLamp; varying float vLamp, vY;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvLamp = aLamp; vY = position.y;')
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uLit, uFocus; uniform vec3 uMist; varying float vLamp, vY;')
      .replace('#include <opaque_fragment>', `
        float lit = 1.0 - smoothstep(uLit - 0.6, uLit + 0.8, vY);
        outgoingLight = mix(outgoingLight, mix(outgoingLight * 0.55, vec3(1.0, 0.80, 0.58), lit), vLamp);
        // Above and below, the pillar is lost in mist.
        outgoingLight = mix(outgoingLight, uMist, smoothstep(5.0, 19.0, abs(vY - uFocus)));
        #include <opaque_fragment>`)
  }
  const column = new THREE.Mesh(stones(THREE), stone)
  column.frustumCulled = false
  root.add(column)

  /* One wheel of light, laid level around the pillar. */
  const wheel = new THREE.Mesh(
    new THREE.PlaneGeometry(16, 16).rotateX(-Math.PI / 2),
    new THREE.ShaderMaterial({
      transparent: true,
      depthWrite: false,
      side: THREE.DoubleSide,
      uniforms,
      vertexShader: 'varying vec2 vP; void main(){ vP = position.xz; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
      fragmentShader: `
        uniform float uShow; varying vec2 vP;
        void main() {
          float r = length(vP);
          float at = mix(3.6, 4.7, uShow);
          float d = abs(r - at);
          float line = smoothstep(0.05 + fwidth(r), 0.05, d);
          float glow = exp(-d * d * 3.0) * 0.4;
          gl_FragColor = vec4(1.0, 0.97, 0.91, (line + glow) * uShow);
          #include <colorspace_fragment>
        }`
    })
  )
  wheel.frustumCulled = false
  wheel.renderOrder = 1
  root.add(wheel)

  /* Where the serpent sleeps: only its shadow says there is ground. */
  const ground = new THREE.Mesh(
    new THREE.PlaneGeometry(26, 26).rotateX(-Math.PI / 2).translate(0, 0.1, pillarZ(0)),
    new THREE.ShaderMaterial({
      transparent: true,
      depthWrite: false,
      uniforms,
      vertexShader: 'varying vec2 vP; void main(){ vP = uv * 2.0 - 1.0; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
      fragmentShader: `
        uniform float uGround; varying vec2 vP;
        void main() {
          float r = length(vP) * 13.0;
          float a = 0.62 * exp(-pow(max(0.0, r - 2.35), 2.0) * 2.2) + 0.22 * exp(-r * r * 0.035);
          gl_FragColor = vec4(0.045, 0.06, 0.075, a * uGround * smoothstep(13.0, 8.0, r));
          #include <colorspace_fragment>
        }`
    })
  )
  ground.renderOrder = -1
  root.add(ground)

  return {
    /** `p` is the place on the journey, `lit` the height reached. */
    update(p: number, lit: number, focus: number) {
      root.visible = p < CENTRES.length + 0.9
      const i = Math.min(CENTRES.length, Math.max(1, Math.round(p)))
      const y = CENTRES[i - 1]!
      uniforms.uLit.value = lit
      uniforms.uFocus.value = focus
      uniforms.uShow.value = 1 - smooth(0.02, 0.42, Math.abs(p - i))
      // Once awake it leaves the ground, and the ground goes with its shadow.
      uniforms.uGround.value = 1 - smooth(0.15, 0.75, p)
      ground.visible = uniforms.uGround.value > 0.003
      wheel.visible = uniforms.uShow.value > 0.003
      wheel.position.set(0, y - 0.4, pillarZ(y))
      wheel.rotation.x = 0.13
    },
    dispose() {
      root.traverse((o) => {
        const m = o as THREE_NS.Mesh
        m.geometry?.dispose()
        ;(m.material as THREE_NS.Material | undefined)?.dispose()
      })
    }
  }
}
