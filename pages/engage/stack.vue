<script setup lang="ts">
/**
 * Stack, an Engage game. Tap to drop each moving block onto the tower.
 * Only the part that lands on the tower stays.
 */
import { useThemeStore } from '~/stores/theme'
import {
  createStackEngine,
  STACK_PALETTE_DARK,
  STACK_PALETTE_LIGHT,
  type StackEngine,
  type StackPhase,
} from '~/composables/stack/useStackEngine'

useSeoMeta({
  title: 'Stack · Engage',
  description: 'Tap to drop each block. Only the part that lands on the tower stays. Stack as high as you can.',
  ogDescription: 'Tap to drop each block. Stack as high as you can.',
  ogUrl: 'https://www.entertrainer.in/engage/stack',
})

const BEST_KEY = 'entertrainer-stack-best'

const theme = useThemeStore()
const canvasRef = ref<HTMLCanvasElement | null>(null)
const phase = ref<StackPhase>('title')
const score = ref(0)
const best = ref(0)
const lastPerfect = ref(false)
const perfectTick = ref(0)
const newBest = ref(false)

let engine: StackEngine | null = null
let audioCtx: AudioContext | null = null
let stopWatch: (() => void) | null = null

function activePalette() {
  return theme.isDark ? STACK_PALETTE_DARK : STACK_PALETTE_LIGHT
}

function ensureAudio() {
  if (audioCtx) return audioCtx
  const AC = window.AudioContext || (window as unknown as { webkitAudioContext: typeof AudioContext }).webkitAudioContext
  if (!AC) return null
  audioCtx = new AC()
  return audioCtx
}

function tone(freq: number, dur = 0.06, type: OscillatorType = 'square', gain = 0.04) {
  const ctx = ensureAudio()
  if (!ctx) return
  if (ctx.state === 'suspended') void ctx.resume()
  const t0 = ctx.currentTime
  const o = ctx.createOscillator()
  const g = ctx.createGain()
  o.type = type
  o.frequency.setValueAtTime(freq, t0)
  g.gain.setValueAtTime(gain, t0)
  g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur)
  o.connect(g)
  g.connect(ctx.destination)
  o.start(t0)
  o.stop(t0 + dur + 0.02)
}

function burstNoise(ctx: AudioContext, t0: number, dur: number, gain: number) {
  const n = Math.max(1, Math.floor(ctx.sampleRate * dur))
  const buf = ctx.createBuffer(1, n, ctx.sampleRate)
  const data = buf.getChannelData(0)
  for (let i = 0; i < n; i++) {
    const env = 1 - i / n
    data[i] = (Math.random() * 2 - 1) * env * env
  }
  const src = ctx.createBufferSource()
  src.buffer = buf
  const g = ctx.createGain()
  g.gain.setValueAtTime(gain, t0)
  g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur + 0.01)
  const hp = ctx.createBiquadFilter()
  hp.type = 'highpass'
  hp.frequency.value = 600
  src.connect(hp)
  hp.connect(g)
  g.connect(ctx.destination)
  src.start(t0)
  src.stop(t0 + dur + 0.02)
}

function speakerHaptic(kind: 'drop' | 'perfect' | 'miss' | 'over') {
  const ctx = ensureAudio()
  if (!ctx) return
  if (ctx.state === 'suspended') void ctx.resume()
  const t0 = ctx.currentTime

  if (kind === 'drop') {
    const o = ctx.createOscillator()
    const g = ctx.createGain()
    o.type = 'sine'
    o.frequency.setValueAtTime(180, t0)
    o.frequency.exponentialRampToValueAtTime(55, t0 + 0.045)
    g.gain.setValueAtTime(0.07, t0)
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + 0.05)
    o.connect(g)
    g.connect(ctx.destination)
    o.start(t0)
    o.stop(t0 + 0.06)
    burstNoise(ctx, t0, 0.012, 0.045)
    return
  }

  if (kind === 'perfect') {
    burstNoise(ctx, t0, 0.01, 0.055)
    const o1 = ctx.createOscillator()
    const g1 = ctx.createGain()
    o1.type = 'triangle'
    o1.frequency.setValueAtTime(920, t0)
    g1.gain.setValueAtTime(0.05, t0)
    g1.gain.exponentialRampToValueAtTime(0.0001, t0 + 0.04)
    o1.connect(g1)
    g1.connect(ctx.destination)
    o1.start(t0)
    o1.stop(t0 + 0.05)
    const o2 = ctx.createOscillator()
    const g2 = ctx.createGain()
    o2.type = 'square'
    o2.frequency.setValueAtTime(620, t0 + 0.028)
    g2.gain.setValueAtTime(0.0001, t0)
    g2.gain.setValueAtTime(0.038, t0 + 0.028)
    g2.gain.exponentialRampToValueAtTime(0.0001, t0 + 0.08)
    o2.connect(g2)
    g2.connect(ctx.destination)
    o2.start(t0 + 0.028)
    o2.stop(t0 + 0.09)
    return
  }

  if (kind === 'miss') {
    const o = ctx.createOscillator()
    const g = ctx.createGain()
    o.type = 'sine'
    o.frequency.setValueAtTime(90, t0)
    o.frequency.exponentialRampToValueAtTime(38, t0 + 0.12)
    g.gain.setValueAtTime(0.08, t0)
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + 0.14)
    o.connect(g)
    g.connect(ctx.destination)
    o.start(t0)
    o.stop(t0 + 0.15)
    burstNoise(ctx, t0, 0.03, 0.035)
    return
  }

  const o = ctx.createOscillator()
  const g = ctx.createGain()
  o.type = 'sine'
  o.frequency.setValueAtTime(70, t0)
  o.frequency.exponentialRampToValueAtTime(28, t0 + 0.18)
  g.gain.setValueAtTime(0.09, t0)
  g.gain.exponentialRampToValueAtTime(0.0001, t0 + 0.2)
  o.connect(g)
  g.connect(ctx.destination)
  o.start(t0)
  o.stop(t0 + 0.22)
  burstNoise(ctx, t0, 0.04, 0.03)
}

function haptic(kind: 'drop' | 'perfect' | 'miss' | 'over' | 'start', vibratePattern?: number | number[]) {
  speakerHaptic(kind === 'start' ? 'drop' : kind)
  if (vibratePattern !== undefined) {
    try {
      if (typeof navigator !== 'undefined' && typeof navigator.vibrate === 'function') {
        navigator.vibrate(vibratePattern)
      }
    } catch { /* ignore */ }
  }
}

function resize() {
  const c = canvasRef.value
  if (!c || !engine) return
  const parent = c.parentElement
  const cssW = parent?.clientWidth || window.innerWidth
  const cssH = parent?.clientHeight || window.innerHeight
  engine.setSize(cssW, cssH)
}

let resizeRaf = 0
function onResize() {
  cancelAnimationFrame(resizeRaf)
  resizeRaf = requestAnimationFrame(resize)
}

function syncTheme() {
  engine?.applyTheme(activePalette(), theme.isDark)
}

onMounted(async () => {
  theme.init()
  best.value = Number(localStorage.getItem(BEST_KEY) || 0) || 0

  const c = canvasRef.value
  if (!c) return

  engine = createStackEngine(c, {
    onScore(n, perfect) {
      score.value = n
      phase.value = 'playing'
      if (perfect) {
        perfectTick.value += 1
        lastPerfect.value = true
        window.setTimeout(() => { lastPerfect.value = false }, 520)
      } else {
        lastPerfect.value = false
      }
    },
    onPlace(perfect) {
      if (perfect) {
        const combo = engine?.getCombo() ?? 1
        haptic('perfect', [8, 30, 16])
        tone(520 + Math.min(combo, 8) * 40, 0.07, 'square', 0.045)
        tone(780 + Math.min(combo, 8) * 30, 0.09, 'triangle', 0.03)
      } else {
        haptic('drop', 18)
        tone(140, 0.08, 'sawtooth', 0.035)
      }
    },
    onMiss() {
      haptic('miss', [30, 40, 50])
    },
    onGameOver(n) {
      score.value = n
      phase.value = 'over'
      const beat = n > best.value
      newBest.value = beat
      if (beat) {
        best.value = n
        localStorage.setItem(BEST_KEY, String(best.value))
        haptic('perfect', [20, 40, 20, 40, 40])
        tone(660, 0.12, 'square', 0.04)
      } else {
        haptic('over', [30, 40, 50])
        tone(90, 0.18, 'sawtooth', 0.04)
      }
    },
  })

  syncTheme()
  resize()
  window.addEventListener('resize', onResize)
  window.addEventListener('orientationchange', onResize)

  stopWatch = watch(
    () => theme.theme,
    () => syncTheme(),
  )
})

onBeforeUnmount(() => {
  cancelAnimationFrame(resizeRaf)
  window.removeEventListener('resize', onResize)
  window.removeEventListener('orientationchange', onResize)
  stopWatch?.()
  engine?.dispose()
  engine = null
  if (audioCtx) {
    void audioCtx.close().catch(() => {})
    audioCtx = null
  }
})

function onPointer() {
  ensureAudio()
  if (!engine) return
  const prev = engine.getPhase()
  const action = engine.onPointer()
  phase.value = engine.getPhase()
  score.value = engine.getScore()
  if (action === 'start' || action === 'again') {
    newBest.value = false
    lastPerfect.value = false
    haptic('start', 12)
    tone(180, 0.05, 'triangle', 0.03)
  }
  // game-over / place feedback handled via hooks
  void prev
}

function onThemeToggle(e: Event) {
  e.stopPropagation()
  e.preventDefault()
  theme.toggle()
  // Apply immediately — don't wait for the watcher (and never double-fire).
  syncTheme()
}
</script>

<template>
  <div class="st" :data-phase="phase" :data-st-theme="theme.theme">
    <div class="st__topbar">
      <NuxtLink to="/engage" class="st__pill" @pointerdown.stop>
        <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6 9 12l6 6" /></svg>
        All games
      </NuxtLink>
      <button
        type="button"
        class="st__pill"
        :aria-label="`Switch to ${theme.theme === 'dark' ? 'light' : 'dark'} colours`"
        @pointerdown.stop
        @click.stop.prevent="onThemeToggle"
      >
        <EdSignalIcon :name="theme.theme === 'dark' ? 'sun' : 'moon'" />
        {{ theme.theme === 'dark' ? 'Light' : 'Dark' }}
      </button>
    </div>

    <div
      class="st__hud"
      :class="{ 'st__hud--on': phase === 'playing' }"
      aria-live="polite"
      :aria-hidden="phase !== 'playing'"
    >
      <strong class="st__score">Score: {{ score }}</strong>
      <span class="st__bestpill">Your best score: {{ best }}</span>
      <span class="st__hint">Tap anywhere to drop the block</span>
    </div>

    <div class="st__stage" @pointerdown.prevent="onPointer">
      <canvas ref="canvasRef" class="st__canvas" role="img" aria-label="Stack game. A block moves back and forth over a tower. Tap to drop it." />

      <div v-if="phase === 'title'" class="st__overlay">
        <p class="st__kicker">Stack</p>
        <h1 class="st__title">Tap to drop each block.</h1>
        <p class="st__lede">
          A block slides back and forth over the tower. Tap anywhere to drop it.
          Only the part that lands on the tower stays, so a block gets smaller
          when part of it misses. Stack as high as you can.
        </p>
        <button
          class="st__cta"
          type="button"
          @pointerdown.stop
          @click.stop="onPointer"
        >
          Start playing
        </button>
      </div>

      <div v-else-if="phase === 'over'" class="st__overlay" role="status" aria-live="polite">
        <h1 class="st__title">Game over</h1>
        <p class="st__lede">
          You stacked {{ score }} {{ score === 1 ? 'block' : 'blocks' }}.
          {{ newBest ? 'That is your best score yet.' : `Your best score is ${best}.` }}
        </p>
        <button
          class="st__cta"
          type="button"
          @pointerdown.stop
          @click.stop="onPointer"
        >
          Play again
        </button>
      </div>

      <p v-else-if="lastPerfect" class="st__perfect" :key="perfectTick">Perfect fit!</p>
    </div>
  </div>
</template>

<style scoped>
.st {
  --st-paper: var(--paper);
  --st-card: var(--surface-elevated);
  --st-ink: var(--ink);
  --st-yellow: var(--accent);
  position: relative;
  width: 100%;
  height: 100svh;
  height: 100dvh;
  max-height: 100dvh;
  background: var(--st-paper);
  color: var(--st-ink);
  overflow: hidden;
  touch-action: none;
  user-select: none;
  -webkit-user-select: none;
  -webkit-tap-highlight-color: transparent;
}

.st__stage {
  position: absolute;
  inset: 0;
  cursor: pointer;
  touch-action: none;
}
.st__canvas {
  display: block;
  width: 100%;
  height: 100%;
  touch-action: none;
}

.st__topbar {
  position: absolute;
  z-index: 20;
  top: max(68px, calc(env(safe-area-inset-top) + 60px));
  left: max(16px, env(safe-area-inset-left));
  right: max(16px, env(safe-area-inset-right));
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  pointer-events: none;
}
.st__pill {
  pointer-events: auto;
  display: inline-flex;
  align-items: center;
  gap: 7px;
  min-height: var(--btn-h);
  padding: 0 16px;
  border: 2px solid #18141E;
  border-radius: var(--r-pill);
  background: var(--st-card);
  color: var(--st-ink);
  box-shadow: 0 4px 0 #18141E;
  font: 700 13.5px/1 var(--font-ui);
  text-decoration: none;
  cursor: pointer;
  transition: background-color 160ms ease, border-color 160ms ease, color 160ms ease, transform 160ms ease;
}
.st__pill svg {
  width: 17px; height: 17px; fill: none; stroke: currentColor;
  stroke-width: 2; stroke-linecap: round; stroke-linejoin: round;
}
.st__pill :deep(svg) { width: 17px; height: 17px; }
.st__pill:hover { background: var(--accent); border-color: #18141E; color: var(--accent-ink); transform: translateY(-2px); }
.st__pill:focus-visible,
.st__cta:focus-visible {
  outline: 3px solid var(--focus);
  outline-offset: 3px;
}

.st__hud {
  position: absolute;
  top: max(122px, calc(env(safe-area-inset-top) + 114px));
  left: 16px;
  right: 16px;
  z-index: 5;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  pointer-events: none;
  opacity: 0;
  transition: opacity 240ms ease;
}
.st__hud--on { opacity: 1; }
.st__score {
  font: 700 clamp(30px, 8vw, 42px)/1.08 var(--font-display);
  letter-spacing: -0.02em;
  font-variant-numeric: tabular-nums;
  color: var(--ink);
}
.st__bestpill,
.st__hint {
  font: 600 13px/1.35 var(--font-ui);
  padding: 6px 14px;
  border-radius: var(--r-pill);
  background: var(--st-card);
  border: 1px solid var(--line);
  color: var(--ink-soft);
  box-shadow: var(--shadow-card);
}
.st__hint { font-weight: 500; }

.st__overlay {
  position: absolute;
  inset: 0;
  display: grid;
  align-content: center;
  justify-items: center;
  gap: 14px;
  padding: 92px 24px 124px;
  box-sizing: border-box;
  text-align: center;
  background: color-mix(in srgb, var(--st-paper) 88%, transparent);
  backdrop-filter: blur(6px);
  -webkit-backdrop-filter: blur(6px);
  animation: st-overlay-in 320ms ease both;
  pointer-events: none;
}
.st__overlay .st__cta { pointer-events: auto; }

.st__kicker { margin: 0; font: 500 11px/1.3 var(--font-mono); letter-spacing: 0.12em; text-transform: uppercase; color: var(--accent-text); }
.st__title {
  margin: 0;
  font-family: var(--font-display);
  font-variation-settings: "opsz" 144, "SOFT" 30, "WONK" 1;
  font-weight: 700;
  font-size: clamp(36px, 9vw, 56px);
  line-height: 1.04;
  letter-spacing: -0.03em;
  max-width: 13ch;
  text-wrap: balance;
  color: var(--ink);
}
.st__lede {
  margin: 0 0 6px;
  font: 400 16px/1.55 var(--font-ui);
  max-width: 42ch;
  color: var(--ink-soft);
}

.st__cta {
  appearance: none;
  border: 1px solid var(--accent);
  background: var(--accent);
  color: var(--accent-ink);
  font: 700 15.5px/1 var(--font-ui);
  padding: 0 28px;
  min-height: var(--btn-h-lg);
  border-radius: var(--r-pill);
  cursor: pointer;
  box-shadow: var(--shadow-card);
  transition: transform 140ms ease, background-color 160ms ease, box-shadow 160ms ease;
}
.st__cta:hover { background: var(--accent-strong); border-color: var(--accent-strong); transform: translateY(-1px); box-shadow: var(--shadow-card-hover); }
.st__cta:active { transform: scale(.98); }

.st__perfect {
  position: absolute;
  left: 50%;
  top: 24%;
  transform: translateX(-50%);
  margin: 0;
  padding: 8px 18px;
  background: var(--accent);
  color: var(--accent-ink);
  font: 700 15px/1.2 var(--font-ui);
  border-radius: var(--r-pill);
  box-shadow: var(--shadow-card);
  pointer-events: none;
  white-space: nowrap;
  animation: st-pop 0.52s ease-out both;
}

@keyframes st-overlay-in {
  from { opacity: 0; }
  to { opacity: 1; }
}
@keyframes st-pop {
  0% { opacity: 0; transform: translateX(-50%) translateY(6px); }
  22% { opacity: 1; transform: translateX(-50%) translateY(0); }
  100% { opacity: 0; transform: translateX(-50%) translateY(-10px); }
}

@media (prefers-reduced-motion: reduce) {
  .st__overlay,
  .st__perfect { animation: none; }
  .st__hud,
  .st__cta { transition: none; }
}
</style>
