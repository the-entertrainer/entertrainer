<script setup lang="ts">
/**
 * Afterimage, an Engage eye trick with colour.
 * Stare at the red dot for one minute. Then the picture turns black and
 * white, and you see colours that are not really there.
 * The words around the picture are plain. The recorded voice and its
 * captions are exact and must not be reworded here.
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
const activeWord = ref(-1)
const countdown = ref<number | null>(null)
const progress = ref(0)
const loading = ref(false)

const grey = computed(() => phase.value === 'reveal' || phase.value === 'done')
const running = computed(() => phase.value !== 'idle' && phase.value !== 'done')

let clips: Record<string, string> = {}
const printSrc = ref('')
const printGrey = ref('')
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

const preloaded: HTMLAudioElement[] = []
function preloadCountdown() {
  for (let n = 1; n <= 10; n++) {
    const a = new Audio(clips[`count-${n}.mp3`])
    a.preload = 'auto'
    preloaded.push(a)
  }
}

function playClip(file: string, my: number): Promise<void> {
  return new Promise((resolve) => {
    if (!audio) audio = new Audio()
    audio.pause()
    audio.src = clips[file]!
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
    const words = cap[0].split(' ').length
    void wait(i * slice, my).then(() => {
      if (my !== token) return
      caption.value = cap
      activeWord.value = 0
      for (let w = 1; w < words; w++) {
        void wait((slice / words) * w, my).then(() => { if (my === token) activeWord.value = w })
      }
    })
  })
  await playClip(seg.clip, my)
}

async function runCountdown(my: number) {
  phase.value = 'countdown'
  for (let n = 10; n >= 1; n--) {
    if (my !== token) return
    countdown.value = n
    caption.value = ['', undefined]
    await Promise.race([playClip(`count-${n}.mp3`, my), wait(1100, my)])
    await wait(120, my)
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
    const [mod, print] = await Promise.all([
      import('~/composables/afterimageAudio'),
      import('~/composables/afterimagePrint')
    ])
    clips = mod.AFTERIMAGE_AUDIO
    printSrc.value = print.AFTERIMAGE_INVERTED
    printGrey.value = print.AFTERIMAGE_GREY
    preloadCountdown()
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
onMounted(async () => {
  document.addEventListener('visibilitychange', onVisibility)
  const print = await import('~/composables/afterimagePrint')
  printSrc.value = print.AFTERIMAGE_INVERTED
  printGrey.value = print.AFTERIMAGE_GREY
})
onBeforeUnmount(() => {
  token++
  audio?.pause()
  document.removeEventListener('visibilitychange', onVisibility)
  document.documentElement.classList.remove('ai-playing')
})

const captionParts = computed(() => {
  const [text] = caption.value
  if (!text) return []
  return text.split(' ').map((word, i) => ({ text: word, hot: i === activeWord.value, done: i < activeWord.value }))
})
</script>

<template>
  <ScSpatialStage
    mascot-tip="Fixate on the red dot for 60 seconds to see false colours appear."
    guide-art="/art/art-labs.png"
    guide-alt="Optical afterimage cognitive lab"
  >
    <div class="ai-stage-shell">
      <BrandAppShell id="afterimage">
        <div class="ai" :class="{ 'is-grey': grey }">
          <div v-if="phase === 'idle'" class="ai__intro">
            <h2>Stare at the red dot for one minute.</h2>
            <p>
              A voice will tell you what to do. Then the picture turns black and white.
            </p>
          </div>
          <div v-else-if="phase === 'done'" class="ai__intro">
            <h2>You saw colours that were not there.</h2>
          </div>

          <!-- The picture. Its colours are wrong on purpose. -->
          <figure class="ai__print">
            <div class="ai__frame">
              <div
                v-if="printSrc"
                class="ai__scene"
                role="img"
                :aria-label="grey
                  ? 'The same park picture, now in black and white'
                  : 'A park picture with the wrong colours. The sky is orange and the trees are purple.'"
                :style="{ backgroundImage: `url(${grey ? printGrey : printSrc})` }"
              />
              <div v-else class="ai__scene ai__scene--empty" aria-hidden="true" />
              <span v-if="running" class="ai__dot" aria-hidden="true" />
              <span v-if="countdown !== null" class="ai__count" aria-live="polite">{{ countdown }}</span>
            </div>
            <figcaption class="ai__cap">
              {{ grey
                ? 'This picture is now black and white.'
                : 'This picture has the wrong colours on purpose. The red dot appears when you start.' }}
            </figcaption>
            <span v-if="running" class="ai__progress" aria-hidden="true"><i :style="{ transform: `scaleX(${progress})` }" /></span>
          </figure>

          <!-- Captions sit under the picture, never over it. The words are the
               exact words the voice says. -->
          <p v-if="running && paused" class="ai__caption">Paused. Press Resume when you are ready.</p>
          <p v-else-if="captionsOn && caption[0] && running" class="ai__caption" aria-live="polite">
            <template v-for="(part, i) in captionParts" :key="i"><span :class="{ hot: part.hot, done: part.done }">{{ part.text }}</span>{{ i < captionParts.length - 1 ? ' ' : '' }}</template>
          </p>

          <div class="ai__controls">
            <button v-if="phase === 'idle'" type="button" class="ai__play" :disabled="loading" @click="start">
              <EdSignalIcon name="play" /> {{ loading ? 'Loading the voice. Please wait.' : 'Start the eye trick' }}
            </button>
            <button v-else-if="phase === 'done'" type="button" class="ai__play" @click="start">
              <EdSignalIcon name="restart" /> Do it again
            </button>
            <template v-else>
              <button type="button" class="ai__ctl" @click="setPaused(!paused)">
                <EdSignalIcon :name="paused ? 'play' : 'pause'" /> {{ paused ? 'Resume' : 'Pause' }}
              </button>
              <button type="button" class="ai__ctl" :aria-pressed="muted" @click="toggleMute">
                <EdSignalIcon :name="muted ? 'volume-off' : 'volume'" /> Sound: {{ muted ? 'off' : 'on' }}
              </button>
              <button type="button" class="ai__ctl" :aria-pressed="captionsOn" @click="captionsOn = !captionsOn">
                <EdSignalIcon name="captions" /> Captions: {{ captionsOn ? 'on' : 'off' }}
              </button>
              <button type="button" class="ai__ctl" @click="restart">
                <EdSignalIcon name="restart" /> Start again
              </button>
            </template>
            <span class="ai__note">Turn your sound on. It takes about one minute. Keep your phone still.</span>
          </div>

          <p v-if="phase === 'done'" class="ai__after">
            The picture was black and white. Your eyes had got used to the wrong
            colours, so your brain filled in colours that were not on the screen.
            Blink a few times and the colours fade away.
          </p>
        </div>
      </BrandAppShell>
    </div>
  </ScSpatialStage>
</template>

<style scoped>
.ai-stage-shell {
  max-width: 1020px;
  margin: 12px auto 24px;
  border-radius: 24px;
  background: #FFFDFC;
  color: #18141E;
  border: 3px solid #18141E;
  box-shadow: 0 9px 0 #18141E;
}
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
/* The shell header around this game, in plain readable words. */
:deep(.as__name) { font-size: clamp(36px, 7vw, 56px); }
:deep(.as__top) {
  font: 400 14px/1.4 var(--font-ui);
  letter-spacing: 0;
  text-transform: none;
}
:deep(.as__line) { font: 400 clamp(19px, 2.4vw, 24px)/1.4 var(--font-ui); max-width: 42ch; }
:deep(.as__steps) {
  font: 400 16px/1.45 var(--font-ui);
  letter-spacing: 0;
  text-transform: none;
}
:deep(.as__steps b) { display: none; }
.ai__intro { display: grid; gap: 8px; justify-items: center; text-align: center; }
.ai__intro h2 {
  margin: 0;
  font: 700 clamp(28px, 5.5vw, 40px)/1.15 var(--font-display);
  letter-spacing: -0.01em;
  text-wrap: balance;
}
.ai__intro p {
  margin: 0;
  font: 400 17px/1.55 var(--font-ui);
  max-width: 48ch;
}
.ai__print {
  position: relative;
  /* Above the site grain veil: the stimulus colours must not be
     dimmed by page texture, in either theme. */
  z-index: 9991;
  width: min(100%, 920px, 118svh);
  margin: 0;
  padding: clamp(10px, 2vw, 18px);
  background: var(--surface-elevated);
  border: 1px solid var(--line);
  border-radius: var(--r-card);
  box-shadow: var(--shadow-card);
}
.ai__frame {
  position: relative;
  aspect-ratio: 12 / 7;
  overflow: hidden;
  border-radius: var(--r-media);
  border: 1px solid var(--line);
  background: var(--surface-sunken);
}
.ai__scene {
  width: 100%;
  height: 100%;
  display: block;
  background-size: cover;
  background-position: center;
  user-select: none;
}
.ai__scene--empty { background: var(--surface-sunken); }
.ai__dot {
  position: absolute;
  left: 50%;
  top: 50%;
  width: 18px;
  height: 18px;
  margin: -9px 0 0 -9px;
  border-radius: 50%;
  background: #E8112D;
  box-shadow: 0 0 0 2px rgba(255, 255, 255, 0.9);
  pointer-events: none;
}
.ai__count {
  position: absolute;
  right: clamp(14px, 3vw, 30px);
  bottom: clamp(6px, 2vw, 18px);
  font: 700 clamp(56px, 10vw, 104px)/1 var(--font-display);
  letter-spacing: -0.04em;
  color: var(--accent);
  background: #161618;
  padding: 0 0.22em;
  border-radius: 12px;
  pointer-events: none;
}
.ai__cap {
  padding-top: 12px;
  font: 400 14.5px/1.45 var(--font-ui);
  color: var(--ink-soft);
}
.ai__progress {
  position: absolute;
  left: 12px;
  right: 12px;
  bottom: 0;
  height: 3px;
  border-radius: 3px;
  overflow: hidden;
  background: var(--line);
}
.ai__progress i {
  display: block;
  height: 100%;
  background: var(--accent);
  transform-origin: left;
}
.ai__caption {
  margin: 0;
  min-height: 2.6em;
  width: min(100%, 34ch);
  text-align: center;
  text-wrap: balance;
  overflow-wrap: break-word;
  font: 400 clamp(21px, 3vw, 28px)/1.3 var(--font-display);
  color: var(--ink);
}
.ai__caption span { transition: background-color .18s ease, color .18s ease; border-radius: 4px; }
.ai__caption .done { opacity: .55; }
.ai__caption .hot {
  background: var(--accent);
  color: var(--accent-ink);
  padding: 0 0.18em;
  box-decoration-break: clone;
  -webkit-box-decoration-break: clone;
}
.ai__controls {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: center;
  gap: 10px 12px;
}
.ai__play {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  min-height: var(--btn-h-lg);
  padding: 0 30px;
  border: 1px solid var(--accent);
  border-radius: var(--r-pill);
  background: var(--accent);
  color: var(--accent-ink);
  font: 700 15.5px/1 var(--font-ui);
  cursor: pointer;
  box-shadow: var(--shadow-card);
  transition: transform 0.15s var(--br-ease), background-color 0.16s ease, box-shadow 0.16s ease;
}
.ai__play:hover:not(:disabled),
.ai__play:focus-visible {
  background: var(--accent-strong);
  border-color: var(--accent-strong);
  transform: translateY(-1px);
  box-shadow: var(--shadow-card-hover);
}
.ai__play:active:not(:disabled) {
  transform: scale(.98);
}
.ai__play:disabled { opacity: 0.6; cursor: wait; }
.ai__ctl {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  min-height: var(--btn-h);
  padding: 0 18px;
  border: 1px solid var(--line-strong);
  border-radius: var(--r-pill);
  background: var(--surface-elevated);
  color: var(--ink);
  font: 600 14px/1 var(--font-ui);
  cursor: pointer;
  transition: background-color 0.16s ease, border-color 0.16s ease, color 0.16s ease;
}
.ai__ctl:hover { border-color: var(--ink); background: var(--surface); }
.ai__ctl[aria-pressed="true"] {
  background: var(--ink);
  border-color: var(--ink);
  color: var(--paper);
}
.ai__note { font: 400 14.5px/1.45 var(--font-ui); color: var(--muted); text-align: center; }
.ai__after {
  margin: 0;
  max-width: 46ch;
  text-align: center;
  font: 400 clamp(16px, 2vw, 18px)/1.55 var(--font-ui);
  color: var(--ink-soft);
}
:focus-visible { outline: 2px solid var(--focus); outline-offset: 3px; }
.ai__play :deep(.ps-icon), .ai__ctl :deep(.ps-icon) { width: 18px; height: 18px; }
.ai__play :deep(.ps-icon svg), .ai__ctl :deep(.ps-icon svg) { width: 18px; height: 18px; stroke-width: 1.8; }

@media (max-width: 860px) {
  .ai { gap: 14px; }
  .ai__print { width: 100%; padding: 8px; box-shadow: 5px 5px 0 var(--ink); }
  .ai__cap { padding-top: 8px; font-size: 14px; }
  .ai__caption { font-size: 19px; line-height: 1.35; min-height: 2.7em; width: 100%; padding: 0 6px; }
  .ai__controls { display: flex; justify-content: center; width: 100%; gap: 10px; }
  .ai__play { grid-column: 1 / -1; justify-content: center; width: 100%; min-height: 56px; font-size: 17px; }
  .ai__ctl { min-height: 48px; }
  .ai__note { grid-column: 1 / -1; text-align: center; }
  .ai__count { font-size: 64px; }
  .ai__dot { width: 16px; height: 16px; margin: -8px 0 0 -8px; }
  :deep(.as__title) { margin-top: 14px; gap: 14px; }
  :deep(.as__sun) { width: 52px; }
  :deep(.as__name) { font-size: clamp(34px, 10vw, 44px); }
  :deep(.as__line) { font-size: 17px; margin-top: 10px; }
  :deep(.as__steps) { grid-template-columns: 1fr; gap: 6px; margin-top: 12px; font-size: 15px; }
  :deep(.as__body) { margin-top: 20px; }
}
@media (prefers-reduced-motion: reduce) {
  .ai__play,
  .ai__caption span { transition: none; }
}
</style>

<style>
/* During fixation the sun cursor must not cover captions or controls. */
html.ai-playing .br-cursor { display: none !important; }
/* Clean screen during fixation: shell header, kin and pager step away. */
html.ai-playing .as__head,
html.ai-playing .as__kin,
html.ai-playing .as__pager { display: none !important; }
html.ai-playing .as { padding-top: 18px; }
html.ai-playing, html.ai-playing button { cursor: auto; }
</style>
