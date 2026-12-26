<script setup lang="ts">
/**
 * Living real black-and-white coiled snake `e` centerpiece.
 *
 * - Lightweight native WebGL fragment shader deforms `/brand/snake-e-real-bw-cutout.png`
 *   with anatomically scoped micro-motion (coordinates measured to 1px on 512x512):
 *     1. Calm asymmetric chest/coil respiration
 *     2. Slow traveling muscular wave along the spiral body
 *     3. Delicate bottom whip-tail sway
 *     4. Subtle head poise & pointer-reactive gaze shift
 *     5. Realistic periodic eyelid blink + live specular eye catchlight
 *     6. Whisper-subtle directional silver studio rim light across the scales
 * - Quotes appear one at a time along the exact outer contour SVG `<textPath>`,
 *   gliding slowly and fading gently away.
 * - Automatically falls back to the static crisp cutout image when WebGL is
 *   unavailable or when OS prefers-reduced-motion / Settings -> Motion is off.
 */
const props = withDefaults(defineProps<{
  theme?: 'dark' | 'light'
}>(), { theme: 'dark' })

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

// Exact outer contour offset 26px radially outward from utils/brandMark.ts
// mapped to match the centered 620x620 real B&W snake inside a 1000x1000 viewBox.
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
const glReady = ref(false)
const reduced = ref(false)

const currentQuote = ref(QUOTES[0]!)
const startOffset = ref(24)
const quoteOpacity = ref(0.88)

let raf = 0
let startTime = 0
let targetPtrX = 0
let targetPtrY = 0
let ptrX = 0
let ptrY = 0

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

// Blink envelope: quick natural eyelid close (~180ms) every ~5.4s, occasional double blink
function blinkAmount(sec: number): number {
  const period = 5.4
  const local = sec % period
  if (local >= 2.2 && local <= 2.40) {
    return Math.sin(((local - 2.2) / 0.20) * Math.PI)
  }
  // Subtle secondary double-blink every other cycle
  if (Math.floor(sec / period) % 2 === 1 && local >= 2.52 && local <= 2.69) {
    return Math.sin(((local - 2.52) / 0.17) * Math.PI) * 0.88
  }
  return 0
}

function onPointerMove(e: PointerEvent) {
  if (!stageEl.value) return
  const r = stageEl.value.getBoundingClientRect()
  const nx = ((e.clientX - r.left) / Math.max(1, r.width)) * 2 - 1
  const ny = ((e.clientY - r.top) / Math.max(1, r.height)) * 2 - 1
  targetPtrX = Math.max(-1, Math.min(1, nx))
  targetPtrY = Math.max(-1, Math.min(1, ny))
}

function onPointerLeave() {
  targetPtrX = 0
  targetPtrY = 0
}

const VERT_SRC = `
attribute vec2 a_pos;
varying vec2 v_uv;
void main() {
  v_uv = vec2((a_pos.x + 1.0) * 0.5, 1.0 - (a_pos.y + 1.0) * 0.5);
  gl_Position = vec4(a_pos, 0.0, 1.0);
}
`

// Pixel-verified 512x512 anatomical coordinates:
// Eye center: (225, 267) -> (0.4395, 0.5215)
// Head neck pivot: (282, 264) -> (0.5508, 0.5156)
// Tail zone: y > 0.688 -> full whip sway near (0.492, 0.953)
const FRAG_SRC = `
precision mediump float;
varying vec2 v_uv;
uniform sampler2D u_tex;
uniform float u_time;
uniform float u_blink;
uniform float u_light_mode;
uniform vec2 u_ptr;

void main() {
  vec2 uv = v_uv;
  vec2 center = vec2(0.50, 0.485);
  vec2 d = uv - center;
  float r = length(d);
  float ang = atan(d.y, d.x);

  // 1. Asymmetric calm living respiration (slightly faster inhale, slower exhale)
  float bp = mod(u_time * 0.165, 1.0);
  float breath = sin(bp * 6.2831853) * 0.5 + sin(bp * 12.56637) * 0.12;
  float ringMask = smoothstep(0.08, 0.24, r) * (1.0 - smoothstep(0.41, 0.52, r));
  vec2 radialDir = normalize(d + vec2(1e-5));
  float breathAmp = 0.0052 * breath * ringMask;

  // 2. Slow traveling muscular S-wave along the coiled body
  float coilWave = sin(ang * 2.0 - u_time * 0.72 + r * 9.0) * 0.0028 * ringMask;
  float microRipple = sin(ang * 5.0 - u_time * 1.15) * 0.0010 * ringMask;

  // 3. Tail-tip delicate live whip sway (bottom tapering tail y > 0.68)
  float tailMask = smoothstep(0.67, 0.94, uv.y) * smoothstep(0.60, 0.45, uv.x);
  float tailWave = (sin(u_time * 1.05) * 0.7 + sin(u_time * 2.3 + 0.9) * 0.3) * 0.0095 * tailMask;
  float tailLift = cos(u_time * 0.85) * 0.0025 * tailMask;

  // 4. Subtle living head poise & cursor gaze tracking around inner neck fold
  vec2 headPivot = vec2(0.555, 0.515);
  float headDist = length((uv - vec2(0.445, 0.520)) * vec2(1.0, 1.55));
  float headMask = 1.0 - smoothstep(0.075, 0.145, headDist);
  float tilt = (sin(u_time * 0.62) * 0.011 + u_ptr.x * 0.018) * headMask;
  float cs = cos(tilt);
  float sn = sin(tilt);
  vec2 hOff = uv - headPivot;
  vec2 hRot = vec2(cs * hOff.x - sn * hOff.y, sn * hOff.x + cs * hOff.y) + headPivot;
  vec2 headMove = (hRot - uv) + (vec2(u_ptr.x * 0.0038, u_ptr.y * 0.0032 + sin(u_time * 0.92) * 0.0016)) * headMask;

  // Gentle overall body parallax reacting to user pointer
  vec2 bodyShift = -u_ptr * 0.0022 * (1.0 - headMask);

  // Compose final UV displacement (small, anatomically faithful, zero distortion!)
  vec2 warped = uv
    - radialDir * (breathAmp + coilWave + microRipple)
    - vec2(tailWave, tailLift)
    - headMove
    + bodyShift;

  vec4 tex = texture2D(u_tex, clamp(warped, 0.0, 1.0));
  if (tex.a < 0.01) {
    gl_FragColor = vec4(0.0);
    return;
  }

  // Strictly monochrome luminance
  float lum = dot(tex.rgb, vec3(0.299, 0.587, 0.114));

  // 5. Realistic directional silver studio rim light sweeping across the scales
  vec2 lightDir = normalize(vec2(sin(u_time * 0.34) * 0.85 + u_ptr.x * 0.55, cos(u_time * 0.27) * 0.65 - 0.35 + u_ptr.y * 0.45));
  float rimFactor = max(0.0, dot(radialDir, lightDir));
  float sheenBand = smoothstep(0.45, 1.0, rimFactor) * (0.055 + 0.035 * sin(u_time * 0.55 + ang));
  lum += sheenBand * smoothstep(0.18, 0.72, lum);

  // Contrast polish for dark vs light gallery paper
  float contrast = u_light_mode > 0.5 ? 1.20 : 1.08;
  lum = clamp((lum - 0.5) * contrast + 0.5, 0.0, 1.0);

  // 6. Real viper eye blink + live pointer-reactive pinpoint catchlight
  vec2 eyeCenter = vec2(0.4395, 0.5215);
  vec2 eyePos = (warped - eyeCenter) / vec2(0.0155, 0.0132);
  float eyeDist = length(eyePos);
  if (eyeDist < 1.25) {
    // Smooth eyelid closing down during u_blink
    if (u_blink > 0.01) {
      float lidEdge = mix(1.05, -0.1, u_blink);
      float upperLid = smoothstep(lidEdge + 0.28, lidEdge - 0.08, -eyePos.y) * step(eyeDist, 1.08);
      float lowerLid = smoothstep(lidEdge + 0.28, lidEdge - 0.08, eyePos.y * 1.15) * step(eyeDist, 1.08);
      float closed = clamp(max(upperLid, lowerLid), 0.0, 1.0) * (1.0 - smoothstep(0.88, 1.08, eyeDist));
      // Eyelid tone matches surrounding dark/graphite supraocular scale
      float lidTone = mix(0.24, 0.36, smoothstep(-1.0, 1.0, -eyePos.y));
      lum = mix(lum, lidTone, closed * u_blink * 0.94);
    }

    // Tiny wet living catchlight that subtly follows pointer
    vec2 glintPos = vec2(-0.22 + u_ptr.x * 0.22, -0.28 + u_ptr.y * 0.18);
    float glint = exp(-dot(eyePos - glintPos, eyePos - glintPos) * 18.0);
    lum = clamp(lum + glint * (1.0 - u_blink) * 0.62, 0.0, 1.0);
  }

  // Clean premultiplied output eliminates dark/white alpha fringe specks
  gl_FragColor = vec4(vec3(lum) * tex.a, tex.a);
}
`

function initWebGL(): (() => void) | null {
  const canvas = canvasEl.value
  if (!canvas) return null

  const gl = canvas.getContext('webgl', {
    alpha: true,
    premultipliedAlpha: true,
    antialias: true,
    powerPreference: 'low-power'
  })
  if (!gl) return null

  const compile = (type: number, src: string) => {
    const sh = gl.createShader(type)
    if (!sh) return null
    gl.shaderSource(sh, src)
    gl.compileShader(sh)
    if (!gl.getShaderParameter(sh, gl.COMPILE_STATUS)) {
      gl.deleteShader(sh)
      return null
    }
    return sh
  }

  const vs = compile(gl.VERTEX_SHADER, VERT_SRC)
  const fs = compile(gl.FRAGMENT_SHADER, FRAG_SRC)
  if (!vs || !fs) return null

  const prog = gl.createProgram()
  if (!prog) return null
  gl.attachShader(prog, vs)
  gl.attachShader(prog, fs)
  gl.linkProgram(prog)
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return null

  gl.useProgram(prog)

  const buf = gl.createBuffer()
  gl.bindBuffer(gl.ARRAY_BUFFER, buf)
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW)
  const locPos = gl.getAttribLocation(prog, 'a_pos')
  gl.enableVertexAttribArray(locPos)
  gl.vertexAttribPointer(locPos, 2, gl.FLOAT, false, 0, 0)

  const uTime = gl.getUniformLocation(prog, 'u_time')
  const uBlink = gl.getUniformLocation(prog, 'u_blink')
  const uLight = gl.getUniformLocation(prog, 'u_light_mode')
  const uPtr = gl.getUniformLocation(prog, 'u_ptr')
  const uTex = gl.getUniformLocation(prog, 'u_tex')

  const tex = gl.createTexture()
  let texReady = false

  const img = new Image()
  img.crossOrigin = 'anonymous'
  img.onload = () => {
    gl.bindTexture(gl.TEXTURE_2D, tex)
    gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false)
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, img)
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE)
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE)
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR)
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR)
    gl.uniform1i(uTex, 0)
    texReady = true
    glReady.value = true
  }
  img.src = '/brand/snake-e-real-bw-cutout.png'

  const resize = () => {
    const dpr = Math.min(window.devicePixelRatio || 1, 2)
    const rect = canvas.getBoundingClientRect()
    const w = Math.max(256, Math.round(rect.width * dpr))
    const h = Math.max(256, Math.round(rect.height * dpr))
    if (canvas.width !== w || canvas.height !== h) {
      canvas.width = w
      canvas.height = h
    }
    gl.viewport(0, 0, canvas.width, canvas.height)
  }
  resize()
  window.addEventListener('resize', resize)

  let destroyed = false
  const render = (now: number) => {
    if (destroyed) return
    const elapsedMs = now - startTime
    const sec = elapsedMs / 1000

    // Smooth pointer inertia
    ptrX += (targetPtrX - ptrX) * 0.06
    ptrY += (targetPtrY - ptrY) * 0.06

    // Update contour-gliding quote
    const raw = elapsedMs / CYCLE_MS + 0.36
    const cycleIndex = Math.floor(raw)
    const phase = raw - cycleIndex
    currentQuote.value = QUOTES[cycleIndex % QUOTES.length]!
    startOffset.value = Number((START_OFFSET_MIN + phase * (START_OFFSET_MAX - START_OFFSET_MIN)).toFixed(2))
    quoteOpacity.value = Number((smoothFade(phase) * 0.9).toFixed(3))

    if (texReady) {
      gl.clearColor(0, 0, 0, 0)
      gl.clear(gl.COLOR_BUFFER_BIT)
      gl.uniform1f(uTime, sec)
      gl.uniform1f(uBlink, blinkAmount(sec))
      gl.uniform1f(uLight, props.theme === 'light' ? 1.0 : 0.0)
      gl.uniform2f(uPtr, ptrX, ptrY)
      gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4)
    }

    raf = requestAnimationFrame(render)
  }

  raf = requestAnimationFrame(render)

  return () => {
    destroyed = true
    window.removeEventListener('resize', resize)
    cancelAnimationFrame(raf)
    if (tex) gl.deleteTexture(tex)
    if (buf) gl.deleteBuffer(buf)
    gl.deleteProgram(prog)
    gl.deleteShader(vs)
    gl.deleteShader(fs)
  }
}

let disposeGL: (() => void) | null = null

function startQuoteOnlyFallback() {
  const tick = (now: number) => {
    const elapsedMs = now - startTime
    const raw = elapsedMs / CYCLE_MS + 0.36
    const cycleIndex = Math.floor(raw)
    const phase = raw - cycleIndex
    currentQuote.value = QUOTES[cycleIndex % QUOTES.length]!
    startOffset.value = Number((START_OFFSET_MIN + phase * (START_OFFSET_MAX - START_OFFSET_MIN)).toFixed(2))
    quoteOpacity.value = Number((smoothFade(phase) * 0.9).toFixed(3))
    raf = requestAnimationFrame(tick)
  }
  raf = requestAnimationFrame(tick)
}

onMounted(() => {
  const osReduce = (() => {
    try { return window.matchMedia('(prefers-reduced-motion: reduce)').matches } catch { return false }
  })()
  const appReduce = document.documentElement.getAttribute('data-reduce-motion') === 'on'
  reduced.value = osReduce || appReduce

  if (reduced.value) {
    currentQuote.value = QUOTES[0]!
    startOffset.value = 24
    quoteOpacity.value = 0.84
    return
  }

  startTime = performance.now()
  window.addEventListener('pointermove', onPointerMove, { passive: true })
  window.addEventListener('pointerleave', onPointerLeave)

  disposeGL = initWebGL()
  if (!disposeGL) {
    startQuoteOnlyFallback()
  }
})

onBeforeUnmount(() => {
  window.removeEventListener('pointermove', onPointerMove)
  window.removeEventListener('pointerleave', onPointerLeave)
  if (disposeGL) disposeGL()
  cancelAnimationFrame(raf)
})
</script>

<template>
  <div ref="stageEl" class="sqh" aria-label="Entertrainer living black and white coiled snake with quotes">
    <div class="sqh__halo" aria-hidden="true" />

    <!-- Real-time living WebGL snake layer (exact 62% centered square matching SVG viewBox) -->
    <canvas
      v-show="!reduced"
      ref="canvasEl"
      class="sqh__canvas"
      :class="{ 'is-ready': glReady }"
      aria-hidden="true"
    />

    <!-- Crisp static fallback (shows while texture warms, if WebGL unavailable, or under reduced motion) -->
    <img
      v-if="reduced || !glReady"
      src="/brand/snake-e-real-bw-cutout.png"
      alt="Entertrainer coiled black and white snake emblem"
      width="512"
      height="512"
      class="sqh__fallback"
    />

    <!-- Exact outer contour quote ring overlay -->
    <svg
      class="sqh__svg"
      viewBox="0 0 1000 1000"
      aria-hidden="true"
    >
      <defs>
        <path id="snake-contour-track" :d="CONTOUR_PATH" fill="none" />
      </defs>

      <path
        :d="CONTOUR_PATH"
        fill="none"
        stroke="currentColor"
        stroke-opacity="0.09"
        stroke-width="1.2"
        stroke-linecap="round"
      />

      <text class="sqh__quote-text" :style="{ opacity: quoteOpacity }">
        <textPath
          href="#snake-contour-track"
          :startOffset="`${startOffset}%`"
          method="align"
          spacing="auto"
        >
          {{ currentQuote }}
        </textPath>
      </text>
    </svg>
  </div>
</template>

<style scoped>
.sqh {
  position: relative;
  width: min(88vw, calc(100dvh - 230px), 580px);
  aspect-ratio: 1;
  display: grid;
  place-items: center;
  color: var(--ink);
  user-select: none;
}

.sqh__halo {
  position: absolute;
  inset: 12%;
  border-radius: 50%;
  background: radial-gradient(circle, color-mix(in srgb, var(--ink) 9%, transparent) 0%, transparent 70%);
  pointer-events: none;
}

.sqh__canvas,
.sqh__fallback {
  position: absolute;
  left: 19%;
  top: 19%;
  width: 62%;
  height: 62%;
  display: block;
  pointer-events: none;
}

.sqh__canvas {
  opacity: 0;
  transition: opacity 280ms ease;
}
.sqh__canvas.is-ready {
  opacity: 1;
}

.sqh__fallback {
  object-fit: contain;
  filter: grayscale(1) contrast(1.08);
}
:global(html[data-theme="light"] .sqh__fallback) {
  filter: grayscale(1) contrast(1.20);
}

.sqh__svg {
  position: relative;
  z-index: 2;
  width: 100%;
  height: 100%;
  display: block;
  overflow: visible;
  pointer-events: none;
}

.sqh__quote-text {
  fill: currentColor;
  font-family: var(--font-display);
  font-style: italic;
  font-weight: 500;
  font-size: 24px;
  letter-spacing: 0.03em;
}

@media (max-width: 760px) {
  .sqh {
    width: min(92vw, calc(100dvh - 248px), 420px);
  }
  .sqh__quote-text {
    font-size: 26px;
  }
}
</style>
