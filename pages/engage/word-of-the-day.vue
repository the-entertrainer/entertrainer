<script setup lang="ts">
import { WOTD_WORDS, type WotdEntry } from '~/content/wotd-words'
import {
  entryForDate,
  fetchWotdDefinition,
  hintIndicesForWord,
  scrambleWord,
  type WotdDefinition
} from '~/composables/useDailyWord'

useSeoMeta({
  title: 'Word of the Day · Engage · Entertrainer',
  description: 'Put the letters in the right order to make today’s word. Use the clue, then read what the word means.',
  ogTitle: 'Word of the Day · Entertrainer',
  ogDescription: 'Put the letters in the right order to make today’s word. Use the clue to help you.'
})

interface LetterTile {
  id: string
  ch: string
  locked?: boolean
}

const {
  today,
  entry: dailyEntry,
  solvedToday,
  refresh,
  markSolved,
  markRevealed
} = useDailyWord()

const isBonus = ref(false)
const activeEntry = ref<WotdEntry>(dailyEntry)
const activeSeed = ref(`${today}:${dailyEntry.word}`)

const slots = ref<(LetterTile | null)[]>([])
const tray = ref<LetterTile[]>([])
const feedback = ref<'idle' | 'wrong' | 'ok' | 'revealed'>('idle')
const failCount = ref(0)
const shake = ref(false)
const meaning = ref<WotdDefinition | null>(null)
const meaningLoading = ref(false)

const word = computed(() => activeEntry.value.word)
const clue = computed(() => activeEntry.value.clue)
const showMeaning = computed(() => feedback.value === 'ok' || feedback.value === 'revealed')
const showReveal = computed(() => failCount.value >= 1 && !showMeaning.value)
const slotsFull = computed(() => slots.value.length > 0 && slots.value.every(Boolean))
const placedCount = computed(() => slots.value.filter(Boolean).length)
const hasRemovable = computed(() => slots.value.some((s) => s && !s.locked))

const formattedDate = computed(() => {
  try {
    const [y, m, d] = today.split('-').map(Number)
    const dt = new Date(y!, (m! - 1), d!)
    return dt.toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' })
  } catch {
    return today
  }
})

function buildBoard(entry: WotdEntry, seed: string) {
  activeEntry.value = entry
  activeSeed.value = seed

  const scrambled = scrambleWord(entry.word, seed)
  const hints = hintIndicesForWord(entry.word, seed)
  const trayTiles: LetterTile[] = scrambled.split('').map((ch, i) => ({ id: `t${i}-${ch}-${seed}`, ch }))
  const nextSlots: (LetterTile | null)[] = Array.from({ length: entry.word.length }, () => null)

  for (const idx of hints) {
    if (idx < 0 || idx >= entry.word.length) continue
    const ch = entry.word[idx]!
    const ti = trayTiles.findIndex((t) => t.ch === ch)
    if (ti < 0) continue
    trayTiles.splice(ti, 1)
    nextSlots[idx] = { id: `hint-${idx}-${ch}`, ch, locked: true }
  }

  tray.value = trayTiles
  slots.value = nextSlots
  feedback.value = 'idle'
  failCount.value = 0
  shake.value = false
  meaning.value = null
  meaningLoading.value = false
}

async function loadMeaning(entry: WotdEntry) {
  meaningLoading.value = true
  try {
    meaning.value = await fetchWotdDefinition(entry)
  } finally {
    meaningLoading.value = false
  }
}

function normalize(s: string) {
  return s.trim().toLowerCase().replace(/[^a-z]/g, '')
}

async function checkAnswer() {
  if (showMeaning.value || !slotsFull.value) return
  const guess = normalize(slots.value.map((t) => t?.ch ?? '').join(''))
  if (!guess) return
  if (guess === word.value) {
    feedback.value = 'ok'
    if (!isBonus.value) markSolved()
    await loadMeaning(activeEntry.value)
    return
  }
  feedback.value = 'wrong'
  failCount.value += 1
  shake.value = true
  window.setTimeout(() => { shake.value = false }, 420)
}

function placeTile(tile: LetterTile) {
  if (showMeaning.value) return
  const empty = slots.value.findIndex((s) => !s)
  if (empty < 0) return
  const ti = tray.value.findIndex((t) => t.id === tile.id)
  if (ti < 0) return
  tray.value = tray.value.filter((t) => t.id !== tile.id)
  const next = slots.value.slice()
  next[empty] = tile
  slots.value = next
  if (feedback.value === 'wrong') feedback.value = 'idle'
  if (slotsFull.value) void checkAnswer()
}

function returnSlot(index: number) {
  if (showMeaning.value) return
  const tile = slots.value[index]
  if (!tile || tile.locked) return
  const next = slots.value.slice()
  next[index] = null
  slots.value = next
  tray.value = [...tray.value, tile]
  if (feedback.value === 'wrong') feedback.value = 'idle'
}

function clearPlaced() {
  if (showMeaning.value) return
  const returned: LetterTile[] = []
  const next = slots.value.map((t) => {
    if (t && !t.locked) {
      returned.push(t)
      return null
    }
    return t
  })
  slots.value = next
  tray.value = [...tray.value, ...returned]
  if (feedback.value === 'wrong') feedback.value = 'idle'
}

function shuffleTray() {
  if (showMeaning.value || tray.value.length < 2) return
  const arr = tray.value.slice()
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1))
    ;[arr[i], arr[j]] = [arr[j]!, arr[i]!]
  }
  tray.value = arr
}

async function revealAnswer() {
  if (showMeaning.value) return
  feedback.value = 'revealed'
  slots.value = word.value.split('').map((ch, i) => ({ id: `reveal-${i}`, ch }))
  tray.value = []
  if (!isBonus.value) markRevealed()
  await loadMeaning(activeEntry.value)
}

function playBonusWord() {
  isBonus.value = true
  const pool = WOTD_WORDS.filter((e) => e.word !== activeEntry.value.word)
  const pick = pool[Math.floor(Math.random() * pool.length)] ?? WOTD_WORDS[0]!
  buildBoard(pick, `bonus:${Date.now()}:${pick.word}`)
}

function backToDaily() {
  isBonus.value = false
  const e = entryForDate(today)
  buildBoard(e, `${today}:${e.word}`)
}

function onKey(e: KeyboardEvent) {
  if (showMeaning.value) return
  if (e.metaKey || e.ctrlKey || e.altKey) return
  const tag = (e.target as HTMLElement | null)?.tagName
  if (tag === 'INPUT' || tag === 'TEXTAREA') return

  if (e.key === 'Backspace') {
    e.preventDefault()
    for (let i = slots.value.length - 1; i >= 0; i--) {
      const t = slots.value[i]
      if (t && !t.locked) {
        returnSlot(i)
        break
      }
    }
    return
  }

  if (e.key === 'Enter') {
    e.preventDefault()
    void checkAnswer()
    return
  }

  const ch = e.key.toLowerCase()
  if (ch.length === 1 && ch >= 'a' && ch <= 'z') {
    e.preventDefault()
    const tile = tray.value.find((t) => t.ch === ch)
    if (tile) placeTile(tile)
  }
}

onMounted(() => {
  refresh()
  const e = entryForDate(today)
  buildBoard(e, `${today}:${e.word}`)
  window.addEventListener('keydown', onKey)
})

const { isNight } = useStudioMood()

onBeforeUnmount(() => {
  window.removeEventListener('keydown', onKey)
})
</script>

<template>
  <ScSpatialStage
    mascot-tip="Guess the daily word using active recall."
    guide-art="/art/art-labs.png"
    guide-alt="Word of the Day cognitive lab"
  >
    <div class="wd" :class="{ 'is-night': isNight }">
      <div class="wd__wrap">
      <div class="wd__top">
        <NuxtLink to="/engage" class="wd__back"><EdSignalIcon name="arrow-left" /> Back to all games</NuxtLink>
        <span class="wd__date">{{ isBonus ? 'Extra word' : formattedDate }}</span>
      </div>

      <section class="wd__card" aria-labelledby="wd-heading">
        <header class="wd__head">
          <p class="wd__kicker">
            {{ isBonus ? 'Extra word for practice' : (solvedToday ? 'You already solved today’s word' : 'A new word every day') }}
          </p>
          <h1 id="wd-heading" class="wd__title">Word of the Day</h1>
          <p class="wd__how">
            Put the letters in the right order to make today’s word. Use the clue to help you.
          </p>
        </header>

        <ClientOnly>
          <p v-if="!showMeaning" class="wd__clue">
            <span><strong>Clue:</strong> {{ clue }}</span>
          </p>

          <p v-if="!showMeaning" class="wd__hint">
            Tap a letter below to put it in the word. Tap a letter in the word to take it back out.
            The yellow letters are already in the right place.
          </p>

          <div
            class="wd__slots"
            :class="{
              'wd__slots--shake': shake,
              'wd__slots--ok': feedback === 'ok' || feedback === 'revealed',
              'wd__slots--wrong': feedback === 'wrong'
            }"
            role="group"
            :aria-label="showMeaning ? `The word is ${word}` : `Your word so far. ${placedCount} of ${word.length} letter boxes are filled.`"
          >
            <button
              v-for="(slot, i) in slots"
              :key="`slot-${i}`"
              type="button"
              class="wd__slot"
              :class="{
                'wd__slot--filled': !!slot && !slot.locked,
                'wd__slot--given': !!slot?.locked,
                'wd__slot--empty': !slot
              }"
              :disabled="showMeaning || !slot || !!slot.locked"
              :aria-label="slot
                ? (slot.locked
                  ? `Letter box ${i + 1}: ${slot.ch.toUpperCase()}. This letter is already in the right place.`
                  : `Letter box ${i + 1}: ${slot.ch.toUpperCase()}. Tap to take this letter back out.`)
                : `Empty letter box ${i + 1}`"
              @click="returnSlot(i)"
            >
              <span v-if="slot" aria-hidden="true">{{ slot.ch }}</span>
            </button>
          </div>

          <div
            v-if="!showMeaning && tray.length"
            class="wd__tray"
            role="group"
            aria-label="Letters you can use. Tap a letter to put it in the word."
          >
            <button
              v-for="tile in tray"
              :key="tile.id"
              type="button"
              class="wd__tile"
              :aria-label="`Put the letter ${tile.ch.toUpperCase()} in the word`"
              @click="placeTile(tile)"
            >
              <span aria-hidden="true">{{ tile.ch }}</span>
            </button>
          </div>

          <p v-if="feedback === 'wrong'" class="wd__feedback" role="status">
            That is not the word. Tap a letter in the word to take it out, then try again.
          </p>

          <div v-if="!showMeaning" class="wd__actions">
            <button
              type="button"
              class="wd__btn"
              :disabled="tray.length < 2"
              @click="shuffleTray()"
            >
              Mix up the letters
            </button>
            <button
              type="button"
              class="wd__btn"
              :disabled="!hasRemovable"
              @click="clearPlaced()"
            >
              Take my letters back
            </button>
            <button
              v-if="showReveal"
              type="button"
              class="wd__btn wd__btn--ghost"
              @click="revealAnswer()"
            >
              Show me the answer
            </button>
          </div>

          <div v-if="showMeaning" class="wd__meaning" aria-live="polite">
            <p class="wd__result-tag">
              {{ feedback === 'ok' ? 'You got it right.' : 'Here is the answer.' }}
            </p>
            <p class="wd__word">{{ word }}</p>
            <p v-if="meaningLoading" class="wd__loading">Loading what the word means.</p>
            <template v-else-if="meaning">
              <p class="wd__def"><strong>What it means:</strong> {{ meaning.definition }}</p>
              <p v-if="meaning.pos" class="wd__pos">Word type: {{ meaning.pos }}</p>
              <p v-if="meaning.example" class="wd__ex">Example: “{{ meaning.example }}”</p>
            </template>

            <div class="wd__done-row">
              <button type="button" class="wd__cta" @click="playBonusWord()">
                Play one more word
              </button>
              <button v-if="isBonus" type="button" class="wd__btn" @click="backToDaily()">
                Back to today’s word
              </button>
            </div>
          </div>

          <template #fallback>
            <p class="wd__loading">Loading today’s word.</p>
          </template>
        </ClientOnly>
      </section>
      </div>
    </div>
  </ScSpatialStage>
</template>

<style scoped>
.wd {
  padding: 16px var(--hub-gutter, 16px) 28px;
}
.wd.is-night {
  --ink: #FDF4F5;
  --ink-soft: #E2D9EE;
  --muted: #B8ABD0;
  --paper: #1B1726;
  --surface: #272238;
  --surface-elevated: #272238;
  --line: rgba(255, 255, 255, 0.2);
  --line-strong: rgba(255, 255, 255, 0.26);
}
.wd__wrap {
  max-width: 560px;
  margin: 0 auto;
  display: grid;
  gap: 16px;
}
.wd__top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}
.wd__back {
  display: inline-flex; align-items: center; gap: 6px; min-height: var(--btn-h);
  padding: 0 14px 0 10px;
  border-radius: var(--r-pill);
  border: 2px solid #18141E;
  box-shadow: 0 4px 0 #18141E;
  background: var(--surface-elevated);
  font: 700 13px/1 var(--font-ui); color: var(--ink); text-decoration: none;
  transition: transform 160ms ease, border-color 160ms ease, background-color 160ms ease;
}
.wd.is-night .wd__back {
  border-color: rgba(255, 255, 255, 0.24);
  box-shadow: 0 4px 0 #09070E;
}
.wd__back :deep(.ps-icon) { width: 15px; height: 15px; }
.wd__back:hover { transform: translateY(-2px); border-color: var(--ink); background: var(--surface); }
.wd__date {
  font: 500 11px/1.3 var(--font-mono);
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--muted);
}

.wd__card {
  background: #FFFDFC;
  color: var(--ink);
  border: 3px solid #18141E;
  border-radius: 22px;
  padding: 26px 22px 24px;
  box-shadow: 0 9px 0 #18141E;
  display: grid;
  gap: 18px;
}
.wd.is-night .wd__card {
  background: #272238;
  border-color: rgba(255, 255, 255, 0.22);
  box-shadow: 0 9px 0 #09070E;
}

.wd__head {
  display: grid;
  gap: 6px;
}
.wd__how {
  margin: 0;
  font: 400 15.5px/1.52 var(--font-ui);
  color: var(--ink-soft);
  max-width: 44ch;
}
.wd__hint {
  margin: 0;
  text-align: center;
  font: 400 14px/1.5 var(--font-ui);
  color: var(--muted);
}
.wd__kicker {
  margin: 0;
  font: 500 11px/1.3 var(--font-mono);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--accent-text);
}
.wd__title {
  margin: 0;
  font-family: var(--font-display);
  font-variation-settings: "opsz" 144, "SOFT" 30, "WONK" 1;
  font-weight: 700;
  font-size: clamp(30px, 6vw, 42px);
  line-height: 1.06;
  letter-spacing: -0.025em;
  color: var(--ink);
}

.wd__clue {
  margin: 0;
  padding: 14px 16px;
  border-radius: var(--r-panel);
  background: var(--surface);
  border: 1px solid var(--line);
  display: grid;
  gap: 4px;
  font: 400 15.5px/1.5 var(--font-ui);
  color: var(--ink);
}
.wd__clue-label {
  color: var(--muted);
  font: 500 11px/1.3 var(--font-mono);
  letter-spacing: 0.1em;
  text-transform: uppercase;
}

.wd__slots {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  align-items: center;
  gap: 8px;
}
.wd__slots--shake {
  animation: wd-shake 380ms cubic-bezier(.22, .82, .32, 1);
}
@keyframes wd-shake {
  0%, 100% { transform: translateX(0); }
  20% { transform: translateX(-6px); }
  40% { transform: translateX(6px); }
  60% { transform: translateX(-4px); }
  80% { transform: translateX(3px); }
}

.wd__slot {
  width: 44px;
  height: 52px;
  display: grid;
  place-items: center;
  border-radius: 10px;
  border: 1.5px solid var(--line-strong);
  background: var(--surface);
  color: var(--ink);
  font: 700 22px/1 var(--font-ui);
  text-transform: uppercase;
  cursor: pointer;
  transition: transform 120ms ease, background-color 140ms ease, border-color 140ms ease;
}
@media (max-width: 480px) {
  .wd__slot { width: 44px; height: 52px; font-size: 20px; }
  .wd__slots { gap: 6px; }
}
.wd__slot--empty {
  background: transparent;
  border-style: dashed;
  border-color: var(--line-strong);
  cursor: default;
}
.wd__slot--given {
  background: var(--accent);
  color: var(--accent-ink);
  border-color: var(--accent);
  cursor: default;
}
.wd__slot--filled:not(:disabled):hover {
  transform: translateY(-2px);
  border-color: var(--accent);
  background: color-mix(in srgb, var(--accent) 22%, var(--surface));
}
.wd__slots--wrong .wd__slot--filled {
  border-color: var(--danger);
  background: color-mix(in srgb, var(--danger) 14%, var(--surface));
}
.wd__slots--ok .wd__slot {
  background: var(--accent);
  color: var(--accent-ink);
  border-color: var(--accent);
}
.wd__slot:disabled {
  cursor: default;
}

.wd__tray {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  align-items: center;
  gap: 8px;
  padding: 14px 12px;
  border-radius: var(--r-panel);
  background: var(--surface);
  border: 1px solid var(--line);
}

.wd__tile {
  width: 46px;
  height: 52px;
  display: grid;
  place-items: center;
  border-radius: 10px;
  border: 1px solid var(--accent);
  background: var(--accent);
  color: var(--accent-ink);
  font: 700 22px/1 var(--font-ui);
  text-transform: uppercase;
  cursor: pointer;
  box-shadow: var(--shadow-card);
  transition: transform 120ms ease, background-color 140ms ease;
}
@media (max-width: 480px) {
  .wd__tile { width: 46px; height: 52px; font-size: 20px; }
  .wd__tray { gap: 6px; }
}
.wd__tile:hover {
  background: var(--accent-strong);
  color: var(--accent-ink);
  transform: translateY(-1px);
}
.wd__tile:active {
  transform: scale(.96);
}

.wd__feedback {
  margin: 0;
  text-align: center;
  font: 600 15px/1.5 var(--font-ui);
  color: var(--danger);
}

.wd__actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10px;
}
.wd__btn {
  min-height: var(--btn-h);
  padding: 0 18px;
  border-radius: var(--r-pill);
  border: 1px solid var(--line-strong);
  background: transparent;
  color: var(--ink);
  font: 600 14px/1 var(--font-ui);
  cursor: pointer;
  transition: background-color 140ms ease, border-color 140ms ease;
}
.wd__btn:hover:not(:disabled) {
  border-color: var(--ink);
  background: var(--surface);
}
.wd__btn:disabled {
  opacity: 0.45;
  cursor: default;
}
.wd__btn--ghost {
  border-color: transparent;
  color: var(--muted);
  text-decoration: underline;
  text-underline-offset: 3px;
}
.wd__btn--ghost:hover {
  color: var(--ink);
  background: transparent;
  border-color: transparent;
}

.wd__meaning {
  display: grid;
  gap: 8px;
  text-align: center;
  padding-top: 6px;
}
.wd__result-tag {
  margin: 0;
  font: 600 15px/1.4 var(--font-ui);
  color: var(--accent-text);
}
.wd__word {
  margin: 0;
  font: 700 clamp(28px, 6vw, 38px)/1.05 var(--font-display);
  letter-spacing: -0.03em;
  text-transform: lowercase;
  color: var(--ink);
}
.wd__pos {
  margin: 0;
  font: 500 11px/1.3 var(--font-mono);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--muted);
}
.wd__def {
  margin: 0 auto;
  max-width: 38ch;
  font: 400 16px/1.55 var(--font-ui);
  color: var(--ink);
}
.wd__ex {
  margin: 0 auto 6px;
  max-width: 38ch;
  font: italic 400 15px/1.5 var(--font-ui);
  color: var(--ink-soft);
}
.wd__loading {
  margin: 12px 0;
  text-align: center;
  font: 400 15px/1.45 var(--font-ui);
  color: var(--muted);
}
.wd__done-row {
  margin-top: 8px;
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10px;
}
.wd__cta {
  min-height: var(--btn-h);
  padding: 0 22px;
  border-radius: var(--r-pill);
  border: 1px solid var(--accent);
  background: var(--accent);
  color: var(--accent-ink);
  font: 700 14.5px/1 var(--font-ui);
  cursor: pointer;
  transition: transform 120ms ease, background-color 140ms ease;
}
.wd__cta:hover {
  background: var(--accent-strong);
  border-color: var(--accent-strong);
  transform: translateY(-1px);
}
</style>

<style scoped>
@media (prefers-reduced-motion: reduce) {
  .wd__slots--shake { animation: none; }
  .wd__slot, .wd__tile, .wd__cta { transition: none; }
}
</style>
