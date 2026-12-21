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
  description: 'Unscramble today’s word from one clue and learn its meaning.',
  ogTitle: 'Word of the Day · Entertrainer',
  ogDescription: 'Unscramble today’s word from one clue.'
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

onBeforeUnmount(() => {
  window.removeEventListener('keydown', onKey)
})
</script>

<template>
  <div class="wd">
    <div class="wd__wrap">
      <div class="wd__top">
        <NuxtLink to="/engage" class="wd__back br-meta"><EdSignalIcon name="arrow-left" /> Engage</NuxtLink>
        <span class="wd__date br-meta">{{ isBonus ? 'Bonus Word' : formattedDate }}</span>
      </div>

      <section class="wd__card" aria-labelledby="wd-heading">
        <header class="wd__head">
          <div class="wd__badge" aria-hidden="true">
            <span class="wd__badge-tile wd__badge-tile--y">W</span>
            <span class="wd__badge-tile">O</span>
            <span class="wd__badge-tile wd__badge-tile--y">D</span>
          </div>
          <div>
            <p class="br-meta wd__kicker">
              {{ isBonus ? 'Practice Round' : (solvedToday ? 'Solved Today' : 'Daily Puzzle') }}
            </p>
            <h1 id="wd-heading" class="wd__title">Word of the Day</h1>
          </div>
        </header>

        <ClientOnly>
          <p v-if="!showMeaning" class="wd__clue">
            <span class="wd__clue-label br-meta">Clue</span>
            <span>{{ clue }}</span>
          </p>

          <div
            class="wd__slots"
            :class="{
              'wd__slots--shake': shake,
              'wd__slots--ok': feedback === 'ok' || feedback === 'revealed',
              'wd__slots--wrong': feedback === 'wrong'
            }"
            role="group"
            :aria-label="showMeaning ? `Answer: ${word}` : `Answer slots, ${placedCount} of ${word.length} filled`"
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
                  ? `Slot ${i + 1}: ${slot.ch.toUpperCase()}, given`
                  : `Slot ${i + 1}: ${slot.ch.toUpperCase()}. Click to remove.`)
                : `Empty slot ${i + 1}`"
              @click="returnSlot(i)"
            >
              <span v-if="slot" aria-hidden="true">{{ slot.ch }}</span>
            </button>
          </div>

          <div
            v-if="!showMeaning && tray.length"
            class="wd__tray"
            role="group"
            aria-label="Scrambled letters"
          >
            <button
              v-for="tile in tray"
              :key="tile.id"
              type="button"
              class="wd__tile"
              :aria-label="`Place letter ${tile.ch.toUpperCase()}`"
              @click="placeTile(tile)"
            >
              <span aria-hidden="true">{{ tile.ch }}</span>
            </button>
          </div>

          <p v-if="feedback === 'wrong'" class="wd__feedback" role="status">
            Not quite — tap a placed letter to remove it, or try another arrangement.
          </p>

          <div v-if="!showMeaning" class="wd__actions">
            <button
              type="button"
              class="wd__btn"
              :disabled="tray.length < 2"
              @click="shuffleTray()"
            >
              Shuffle
            </button>
            <button
              type="button"
              class="wd__btn"
              :disabled="!hasRemovable"
              @click="clearPlaced()"
            >
              Clear
            </button>
            <button
              v-if="showReveal"
              type="button"
              class="wd__btn wd__btn--ghost"
              @click="revealAnswer()"
            >
              Show answer
            </button>
          </div>

          <div v-if="showMeaning" class="wd__meaning" aria-live="polite">
            <p class="wd__result-tag br-meta">
              {{ feedback === 'ok' ? 'Solved' : 'Answer' }}
            </p>
            <p class="wd__word">{{ word }}</p>
            <p v-if="meaningLoading" class="wd__loading">Loading definition…</p>
            <template v-else-if="meaning">
              <p v-if="meaning.pos" class="wd__pos br-meta">{{ meaning.pos }}</p>
              <p class="wd__def">{{ meaning.definition }}</p>
              <p v-if="meaning.example" class="wd__ex">“{{ meaning.example }}”</p>
            </template>

            <div class="wd__done-row">
              <button type="button" class="wd__cta" @click="playBonusWord()">
                Play another word
              </button>
              <button v-if="isBonus" type="button" class="wd__btn" @click="backToDaily()">
                Today’s word
              </button>
            </div>
          </div>

          <template #fallback>
            <p class="wd__loading">Loading today’s puzzle…</p>
          </template>
        </ClientOnly>
      </section>
    </div>
  </div>
</template>

<style scoped>
.wd {
  min-height: calc(100dvh - 120px);
  background: var(--paper);
  color: var(--ink);
  padding: 20px var(--hub-gutter, 16px) 96px;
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
.wd__back { display: inline-flex; align-items: center; gap: 7px; min-height: 44px; }
.wd__back :deep(.ps-icon) { width: 15px; height: 15px; }
.wd__back-old {
  color: var(--ink);
  text-decoration: none;
  padding: 6px 0;
}
.wd__back:hover {
  text-decoration: underline;
  text-underline-offset: 4px;
}
.wd__date {
  color: var(--muted);
}

.wd__card {
  background: var(--paper);
  color: var(--ink);
  border: 1.5px solid var(--ink);
  border-radius: 20px;
  padding: 26px 22px 24px;
  box-shadow: 0 18px 44px -24px rgba(0, 0, 0, 0.22);
  display: grid;
  gap: 18px;
}
:global(html[data-theme="dark"]) .wd__card {
  background: #17171A;
  border-color: rgba(242, 242, 244, 0.28);
  box-shadow: 0 24px 56px -20px rgba(0, 0, 0, 0.65);
}

.wd__head {
  display: flex;
  align-items: center;
  gap: 14px;
}
.wd__badge {
  display: flex;
  gap: 4px;
  flex: none;
}
.wd__badge-tile {
  width: 28px;
  height: 30px;
  display: grid;
  place-items: center;
  border-radius: 6px;
  border: 1.5px solid #161618;
  background: #FFFFFF;
  color: #161618;
  font: 800 13px/1 var(--font-mono);
}
.wd__badge-tile--y {
  background: #FFD43B;
}
.wd__kicker {
  margin: 0 0 4px;
  color: var(--accent-text);
}
.wd__title {
  margin: 0;
  font: 700 clamp(22px, 4.5vw, 28px)/1.08 var(--font-display);
  letter-spacing: -0.025em;
  color: var(--ink);
}

.wd__clue {
  margin: 0;
  padding: 14px 16px;
  border-radius: 12px;
  background: var(--paper-2);
  border: 1px solid var(--line);
  display: grid;
  gap: 4px;
  font: 500 16px/1.45 var(--font-ui);
  color: var(--ink);
}
:global(html[data-theme="dark"]) .wd__clue {
  background: #222227;
  border-color: rgba(242, 242, 244, 0.16);
}
.wd__clue-label {
  color: var(--muted);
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
  border: 1.5px solid var(--ink);
  background: var(--paper-2);
  color: var(--ink);
  font: 700 22px/1 var(--font-ui);
  text-transform: uppercase;
  cursor: pointer;
  transition: transform 120ms ease, background-color 140ms ease, border-color 140ms ease;
}
@media (max-width: 480px) {
  .wd__slot { width: 36px; height: 44px; font-size: 18px; }
}
.wd__slot--empty {
  background: transparent;
  border-style: dashed;
  border-color: var(--line-strong);
  cursor: default;
}
.wd__slot--given {
  background: #FFD43B;
  color: #161618;
  border-color: #161618;
  box-shadow: 2px 2px 0 rgba(22, 22, 24, 0.25);
  cursor: default;
}
.wd__slot--filled:not(:disabled):hover {
  transform: translateY(-2px);
  background: color-mix(in srgb, #FFD43B 26%, var(--paper));
}
.wd__slots--wrong .wd__slot--filled {
  border-color: var(--danger);
  background: color-mix(in srgb, var(--danger) 14%, var(--paper));
}
.wd__slots--ok .wd__slot {
  background: #FFD43B;
  color: #161618;
  border-color: #161618;
  box-shadow: 2px 2px 0 #161618;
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
  border-radius: 14px;
  background: color-mix(in srgb, #FFD43B 14%, var(--paper-2));
  border: 1px solid var(--line);
}
:global(html[data-theme="dark"]) .wd__tray {
  background: #222227;
  border-color: rgba(255, 212, 59, 0.24);
}

.wd__tile {
  width: 46px;
  height: 52px;
  display: grid;
  place-items: center;
  border-radius: 10px;
  border: 1.5px solid #161618;
  background: #FFD43B;
  color: #161618;
  font: 700 22px/1 var(--font-ui);
  text-transform: uppercase;
  cursor: pointer;
  box-shadow: 2px 2px 0 #161618;
  transition: transform 120ms ease, box-shadow 120ms ease, background-color 140ms ease;
}
@media (max-width: 480px) {
  .wd__tile { width: 40px; height: 46px; font-size: 19px; }
}
.wd__tile:hover {
  background: #FFE38A;
  color: #161618;
  transform: translate(-1px, -1px);
  box-shadow: 3px 3px 0 #161618;
}
.wd__tile:active {
  transform: translate(1px, 1px);
  box-shadow: 1px 1px 0 #161618;
}

.wd__feedback {
  margin: 0;
  text-align: center;
  font: 600 14px/1.4 var(--font-ui);
  color: var(--danger);
}

.wd__actions {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10px;
}
.wd__btn {
  min-height: 44px;
  padding: 0 16px;
  border-radius: 999px;
  border: 1px solid var(--line-strong);
  background: transparent;
  color: var(--ink);
  font: 600 13px/1 var(--font-ui);
  cursor: pointer;
  transition: background-color 140ms ease, border-color 140ms ease;
}
.wd__btn:hover:not(:disabled) {
  border-color: var(--ink);
  background: var(--paper-2);
}
.wd__btn:disabled {
  opacity: 0.4;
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
  color: var(--muted);
}
.wd__def {
  margin: 0 auto;
  max-width: 38ch;
  font: 500 16px/1.5 var(--font-ui);
  color: var(--ink);
}
.wd__ex {
  margin: 0 auto 6px;
  max-width: 38ch;
  font: italic 400 14px/1.45 var(--font-ui);
  color: var(--muted);
}
.wd__loading {
  margin: 12px 0;
  text-align: center;
  font: 500 14px/1.4 var(--font-ui);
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
  min-height: 44px;
  padding: 0 22px;
  border-radius: 999px;
  border: 1.5px solid #161618;
  background: #FFD43B;
  color: #161618;
  font: 700 14px/1 var(--font-ui);
  box-shadow: 2px 2px 0 #161618;
  cursor: pointer;
  transition: transform 120ms ease, background-color 140ms ease;
}
.wd__cta:hover {
  background: #FFE38A;
  transform: translateY(-1px);
}
</style>
