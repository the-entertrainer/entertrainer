<script setup lang="ts">
/**
 * Word of the Day — scramble tiles into answer slots.
 * Clue + locked hints → place → auto-check → meaning.
 */
import type { WotdDefinition } from '~/composables/useDailyWord'

interface LetterTile {
  id: string
  ch: string
  locked?: boolean
}

const {
  open,
  word,
  scrambled,
  clue,
  hintIndices,
  entry,
  markSolved,
  markSkipped,
  markRevealed,
  close,
  fetchWotdDefinition,
  refresh
} = useDailyWord()

const feedback = ref<'idle' | 'wrong' | 'ok' | 'revealed'>('idle')
const failCount = ref(0)
const meaning = ref<WotdDefinition | null>(null)
const meaningLoading = ref(false)
const slots = ref<(LetterTile | null)[]>([])
const tray = ref<LetterTile[]>([])
const boardEl = ref<HTMLElement | null>(null)
const shake = ref(false)

const showReveal = computed(() => failCount.value >= 1 && feedback.value !== 'ok' && feedback.value !== 'revealed')
const showMeaning = computed(() => feedback.value === 'ok' || feedback.value === 'revealed')
const slotsFull = computed(() => slots.value.length > 0 && slots.value.every(Boolean))
const placedCount = computed(() => slots.value.filter(Boolean).length)

/** One-line tiles on phone-width cards — scale by letter count. */
const slotStyle = computed(() => {
  const n = Math.max(word.length, 1)
  const trayN = Math.max(tray.value.length, 1)
  const max = n <= 5 ? 52 : n <= 7 ? 44 : n <= 9 ? 36 : n <= 11 ? 30 : n <= 13 ? 24 : 20
  const gap = n <= 5 ? 8 : n <= 7 ? 6 : n <= 9 ? 5 : n <= 11 ? 4 : 3
  const fsMax = n <= 5 ? 24 : n <= 7 ? 20 : n <= 9 ? 17 : n <= 11 ? 14 : 12
  const trayMax = trayN <= 5 ? 54 : trayN <= 7 ? 46 : trayN <= 9 ? 38 : trayN <= 11 ? 32 : 26
  const trayGap = trayN <= 5 ? 10 : trayN <= 7 ? 8 : trayN <= 9 ? 6 : 4
  const trayFs = trayN <= 5 ? 24 : trayN <= 7 ? 20 : trayN <= 9 ? 16 : 13
  return {
    '--slot-count': String(n),
    '--slot-gap': `${gap}rem`,
    '--slot-max': `${max}rem`,
    '--slot-fs-max': `${fsMax}rem`,
    '--tray-count': String(trayN),
    '--tray-gap': `${trayGap}rem`,
    '--tray-max': `${trayMax}rem`,
    '--tray-fs-max': `${trayFs}rem`,
  }
})

function buildBoard() {
  const letters = scrambled.split('')
  const trayTiles: LetterTile[] = letters.map((ch, i) => ({ id: `t${i}-${ch}`, ch }))
  const nextSlots: (LetterTile | null)[] = Array.from({ length: word.length }, () => null)

  for (const idx of hintIndices) {
    if (idx < 0 || idx >= word.length) continue
    const ch = word[idx]!
    const ti = trayTiles.findIndex((t) => t.ch === ch)
    if (ti < 0) continue
    trayTiles.splice(ti, 1)
    nextSlots[idx] = { id: `hint-${idx}-${ch}`, ch, locked: true }
  }

  tray.value = trayTiles
  slots.value = nextSlots
  feedback.value = 'idle'
  failCount.value = 0
  meaning.value = null
  meaningLoading.value = false
  shake.value = false
}

watch(open, async (v) => {
  if (!v) return
  refresh()
  buildBoard()
  await nextTick()
  boardEl.value?.focus()
}, { immediate: true })

function normalize(s: string) {
  return s.trim().toLowerCase().replace(/[^a-z]/g, '')
}

async function loadMeaning() {
  meaningLoading.value = true
  try {
    meaning.value = await fetchWotdDefinition(entry)
  } finally {
    meaningLoading.value = false
  }
}

function guessFromSlots() {
  return slots.value.map((t) => t?.ch ?? '').join('')
}

async function checkAnswer() {
  if (showMeaning.value) return
  if (!slotsFull.value) return
  const g = normalize(guessFromSlots())
  if (!g) return
  if (g === word) {
    feedback.value = 'ok'
    markSolved()
    await loadMeaning()
    return
  }
  feedback.value = 'wrong'
  failCount.value += 1
  shake.value = true
  window.setTimeout(() => { shake.value = false }, 420)
}

async function maybeAutoCheck() {
  if (slotsFull.value) await checkAnswer()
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
  void maybeAutoCheck()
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

function onTrayActivate(tile: LetterTile) {
  placeTile(tile)
}

function onSlotActivate(index: number) {
  returnSlot(index)
}

async function revealAnswer() {
  if (!showReveal.value) return
  feedback.value = 'revealed'
  const chars = word.split('')
  slots.value = chars.map((ch, i) => ({ id: `reveal-${i}`, ch }))
  tray.value = []
  markRevealed()
  await loadMeaning()
}

function dismiss() {
  if (feedback.value === 'idle' || feedback.value === 'wrong') {
    markSkipped()
  } else {
    close()
  }
}

function onKey(e: KeyboardEvent) {
  if (!open.value) return
  if (e.key === 'Escape') {
    e.preventDefault()
    dismiss()
    return
  }
  if (showMeaning.value) return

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
  window.addEventListener('keydown', onKey)
})
onBeforeUnmount(() => window.removeEventListener('keydown', onKey))
</script>

<template>
  <ClientOnly>
  <Teleport to="body">
    <div
      v-if="open"
      class="wotd"
      role="presentation"
      @click.self="dismiss()"
    >
      <div
        ref="boardEl"
        class="wotd__panel"
        role="dialog"
        aria-modal="true"
        aria-labelledby="wotd-title"
        :aria-describedby="showMeaning ? undefined : 'wotd-clue-text'"
        tabindex="-1"
      >
        <header class="wotd__head">
          <div class="wotd__brand" aria-hidden="true">
            <span class="wotd__brand-tile">W</span>
            <span class="wotd__brand-tile wotd__brand-tile--paper">O</span>
            <span class="wotd__brand-tile">D</span>
          </div>
          <h2 id="wotd-title" class="wotd__title">Word of the day</h2>
          <button
            type="button"
            class="wotd__close u-icon-btn u-icon-btn--idle"
            aria-label="Close"
            @click="dismiss()"
          >
            <EdSignalIcon name="close" />
          </button>
        </header>

        <p v-if="!showMeaning" id="wotd-clue-text" class="wotd__clue">{{ clue }}</p>

        <div
          class="wotd__slots"
          :class="{
            'wotd__slots--shake': shake,
            'wotd__slots--ok': feedback === 'ok' || feedback === 'revealed',
            'wotd__slots--wrong': feedback === 'wrong'
          }"
          :style="slotStyle"
          role="group"
          :aria-label="showMeaning ? `Today's word: ${word}` : `Answer slots, ${placedCount} of ${word.length} filled`"
        >
          <button
            v-for="(slot, i) in slots"
            :key="`slot-${i}`"
            type="button"
            class="wotd__slot"
            :class="{
              'wotd__slot--filled': !!slot && !slot.locked,
              'wotd__slot--given': !!slot?.locked,
              'wotd__slot--empty': !slot
            }"
            :disabled="showMeaning || !slot || !!slot.locked"
            :aria-label="slot
              ? (slot.locked
                ? `Slot ${i + 1}: ${slot.ch.toUpperCase()}, given`
                : `Slot ${i + 1}: ${slot.ch.toUpperCase()}. Activate to remove.`)
              : `Empty slot ${i + 1}`"
            @click="onSlotActivate(i)"
          >
            <span v-if="slot" aria-hidden="true">{{ slot.ch }}</span>
          </button>
        </div>

        <div
          v-if="!showMeaning && tray.length"
          class="wotd__tray"
          :style="slotStyle"
          role="group"
          aria-label="Scrambled letters"
        >
          <button
            v-for="tile in tray"
            :key="tile.id"
            type="button"
            class="wotd__tile"
            :aria-label="`Place letter ${tile.ch.toUpperCase()}`"
            @click="onTrayActivate(tile)"
          >
            <span aria-hidden="true">{{ tile.ch }}</span>
          </button>
        </div>

        <p
          v-if="feedback === 'wrong'"
          id="wotd-feedback"
          class="wotd__feedback"
          role="status"
        >
          Not quite. Try again.
        </p>

        <button
          v-if="showReveal"
          type="button"
          class="wotd__show-answer"
          @click="revealAnswer()"
        >
          Show answer
        </button>

        <div v-if="showMeaning" class="wotd__meaning" aria-live="polite">
          <p class="wotd__word">{{ word }}</p>
          <p v-if="meaningLoading" class="wotd__meaning-loading">Loading…</p>
          <template v-else-if="meaning">
            <p v-if="meaning.pos" class="wotd__meaning-pos">{{ meaning.pos }}</p>
            <p class="wotd__meaning-def">{{ meaning.definition }}</p>
            <p v-if="meaning.example" class="wotd__meaning-ex">“{{ meaning.example }}”</p>
          </template>
          <button
            type="button"
            class="wotd__done"
            @click="close()"
          >
            Got it, close
          </button>
        </div>
      </div>
    </div>
  </Teleport>
  </ClientOnly>
</template>

<style scoped>
.wotd {
  position: fixed;
  inset: 0;
  z-index: var(--z-overlay, 9200);
  display: grid;
  place-items: center;
  padding: max(16px, var(--safe-top)) 16px max(16px, var(--safe-bottom));
  background: var(--backdrop);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
}
.wotd__panel {
  position: relative;
  isolation: isolate;
  width: min(440px, 100%);
  max-height: calc(100dvh - 32px);
  overflow-y: auto;
  padding: 22px 20px 20px;
  background: var(--surface-elevated);
  color: var(--ink);
  border: 1px solid var(--line-strong);
  border-radius: var(--r-card);
  box-shadow: var(--shadow-overlay);
  animation: wotd-in 240ms var(--ease-out) both;
  opacity: 1;
}
@media (min-width: 560px) {
  .wotd__panel { padding: 26px 26px 24px; }
}
@keyframes wotd-in {
  from { opacity: 0; transform: translateY(14px) scale(.98); }
  to { opacity: 1; transform: none; }
}

.wotd__head {
  display: grid;
  grid-template-columns: auto 1fr auto;
  align-items: center;
  gap: 10px;
  margin: 0 0 14px;
}
.wotd__brand {
  position: relative;
  width: 28px;
  height: 22px;
}
.wotd__brand-tile {
  position: absolute;
  display: grid;
  place-items: center;
  width: 14px;
  height: 15px;
  border: 1.5px solid var(--accent-ink);
  border-radius: 4px;
  background: var(--accent);
  color: var(--accent-ink);
  font: 900 9px/1 var(--font-mono);
}
.wotd__brand-tile:nth-child(1) { left: 0; top: 0; }
.wotd__brand-tile--paper { left: 7px; top: 3px; background: var(--paper); color: var(--ink); border-color: var(--line-strong); }
.wotd__brand-tile:nth-child(3) { left: 14px; top: 6px; }
.wotd__title {
  margin: 0;
  font: 700 clamp(20px, 3.8vw, 24px)/1.12 var(--font-display);
  letter-spacing: -.02em;
  color: var(--ink);
}
.wotd__close {
  flex: none;
  width: 44px;
  height: 44px;
  margin: -6px -8px -6px 0;
  border-radius: var(--r-pill);
  color: var(--ink-soft);
  background: transparent;
  border: 1px solid transparent;
  box-shadow: none;
}
.wotd__close:hover {
  color: var(--ink);
  background: var(--surface);
  border-color: var(--line);
}

.wotd__clue {
  margin: 0 0 16px;
  font: 400 15px/1.5 var(--font-ui);
  color: var(--ink-soft);
}

.wotd__slots {
  display: flex;
  flex-wrap: nowrap;
  justify-content: center;
  align-items: center;
  gap: var(--slot-gap, 6px);
  margin: 0 0 14px;
  width: 100%;
  max-width: 100%;
  overflow: hidden;
  container-type: inline-size;
}
.wotd__slots--ok .wotd__slot {
  background: var(--accent);
  color: var(--accent-ink);
  border-color: var(--accent-ink);
  animation: wotd-pop 320ms var(--ease-out) both;
}
.wotd__slots--ok .wotd__slot:nth-child(2) { animation-delay: 40ms; }
.wotd__slots--ok .wotd__slot:nth-child(3) { animation-delay: 80ms; }
.wotd__slots--ok .wotd__slot:nth-child(4) { animation-delay: 120ms; }
.wotd__slots--ok .wotd__slot:nth-child(5) { animation-delay: 160ms; }
.wotd__slots--ok .wotd__slot:nth-child(n+6) { animation-delay: 200ms; }
@keyframes wotd-pop {
  from { transform: scale(.86); }
  60% { transform: scale(1.06); }
  to { transform: none; }
}
.wotd__slots--wrong .wotd__slot--filled {
  border-color: var(--danger);
  background: color-mix(in srgb, var(--danger) 14%, var(--surface-elevated));
}
.wotd__slots--shake {
  animation: wotd-shake 380ms var(--ease-out);
}
@keyframes wotd-shake {
  0%, 100% { transform: translateX(0); }
  20% { transform: translateX(-5px); }
  40% { transform: translateX(5px); }
  60% { transform: translateX(-3px); }
  80% { transform: translateX(2px); }
}
.wotd__slot {
  box-sizing: border-box;
  display: grid;
  place-items: center;
  flex: 1 1 0;
  min-width: 0;
  max-width: var(--slot-max, 48px);
  width: auto;
  aspect-ratio: 5 / 6;
  height: auto;
  padding: 0;
  border: 1.5px solid var(--line-strong);
  border-radius: 10px;
  background: var(--surface);
  color: var(--ink);
  font: 700 clamp(12px, calc(52cqw / var(--slot-count, 8)), var(--slot-fs-max, 22px))/1 var(--font-ui);
  letter-spacing: 0;
  text-transform: uppercase;
  cursor: pointer;
  -webkit-tap-highlight-color: transparent;
  transition: background-color 140ms ease, transform 120ms ease, border-color 140ms ease, color 140ms ease;
}
.wotd__slot--empty {
  background: transparent;
  border-style: dashed;
  border-color: var(--line-strong);
  cursor: default;
}
.wotd__slot--given {
  background: var(--accent);
  color: var(--accent-ink);
  border-style: solid;
  border-color: var(--accent-ink);
  cursor: default;
}
.wotd__slots--wrong .wotd__slot--given {
  background: var(--accent);
  color: var(--accent-ink);
  border-color: var(--accent-ink);
}
.wotd__slot--filled:not(:disabled):hover {
  transform: translateY(-1px);
  border-color: var(--ink);
  background: color-mix(in srgb, var(--accent) 24%, var(--surface-elevated));
}
.wotd__slot--filled:not(:disabled):active {
  transform: translateY(1px);
}
.wotd__slot:focus-visible {
  outline: 2px solid var(--focus);
  outline-offset: 2px;
}
.wotd__slot:disabled { cursor: default; }

.wotd__tray {
  display: flex;
  flex-wrap: nowrap;
  justify-content: center;
  align-items: center;
  gap: var(--tray-gap, 8px);
  margin: 0 0 12px;
  padding: 10px 8px;
  width: 100%;
  overflow: hidden;
  border: 1px solid var(--line);
  border-radius: var(--r-panel);
  background: var(--surface);
  container-type: inline-size;
}
.wotd__tile {
  box-sizing: border-box;
  display: grid;
  place-items: center;
  flex: 1 1 0;
  min-width: 0;
  max-width: var(--tray-max, 52px);
  width: auto;
  aspect-ratio: 5 / 6;
  height: auto;
  padding: 0;
  border: 1.5px solid var(--accent-ink);
  border-radius: 10px;
  background: var(--accent);
  color: var(--accent-ink);
  font: 700 clamp(12px, calc(48cqw / var(--tray-count, 8)), var(--tray-fs-max, 24px))/1 var(--font-ui);
  text-transform: uppercase;
  cursor: pointer;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.14);
  -webkit-tap-highlight-color: transparent;
  transition: transform 120ms var(--ease-out), background-color 140ms ease, border-color 140ms ease;
}
.wotd__tile:hover {
  background: var(--accent-strong);
  color: var(--accent-ink);
  transform: translateY(-2px);
}
.wotd__tile:active {
  transform: translateY(0);
}
.wotd__tile:focus-visible {
  outline: 2px solid var(--focus);
  outline-offset: 2px;
}

.wotd__feedback {
  margin: 0 0 10px;
  font: 600 13px/1.35 var(--font-ui);
  color: var(--danger);
  text-align: center;
}

.wotd__show-answer {
  display: block;
  margin: 4px auto 2px;
  min-height: 36px;
  padding: 0 12px;
  border: 0;
  border-radius: var(--r-pill);
  background: transparent;
  color: var(--ink-soft);
  font: 600 13px/1 var(--font-ui);
  text-decoration: underline;
  text-underline-offset: 3px;
  cursor: pointer;
}
.wotd__show-answer:hover { color: var(--ink); }
.wotd__show-answer:focus-visible {
  outline: 2px solid var(--focus);
  outline-offset: 2px;
}

.wotd__meaning {
  margin: 8px 0 0;
  padding: 0;
  text-align: center;
}
.wotd__word {
  margin: 0 0 8px;
  font: 700 clamp(28px, 6vw, 36px)/1.05 var(--font-display);
  letter-spacing: -.03em;
  text-transform: lowercase;
  color: var(--ink);
}
.wotd__meaning-pos {
  margin: 0 0 6px;
  font: 600 11px/1.2 var(--font-mono);
  letter-spacing: .08em;
  text-transform: uppercase;
  color: var(--accent-text);
}
.wotd__meaning-def {
  margin: 0 auto 8px;
  max-width: 34ch;
  font: 400 15px/1.5 var(--font-ui);
  color: var(--ink);
}
.wotd__meaning-ex {
  margin: 0 auto 16px;
  max-width: 34ch;
  font: italic 400 13.5px/1.4 var(--font-ui);
  color: var(--ink-soft);
}
.wotd__meaning-loading {
  margin: 0 0 14px;
  font: 400 13px/1.3 var(--font-ui);
  color: var(--muted);
}
.wotd__done {
  display: block;
  width: 100%;
  min-height: var(--btn-h-lg);
  margin-top: 4px;
  padding: 0 22px;
  border: 1px solid var(--accent);
  border-radius: var(--r-pill);
  background: var(--accent);
  color: var(--accent-ink);
  font: 700 14.5px/1 var(--font-ui);
  cursor: pointer;
  transition: transform 120ms ease, background-color 140ms ease, border-color 140ms ease;
}
.wotd__done:hover {
  background: var(--accent-strong);
  border-color: var(--accent-strong);
  color: var(--accent-ink);
}
.wotd__done:active {
  transform: scale(.98);
}
.wotd__done:focus-visible {
  outline: 2px solid var(--focus);
  outline-offset: 2px;
}

@media (prefers-reduced-motion: reduce) {
  .wotd__panel,
  .wotd__slots--shake,
  .wotd__slots--ok .wotd__slot { animation: none; }
  .wotd__tile,
  .wotd__slot,
  .wotd__done { transition: none; }
}
html[data-reduce-motion="on"] .wotd__panel,
html[data-reduce-motion="on"] .wotd__slots--shake,
html[data-reduce-motion="on"] .wotd__slots--ok .wotd__slot { animation: none; }
html[data-reduce-motion="on"] .wotd__tile,
html[data-reduce-motion="on"] .wotd__slot,
html[data-reduce-motion="on"] .wotd__done { transition: none; }
</style>
