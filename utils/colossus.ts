/**
 * The serpent, at the size of a landscape. You are inside its coils and only
 * ever see a part of it.
 *
 * Every scale is its own polished plate, laid on an endless body in the
 * staggered rows of a real snake: 27 rows of dorsal scales, a single row of
 * wide belly plates, the free edge of each pointing to the tail and lying over
 * the next. The body slides along its own path, breathes, and lifts its scales
 * where you touch it. The steel has no colour of its own: what colour you see
 * in it is the film beside it, truly mirrored in each plate.
 */
import type * as THREE_NS from 'three'

type Three = typeof THREE_NS

export const GIRTH = 9
/** Distance between two rows of scales, along the body. */
const STEP = 1.1
const ACROSS = 27
const BELLY = 0.5
export const FIRST = 180
export const LEG = 44
export const EYE_RADIUS = 5

const smooth = (a: number, b: number, x: number) => {
  const t = Math.min(1, Math.max(0, (x - a) / (b - a)))
  return t * t * (3 - 2 * t)
}

/** The coiled path, evenly spaced, with the way the back and the hollow face. */
export function createPath(THREE: Three, length: number) {
  const raw: THREE_NS.Vector3[] = []
  const spot = (a: number) => {
    const r = 26 + 2.2 * Math.sin(a * 0.71 + 1)
    return new THREE.Vector3(Math.cos(a) * r, (a / (Math.PI * 2)) * 28 + 3 * Math.sin(a * 1.3), Math.sin(a) * r)
  }
  const turns = (length + 40) / 24
  const FINE = 9000
  const run = [0]
  for (let i = 0; i <= FINE; i++) {
    raw.push(spot((i / FINE) * turns))
    if (i) run.push(run[i - 1]! + raw[i]!.distanceTo(raw[i - 1]!))
  }
  const COUNT = 2048
  const gap = length / (COUNT - 1)
  const at: THREE_NS.Vector3[] = []
  for (let n = 0, k = 0; n < COUNT; n++) {
    while (k < FINE - 1 && run[k + 1]! < n * gap) k++
    at.push(raw[k]!.clone().lerp(raw[k + 1]!, (n * gap - run[k]!) / (run[k + 1]! - run[k]!)))
  }
  const data = new Float32Array(COUNT * 3 * 4)
  const tangent: THREE_NS.Vector3[] = []
  const inward: THREE_NS.Vector3[] = []
  const back: THREE_NS.Vector3[] = []
  for (let n = 0; n < COUNT; n++) {
    const t = at[Math.min(COUNT - 1, n + 1)]!.clone().sub(at[Math.max(0, n - 1)]!).normalize()
    const i = new THREE.Vector3(-at[n]!.x, 0, -at[n]!.z).normalize()
    i.addScaledVector(t, -i.dot(t)).normalize()
    // The back faces up and into the hollow; the belly lies outward and down.
    const b = i.clone().multiplyScalar(0.72).add(new THREE.Vector3(0, 0.7, 0))
    b.addScaledVector(t, -b.dot(t)).normalize()
    tangent.push(t)
    inward.push(i)
    back.push(b)
    ;[at[n]!, b, t].forEach((v, row) => data.set([v.x, v.y, v.z, 0], (row * COUNT + n) * 4))
  }
  const texture = new THREE.DataTexture(data, COUNT, 3, THREE.RGBAFormat, THREE.FloatType)
  texture.needsUpdate = true
  const pick = (list: THREE_NS.Vector3[], s: number, out: THREE_NS.Vector3) => {
    const x = Math.min(COUNT - 1.001, Math.max(0, s / gap))
    return out.lerpVectors(list[Math.floor(x)]!, list[Math.floor(x) + 1]!, x % 1)
  }
  return {
    texture,
    gap,
    at: (s: number, out: THREE_NS.Vector3) => pick(at, s, out),
    tangent: (s: number, out: THREE_NS.Vector3) => pick(tangent, s, out).normalize(),
    inward: (s: number, out: THREE_NS.Vector3) => pick(inward, s, out).normalize(),
    back: (s: number, out: THREE_NS.Vector3) => pick(back, s, out).normalize()
  }
}
export type SerpentPath = ReturnType<typeof createPath>

/** The dark studio every polished thing here mirrors, and what the air does. */
const LIGHT = /* glsl */ `
  uniform float uTime, uTurn, uWake, uDim;
  uniform vec2 uLean, uView;
  uniform vec4 uShade;
  uniform vec3 uInk;
  float span(float x, float half_, float soft) { return smoothstep(half_ + soft, half_ - soft, abs(x)); }
  float hash(vec2 p) { p = fract(p * vec2(0.1031, 0.1130)); p += dot(p, p.yx + 33.33); return fract((p.x + p.y) * p.x * 7.13); }
  vec3 studio(vec3 r, float blur) {
    float c = cos(uTurn), s = sin(uTurn);
    r = vec3(c * r.x - s * r.z, r.y, s * r.x + c * r.z);
    float az = atan(r.x, r.z) + 0.22 * sin(uTime * 0.13) - uLean.x * 0.35;
    float el = asin(clamp(r.y, -1.0, 1.0)) - uLean.y * 0.2;
    float b = 0.035 + blur;
    // A bright sky, a hard horizon and a dark floor: what makes metal read as metal.
    vec3 col = mix(vec3(0.42, 0.50, 0.58), vec3(0.055, 0.078, 0.105), smoothstep(0.0, 1.15, el));
    col = mix(vec3(0.008, 0.011, 0.015) + vec3(0.10, 0.13, 0.165) * smoothstep(-0.55, -1.35, el), col, smoothstep(-b, b, el + 0.04));
    float dull = 1.0 / (1.0 + blur * 2.2);
    col += dull * vec3(0.93, 0.98, 1.05) * (
      3.6 * span(az + 0.75, 0.66, b) * span(el - 0.66, 0.2, b)
      + 3.0 * span(az - 1.05, 0.09, b) * span(el - 0.1, 0.8, b)
      + 1.9 * span(az + 1.9, 0.12, b) * span(el - 0.1, 0.7, b)
      + 0.9 * smoothstep(1.12 - b, 1.32 + b, el));
    col += dull * vec3(0.30, 0.38, 0.46) * span(az - 0.2, 1.3, b) * span(el + 0.62, 0.045, b) * 2.4;
    return col;
  }
  /** Distance, the dark side where the words sit, and the curve of the film. */
  vec3 air(vec3 col, float far) {
    col = mix(uInk, col, exp(-max(0.0, far - 9.0) * 0.034));
    vec2 q = gl_FragCoord.xy / uView * 2.0 - 1.0;
    float dark = smoothstep(uShade.z, uShade.w, dot(q, uShade.xy));
    col *= mix(1.0, 0.045, dark) * uDim;
    col *= 1.0 - 0.3 * smoothstep(0.7, 1.5, length(q));
    return col * 1.3 / (1.0 + col * 0.45);
  }
`

const FILM = /* glsl */ `
  uniform sampler2D uStill, uFilm;
  uniform float uMix, uShow;
  uniform vec3 uFilmAt, uFilmRight, uFilmUp;
  uniform vec2 uFilmHalf;
  vec3 lin(vec3 c) { return pow(c, vec3(2.2)); }
  /** What a mirror at p, looking along r, sees of the film. */
  vec4 filmIn(vec3 p, vec3 r, float blur) {
    vec3 n = cross(uFilmRight, uFilmUp);
    float d = dot(r, n);
    float t = dot(uFilmAt - p, n) / (abs(d) < 1e-4 ? 1e-4 : d);
    vec3 h = p + r * t - uFilmAt;
    vec2 q = vec2(dot(h, uFilmRight), dot(h, uFilmUp)) / uFilmHalf;
    float soft = 0.05 + blur * 0.5;
    float in_ = step(0.0, t) * span(q.x, 1.0, soft) * span(q.y, 1.0, soft * 1.6);
    vec2 uv = clamp(q * 0.5 + 0.5, 0.01, 0.99);
    float lod = clamp(2.0 + blur * 6.0, 0.0, 7.0);
    vec3 c = mix(textureLod(uStill, uv, lod).rgb, textureLod(uFilm, uv, 0.0).rgb, uMix);
    return vec4(lin(c), in_ * uShow);
  }
  vec3 spill(vec3 p, vec3 n) {
    vec3 to = uFilmAt - p;
    vec2 q = clamp(-vec2(dot(to, uFilmRight), dot(to, uFilmUp)) / uFilmHalf, -1.0, 1.0);
    vec3 near = uFilmAt + uFilmRight * q.x * uFilmHalf.x + uFilmUp * q.y * uFilmHalf.y - p;
    float d2 = dot(near, near);
    return lin(textureLod(uStill, q * 0.35 + 0.5, 6.0).rgb) * uShow * max(0.0, dot(n, near) / sqrt(d2)) * 9.0 / (9.0 + d2);
  }
`

const BODY = /* glsl */ `
  uniform highp sampler2D uPath;
  uniform float uGap, uFrom, uRow0, uTime, uPulse, uTouchOn, uRing, uRingOn, uEyeS, uEyeTurn;
  uniform vec3 uTouch, uRingAt;
  const float G = ${GIRTH.toFixed(1)};
  const float STEP = ${STEP};
  const float EYE = ${EYE_RADIUS.toFixed(1)};
  vec3 path(float s, int row) {
    float x = clamp(s / uGap, 0.0, 2046.0);
    int i = int(floor(x));
    return mix(texelFetch(uPath, ivec2(i, row), 0).xyz, texelFetch(uPath, ivec2(i + 1, row), 0).xyz, fract(x));
  }
  struct Skin { vec3 at, out_, along, around; float girth; vec2 eye; };
  /** Where a point of the skin is. The scales part around the eye. */
  Skin skin(float s, float turn) {
    vec2 q = vec2(s - uEyeS, (mod(turn - uEyeTurn + 3.14159, 6.28318) - 3.14159) * G);
    float d = max(length(q), 0.001);
    float wide = pow(d * d * d + EYE * EYE * EYE, 1.0 / 3.0);
    vec2 e = q / d * wide;
    float close_ = 1.0 - smoothstep(9.0, 15.0, d);
    vec2 to = mix(q, e, close_);
    s = uEyeS + to.x;
    turn = uEyeTurn + to.y / G;
    vec3 along = normalize(path(s, 2));
    vec3 back = path(s, 1);
    back = normalize(back - along * dot(back, along));
    vec3 side = cross(along, back);
    float still = smoothstep(14.0, 40.0, abs(q.x));
    // It breathes in long slow waves, and its weight shifts.
    float g = G * (1.0 + 0.028 * sin(s * 0.13 - uTime * 0.62) * mix(0.35, 1.0, still) + 0.012 * sin(s * 0.31 - uTime * 0.9) * still);
    // Past the eye, the body closes into the snout.
    float snout = clamp((s - uEyeS - 7.0) / 24.0, 0.0, 1.0);
    g *= sqrt(max(0.0, 1.0 - snout * snout));
    // A firm brow around the eye.
    g += close_ * 0.75 * exp(-pow((wide - EYE - 0.9) / 1.0, 2.0));
    Skin k;
    k.out_ = back * cos(turn) + side * sin(turn);
    k.around = side * cos(turn) - back * sin(turn);
    k.along = along;
    k.girth = g;
    k.at = path(s, 0) + normalize(cross(along, vec3(0.0, 1.0, 0.0))) * 0.55 * sin(s * 0.05 - uTime * 0.33) * still;
    k.eye = vec2(mix(99.0, wide, close_), snout);
    return k;
  }
`

export function createColossus(THREE: Three, scene: THREE_NS.Scene, path: SerpentPath, eyeS: number, eyeTurn: number, light: boolean) {
  const blank = new THREE.DataTexture(new Uint8Array([0, 0, 0, 255]), 1, 1)
  blank.needsUpdate = true
  const v3 = () => ({ value: new THREE.Vector3() })
  const uniforms = {
    uTime: { value: 0 },
    /** Which way the camera faces, so the lights travel with you. */
    uTurn: { value: 0 },
    uWake: { value: 0 },
    uDim: { value: 1 },
    uLean: { value: new THREE.Vector2() },
    uView: { value: new THREE.Vector2(1, 1) },
    uShade: { value: new THREE.Vector4(0, -1, 0, 1) },
    uInk: { value: new THREE.Color(0x0a0f14) },
    uStill: { value: blank as THREE_NS.Texture },
    uFilm: { value: blank as THREE_NS.Texture },
    uMix: { value: 0 },
    uShow: { value: 0 },
    uFilmAt: v3(), uFilmRight: v3(), uFilmUp: v3(),
    uFilmHalf: { value: new THREE.Vector2(1, 1) },
    uPath: { value: path.texture },
    uGap: { value: path.gap },
    uFrom: { value: 0 },
    uRow0: { value: 0 },
    uPulse: { value: 0 },
    uTouch: v3(),
    uTouchOn: { value: 0 },
    uRing: { value: 0 },
    uRingOn: { value: 0 },
    uRingAt: v3(),
    uEyeS: { value: eyeS },
    uEyeTurn: { value: eyeTurn },
    uHome: { value: FIRST }
  }

  /* ── Scales ──────────────────────────────────────────────── */
  const plateVertex = /* glsl */ `
    attribute vec4 aPlate; // row, turn, half width, kind (1 belly)
    varying vec2 vUv2; varying vec3 vAt, vOut, vAlong, vAround; flat varying vec4 vInfo; varying vec2 vEye;
    ${BODY}
    void main() {
      float u = position.x, v = position.y;
      float belly = aPlate.w;
      float half_ = mix(1.36, 0.78, belly) * STEP;
      float w = mix(pow(max(0.0, 1.0 - u * u), 0.6), pow(max(0.0, 1.0 - pow(abs(u), 7.0)), 0.5), belly);
      float mid = uFrom + aPlate.x * STEP;
      Skin c = skin(mid, aPlate.y);
      vec3 centre = c.at + c.out_ * c.girth;
      Skin k = skin(mid - u * half_, aPlate.y + v * w * aPlate.z);
      // How far this plate lifts: a slow shiver, your hand, a ring from a tap.
      float shiver = pow(0.5 + 0.5 * sin(mid * 0.12 - uTime * 0.8 + aPlate.y * 0.6), 10.0) * 0.16;
      float hand = exp(-dot(centre - uTouch, centre - uTouch) / 11.0) * uTouchOn;
      float r = distance(centre, uRingAt) - uRing;
      float ring = exp(-r * r * 0.32) * uRingOn;
      float lift = (shiver + uPulse * 0.22 * (0.5 + 0.5 * sin(mid * 0.5 + aPlate.y * 3.0))) + hand * 0.6 + ring * 0.85;
      lift *= smoothstep(EYE + 0.4, EYE + 4.0, c.eye.x);
      float e = max(abs(v), pow(abs(u), 3.0));
      float h = mix(0.02, 0.4, u * 0.5 + 0.5) + 0.2 * (1.0 - v * v) * w - 0.2 * smoothstep(0.86, 1.0, e);
      h += lift * (u * 0.5 + 0.5) * 1.5;
      vec3 p = k.at + k.out_ * (k.girth + h * mix(1.0, 0.5, belly));
      vAt = p; vOut = k.out_; vAlong = k.along; vAround = k.around;
      vUv2 = vec2(u, v);
      float row = mod(uRow0 + aPlate.x, 512.0);
      vInfo = vec4(row, aPlate.y, lift, belly);
      vEye = k.eye;
      gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.0);
      // The far side of the body, and anything past the snout, is never drawn.
      if (dot(normalize(cameraPosition - centre), c.out_) < -0.3 || c.eye.y > 0.985) gl_Position = vec4(2.0, 2.0, 2.0, 1.0);
    }`
  const plateFragment = /* glsl */ `
    varying vec2 vUv2; varying vec3 vAt, vOut, vAlong, vAround; flat varying vec4 vInfo; varying vec2 vEye;
    uniform float uHome;
    ${LIGHT}
    ${FILM}
    void main() {
      if (vEye.x < ${(EYE_RADIUS * 1.002).toFixed(3)}) discard;
      float u = vUv2.x, v = vUv2.y, belly = vInfo.w;
      float far = distance(cameraPosition, vAt);
      vec3 look = normalize(vAt - cameraPosition);
      float id = hash(vec2(vInfo.x, floor(vInfo.y * 57.0)));
      // The curve of one plate: domed, tilted to its free edge, rounded at the rim.
      float across = v * mix(0.74, 0.3, belly) + sign(v) * smoothstep(0.8, 1.0, abs(v)) * 0.9;
      float down = -0.2 + u * 0.52 + smoothstep(0.86, 1.0, u) * 0.8 - vInfo.z * 0.75;
      // No two plates sit quite alike.
      across += (id - 0.5) * 0.12;
      down += (hash(vec2(vInfo.x + 7.0, floor(vInfo.y * 57.0))) - 0.5) * 0.12;
      vec3 n = normalize(vOut + vAround * across - vAlong * down);
      vec3 r = reflect(look, n);
      float blur = clamp(length(fwidth(r)) * 0.9, 0.0, 0.7);
      float facing = clamp(-dot(look, n), 0.0, 1.0);

      // Darker saddles down the back, as on a python, in the metal itself.
      float back_ = mod(vInfo.y + 3.14159, 6.28318) - 3.14159;
      float saddle = smoothstep(0.05, 0.42, sin(vInfo.x * 6.28318 / 32.0) * 0.55 + 0.45 - abs(back_) * 0.42 + (id - 0.5) * 0.12);
      vec3 metal = mix(vec3(0.86, 0.91, 0.96), vec3(0.34, 0.39, 0.45), saddle * (1.0 - belly));
      metal *= 0.88 + 0.24 * id;
      vec3 f = metal + (1.0 - metal) * pow(1.0 - facing, 5.0);

      // Dark where the plate above lies over it, and in the seams.
      float ao = smoothstep(-1.0, -0.05, u) * 0.86 + 0.14;
      ao *= 1.0 - 0.72 * smoothstep(0.9, 1.0, max(abs(v), u));
      float under = 0.5 + 0.5 * dot(n, vOut);

      vec3 col = studio(r, blur) * f * ao * under;
      vec4 film = filmIn(vAt, r, blur);
      col = mix(col, film.rgb * f * ao * 1.25, film.a * 0.92);
      col += spill(vAt, n) * f * ao * 0.7;
      // Lifted plates let a little light out from beneath.
      col += vec3(0.75, 0.86, 1.0) * vInfo.z * 0.16 * smoothstep(0.35, -0.8, u);
      // Waking: light runs outward along the body.
      col *= uWake;
      gl_FragColor = vec4(air(col, far), 1.0);
      #include <colorspace_fragment>
    }`
  const plates = new THREE.ShaderMaterial({ uniforms, vertexShader: plateVertex, fragmentShader: plateFragment, side: THREE.DoubleSide })

  function field(us: number[], vs: number[], rows: number[]) {
    const g = new THREE.InstancedBufferGeometry()
    const pos: number[] = []
    const index: number[] = []
    us.forEach((u, i) => vs.forEach((v, j) => {
      pos.push(u, v, 0)
      if (i && j) {
        const d = i * vs.length + j
        index.push(d, d - 1, d - vs.length, d - 1, d - vs.length - 1, d - vs.length)
      }
    }))
    const inst: number[] = []
    const wide = (Math.PI * 2 - BELLY * 2) / ACROSS
    for (const row of rows) {
      const odd = Math.abs(row) % 2
      for (let c = 0; c < ACROSS + odd; c++) inst.push(row, -Math.PI + BELLY + (c + (odd ? 0 : 0.5)) * wide, wide * 0.57, 0)
      inst.push(row, Math.PI, BELLY * 1.04, 1)
    }
    g.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3))
    g.setIndex(index)
    g.setAttribute('aPlate', new THREE.InstancedBufferAttribute(new Float32Array(inst), 4))
    g.instanceCount = inst.length / 4
    const mesh = new THREE.Mesh(g, plates)
    mesh.frustumCulled = false
    scene.add(mesh)
    return mesh
  }
  const NEAR = 40
  const FAR = 200
  // Nearest rows first, so hidden ones are skipped cheaply.
  const ring = (a: number, b: number) => Array.from({ length: b - a }, (_, n) => [a + n, -(a + n) - 1]).flat()
  const near = light
    ? field([-1, -0.8, -0.4, 0, 0.4, 0.75, 0.93, 1], [-1, -0.88, -0.45, 0, 0.45, 0.88, 1], ring(0, NEAR))
    : field([-1, -0.9, -0.7, -0.4, -0.1, 0.2, 0.5, 0.72, 0.86, 0.95, 1], [-1, -0.94, -0.8, -0.5, -0.2, 0.2, 0.5, 0.8, 0.94, 1], ring(0, NEAR))
  const far = field([-1, -0.6, 0, 0.6, 1], [-1, 0, 1], ring(NEAR, FAR))

  /* The dark skin between the scales. */
  const under = new THREE.PlaneGeometry(1, 1, 260, 48)
  const flesh = new THREE.Mesh(under, new THREE.ShaderMaterial({
    uniforms,
    side: THREE.DoubleSide,
    vertexShader: `${BODY}
      varying vec3 vAt; varying vec2 vEye;
      void main() {
        Skin k = skin(uFrom + position.x * ${(FAR * 2 * STEP).toFixed(1)}, position.y * 6.28318);
        vAt = k.at + k.out_ * max(0.0, k.girth - 0.12);
        vEye = k.eye;
        gl_Position = projectionMatrix * viewMatrix * vec4(vAt, 1.0);
      }`,
    fragmentShader: `${LIGHT}
      varying vec3 vAt; varying vec2 vEye;
      void main() { if (vEye.x < ${EYE_RADIUS.toFixed(1)} * 1.002) discard; gl_FragColor = vec4(air(vec3(0.004, 0.006, 0.008), distance(cameraPosition, vAt)), 1.0);
        #include <colorspace_fragment>
      }`
  }))
  flesh.frustumCulled = false
  scene.add(flesh)

  /* The hollow between the coils. */
  const hollow = new THREE.Mesh(new THREE.SphereGeometry(260, 24, 16), new THREE.ShaderMaterial({
    uniforms,
    side: THREE.BackSide,
    depthWrite: false,
    vertexShader: 'varying vec3 vP; void main(){ vP = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `${LIGHT}
      varying vec3 vP;
      void main() {
        float g = normalize(vP).y;
        gl_FragColor = vec4(air(vec3(0.0), 1000.0) + vec3(0.010, 0.015, 0.020) * smoothstep(-0.5, 0.8, g) * uDim, 1.0);
        #include <colorspace_fragment>
        gl_FragColor.rgb += (hash(gl_FragCoord.xy) - 0.5) / 150.0;
      }`
  }))
  hollow.renderOrder = -1
  hollow.frustumCulled = false
  scene.add(hollow)

  /* ── The eye ─────────────────────────────────────────────── */
  const eyeUniforms = { ...uniforms, uFace: { value: blank as THREE_NS.Texture }, uPupil: { value: 0.9 }, uSee: { value: 0 }, uGaze: { value: new THREE.Vector2() } }
  const eye = new THREE.Mesh(
    new THREE.SphereGeometry(5.72, 96, 64),
    new THREE.ShaderMaterial({
      uniforms: eyeUniforms,
      vertexShader: 'varying vec3 vP, vW; void main(){ vP = position; vW = (modelMatrix * vec4(position, 1.0)).xyz; gl_Position = projectionMatrix * viewMatrix * vec4(vW, 1.0); }',
      fragmentShader: `${LIGHT}
        varying vec3 vP, vW;
        uniform sampler2D uFace; uniform float uPupil, uSee; uniform vec2 uGaze;
        float noise(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * (3.0 - 2.0 * f);
          return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y); }
        void main() {
          vec3 n = normalize(mat3(MODEL) * vP);
          vec3 look = normalize(vW - cameraPosition);
          // Look through the clear cap to the iris lying flat behind it.
          vec3 l = normalize(look * mat3(MODEL));
          vec3 bent = normalize(refract(l, normalize(vP), 0.78));
          vec2 q = vP.xy + bent.xy * max(0.0, (vP.z - 2.55) / max(0.15, -bent.z)) - uGaze * 0.42;
          float r = length(q), a = atan(q.y, q.x);
          float f = clamp((r - uPupil) / (5.1 - uPupil), 0.0, 1.0);
          // Fibres run from the pupil to the rim, and fold when it opens.
          float fib = noise(vec2(a * 38.0, f * 1.4 + 3.0)) * 0.6 + noise(vec2(a * 96.0, f * 2.2)) * 0.4;
          fib *= smoothstep(3.14159, 3.0, abs(a)) * 0.5 + 0.5;
          float fold = 0.5 + 0.5 * sin(f * 15.0 + noise(vec2(a * 5.0, 1.0)) * 5.0);
          vec3 iris = mix(vec3(0.62, 0.36, 0.13), vec3(0.16, 0.085, 0.04), smoothstep(0.05, 0.95, f));
          iris *= 0.22 + 1.6 * fib * fib + 0.22 * fold;
          iris += vec3(1.0, 0.68, 0.32) * exp(-pow(f * 9.0, 2.0)) * 0.55;
          iris *= smoothstep(1.0, 0.7, f) * (0.55 + 0.45 * smoothstep(-4.0, 4.0, q.y));
          vec2 uv = q / 8.0 + vec2(0.5, 0.53);
          vec3 face = pow(texture2D(uFace, clamp(uv, 0.0, 1.0)).rgb, vec3(2.2)) * 0.9;
          face *= mix(0.72, 1.0, smoothstep(uPupil, uPupil - 0.9, r));
          vec3 col = mix(iris, face * uSee, smoothstep(uPupil + 0.05, uPupil - 0.05, r));
          col *= smoothstep(5.3, 4.3, length(vP.xy));
          vec3 m = reflect(look, n);
          float fr = 0.045 + 0.95 * pow(1.0 - clamp(-dot(look, n), 0.0, 1.0), 5.0);
          col += studio(m, 0.03) * fr * mix(0.9, 0.08, uSee * smoothstep(uPupil + 0.4, uPupil - 0.2, r));
          vec2 s = gl_FragCoord.xy / uView * 2.0 - 1.0;
          col *= uWake * uDim;
          col = mix(uInk, col, exp(-max(0.0, distance(cameraPosition, vW) - 22.0) * 0.034));
          gl_FragColor = vec4(col * 1.1 / (1.0 + col * 0.1), 1.0);
          #include <colorspace_fragment>
        }`.replaceAll('MODEL', 'uModel').replace('uniform sampler2D uFace;', 'uniform mat4 uModel; uniform sampler2D uFace;')
    })
  )
  const model = { value: new THREE.Matrix4() }
  ;(eye.material as THREE_NS.ShaderMaterial).uniforms.uModel = model
  const c = path.at(eyeS, new THREE.Vector3())
  const t = path.tangent(eyeS, new THREE.Vector3())
  const b = path.back(eyeS, new THREE.Vector3())
  const outward = b.clone().multiplyScalar(Math.cos(eyeTurn)).addScaledVector(t.clone().cross(b), Math.sin(eyeTurn))
  eye.position.copy(c).addScaledVector(outward, GIRTH - 2.1)
  eye.up.set(0, 1, 0)
  eye.lookAt(eye.position.clone().add(outward))
  eye.updateMatrixWorld()
  model.value.copy(eye.matrixWorld)
  scene.add(eye)

  /* ── Dust, so the hollow has depth ───────────────────────── */
  const COUNT = 110
  const spots = new Float32Array(COUNT * 3).map(() => Math.random())
  const dustGeo = new THREE.BufferGeometry()
  dustGeo.setAttribute('position', new THREE.BufferAttribute(spots, 3))
  const dust = new THREE.Points(dustGeo, new THREE.ShaderMaterial({
    transparent: true,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
    uniforms,
    vertexShader: `uniform float uTime; uniform vec2 uView; varying float vA;
      void main() {
        vec3 size = vec3(34.0, 26.0, 34.0);
        vec3 p = cameraPosition + (fract(position + (vec3(0.3, uTime * 0.25, 0.0) - cameraPosition) / size) - 0.5) * size;
        vec4 mv = viewMatrix * vec4(p, 1.0);
        float d = -mv.z;
        vA = smoothstep(2.0, 5.0, d) * smoothstep(17.0, 10.0, d) * position.x;
        gl_PointSize = uView.y * (0.012 + 0.03 * position.y * position.y) / max(d, 1.0) * 1.6;
        gl_Position = projectionMatrix * mv;
      }`,
    fragmentShader: `uniform float uDim, uWake; varying float vA;
      void main() { gl_FragColor = vec4(vec3(0.7, 0.8, 0.9), smoothstep(0.5, 0.0, length(gl_PointCoord - 0.5)) * vA * 0.45 * uDim * uWake); }`
  }))
  dust.frustumCulled = false
  dust.renderOrder = 3
  scene.add(dust)

  /* ── The body passing in front of you, for long jumps ────── */
  const pass = { value: 0 }
  const veil = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), new THREE.ShaderMaterial({
    transparent: true,
    depthTest: false,
    depthWrite: false,
    uniforms: { ...uniforms, uPass: pass },
    vertexShader: 'void main(){ gl_Position = vec4(position.xy, 0.0, 1.0); }',
    fragmentShader: `${LIGHT}
      uniform float uPass; // 0 open, 1 closed, 2 open again
      void main() {
        vec2 p = (gl_FragCoord.xy * 2.0 - uView) / min(uView.x, uView.y);
        vec2 lat = p * mat2(0.94, 0.34, -0.34, 0.94) * vec2(3.2, 4.6);
        vec4 best = vec4(0.0);
        float top = -1.0;
        vec2 pick = vec2(0.0);
        float row = floor(lat.x);
        for (int i = -2; i <= 2; i++) {
          float R = row + float(i);
          float off = mod(R, 2.0) * 0.5;
          float C = floor(lat.y - off + 0.5);
          vec2 mid = vec2(R + 0.5, C + off);
          vec2 at = mid / vec2(3.2, 4.6);
          float when = dot(at, vec2(0.5, 0.16)) / (uView.x / min(uView.x, uView.y)) + 0.5;
          float open = uPass < 1.0
            ? smoothstep(0.0, 0.42, uPass * 1.5 - when * 0.85)
            : 1.0 - smoothstep(0.0, 0.42, (uPass - 1.0) * 1.5 - when * 0.85);
          if (open < 0.01) continue;
          vec2 q = (lat - mid) / vec2(1.42, 0.62) / open;
          float w = pow(max(0.0, 1.0 - q.x * q.x), 0.6);
          if (abs(q.y) >= w) continue;
          // Plates further along lie on top.
          if (R > top || best.w == 0.0) { top = R; best = vec4(q.x, q.y / max(w, 0.05), open, 1.0); pick = vec2(R, C); }
        }
        if (best.w == 0.0) discard;
        float id = hash(pick + 60.0);
        float tip = (1.0 - best.z) * 1.3;
        vec3 n = normalize(vec3(best.x * 0.34 + tip + (id - 0.5) * 0.14, best.y * 0.55 + (id - 0.5) * 0.14, 1.0));
        float c = cos(uTurn), s = sin(uTurn);
        vec3 l = normalize(vec3(p * 0.42, -1.0));
        vec3 r = reflect(l, n);
        r = vec3(c * r.x + s * r.z, r.y, -s * r.x + c * r.z);
        float ao = smoothstep(1.0, 0.1, best.x) * 0.86 + 0.14;
        ao *= 1.0 - 0.7 * smoothstep(0.88, 1.0, abs(best.y));
        vec3 col = studio(r, 0.05) * mix(vec3(0.3, 0.35, 0.41), vec3(0.72, 0.78, 0.84), id) * ao;
        gl_FragColor = vec4(col * 1.3 / (1.0 + col * 0.45), smoothstep(0.0, 0.25, best.z));
        #include <colorspace_fragment>
      }`
  }))
  veil.frustumCulled = false
  veil.renderOrder = 10
  veil.visible = false
  scene.add(veil)

  const meshes = [near, far, flesh, hollow, eye, dust, veil]
  return {
    uniforms,
    eye: { uniforms: eyeUniforms, mesh: eye, outward },
    /** Draw the rows around `s`, with the whole skin slid forward by `slide`. */
    show(s: number, slide: number) {
      const row = 2 * Math.floor((s - slide) / STEP / 2)
      uniforms.uFrom.value = row * STEP + slide
      uniforms.uRow0.value = ((row % 512) + 512) % 512
      eye.visible = Math.abs(eyeS - s) < 120
    },
    pass(x: number) { pass.value = x; veil.visible = x > 0 && x < 2 },
    meshes,
    dispose() {
      for (const m of meshes) { m.geometry.dispose(); (m.material as THREE_NS.Material).dispose() }
      path.texture.dispose()
      blank.dispose()
    }
  }
}

/** Where a ray first meets the body near `s`, or null. */
export function touchBody(path: SerpentPath, s: number, from: THREE_NS.Vector3, dir: THREE_NS.Vector3, out: THREE_NS.Vector3) {
  const p = from.clone()
  const q = from.clone()
  let went = 0
  for (let i = 0; i < 26; i++) {
    p.copy(from).addScaledVector(dir, went)
    let d = Infinity
    for (let k = -30; k <= 30; k++) d = Math.min(d, path.at(s + k * 1.4, q).distanceTo(p))
    d -= GIRTH
    if (d < 0.15) { out.copy(p); return true }
    went += d
    if (went > 60) return false
  }
  return false
}

/** A film with softly rounded corners. */
export function createScreen(THREE: Three, w: number, h: number, still: THREE_NS.Texture) {
  const uniforms = { uStill: { value: still }, uFilm: { value: still }, uMix: { value: 0 }, uShow: { value: 0 }, uSize: { value: new THREE.Vector2(w, h) }, uRound: { value: 0.16 } }
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.ShaderMaterial({
    transparent: true,
    uniforms,
    vertexShader: 'varying vec2 vUv; void main(){ vUv = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0); }',
    fragmentShader: `
      uniform sampler2D uStill, uFilm; uniform float uMix, uShow, uRound; uniform vec2 uSize; varying vec2 vUv;
      vec3 lin(vec3 c) { return mix(c / 12.92, pow((c + 0.055) / 1.055, vec3(2.4)), step(0.04045, c)); }
      void main() {
        vec3 c = mix(texture2D(uStill, vUv).rgb, texture2D(uFilm, vUv).rgb, uMix);
        // It opens from its middle line, like a scale lifting.
        vec2 half_ = uSize * 0.5 * vec2(1.0, mix(0.02, 1.0, uShow));
        vec2 q = abs((vUv - 0.5) * uSize) - half_ + uRound;
        float d = length(max(q, 0.0)) + min(max(q.x, q.y), 0.0) - uRound;
        float a = smoothstep(fwidth(d), -fwidth(d), d) * smoothstep(0.0, 0.25, uShow);
        if (a < 0.004) discard;
        gl_FragColor = vec4(lin(c), a);
        #include <colorspace_fragment>
      }`
  }))
  mesh.renderOrder = 2
  return { mesh, uniforms }
}

export { smooth }
