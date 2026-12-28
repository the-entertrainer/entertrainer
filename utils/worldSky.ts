/**
 * The air of the world: one colour of mist that warms from blue hour to the
 * cream of first light, one soft light behind the subject, a little dust.
 * Films hang in it, muted to the same air until you point at one.
 */
import type * as THREE_NS from 'three'

type Three = typeof THREE_NS

const GRADES = [
  { at: 0, high: '#7d909d', low: '#b4c1c9', light: '#dfe7ea' },
  { at: 0.45, high: '#8699a5', low: '#bdc8ce', light: '#e4e9ea' },
  { at: 0.89, high: '#97a5ac', low: '#c9cecd', light: '#ebeae2' },
  { at: 1, high: '#ddd9cc', low: '#ebe0ca', light: '#f4ead7' }
] as const
const TONES = ['uHigh', 'uLow', 'uLight'] as const

const GRAIN = 'float grain(vec2 p) { return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }'

export function createWorld(THREE: Three, scene: THREE_NS.Scene) {
  const tone = () => ({ value: new THREE.Color() })
  const uniforms = { uHigh: tone(), uLow: tone(), uLight: tone(), uLightDir: { value: new THREE.Vector3(0, 0, -1) }, uTime: { value: 0 } }
  const grades = GRADES.map((g) => ({ at: g.at, uHigh: new THREE.Color(g.high), uLow: new THREE.Color(g.low), uLight: new THREE.Color(g.light) }))
  const mist = new THREE.Color()

  const sky = new THREE.Mesh(
    new THREE.SphereGeometry(200, 32, 24),
    new THREE.ShaderMaterial({
      side: THREE.BackSide,
      depthWrite: false,
      depthTest: false,
      uniforms,
      vertexShader: 'varying vec3 vDir; void main(){ vDir = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
      fragmentShader: `
        varying vec3 vDir;
        uniform vec3 uHigh, uLow, uLight, uLightDir;
        uniform float uTime;
        ${GRAIN}
        void main() {
          vec3 v = normalize(vDir);
          vec3 col = mix(uLow, uHigh, smoothstep(-0.3, 0.5, v.y));
          float d = distance(v, normalize(uLightDir));
          col = mix(col, uLight, exp(-d * d * 7.0) * 0.72);
          // Mist drifting, barely there.
          float m = sin(v.x * 5.0 + uTime * 0.05 + sin(v.y * 7.0 - uTime * 0.03) * 1.3) * sin(v.y * 9.0 + v.x * 3.0);
          col *= 1.0 + m * 0.014;
          gl_FragColor = vec4(col, 1.0);
          #include <colorspace_fragment>
          gl_FragColor.rgb += (grain(gl_FragCoord.xy) - 0.5) / 120.0;
        }`
    })
  )
  sky.renderOrder = -10
  sky.frustumCulled = false
  scene.add(sky)

  const COUNT = 130
  const spots = new Float32Array(COUNT * 3)
  const seeds = new Float32Array(COUNT)
  for (let i = 0; i < COUNT; i++) {
    spots.set([(Math.random() - 0.5) * 50, Math.random() * 44, (Math.random() - 0.5) * 30], i * 3)
    seeds[i] = Math.random()
  }
  const dustGeo = new THREE.BufferGeometry()
  dustGeo.setAttribute('position', new THREE.BufferAttribute(spots, 3))
  dustGeo.setAttribute('seed', new THREE.BufferAttribute(seeds, 1))
  const dustUniforms = { uTime: uniforms.uTime, uEyeY: { value: 0 }, uPx: { value: 1 } }
  const dust = new THREE.Points(dustGeo, new THREE.ShaderMaterial({
    transparent: true,
    depthWrite: false,
    uniforms: dustUniforms,
    vertexShader: `
      attribute float seed; uniform float uTime, uEyeY, uPx; varying float vGlow;
      void main() {
        vec3 p = position;
        // The same dust travels with you, so it never runs out.
        p.y = uEyeY - 22.0 + mod(p.y + uTime * 0.1 - uEyeY + 22.0, 44.0);
        p.x += sin(uTime * 0.13 + seed * 40.0) * 1.1;
        vec4 mv = viewMatrix * vec4(p, 1.0);
        float d = -mv.z;
        vGlow = smoothstep(6.0, 14.0, d) * (0.2 + 0.8 * seed);
        gl_PointSize = uPx * (20.0 + 30.0 * seed * seed) / max(d, 4.0);
        gl_Position = projectionMatrix * mv;
      }`,
    fragmentShader: `
      varying float vGlow;
      void main() { gl_FragColor = vec4(1.0, 1.0, 1.0, smoothstep(1.0, 0.0, length(gl_PointCoord - 0.5) * 2.0) * vGlow * 0.6); }`
  }))
  dust.frustumCulled = false
  dust.renderOrder = 5
  scene.add(dust)

  return {
    /** Colour of the air at eye level, for things that fade into it. */
    mist,
    /** `along` runs 0..1 through the journey. */
    paint(eye: THREE_NS.Vector3, lightDir: THREE_NS.Vector3, along: number, t: number, px: number) {
      let i = 0
      while (i < grades.length - 2 && along > grades[i + 1]!.at) i++
      const a = grades[i]!
      const b = grades[i + 1]!
      const f = Math.min(1, Math.max(0, (along - a.at) / (b.at - a.at)))
      for (const key of TONES) uniforms[key].value.lerpColors(a[key], b[key], f * f * (3 - 2 * f))
      mist.lerpColors(uniforms.uLow.value, uniforms.uHigh.value, 0.32).lerp(uniforms.uLight.value, 0.3)
      uniforms.uLightDir.value.copy(lightDir)
      uniforms.uTime.value = t
      dustUniforms.uEyeY.value = eye.y
      dustUniforms.uPx.value = px
      sky.position.copy(eye)
    },
    dispose() {
      sky.geometry.dispose()
      ;(sky.material as THREE_NS.Material).dispose()
      dustGeo.dispose()
      ;(dust.material as THREE_NS.Material).dispose()
    }
  }
}

/** A film with softly rounded corners, or the portrait, which has no edge. */
export function createScreen(THREE: Three, w: number, h: number, still: THREE_NS.Texture, melt: boolean) {
  const uniforms = {
    uStill: { value: still },
    uFilm: { value: still },
    uMix: { value: 0 },
    uShow: { value: 0 },
    /** 0 muted to the mist, 1 full colour. */
    uColour: { value: melt ? 1 : 0 },
    uSize: { value: new THREE.Vector2(w, h) }
  }
  const mesh = new THREE.Mesh(
    new THREE.PlaneGeometry(w, h),
    new THREE.ShaderMaterial({
      transparent: true,
      depthWrite: !melt,
      uniforms,
      vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
      fragmentShader: `
        uniform sampler2D uStill, uFilm;
        uniform float uMix, uShow, uColour;
        uniform vec2 uSize;
        varying vec2 vUv;
        vec3 lin(vec3 c) { return mix(c / 12.92, pow((c + 0.055) / 1.055, vec3(2.4)), step(0.04045, c)); }
        float box(vec2 p, vec2 b, float r) { vec2 q = abs(p) - b + r; return length(max(q, 0.0)) + min(max(q.x, q.y), 0.0) - r; }
        void main() {
          vec3 c = mix(texture2D(uStill, vUv).rgb, texture2D(uFilm, vUv).rgb, uMix);
          float grey = dot(c, vec3(0.3, 0.59, 0.11));
          vec3 air = mix(vec3(0.13, 0.17, 0.205), vec3(0.87, 0.905, 0.92), smoothstep(0.02, 0.95, grey));
          c = mix(air, c, uColour);
          float d = box((vUv - 0.5) * uSize, uSize * 0.5, ${melt ? '1.2' : '0.16'});
          float a = ${melt ? 'smoothstep(0.0, -1.35, d)' : 'smoothstep(fwidth(d), -fwidth(d), d)'};
          gl_FragColor = vec4(lin(c), a * uShow);
          if (gl_FragColor.a < 0.004) discard;
          #include <colorspace_fragment>
        }`
    })
  )
  mesh.renderOrder = 2
  return { mesh, uniforms }
}
