<script setup lang="ts">
/**
 * Mind Reader, an Engage number trick.
 * The page tells the player what to do in plain words, one step at a time.
 * The secret is never explained on this page.
 */
import { useThemeStore } from '~/stores/theme'

useSeoMeta({
  title: 'Mind Reader · Engage',
  description: 'Think of a number from 10 to 99, do two easy sums, and we will show you the picture you picked.',
  ogTitle: 'Mind Reader · Engage',
  ogDescription: 'Think of a number from 10 to 99. We will show you the picture you are looking at.',
  ogUrl: 'https://www.entertrainer.in/engage/read-my-mind',
})

type SymbolKind =
  | 'ouroboros'
  | 'eye'
  | 'pentacle'
  | 'mercury'
  | 'ankh'
  | 'triquetra'
  | 'sun'
  | 'crescent'
  | 'solomon'

type GuideStep = 1 | 2 | 3 | 4

type SymbolDef = {
  id: SymbolKind
  label: string
  color: string
  svg: string
}

type GridCard = {
  number: number
  symbol: SymbolDef
}

const LAST_TARGET_KEY = 'entertrainer-mind-last-target'

const SYMBOLS: SymbolDef[] = [
  {
    id: 'ouroboros',
    label: 'snake in a circle',
    color: 'currentColor',
    svg: [
      '<circle cx="24" cy="24" r="16.5" fill="none" stroke="currentColor" stroke-width="1.25"/>',
      '<path d="M24 7.2c9.4 0 16.8 6.6 16.8 14.8S33.4 36.8 24 36.8 7.2 30.2 7.2 22 14.6 7.2 24 7.2Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
      '<path d="M33.2 11.4c1.8 1.2 3.2 2.8 4.2 4.6" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round"/>',
      '<path d="M37.6 16.2c.4 1.6.6 3.2.6 4.8" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round"/>',
      '<ellipse cx="34.8" cy="12.6" rx="3.4" ry="2.6" transform="rotate(35 34.8 12.6)" fill="none" stroke="currentColor" stroke-width="2"/>',
      '<circle cx="35.6" cy="11.8" r="1.1" fill="currentColor"/>',
      '<path d="M32.4 14.8 30.8 16.4M31.2 13.2l-2 1" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round"/>',
      '<path d="M10.4 27.6c1.2 2.8 3.4 5.2 6.2 6.8" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round"/>',
      '<path d="M14 18.4c1.6-1.2 3.4-1.8 5.4-1.8M29 16.6c1.8.2 3.4.8 4.8 1.8" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" opacity=".75"/>'
    ].join('')
  },
  {
    id: 'eye',
    label: 'eye in a triangle',
    color: 'currentColor',
    svg: [
      '<path d="M24 6.5 40 36.5H8Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
      '<path d="M24 11.2 35.6 33.2H12.4Z" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linejoin="round" opacity=".55"/>',
      '<ellipse cx="24" cy="25.2" rx="9.2" ry="5.4" fill="none" stroke="currentColor" stroke-width="2"/>',
      '<circle cx="24" cy="25.2" r="3.2" fill="none" stroke="currentColor" stroke-width="1.25"/>',
      '<circle cx="24" cy="25.2" r="1.35" fill="currentColor"/>',
      '<path d="M24 6.5v4.2M8 36.5h32" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round"/>',
      '<path d="M16.2 25.2h2.2M29.6 25.2h2.2" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round"/>'
    ].join('')
  },
  {
    id: 'pentacle',
    label: 'star in a circle',
    color: 'currentColor',
    svg: [
      '<circle cx="24" cy="24" r="17.2" fill="none" stroke="currentColor" stroke-width="2"/>',
      '<circle cx="24" cy="24" r="14.6" fill="none" stroke="currentColor" stroke-width="1.25" opacity=".55"/>',
      '<path d="M24 9.4 33.8 38.2 8.8 20.4h30.4L14.2 38.2Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
      '<circle cx="24" cy="24" r="1.2" fill="currentColor"/>'
    ].join('')
  },
  {
    id: 'mercury',
    label: 'circle with a cross under it',
    color: 'currentColor',
    svg: [
      '<circle cx="24" cy="22" r="8.2" fill="none" stroke="currentColor" stroke-width="2"/>',
      '<path d="M24 30.2v9.4M19.2 35.4h9.6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
      '<path d="M15.2 10.6c2.4-3.2 5.4-4.8 8.8-4.8s6.4 1.6 8.8 4.8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
      '<path d="M17.6 13.4c1.8-2.2 3.9-3.3 6.4-3.3s4.6 1.1 6.4 3.3" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" opacity=".65"/>',
      '<circle cx="24" cy="22" r="2.1" fill="currentColor"/>'
    ].join('')
  },
  {
    id: 'ankh',
    label: 'cross with a loop on top',
    color: 'currentColor',
    svg: [
      '<path d="M24 18.8c-4.6 0-7.8-3.2-7.8-7.2S19.4 4.4 24 4.4s7.8 3.2 7.8 7.2-3.2 7.2-7.8 7.2Z" fill="none" stroke="currentColor" stroke-width="2"/>',
      '<path d="M24 18.8v24.4" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
      '<path d="M13.6 27.6h20.8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
      '<path d="M24 11.6c-2.2 0-3.8 1.5-3.8 3.4" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" opacity=".55"/>',
      '<circle cx="24" cy="11.2" r="1.1" fill="currentColor"/>'
    ].join('')
  },
  {
    id: 'triquetra',
    label: 'three joined loops',
    color: 'currentColor',
    svg: [
      '<path d="M24 8.2c6.4 0 11.2 4.2 11.2 9.4 0 3.4-1.9 6.4-4.8 8.2 2.9 1.8 4.8 4.8 4.8 8.2 0 5.2-4.8 9.4-11.2 9.4S12.8 39.2 12.8 34c0-3.4 1.9-6.4 4.8-8.2-2.9-1.8-4.8-4.8-4.8-8.2 0-5.2 4.8-9.4 11.2-9.4Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
      '<path d="M24 17.4c3.6 0 6.2 2.2 6.2 4.9S27.6 27.2 24 27.2s-6.2-2.2-6.2-4.9 2.6-4.9 6.2-4.9Z" fill="none" stroke="currentColor" stroke-width="1.25"/>',
      '<circle cx="24" cy="22.3" r="1.4" fill="currentColor"/>'
    ].join('')
  },
  {
    id: 'sun',
    label: 'sun',
    color: 'currentColor',
    svg: [
      '<circle cx="24" cy="24" r="7.6" fill="none" stroke="currentColor" stroke-width="2"/>',
      '<circle cx="24" cy="24" r="3.4" fill="none" stroke="currentColor" stroke-width="1.25"/>',
      '<circle cx="24" cy="24" r="1.35" fill="currentColor"/>',
      '<path d="M24 4.4v5.2M24 38.4v5.2M4.4 24h5.2M38.4 24h5.2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
      '<path d="M10 10l3.7 3.7M34.3 34.3 38 38M38 10l-3.7 3.7M13.7 34.3 10 38" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"/>',
      '<path d="M24 12.2l.55 1.7h1.8l-1.45 1.05.55 1.7L24 15.55l-1.45 1.1.55-1.7-1.45-1.05h1.8Z" fill="currentColor" opacity=".9"/>'
    ].join('')
  },
  {
    id: 'crescent',
    label: 'moon',
    color: 'currentColor',
    svg: [
      '<path d="M30.8 8.4A16.4 16.4 0 1 0 30.8 39.6 12.6 12.6 0 1 1 30.8 8.4Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
      '<path d="M28.4 13.2A10.4 10.4 0 1 0 28.4 34.8" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" opacity=".55"/>',
      '<circle cx="33.6" cy="16.4" r="1.1" fill="currentColor"/>',
      '<circle cx="36.2" cy="22.8" r=".8" fill="currentColor" opacity=".8"/>',
      '<circle cx="34.4" cy="28.6" r=".95" fill="currentColor" opacity=".7"/>',
      '<path d="M19.2 18.4c1.4-1 3-1.5 4.6-1.5" fill="none" stroke="currentColor" stroke-width="1.25" stroke-linecap="round" opacity=".45"/>'
    ].join('')
  },
  {
    id: 'solomon',
    label: 'two triangles, one over the other',
    color: 'currentColor',
    svg: [
      '<circle cx="24" cy="24" r="17.4" fill="none" stroke="currentColor" stroke-width="1.25"/>',
      '<path d="M24 8.6 36.6 32.4H11.4Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
      '<path d="M24 39.4 11.4 15.6h25.2Z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>',
      '<circle cx="24" cy="24" r="3.6" fill="none" stroke="currentColor" stroke-width="1.25"/>',
      '<circle cx="24" cy="24" r="1.15" fill="currentColor"/>'
    ].join('')
  }
]

const theme = useThemeStore()
const phase = ref<'intro' | 'guide'>('intro')
const step = ref<GuideStep>(1)
const revealed = ref(false)
const cards = ref<GridCard[]>([])
const targetSymbol = ref<SymbolDef>(SYMBOLS[0]!)
const roundNumber = ref(0)

const stepMeta: Record<GuideStep, { label: string; title: string }> = {
  1: { label: 'Pick a number', title: 'Think of a number from 10 to 99' },
  2: { label: 'Add the two digits', title: 'Add the two digits together' },
  3: { label: 'Take the sum away', title: 'Take that sum away from your number' },
  4: { label: 'Find your picture', title: 'Find your answer. Remember its picture.' },
}

function shuffle<T>(items: T[]) {
  const copy = [...items]
  for (let i = copy.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1))
    ;[copy[i], copy[j]] = [copy[j]!, copy[i]!]
  }
  return copy
}

function readLastTargetId(): SymbolKind | null {
  if (!import.meta.client) return null
  try {
    const value = sessionStorage.getItem(LAST_TARGET_KEY)
    if (!value) return null
    return SYMBOLS.some((symbol) => symbol.id === value) ? (value as SymbolKind) : null
  } catch {
    return null
  }
}

function writeLastTargetId(id: SymbolKind) {
  if (!import.meta.client) return
  try {
    sessionStorage.setItem(LAST_TARGET_KEY, id)
  } catch {
    /* ignore quota / private mode */
  }
}

function pickTarget(): SymbolDef {
  const lastId = readLastTargetId()
  const pool = lastId ? SYMBOLS.filter((symbol) => symbol.id !== lastId) : SYMBOLS
  return pool[Math.floor(Math.random() * pool.length)]!
}

function buildRound() {
  const target = pickTarget()
  const decoys = shuffle(SYMBOLS.filter((symbol) => symbol.id !== target.id))
  const numbers = shuffle(Array.from({ length: 100 }, (_, number) => number))
  let decoyIndex = 0

  targetSymbol.value = target
  writeLastTargetId(target.id)
  cards.value = numbers.map((number) => {
    const isGuaranteedResult = number > 0 && number % 9 === 0 && number <= 81
    const symbol = isGuaranteedResult ? target : decoys[decoyIndex++ % decoys.length]!
    return { number, symbol }
  })
  roundNumber.value += 1
  revealed.value = false
}

function startGame() {
  buildRound()
  phase.value = 'guide'
  step.value = 1
}

function nextStep() {
  if (step.value < 4) step.value = (step.value + 1) as GuideStep
}

function previousStep() {
  if (step.value > 1) step.value = (step.value - 1) as GuideStep
}

const revealRef = ref<HTMLElement | null>(null)
async function reveal() {
  revealed.value = true
  await nextTick()
  const calm = window.matchMedia('(prefers-reduced-motion: reduce)').matches
  revealRef.value?.scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'center' })
  revealRef.value?.focus({ preventScroll: true })
}

function playAgain() {
  buildRound()
  step.value = 1
  revealed.value = false
}

/* The secret stays secret: no explanation is shown to the player. */

function onThemeToggle(e: Event) {
  e.stopPropagation()
  e.preventDefault()
  theme.toggle()
}

const { isNight } = useStudioMood()

onMounted(() => {
  theme.init()
})
</script>

<template>
  <ScSpatialStage
    mascot-tip="Think of any two-digit number and watch the symbol board read it."
    guide-art="/art/art-labs.png"
    guide-alt="Mind Reader number logic lab"
  >
    <div class="mr" :class="{ 'is-night': isNight }" :data-phase="phase" :data-mr-theme="theme.theme">
      <div class="mr__topbar">
        <NuxtLink to="/engage" class="mr__pill">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6 9 12l6 6" /></svg>
          All games
        </NuxtLink>
      <button
        type="button"
        class="mr__pill"
        :aria-label="`Switch to ${theme.theme === 'dark' ? 'light' : 'dark'} colours`"
        @click.stop.prevent="onThemeToggle"
      >
        <EdSignalIcon :name="theme.theme === 'dark' ? 'sun' : 'moon'" />
        {{ theme.theme === 'dark' ? 'Light' : 'Dark' }}
      </button>
    </div>

    <div class="mr__stage">
      <div v-if="phase === 'intro'" class="mr__intro">
        <p class="mr__kicker">Mind Reader</p>
        <h1 class="mr__title">Think of a number from 10 to 99.</h1>
        <p class="mr__lede">
          Keep your number secret. Do two easy sums, then find your answer on a
          board of pictures. We will show you the picture you are looking at.
        </p>
        <button class="mr__cta" type="button" @click="startGame">Start the trick</button>
      </div>

      <section v-else class="mr__guide" aria-label="Mind Reader">
        <p class="mr__kicker">Mind Reader</p>
        <p class="mr__step-label" aria-live="polite">
          Step {{ step }} of 4: {{ stepMeta[step].label }}
        </p>
        <div class="mr__progress" aria-hidden="true">
          <i :style="{ width: `${step * 25}%` }" />
        </div>

        <article class="mr__card" :class="{ 'mr__card--board': step === 4 }">
          <div v-if="step === 1" class="mr__panel">
            <h1>{{ stepMeta[1].title }}</h1>
            <p class="mr__copy">
              Pick any number from 10 to 99. Do not type it anywhere. Just remember it.
            </p>
            <p class="mr__example">
              <span>Example</span>
              <strong>Say you pick 42</strong>
              <em>That is only an example. Your number can be any number from 10 to 99.</em>
            </p>
            <div class="mr__actions">
              <button class="mr__cta" type="button" @click="nextStep">I have my number</button>
            </div>
          </div>

          <div v-else-if="step === 2" class="mr__panel">
            <h1>{{ stepMeta[2].title }}</h1>
            <p class="mr__copy">
              Your number has two digits. Add the first digit and the second digit together.
            </p>
            <p class="mr__example">
              <span>Example</span>
              <strong>4 + 2 = 6</strong>
              <em>If your number was 42, you would add 4 and 2. Remember the sum you get.</em>
            </p>
            <div class="mr__actions">
              <button class="mr__ghost" type="button" @click="previousStep">Back to step 1</button>
              <button class="mr__cta" type="button" @click="nextStep">Next: take the sum away</button>
            </div>
          </div>

          <div v-else-if="step === 3" class="mr__panel">
            <h1>{{ stepMeta[3].title }}</h1>
            <p class="mr__copy">
              Take the sum away from the number you first picked. Keep your answer secret.
            </p>
            <p class="mr__example">
              <span>Example</span>
              <strong>42 take away 6</strong>
              <em>Work out your own answer in your head. Do not tell us what it is.</em>
            </p>
            <div class="mr__actions">
              <button class="mr__ghost" type="button" @click="previousStep">Back to step 2</button>
              <button class="mr__cta" type="button" @click="nextStep">Next: find my answer</button>
            </div>
          </div>

          <div v-else class="mr__board">
            <h1>{{ stepMeta[4].title }}</h1>
            <p class="mr__copy">
              Find your answer in the board below. Look at the small picture next to
              your answer, and remember that picture. Then press the button.
            </p>
            <div
              class="mr__grid"
              role="grid"
              aria-label="Board of numbers. Each number has a small picture next to it. Find your answer and remember its picture."
            >
              <div
                v-for="card in cards"
                :key="`${roundNumber}-${card.number}`"
                class="mr__cell"
                role="gridcell"
                :aria-label="`Number ${card.number}, picture: ${card.symbol.label}`"
              >
                <span>{{ card.number }}</span>
                <svg
                  viewBox="0 0 48 48"
                  aria-hidden="true"
                  :style="{ color: card.symbol.color }"
                  v-html="card.symbol.svg"
                />
              </div>
            </div>
            <div class="mr__actions mr__actions--spread">
              <button class="mr__ghost" type="button" @click="previousStep">Back to step 3</button>
              <button v-if="!revealed" class="mr__cta" type="button" @click="reveal">
                Show me the picture
              </button>
            </div>

            <div
              v-if="revealed"
              ref="revealRef"
              class="mr__reveal"
              tabindex="-1"
              role="status"
              aria-live="polite"
            >
              <p class="mr__reveal-title">This is the picture you were looking at.</p>
              <p class="mr__sr">Your picture is the {{ targetSymbol.label }}.</p>
              <svg
                aria-hidden="true"
                class="mr__reveal-symbol"
                viewBox="0 0 48 48"
                :style="{ color: targetSymbol.color }"
                v-html="targetSymbol.svg"
              />
              <p class="mr__reveal-name">The {{ targetSymbol.label }}</p>
              <button class="mr__cta" type="button" @click="playAgain">
                Play again with new pictures
              </button>
              <p class="mr__secret">How? That part stays secret.</p>
            </div>
          </div>
        </article>

        <p class="mr__restart">
          <button class="mr__ghost" type="button" @click="playAgain">
            Start again with a new number
          </button>
        </p>
      </section>
    </div>
    </div>
  </ScSpatialStage>
</template>

<style scoped>
.mr {
  --mr-paper: transparent;
  --mr-card: #FFFDFC;
  --mr-ink: #18141E;
  --mr-yellow: var(--accent);
  position: relative;
  width: 100%;
  background: transparent;
  color: var(--mr-ink);
  touch-action: manipulation;
  -webkit-tap-highlight-color: transparent;
}
.mr.is-night {
  --ink: #FDF4F5;
  --ink-soft: #E2D9EE;
  --muted: #B8ABD0;
  --mr-ink: #FDF4F5;
  --mr-card: #272238;
  --surface: #272238;
  --surface-elevated: #272238;
  --line-strong: rgba(255, 255, 255, 0.24);
}
.mr__sr {
  position: absolute; width: 1px; height: 1px; overflow: hidden;
  clip: rect(0 0 0 0); white-space: nowrap;
}

.mr__topbar {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  width: min(100%, 920px);
  margin: 0 auto;
  padding: 12px clamp(16px, 3vw, 28px) 0;
  box-sizing: border-box;
}
.mr__pill {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  min-height: var(--btn-h);
  padding: 0 16px;
  border: 2px solid #18141E;
  border-radius: var(--r-pill);
  background: var(--mr-card);
  color: var(--mr-ink);
  box-shadow: 0 4px 0 #18141E;
  font: 700 13.5px/1 var(--font-ui);
  text-decoration: none;
  cursor: pointer;
  transition: background-color 160ms ease, border-color 160ms ease, color 160ms ease;
}
.mr__pill svg {
  width: 17px; height: 17px; fill: none; stroke: currentColor;
  stroke-width: 1.9; stroke-linecap: round; stroke-linejoin: round;
}
.mr__pill :deep(svg) { width: 17px; height: 17px; }
.mr__pill:hover { background: var(--accent); border-color: var(--accent); color: var(--accent-ink); }
.mr__pill:focus-visible,
.mr__cta:focus-visible,
.mr__ghost:focus-visible {
  outline: 3px solid var(--focus);
  outline-offset: 3px;
}

.mr__stage { width: 100%; }
.mr__intro {
  width: min(100%, 720px);
  margin: 0 auto;
  padding: clamp(28px, 6vh, 64px) clamp(20px, 4vw, 32px) 48px;
  box-sizing: border-box;
  display: grid;
  gap: 16px;
  justify-items: start;
}
.mr__kicker {
  margin: 0;
  font: 500 11px/1.3 var(--font-mono);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--accent-text);
}
.mr__title {
  margin: 0;
  font-family: var(--font-display);
  font-variation-settings: "opsz" 144, "SOFT" 30, "WONK" 1;
  font-weight: 700;
  font-size: clamp(36px, 8vw, 58px);
  line-height: 1.04;
  letter-spacing: -0.03em;
  max-width: 14ch;
  text-wrap: balance;
  color: var(--ink);
}
.mr__lede,
.mr__copy {
  margin: 0;
  font: 400 16.5px/1.55 var(--font-ui);
  max-width: 44ch;
  color: var(--ink-soft);
}

.mr__cta {
  appearance: none;
  border: 1px solid var(--accent);
  background: var(--accent);
  color: var(--accent-ink);
  font: 700 15.5px/1 var(--font-ui);
  padding: 0 26px;
  min-height: var(--btn-h-lg);
  border-radius: var(--r-pill);
  cursor: pointer;
  box-shadow: var(--shadow-card);
  transition: transform 140ms ease, background-color 160ms ease, box-shadow 160ms ease;
}
.mr__cta:hover { background: var(--accent-strong); border-color: var(--accent-strong); transform: translateY(-1px); box-shadow: var(--shadow-card-hover); }
.mr__cta:active { transform: scale(.98); }

.mr__ghost {
  appearance: none;
  border: 1px solid var(--line-strong);
  background: transparent;
  color: var(--mr-ink);
  font: 600 14px/1 var(--font-ui);
  padding: 0 18px;
  min-height: var(--btn-h);
  border-radius: var(--r-pill);
  cursor: pointer;
  transition: background-color 160ms ease, border-color 160ms ease;
}
.mr__ghost:hover { background: var(--surface); border-color: var(--ink); }

.mr__guide {
  width: min(100%, 920px);
  margin: 0 auto;
  padding: 28px clamp(16px, 3vw, 28px) max(44px, env(safe-area-inset-bottom));
  box-sizing: border-box;
}
.mr__step-label {
  margin: 6px 0 10px;
  font: 600 17px/1.35 var(--font-ui);
  color: var(--ink);
}
.mr__progress {
  height: 6px;
  border-radius: var(--r-pill);
  background: var(--surface-sunken);
  overflow: hidden;
  margin-bottom: 18px;
}
.mr__progress i {
  display: block;
  height: 100%;
  background: var(--accent);
  transition: width 300ms ease;
}

.mr__card {
  padding: clamp(22px, 4vw, 40px);
  background: var(--mr-card);
  border: 3px solid #18141E;
  border-radius: 22px;
  box-shadow: 0 9px 0 #18141E;
}
.mr.is-night .mr__card {
  border-color: rgba(255, 255, 255, 0.22);
  box-shadow: 0 9px 0 #09070E;
}
.mr__card--board { padding: clamp(18px, 3vw, 28px); }

.mr__panel { display: grid; gap: 16px; max-width: 560px; }
.mr__panel h1,
.mr__board h1 {
  margin: 0;
  font-family: var(--font-display);
  font-variation-settings: "opsz" 144, "SOFT" 30, "WONK" 1;
  font-weight: 700;
  font-size: clamp(28px, 5.5vw, 42px);
  line-height: 1.08;
  letter-spacing: -0.025em;
  text-wrap: balance;
  color: var(--ink);
}
.mr__board { display: grid; gap: 14px; }

.mr__example {
  display: grid;
  gap: 6px;
  margin: 0;
  max-width: 42ch;
  padding: 16px 18px;
  border-radius: var(--r-panel);
  border: 1px solid var(--accent);
  background: var(--accent);
  color: var(--accent-ink);
}
.mr__example span { font: 700 13px/1.3 var(--font-ui); }
.mr__example strong {
  font: 700 clamp(26px, 5vw, 36px)/1.12 var(--font-display);
  letter-spacing: -0.02em;
}
.mr__example em { font: 400 15.5px/1.5 var(--font-ui); font-style: normal; }

.mr__actions {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
  margin-top: 6px;
}
.mr__actions--spread { justify-content: space-between; }
.mr__restart { margin: 18px 0 0; }

.mr__grid {
  display: grid;
  grid-template-columns: repeat(10, minmax(0, 1fr));
  gap: 4px;
}
.mr__cell {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 2px;
  min-height: 54px;
  border-radius: 8px;
  background: var(--surface);
  border: 1px solid var(--line);
  font: 700 13px/1 var(--font-ui);
  font-variant-numeric: tabular-nums;
  color: var(--ink);
}
.mr__cell svg { width: 22px; height: 22px; }

.mr__reveal {
  display: grid;
  justify-items: center;
  gap: 14px;
  text-align: center;
  padding: clamp(24px, 5vw, 40px) 20px;
  border-radius: var(--r-card);
  background: var(--surface);
  border: 1px solid var(--accent);
  color: var(--ink);
  animation: mr-reveal-in 420ms var(--br-ease) both;
}
.mr__reveal-title {
  margin: 0;
  font: 700 clamp(24px, 5vw, 34px)/1.16 var(--font-display);
  max-width: 22ch;
  text-wrap: balance;
  color: var(--ink);
}
.mr__reveal-symbol {
  width: min(170px, 44vw);
  height: min(170px, 44vw);
  background: var(--accent);
  color: var(--accent-ink);
  border-radius: 50%;
  padding: 20px;
  box-sizing: border-box;
  animation: mr-pop 520ms var(--br-ease) both;
}
.mr__reveal-name { margin: 0; font: 700 18px/1.35 var(--font-ui); color: var(--ink); }

@keyframes mr-reveal-in {
  from { opacity: 0; transform: translateY(14px); }
  to { opacity: 1; transform: none; }
}
@keyframes mr-pop {
  0% { transform: scale(0.82); }
  55% { transform: scale(1.04); }
  100% { transform: scale(1); }
}

@media (max-width: 560px) {
  .mr__actions .mr__cta,
  .mr__actions .mr__ghost { flex: 1 1 auto; }
  .mr__grid { gap: 3px; }
  .mr__cell { min-height: 44px; font-size: 11px; border-radius: 6px; }
  .mr__cell svg { width: 16px; height: 16px; }
}

@media (prefers-reduced-motion: reduce) {
  .mr__reveal,
  .mr__reveal-symbol { animation: none; }
  .mr__cta,
  .mr__progress i { transition: none; }
}
.mr__secret { margin: 14px 0 0; text-align: center; color: var(--muted); font-size: 14px; }
</style>
