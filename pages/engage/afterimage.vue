<script setup lang="ts">
/**
 * Afterimage — Engage game.
 * A colour-afterimage illusion inside the family shell: the print on
 * paper is the only place colour is allowed to misbehave. Everything
 * around it follows DESIGN.md (cream paper, ink, one sun yellow,
 * Fraunces display, mono meta) and the cover look in AGENTS.md.
 *
 * Voice clips are recorded narration, one per phase and one per
 * countdown number. They are embedded as data URIs in
 * composables/afterimageAudio.ts because the GitHub connector push
 * route is text-only; the module is loaded lazily on Play so the
 * clips never weigh down the page for anyone who does not start.
 */
definePageMeta({ pageTransition: { name: 'fade', mode: 'out-in' } })

type Phase = 'idle' | 'adapt' | 'countdown' | 'reveal' | 'done'

interface Segment {
  clip: string
  captions: Array<[string, string?]>
}

const ADAPT: Segment[] = [
  { clip: '01-intro.mp3', captions: [
    ['I am going to make you see', 'see'],
    ['colours that are not really there', 'colours'],
    ['Every colour in this picture is wrong', 'wrong'],
    ['The sky is orange. The trees are purple.', 'orange'],
    ['Your own brain is going to fix it', 'brain'],
  ] },
  { clip: '02-rules.mp3', captions: [
    ['Stare at the red dot', 'red dot'],
    ['in the middle of the picture', 'middle'],
    ['Try not to blink', 'blink'],
    ['Keep your phone as still as you can', 'still'],
    ['The steadier your eyes, the stronger this gets', 'stronger'],
  ] },
  { clip: '03-preview.mp3', captions: [
    ['In a few seconds, I will take', 'seconds'],
    ['all the colour away', 'colour'],
    ['The picture will turn black and white', 'black and white'],
    ['But you will still see a blue sky', 'blue sky'],
    ['dark green leaves, bright green grass', 'green'],
    ['None of it will really be there', 'None'],
    ['Just keep staring at the dot', 'staring'],
  ] },
  { clip: '04-countdown-intro.mp3', captions: [['Almost there. Keep staring', 'staring']] },
]

const REVEAL: Segment[] = [
  { clip: '06-reveal.mp3', captions: [
    ['Now. The colour is gone.', 'gone'],
    ['This is a black and white picture', 'black and white'],
    ['But look at that blue sky', 'blue sky'],
    ['The green leaves. The bright grass.', 'green'],
    ['Your brain painted all of it', 'brain'],
  ] },
  { clip: '07-closing.mp3', captions: [
    ['Blink a few times, and watch it fade', 'fade'],
    ['That is a colour afterimage', 'afterimage'],
    ['Your eyes adapted to the wrong colours', 'adapted'],
    ['so for a moment, grey looked alive', 'alive'],
  ] },
]

const phase = ref<Phase>('idle')
const paused = ref(false)
const muted = ref(false)
const captionsOn = ref(true)
const caption = ref<[string, string?]>(['', undefined])
const countdown = ref<number | null>(null)
const progress = ref(0)
const loading = ref(false)

const grey = computed(() => phase.value === 'reveal' || phase.value === 'done')
const running = computed(() => phase.value !== 'idle' && phase.value !== 'done')

let clips: Record<string, string> = {}
let audio: HTMLAudioElement | null = null
let token = 0
let startedAt = 0
let pausedTotal = 0
let pauseBegan = 0
const TOTAL_MS = 72000

/** Pause-aware wait: time only counts while running and visible. */
function wait(ms: number, my: number): Promise<void> {
  return new Promise((resolve) => {
    let left = ms
    let last = performance.now()
    const tick = () => {
      if (my !== token) return resolve()
      const now = performance.now()
      if (!paused.value) left -= now - last
      last = now
      if (left <= 0) return resolve()
      setTimeout(tick, 50)
    }
    tick()
  })
}

function playClip(file: string, my: number): Promise<void> {
  return new Promise((resolve) => {
    audio?.pause()
    audio = new Audio(clips[file])
    audio.muted = muted.value
    audio.preload = 'auto'
    let settled = false
    const done = () => { if (!settled) { settled = true; resolve() } }
    audio.addEventListener('ended', done, { once: true })
    audio.addEventListener('error', done, { once: true })
    // A stalled clip must never hang the activity.
    void wait(30000, my).then(done)
    audio.play().catch(done)
  })
}

async function playSegment(seg: Segment, my: number) {
  const probe = new Audio(clips[seg.clip])
  const duration = await new Promise<number>((resolve) => {
    probe.addEventListener('loadedmetadata', () => resolve(probe.duration || 10), { once: true })
    probe.addEventListener('error', () => resolve(10), { once: true })
    setTimeout(() => resolve(10), 3000)
  })
  if (my !== token) return
  const slice = (duration * 1000) / seg.captions.length
  seg.captions.forEach((cap, i) => {
    void wait(i * slice, my).then(() => { if (my === token) caption.value = cap })
  })
  await playClip(seg.clip, my)
}

async function runCountdown(my: number) {
  phase.value = 'countdown'
  for (let n = 10; n >= 1; n--) {
    if (my !== token) return
    countdown.value = n
    caption.value = ['', undefined]
    void playClip(`count-${n}.mp3`, my)
    await wait(1000, my)
    if (n === 5) {
      countdown.value = null
      caption.value = ['Just keep looking', 'looking']
      await playClip('05-reminder.mp3', my)
    }
  }
  countdown.value = null
}

function trackProgress(my: number) {
  const tick = () => {
    if (my !== token || !running.value) return
    const elapsed = performance.now() - startedAt - pausedTotal - (paused.value ? performance.now() - pauseBegan : 0)
    progress.value = Math.min(0.99, Math.max(0, elapsed / TOTAL_MS))
    requestAnimationFrame(tick)
  }
  tick()
}

async function start() {
  const my = ++token
  phase.value = 'adapt'
  caption.value = ['', undefined]
  countdown.value = null
  loading.value = true
  try {
    const mod = await import('~/composables/afterimageAudio')
    clips = mod.AFTERIMAGE_AUDIO
  } finally {
    loading.value = false
  }
  if (my !== token) return
  paused.value = false
  pausedTotal = 0
  progress.value = 0
  startedAt = performance.now()
  phase.value = 'adapt'
  trackProgress(my)
  for (const seg of ADAPT) {
    if (my !== token) return
    await playSegment(seg, my)
    await wait(350, my)
  }
  if (my !== token) return
  await runCountdown(my)
  if (my !== token) return
  // The reveal: instant cut, no fade. Same print, greyscale only.
  phase.value = 'reveal'
  for (const seg of REVEAL) {
    if (my !== token) return
    await playSegment(seg, my)
    await wait(300, my)
  }
  if (my !== token) return
  phase.value = 'done'
  caption.value = ['', undefined]
  progress.value = 1
}

function setPaused(next: boolean) {
  if (!running.value || paused.value === next) return
  paused.value = next
  if (next) {
    pauseBegan = performance.now()
    audio?.pause()
  } else {
    pausedTotal += performance.now() - pauseBegan
    audio?.play().catch(() => {})
  }
}

function onVisibility() {
  // Fixation cannot survive a hidden tab; pause honestly instead of
  // letting the clock run and quietly ruining the illusion.
  if (document.hidden) setPaused(true)
}

function toggleMute() {
  muted.value = !muted.value
  if (audio) audio.muted = muted.value
}

function restart() {
  token++
  audio?.pause()
  countdown.value = null
  caption.value = ['', undefined]
  progress.value = 0
  paused.value = false
  phase.value = 'idle'
}

watch(running, (on) => document.documentElement.classList.toggle('ai-playing', on))
onMounted(() => document.addEventListener('visibilitychange', onVisibility))
onBeforeUnmount(() => {
  token++
  audio?.pause()
  document.removeEventListener('visibilitychange', onVisibility)
  document.documentElement.classList.remove('ai-playing')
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
  <BrandAppShell id="afterimage">
    <div class="ai" :class="{ 'is-grey': grey }">
      <!-- The print: colour misbehaves only inside this frame. -->
      <figure class="ai__print">
        <div class="ai__frame">
          <svg class="ai__scene" viewBox="0 0 1200 700" preserveAspectRatio="xMidYMid slice" role="img" aria-label="A park print: trees, grass and a cloudy sky, shown in inverted colours">
            <defs>
              <pattern id="ai-hatch" width="9" height="9" patternTransform="rotate(45)" patternUnits="userSpaceOnUse">
                <line x1="0" y1="0" x2="0" y2="9" stroke="var(--ai-hatch)" stroke-width="1.4" opacity="0.09" />
              </pattern>
            </defs>
            <rect width="1200" height="430" fill="var(--ai-sky)" />
            <g fill="var(--ai-cloud)">
              <ellipse cx="190" cy="95" rx="135" ry="34" />
              <ellipse cx="275" cy="72" rx="88" ry="28" />
              <ellipse cx="885" cy="70" rx="152" ry="36" />
              <ellipse cx="990" cy="96" rx="94" ry="27" />
              <ellipse cx="565" cy="54" rx="104" ry="25" />
              <ellipse cx="425" cy="150" rx="80" ry="19" opacity="0.75" />
              <ellipse cx="1080" cy="164" rx="84" ry="19" opacity="0.75" />
            </g>
            <rect y="420" width="1200" height="280" fill="var(--ai-grass)" />
            <g fill="var(--ai-shadow)" opacity="0.55">
              <polygon points="120,700 335,700 215,455 163,455" />
              <polygon points="430,700 665,700 545,450 488,450" />
              <polygon points="760,700 1015,700 880,452 813,452" />
              <polygon points="1020,700 1200,700 1120,460 1073,460" />
            </g>
            <g fill="var(--ai-trunk)">
              <rect x="178" y="330" width="20" height="140" rx="8" />
              <rect x="505" y="300" width="26" height="165" rx="9" />
              <rect x="838" y="320" width="22" height="148" rx="8" />
              <rect x="1088" y="350" width="16" height="118" rx="7" />
              <rect x="52" y="365" width="14" height="105" rx="6" />
            </g>
            <g fill="var(--ai-canopy)">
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
            <g fill="var(--ai-leaf)" opacity="0.8">
              <circle cx="150" cy="245" r="42" />
              <circle cx="465" cy="195" r="52" />
              <circle cx="800" cy="230" r="45" />
              <circle cx="1062" cy="282" r="34" />
              <circle cx="575" cy="268" r="36" />
            </g>
            <rect width="1200" height="700" fill="url(#ai-hatch)" />
          </svg>
          <span v-if="running" class="ai__dot" aria-hidden="true" />
          <span v-if="countdown !== null" class="ai__count" aria-live="polite">{{ countdown }}</span>
        </div>
        <figcaption class="ai__cap br-meta">
          <span>{{ grey ? 'The same print, in grey' : 'The print, in the wrong colours' }}</span>
          <span>Fig. 01</span>
        </figcaption>
        <span v-if="running" class="ai__progress" aria-hidden="true"><i :style="{ transform: `scaleX(${progress})` }" /></span>
      </figure>

      <!-- Captions sit on paper, under the print, never over the scene. -->
      <p v-if="captionsOn && caption[0] && running" class="ai__caption" aria-live="polite">
        <template v-for="(part, i) in captionParts" :key="i">
          <span :class="{ hot: part.hot }">{{ part.text }}</span>
        </template>
      </p>
      <p v-else-if="running && paused" class="ai__caption">Paused. Your eyes get a rest.</p>

      <div class="ai__controls">
        <button v-if="phase === 'idle'" type="button" class="ai__play" :disabled="loading" @click="start">
          <EdSignalIcon name="play" /> {{ loading ? 'Loading voice…' : 'Play' }}
        </button>
        <button v-else-if="phase === 'done'" type="button" class="ai__play" @click="start"><EdSignalIcon name="restart" /> Play again</button>
        <template v-else>
          <button type="button" class="ai__ctl" @click="setPaused(!paused)"><EdSignalIcon :name="paused ? 'play' : 'pause'" /> {{ paused ? 'Resume' : 'Pause' }}</button>
          <button type="button" class="ai__ctl" :aria-pressed="muted" @click="toggleMute"><EdSignalIcon :name="muted ? 'volume-off' : 'volume'" /> {{ muted ? 'Voice off' : 'Voice on' }}</button>
          <button type="button" class="ai__ctl" :aria-pressed="captionsOn" @click="captionsOn = !captionsOn"><EdSignalIcon name="captions" /> Captions</button>
          <button type="button" class="ai__ctl" @click="restart"><EdSignalIcon name="restart" /> Restart</button>
        </template>
        <span class="ai__note br-meta">Sound on · about a minute · keep still</span>
      </div>

      <p v-if="phase === 'done'" class="ai__after">
        That blue sky was your brain, repainting the world from memory.
        Blink a few times and it fades, as your eyes readapt.
      </p>
    </div>
  </BrandAppShell>
</template>

<style scoped>
.ai {
  display: grid;
  gap: 20px;
  justify-items: center;
  /* Authored inverted palette. CSS filter on the SVG did not apply
     reliably in the site shell, so the print carries its own colours:
     orange sky, violet trees, magenta grass. */
  --ai-sky: #E07B2A;
  --ai-cloud: #2A3A4A;
  --ai-grass: #A03D8F;
  --ai-shadow: #C45AA8;
  --ai-trunk: #7E93A8;
  --ai-canopy: #4A1E7A;
  --ai-leaf: #8A5AB8;
  --ai-hatch: #F7F1E4;
}
.ai.is-grey {
  --ai-sky: #B4B4B4;
  --ai-cloud: #F0F0F0;
  --ai-grass: #8A8A8A;
  --ai-shadow: #6E6E6E;
  --ai-trunk: #666666;
  --ai-canopy: #484848;
  --ai-leaf: #767676;
  --ai-hatch: #222222;
}
/* Long one-word name: keep the shell title inside a phone viewport. */
:deep(.as__name) { font-size: clamp(42px, 12.5vw, var(--br-giant)); }
.ai__print {
  position: relative;
  /* Above the site grain veil: the stimulus colours must not be
     dimmed by page texture, in either theme. */
  z-index: 9991;
  width: min(100%, 920px, 118svh);
  margin: 0;
  padding: clamp(10px, 2vw, 18px);
  background: var(--br-paper);
  border: 1.5px solid var(--ink);
  box-shadow: 8px 8px 0 var(--ink);
}
.ai__frame {
  position: relative;
  aspect-ratio: 12 / 7;
  overflow: hidden;
  border: 1px solid var(--ink);
  background: var(--br-ink);
}
.ai__scene {
  width: 100%;
  height: 100%;
  display: block;
}
.ai__dot {
  position: absolute;
  left: 50%;
  top: 50%;
  width: 18px;
  height: 18px;
  margin: -9px 0 0 -9px;
  border-radius: 50%;
  background: #E8112D;
  box-shadow: 0 0 0 2px rgba(247, 241, 228, 0.8);
  pointer-events: none;
}
.ai__count {
  position: absolute;
  right: clamp(14px, 3vw, 30px);
  bottom: clamp(6px, 2vw, 18px);
  font: 800 clamp(56px, 10vw, 104px)/1 var(--font-display);
  letter-spacing: -0.04em;
  color: var(--br-sun);
  background: var(--br-ink);
  padding: 0 0.22em;
  border-radius: 12px;
  pointer-events: none;
}
.ai__cap {
  display: flex;
  justify-content: space-between;
  gap: 16px;
  padding-top: 12px;
  color: var(--gray-500);
}
.ai__progress {
  position: absolute;
  left: 0;
  right: 0;
  bottom: -1.5px;
  height: 3px;
  background: color-mix(in srgb, var(--ink) 22%, transparent);
}
.ai__progress i {
  display: block;
  height: 100%;
  background: var(--br-sun);
  transform-origin: left;
}
.ai__caption {
  margin: 0;
  min-height: 2.6em;
  display: grid;
  place-items: center;
  max-width: 34ch;
  text-align: center;
  font: 400 clamp(21px, 3vw, 28px)/1.3 var(--font-display);
  color: var(--ink);
}
.ai__caption .hot {
  background: var(--br-sun);
  color: var(--br-ink);
  padding: 0 0.18em;
  box-decoration-break: clone;
  -webkit-box-decoration-break: clone;
}
.ai__controls {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: center;
  gap: 10px 14px;
}
.ai__play {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  min-height: 52px;
  padding: 0 34px;
  border: 1.5px solid var(--ink);
  border-radius: 999px;
  background: var(--br-sun);
  color: var(--br-ink);
  font: 800 16px/1 var(--font-ui);
  letter-spacing: 0.02em;
  cursor: pointer;
  box-shadow: 5px 5px 0 var(--ink);
  transition: transform 0.15s var(--br-ease), box-shadow 0.15s var(--br-ease);
}
.ai__play:hover:not(:disabled),
.ai__play:focus-visible {
  transform: translate(-1px, -1px);
  box-shadow: 6px 6px 0 var(--ink);
}
.ai__play:active:not(:disabled) {
  transform: translate(3px, 3px);
  box-shadow: 2px 2px 0 var(--ink);
}
.ai__play:disabled { opacity: 0.6; cursor: wait; }
.ai__ctl {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  min-height: 44px;
  padding: 0 18px;
  border: 1.5px solid var(--ink);
  border-radius: 999px;
  background: transparent;
  color: var(--ink);
  font: 700 13px/1 var(--font-ui);
  cursor: pointer;
}
.ai__ctl[aria-pressed="true"] {
  background: var(--br-ink);
  color: var(--br-paper);
}
.ai__note { color: var(--gray-500); }
.ai__after {
  margin: 0;
  max-width: 46ch;
  text-align: center;
  font: 400 clamp(17px, 2.2vw, 20px)/1.5 var(--font-body);
  color: var(--ink);
}
:focus-visible { outline: 2px solid var(--ink); outline-offset: 3px; }
.ai__play :deep(.ps-icon), .ai__ctl :deep(.ps-icon) { width: 18px; height: 18px; }
.ai__play :deep(.ps-icon svg), .ai__ctl :deep(.ps-icon svg) { width: 18px; height: 18px; stroke-width: 1.8; }

@media (max-width: 860px) {
  .ai { gap: 14px; }
  .ai__print { width: 100%; padding: 8px; box-shadow: 5px 5px 0 var(--ink); }
  .ai__cap { padding-top: 8px; font-size: 9px; }
  .ai__caption { font-size: 20px; min-height: 2.6em; max-width: 30ch; }
  .ai__controls { display: grid; grid-template-columns: 1fr 1fr; width: 100%; gap: 8px; }
  .ai__play { grid-column: 1 / -1; justify-content: center; width: 100%; min-height: 56px; font-size: 17px; }
  .ai__ctl { justify-content: center; min-height: 48px; padding: 0 10px; font-size: 13px; }
  .ai__note { grid-column: 1 / -1; text-align: center; }
  .ai__count { font-size: 64px; }
  .ai__dot { width: 16px; height: 16px; margin: -8px 0 0 -8px; }
  :deep(.as__title) { margin-top: 14px; gap: 14px; }
  :deep(.as__sun) { width: 52px; }
  :deep(.as__name) { font-size: clamp(38px, 11.5vw, 56px); }
  :deep(.as__line) { font-size: 17px; margin-top: 10px; }
  :deep(.as__steps) { grid-template-columns: 1fr; gap: 4px; margin-top: 12px; font-size: 10px; }
  :deep(.as__body) { margin-top: 20px; }
}
@media (prefers-reduced-motion: reduce) {
  .ai__play { transition: none; }
}
</style>

<style>
/* During fixation the sun cursor must not cover captions or controls. */
html.ai-playing .br-cursor { display: none !important; }
html.ai-playing, html.ai-playing button { cursor: auto; }
</style>
