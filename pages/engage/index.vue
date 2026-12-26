<script setup lang="ts">
import { ENGAGE_ID_BLUEPRINTS } from '~/content/cogsci-storyline'

const CARDS = [
  { id: 'stack', name: 'Stack', href: '/engage/stack', meta: 'Timing & precision', line: 'Tap to drop each block. Only the part that lands on the tower stays. Stack as high as you can.' },
  { id: 'afterimage', name: 'Afterimage', href: '/engage/afterimage', meta: 'Visual perception', line: 'Stare at the red dot for one minute. Then you will see colours that are not really there.' },
  { id: 'mind-reader', name: 'Mind Reader', href: '/engage/read-my-mind', meta: 'Number logic', line: 'Think of a number from 10 to 99. We will show you the picture you are looking at.' }
]

useSeoMeta({
  title: 'Engage · Entertrainer',
  description: 'Pick a one-minute game to play and learn the cognitive science and interactive design mechanic behind each one.',
  ogTitle: 'Engage · Entertrainer',
  ogDescription: 'Pick a one-minute game to play and learn the cognitive science and interactive design mechanic behind each one.'
})

const { solvedToday, refresh } = useDailyWord()
const hydrated = ref(false)
onMounted(() => {
  refresh()
  hydrated.value = true
})
</script>

<template>
  <div class="eng">
    <div class="eng__wrap">
      <header class="eng__head">
        <p class="eng__kicker br-meta">Engage · 4 cognitive labs</p>
        <h1 class="eng__title br-display">Play the mechanic, steal the insight</h1>
        <p class="eng__intro">Each one takes about a minute in your browser. Play first, then adapt the underlying cognitive trick for your next course.</p>
      </header>

      <div class="eng__list">
        <NuxtLink v-for="game in CARDS" :key="game.id" :to="game.href" class="eng__row">
          <div class="eng__visual" aria-hidden="true">
            <BrandMark :id="game.id" :size="80" />
          </div>
          <div class="eng__body">
            <span class="eng__tag br-meta">{{ game.meta }}</span>
            <h2 class="eng__name br-display">{{ game.name }}</h2>
            <p class="eng__line">{{ game.line }}</p>
            <div v-if="ENGAGE_ID_BLUEPRINTS[game.id]" class="eng__id-note">
              <p><strong>Science:</strong> {{ ENGAGE_ID_BLUEPRINTS[game.id]!.cogPrinciple }}</p>
              <p><strong>Course design:</strong> {{ ENGAGE_ID_BLUEPRINTS[game.id]!.storylineTip }}</p>
            </div>
            <span class="eng__cta">
              <span>Play {{ game.name }}</span>
              <EdSignalIcon name="arrow" />
            </span>
          </div>
        </NuxtLink>

        <NuxtLink to="/engage/word-of-the-day" class="eng__row">
          <div class="eng__visual eng__visual--wotd" aria-hidden="true">
            <div class="eng__tiles">
              <span class="eng__tile eng__tile--y">W</span>
              <span class="eng__tile">O</span>
              <span class="eng__tile eng__tile--y">D</span>
            </div>
          </div>
          <div class="eng__body">
            <span class="eng__tag br-meta">{{ hydrated && solvedToday ? 'Solved today' : 'Daily recall' }}</span>
            <h2 class="eng__name br-display">Word of the Day</h2>
            <p class="eng__line">Put the letters in the right order to make today’s word. Use the clue to help you.</p>
            <div class="eng__id-note">
              <p><strong>Science:</strong> {{ ENGAGE_ID_BLUEPRINTS['word-of-the-day']!.cogPrinciple }}</p>
              <p><strong>Course design:</strong> {{ ENGAGE_ID_BLUEPRINTS['word-of-the-day']!.storylineTip }}</p>
            </div>
            <span class="eng__cta">
              <span>{{ hydrated && solvedToday ? 'See today’s word' : 'Play today’s word' }}</span>
              <EdSignalIcon name="arrow" />
            </span>
          </div>
        </NuxtLink>
      </div>

      <BrandEngage title="Engage · Entertrainer" prompt="Which game did you play? Tell us your score, or tell us what you saw." />
    </div>
  </div>
</template>

<style scoped>
.eng {
  min-height: calc(100dvh - 58px);
  background: var(--paper);
  color: var(--ink);
  padding: clamp(20px, 3vw, 36px) var(--shell-gutter) 84px;
}

.eng__wrap { max-width: 960px; margin: 0 auto; display: grid; gap: 28px; }

.eng__head {
  display: grid;
  gap: 10px;
  padding-bottom: 20px;
  border-bottom: 2px solid var(--ink);
}
.eng__kicker { margin: 0; color: var(--accent-text); }
.eng__title { font-size: clamp(34px, 6vw, 56px); margin: 0; line-height: 0.98; color: var(--ink); text-wrap: balance; }
.eng__intro { margin: 0; color: var(--ink-soft); font: 400 16px/1.52 var(--font-ui); max-width: 56ch; }

.eng__list { display: grid; }

.eng__row {
  display: grid;
  grid-template-columns: 200px 1fr;
  gap: 20px;
  align-items: start;
  padding: 22px 6px;
  border-bottom: 1px solid var(--line-strong);
  color: var(--ink);
  text-decoration: none;
  cursor: pointer;
  transition: background-color 0.18s ease, padding-inline 0.22s var(--br-ease);
}

.eng__row:hover {
  background: color-mix(in srgb, var(--accent) 12%, transparent);
  padding-inline: 12px;
}
.eng__row:focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; border-radius: 8px; }

.eng__visual {
  aspect-ratio: 16 / 10;
  border-radius: 12px;
  background: var(--surface);
  border: 1px solid var(--line);
  display: grid;
  place-items: center;
  padding: 10px;
}

.eng__tiles { display: flex; gap: 8px; }
.eng__tile {
  width: 44px;
  height: 48px;
  border-radius: 8px;
  border: 1.5px solid var(--ink);
  background: var(--paper);
  color: var(--ink);
  display: grid;
  place-items: center;
  font: 800 22px/1 var(--font-ui);
}
.eng__tile--y { background: var(--accent); color: var(--accent-ink); border-color: var(--accent-ink); }

.eng__body { display: grid; gap: 7px; justify-items: start; }
.eng__tag { color: var(--accent-text); font-size: 10.5px; }
.eng__name { margin: 0; font-size: clamp(24px, 4vw, 32px); line-height: 1.04; color: var(--ink); }
.eng__line { margin: 0; font: 400 15px/1.5 var(--font-ui); color: var(--ink-soft); max-width: 56ch; }

.eng__id-note {
  border-left: 3px solid var(--cobalt);
  background: color-mix(in srgb, var(--cobalt-soft) 55%, var(--surface));
  border-radius: 0 10px 10px 0;
  padding: 9px 12px;
  display: grid;
  gap: 3px;
  margin: 4px 0;
  max-width: 58ch;
}
.eng__id-note p { margin: 0; font: 400 13px/1.45 var(--font-ui); color: var(--ink-soft); }
.eng__id-note strong { color: var(--ink); }

.eng__cta {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  min-height: 44px;
  padding: 0 18px;
  border-radius: var(--r-pill);
  background: var(--accent);
  color: var(--accent-ink);
  font: 700 13.5px/1 var(--font-ui);
  margin-top: 2px;
}
.eng__cta :deep(.ps-icon) { width: 15px; height: 15px; }

@media (max-width: 640px) {
  .eng__row {
    grid-template-columns: 1fr;
    gap: 14px;
    padding: 18px 0;
  }
  .eng__row:hover { padding-inline: 0; }
}

@media (prefers-reduced-motion: reduce) {
  .eng__row { transition: none; }
}
html[data-reduce-motion="on"] .eng__row { transition: none; }
</style>
