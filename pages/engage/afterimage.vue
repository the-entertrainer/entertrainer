<script setup lang="ts">
/**
 * Afterimage — Engage app
 * Colour-afterimage optical illusion with recorded voice guidance.
 * Immersive full-bleed pattern, following /engage/stack:
 * no site header/footer, back chevron top-left, title overlay,
 * signal-yellow PLAY pill. Tokens mirror assets/css/main.css.
 *
 * Recorded voice clips are embedded in composables/afterimageAudio.ts
 * (one per phase + one per countdown number for exact sync).
 */
import { computed, onBeforeUnmount, ref } from 'vue'
import { AFTERIMAGE_AUDIO } from '~/composables/afterimageAudio'

useSeoMeta({
  title: 'Afterimage · Engage',
  description: 'Stare at the red dot, then see colours that are not there. A one-minute colour-afterimage illusion, guided by voice.',
  ogTitle: 'Afterimage · Engage',
  ogDescription: 'Stare at the red dot, then see colours that are not there.',
  ogUrl: 'https://entertrainer.in/engage/afterimage',
})

// Immersive page: opt out of the publication layout, like Stack.
// If the layout is named differently in this repo, adjust here.
definePageMeta({ layout: false })

type Phase = 'idle' | 'adapt' | 'countdown' | 'reveal' | 'done'


interface Segment {
  clip: string
  /** caption chunks shown across the clip, [text, highlightWord] */
  captions: Array<[string, string?]>
}

const ADAPT_SEGMENTS: Segment[] = [
  {
    clip: '01-intro.mp3',
    captions: [
      ['I am going to make you see', 'see'],
      ['colours that are not really there', 'colours'],
      ['Every colour in this picture is wrong', 'wrong'],
      ['The sky is orange. The trees are purple.', 'orange'],
      ['Your own brain is going to fix it', 'brain'],
    ],
  },
  {
    clip: '02-rules.mp3',
    captions: [
      ['Stare at the red dot', 'red dot'],
      ['in the middle of the picture', 'middle'],
      ['Try not to blink', 'blink'],
      ['Keep your phone as still as you can', 'still'],
      ['The steadier your eyes, the stronger this gets', 'stronger'],
    ],
  },
  {
    clip: '03-preview.mp3',
    captions: [
      ['In a few seconds, I will take', 'seconds'],
      ['all the colour away', 'colour'],
      ['The picture will turn black and white', 'black and white'],
      ['But you will still see a blue sky', 'blue sky'],
      ['dark green leaves, bright green grass', 'green'],
      ['None of it will really be there', 'None'],
      ['Just keep staring at the dot', 'staring'],
    ],
  },
  {
    clip: '04-countdown-intro.mp3',
    captions: [['Almost there. Keep staring', 'staring']],
  },
]

const REVEAL_SEGMENTS: Segment[] = [
  {
    clip: '06-reveal.mp3',
    captions: [
      ['Now. The colour is gone.', 'gone'],
      ['This is a black and white picture', 'black and white'],
      ['But look at that blue sky', 'blue sky'],
      ['The green leaves. The bright grass.', 'green'],
      ['Your brain painted all of it', 'brain'],
    ],
  },
  {
    clip: '07-closing.mp3',
    captions: [
      ['Blink a few times, and watch it fade', 'fade'],
      ['That is a colour afterimage', 'afterimage'],
      ['Your eyes adapted to the wrong colours', 'adapted'],
      ['so for a moment, grey looked alive', 'alive'],
    ],
  },
]

const phase = ref<Phase>('idle')
const paused = ref(false)
const muted = ref(false)
const captionsOn = ref(true)
const caption = ref<[string, string?]>(['', undefined])
const countdown = ref<number | null>(null)
const progress = ref(0)

const grey = computed(() => phase.value === 'reveal' || phase.value === 'done')
const running = computed(() => phase.value !== 'idle' && phase.value !== 'done')

let audio: HTMLAudioElement | null = null
let timers: ReturnType<typeof setTimeout>[] = []
let raf = 0
let runToken = 0
let pausedAt = 0
let phaseStartedAt = 0
let phaseDuration = 0

function clearTimers() {
  timers.forEach(clearTimeout)
  timers = []
  cancelAnimationFrame(raf)
}

function later(fn: () => void, ms: number) {
  const id = setTimeout(fn, ms)
  timers.push(id)
  return id
}

function playClip(file: string): Promise<void> {
  return new Promise((resolve) => {
    const token = runToken
    audio?.pause()
    audio = new Audio(AFTERIMAGE_AUDIO[file])
    audio.muted = muted.value
    audio.preload = 'auto'
    const done = () => resolve()
    audio.addEventListener('ended', done, { once: true })
    audio.addEventListener('error', done, { once: true })
    // Safety net: never let a stalled clip hang the activity.
    later(() => { if (token === runToken) done() }, 30000)
    audio.play().catch(done)
  })
}

async function playSegment(seg: Segment) {
  const token = runToken
  const probe = new Audio(AFTERIMAGE_AUDIO[seg.clip])
  const duration = await new Promise<number>((resolve) => {
    probe.addEventListener('loadedmetadata', () => resolve(probe.duration || 10), { once: true })
    probe.addEventListener('error', () => resolve(10), { once: true })
    later(() => resolve(10), 3000)
  })
  if (token !== runToken) return
  const slice = (duration * 1000) / seg.captions.length
  seg.captions.forEach((cap, i) => {
    later(() => { if (token === runToken) caption.value = cap }, i * slice)
  })
  await playClip(seg.clip)
}

async function runCountdown() {
  const token = runToken
  phase.value = 'countdown'
  for (let n = 10; n >= 1; n--) {
    if (token !== runToken) return
    countdown.value = n
    caption.value = ['', undefined]
    playClip(`count-${n}.mp3`)
    await waitWhileRunning(1000)
    if (n === 5) {
      countdown.value = null
      caption.value = ['Just keep looking', 'looking']
      await playClip('05-reminder.mp3')
    }
  }
  countdown.value = null
}

function waitWhileRunning(ms: number): Promise<void> {
  return new Promise((resolve) => {
    const started = performance.now()
    const tick = () => {
      if (!paused.value && performance.now() - started >= ms) return resolve()
      if (paused.value) {
        // Freeze the countdown clock while paused.
        const shift = performance.now() - started
        return later(() => waitWhileRunning(ms - shift).then(resolve), 120)
      }
      raf = requestAnimationFrame(tick)
    }
    tick()
  })
}

async function start() {
  runToken++
  const token = runToken
  clearTimers()
  paused.value = false
  progress.value = 0
  phase.value = 'adapt'
  phaseStartedAt = performance.now()
  // ~40s adaptation + ~12s countdown + ~20s reveal, for the progress hairline.
  phaseDuration = 72000
  trackProgress(token)

  for (const seg of ADAPT_SEGMENTS) {
    if (token !== runToken) return
    await playSegment(seg)
    await waitWhileRunning(350)
  }
  if (token !== runToken) return
  await runCountdown()
  if (token !== runToken) return

  // The reveal: instant cut, no fade. Same scene, greyscale only.
  phase.value = 'reveal'
  for (const seg of REVEAL_SEGMENTS) {
    if (token !== runToken) return
    await playSegment(seg)
    await waitWhileRunning(300)
  }
  if (token !== runToken) return
  phase.value = 'done'
  caption.value = ['', undefined]
  progress.value = 1
}

function trackProgress(token: number) {
  const tick = () => {
    if (token !== runToken || phase.value === 'done' || phase.value === 'idle') return
    if (!paused.value) {
      progress.value = Math.min(0.99, (performance.now() - phaseStartedAt) / phaseDuration)
    } else {
      phaseStartedAt += 50
    }
    raf = requestAnimationFrame(tick)
  }
  tick()
}

function togglePause() {
  if (!running.value) return
  paused.value = !paused.value
  if (paused.value) {
    pausedAt = performance.now()
    audio?.pause()
  } else {
    audio?.play().catch(() => {})
  }
}

function toggleMute() {
  muted.value = !muted.value
  if (audio) audio.muted = muted.value
}

function restart() {
  runToken++
  clearTimers()
  audio?.pause()
  countdown.value = null
  caption.value = ['', undefined]
  progress.value = 0
  paused.value = false
  phase.value = 'idle'
}

onBeforeUnmount(() => {
  runToken++
  clearTimers()
  audio?.pause()
})

const captionParts = computed(() => {
  const [text, highlight] = caption.value
  if (!text || !highlight) return [{ text, hot: false }]
  const i = text.toLowerCase().indexOf(highlight.toLowerCase())
  if (i < 0) return [{ text, hot: false }]
  return [
    { text: text.slice(0, i), hot: false },
    { text: text.slice(i, i + highlight.length), hot: true },
    { text: text.slice(i + highlight.length), hot: false },
  ]
})
</script>

<template>
  <main class="afterimage" :class="{ 'is-grey': grey }">
    <!-- Back to Engage, same chrome as Stack -->
    <NuxtLink to="/engage" class="back" aria-label="Back to Engage">‹</NuxtLink>

    <!-- Controls -->
    <div v-if="running" class="controls">
      <button type="button" class="ctl" :aria-label="paused ? 'Resume' : 'Pause'" @click="togglePause">
        {{ paused ? '▶' : '❚❚' }}
      </button>
      <button type="button" class="ctl ctl--text ctl--wide" :aria-label="muted ? 'Unmute voice' : 'Mute voice'" @click="toggleMute">
        {{ muted ? 'MUTED' : 'SOUND' }}
      </button>
      <button
        type="button"
        class="ctl ctl--text"
        :aria-pressed="captionsOn"
        aria-label="Toggle captions"
        @click="captionsOn = !captionsOn"
      >
        CC
      </button>
      <button type="button" class="ctl" aria-label="Restart" @click="restart">↺</button>
    </div>

    <!-- The scene: one SVG, colour-inverted, then greyscale. Pixel-aligned. -->
    <div class="stage" aria-hidden="true">
      <svg class="scene" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A park with trees, grass and a cloudy sky">
        <defs>
          <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stop-color="#2f7fd0" />
            <stop offset="0.7" stop-color="#8ec9ee" />
            <stop offset="1" stop-color="#cfe9f7" />
          </linearGradient>
          <linearGradient id="grass" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stop-color="#57a83c" />
            <stop offset="1" stop-color="#2e7d24" />
          </linearGradient>
          <radialGradient id="canopy" cx="0.4" cy="0.35" r="0.8">
            <stop offset="0" stop-color="#4d9b3a" />
            <stop offset="0.6" stop-color="#2f7023" />
            <stop offset="1" stop-color="#1d4d16" />
          </radialGradient>
        </defs>

        <rect width="1200" height="430" fill="url(#sky)" />
        <!-- clouds -->
        <g fill="#ffffff" opacity="0.92">
          <ellipse cx="180" cy="95" rx="130" ry="34" />
          <ellipse cx="260" cy="75" rx="90" ry="30" />
          <ellipse cx="880" cy="70" rx="150" ry="36" />
          <ellipse cx="985" cy="95" rx="95" ry="28" />
          <ellipse cx="560" cy="55" rx="105" ry="26" />
          <ellipse cx="420" cy="150" rx="80" ry="20" opacity="0.7" />
          <ellipse cx="1080" cy="165" rx="85" ry="20" opacity="0.7" />
        </g>

        <rect y="420" width="1200" height="280" fill="url(#grass)" />
        <!-- long shadows on the grass -->
        <g fill="#1e5c18" opacity="0.45">
          <polygon points="120,700 330,700 215,455 165,455" />
          <polygon points="430,700 660,700 545,450 490,450" />
          <polygon points="760,700 1010,700 880,452 815,452" />
          <polygon points="1020,700 1200,700 1120,460 1075,460" />
        </g>
        <g fill="#7cc65a" opacity="0.5">
          <ellipse cx="300" cy="600" rx="220" ry="26" />
          <ellipse cx="900" cy="640" rx="260" ry="30" />
          <ellipse cx="620" cy="540" rx="180" ry="18" />
        </g>

        <!-- trees: trunks, then layered canopies -->
        <g fill="#5a4030">
          <rect x="178" y="330" width="20" height="140" rx="8" />
          <rect x="505" y="300" width="26" height="165" rx="9" />
          <rect x="838" y="320" width="22" height="148" rx="8" />
          <rect x="1088" y="350" width="16" height="118" rx="7" />
          <rect x="52" y="365" width="14" height="105" rx="6" />
        </g>
        <g fill="url(#canopy)">
          <circle cx="188" cy="285" r="105" />
          <circle cx="120" cy="330" r="72" />
          <circle cx="258" cy="330" r="76" />
          <circle cx="518" cy="240" r="128" />
          <circle cx="425" cy="300" r="86" />
          <circle cx="612" cy="300" r="90" />
          <circle cx="849" cy="272" r="112" />
          <circle cx="770" cy="325" r="78" />
          <circle cx="932" cy="325" r="80" />
          <circle cx="1096" cy="315" r="82" />
          <circle cx="59" cy="330" r="64" />
        </g>
        <!-- canopy highlights -->
        <g fill="#79c455" opacity="0.55">
          <circle cx="150" cy="245" r="42" />
          <circle cx="465" cy="195" r="52" />
          <circle cx="800" cy="230" r="45" />
          <circle cx="1062" cy="282" r="34" />
          <circle cx="575" cy="268" r="36" />
        </g>
      </svg>

      <!-- Fixation dot: exact centre, stays red in both states -->
      <span v-if="running" class="dot" />
    </div>

    <!-- Countdown numeral -->
    <div v-if="countdown !== null" class="countdown" aria-live="polite">{{ countdown }}</div>

    <!-- Captions -->
    <p v-if="captionsOn && caption[0] && running" class="caption" aria-live="polite">
      <template v-for="(part, i) in captionParts" :key="i">
        <span :class="{ hot: part.hot }">{{ part.text }}</span>
      </template>
    </p>

    <!-- Idle / title overlay, following Stack -->
    <section v-if="phase === 'idle'" class="overlay">
      <p class="eyebrow">Engage · Optical illusion</p>
      <h1>AFTERIMAGE</h1>
      <p class="standfirst">
        Stare at the red dot. Then see colours that are not there.
        Sound on — a voice will guide you.
      </p>
      <button type="button" class="play" @click="start">▶ PLAY</button>
      <p class="hint">ABOUT A MINUTE · KEEP THE PHONE STILL</p>
    </section>

    <!-- End overlay -->
    <section v-if="phase === 'done'" class="overlay">
      <p class="eyebrow">Engage · Optical illusion</p>
      <h1>GREY, ALIVE.</h1>
      <p class="standfirst">
        That blue sky was your brain, repainting the world from memory.
        It fades as your eyes readapt.
      </p>
      <button type="button" class="play" @click="start">▶ PLAY AGAIN</button>
      <p class="hint"><NuxtLink to="/engage" class="hint-link">BACK TO ENGAGE</NuxtLink></p>
    </section>

    <!-- Progress hairline -->
    <div v-if="running" class="progress" aria-hidden="true">
      <span :style="{ transform: `scaleX(${progress})` }" />
    </div>
  </main>
</template>

<style scoped>
/* Tokens mirror the publication stylesheet (see /colophon):
   paper, ink, signal yellow — yellow is a fill, never text on paper. */
.afterimage {
  --ink: #161618;
  --paper: #ffffff;
  --accent: #ffd43b;
  --muted: #a7a7ae;
  position: fixed;
  inset: 0;
  background: #101012;
  color: var(--paper);
  font-family: var(--font-ui, Archivo, system-ui, sans-serif);
  overflow: hidden;
  overscroll-behavior: none;
  touch-action: none;
  user-select: none;
  -webkit-user-select: none;
}

.stage {
  position: absolute;
  inset: 0;
  display: grid;
  place-items: center;
}

.scene {
  width: 100%;
  height: 100%;
  display: block;
  /* Colour-inverted park: orange sky, violet trees, magenta grass. */
  filter: invert(1) hue-rotate(180deg) saturate(1.35);
}

.is-grey .scene {
  /* The reveal. No transition — the cut is the illusion. */
  filter: grayscale(1) contrast(1.05);
}

.dot {
  position: absolute;
  left: 50%;
  top: 50%;
  width: 14px;
  height: 14px;
  margin: -7px 0 0 -7px;
  border-radius: 50%;
  background: #e8112d;
  box-shadow: 0 0 0 2px rgba(255, 255, 255, 0.65);
  pointer-events: none;
}

.back {
  position: absolute;
  top: max(16px, env(safe-area-inset-top));
  left: 16px;
  z-index: 5;
  width: 40px;
  height: 40px;
  display: grid;
  place-items: center;
  border-radius: 12px;
  border: 1px solid rgba(255, 255, 255, 0.28);
  background: rgba(16, 16, 18, 0.55);
  color: var(--paper);
  font-size: 24px;
  line-height: 1;
  text-decoration: none;
  backdrop-filter: blur(6px);
}

.controls {
  position: absolute;
  top: max(16px, env(safe-area-inset-top));
  right: 16px;
  z-index: 5;
  display: flex;
  gap: 8px;
}

.ctl {
  width: 40px;
  height: 40px;
  display: grid;
  place-items: center;
  border-radius: 12px;
  border: 1px solid rgba(255, 255, 255, 0.28);
  background: rgba(16, 16, 18, 0.55);
  color: var(--paper);
  font-size: 15px;
  cursor: pointer;
  backdrop-filter: blur(6px);
}

.ctl--wide { width: auto; padding: 0 12px; }
.ctl--text {
  font-family: var(--font-mono, 'IBM Plex Mono', monospace);
  font-size: 12px;
  letter-spacing: 0.08em;
}

.countdown {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 12vh;
  z-index: 4;
  text-align: center;
  font-size: clamp(72px, 18vw, 150px);
  font-weight: 800;
  letter-spacing: -0.03em;
  color: var(--accent);
  text-shadow: 0 2px 24px rgba(0, 0, 0, 0.55);
  pointer-events: none;
}

.caption {
  position: absolute;
  left: 50%;
  transform: translateX(-50%);
  bottom: max(28px, env(safe-area-inset-bottom));
  z-index: 4;
  width: min(92vw, 760px);
  margin: 0;
  text-align: center;
  font-size: clamp(22px, 4.6vw, 38px);
  font-weight: 800;
  line-height: 1.15;
  letter-spacing: -0.01em;
  text-transform: uppercase;
  color: var(--paper);
  text-shadow:
    0 2px 0 rgba(0, 0, 0, 0.85),
    0 0 22px rgba(0, 0, 0, 0.65);
  pointer-events: none;
}

.caption .hot {
  color: var(--accent);
}

.overlay {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  z-index: 6;
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  padding: 48px 24px max(40px, env(safe-area-inset-bottom));
  background: linear-gradient(transparent, rgba(10, 10, 12, 0.88) 38%);
}

.eyebrow {
  margin: 0 0 10px;
  font-family: var(--font-mono, 'IBM Plex Mono', monospace);
  font-size: 12px;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--accent);
}

.overlay h1 {
  margin: 0;
  font-size: clamp(44px, 11vw, 92px);
  font-weight: 800;
  letter-spacing: -0.035em;
  line-height: 0.95;
}

.standfirst {
  margin: 16px 0 26px;
  max-width: 520px;
  font-family: 'Source Serif 4', Georgia, serif;
  font-size: clamp(17px, 2.6vw, 20px);
  line-height: 1.45;
  color: #d8d8de;
}

.play {
  border: 0;
  border-radius: 999px;
  padding: 16px 38px;
  background: var(--accent);
  color: var(--ink);
  font-family: var(--font-ui, Archivo, system-ui, sans-serif);
  font-size: 17px;
  font-weight: 800;
  letter-spacing: 0.04em;
  cursor: pointer;
  box-shadow: 5px 5px 0 rgba(0, 0, 0, 0.85);
  transition: transform 140ms ease, box-shadow 140ms ease;
}

.play:hover,
.play:focus-visible {
  transform: translate(-1px, -1px);
  box-shadow: 6px 6px 0 rgba(0, 0, 0, 0.85);
}

.play:active {
  transform: translate(3px, 3px);
  box-shadow: 2px 2px 0 rgba(0, 0, 0, 0.85);
}

.hint {
  margin: 20px 0 0;
  font-family: var(--font-mono, 'IBM Plex Mono', monospace);
  font-size: 11px;
  letter-spacing: 0.16em;
  text-transform: uppercase;
  color: var(--muted);
}

.hint-link {
  color: inherit;
  text-decoration: none;
  border-bottom: 1px solid currentColor;
}

.progress {
  position: absolute;
  left: 0;
  right: 0;
  bottom: 0;
  height: 3px;
  background: rgba(255, 255, 255, 0.14);
  z-index: 7;
}

.progress span {
  display: block;
  height: 100%;
  background: var(--accent);
  transform-origin: left;
}

:focus-visible {
  outline: 2px solid var(--accent);
  outline-offset: 3px;
}

@media (prefers-reduced-motion: reduce) {
  .play {
    transition: none;
  }
}
</style>
