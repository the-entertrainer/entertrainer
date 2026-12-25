<script setup lang="ts">
import { ENGAGE_ID_BLUEPRINTS } from '~/content/cogsci-storyline'

const CARDS = [
  { id: 'stack', num: '01', name: 'Stack', href: '/engage/stack', meta: 'Timing & precision', line: 'Tap to drop each block. Only the part that lands on the tower stays. Stack as high as you can.' },
  { id: 'afterimage', num: '02', name: 'Afterimage', href: '/engage/afterimage', meta: 'Visual perception', line: 'Stare at the red dot for one minute. Then you will see colours that are not really there.' },
  { id: 'mind-reader', num: '03', name: 'Mind Reader', href: '/engage/read-my-mind', meta: 'Number logic', line: 'Think of a number from 10 to 99. We will show you the picture you are looking at.' }
]

useSeoMeta({
  title: 'Engage · Entertrainer',
  description: 'Pick a one-minute game to play and learn the cognitive science and Storyline 360 mechanic behind each one.',
  ogTitle: 'Engage · Entertrainer',
  ogDescription: 'Pick a one-minute game to play and learn the cognitive science and Storyline 360 mechanic behind each one.'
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
    <section class="eng-hero" aria-label="Engage cognitive labs">
      <BrandAuroraField tone="cobalt" />
      <div class="eng-hero__scrim" aria-hidden="true" />
      <div class="eng-hero__inner">
        <span class="eng-hero__kicker br-meta">03 · Engage · 4 Cognitive Labs</span>
        <h1 class="eng-hero__title br-display">Play the mechanic.<br /><em>Steal the insight.</em></h1>
        <p class="eng-hero__sub">Each interactive takes about a minute right in your browser. Feel the cognitive effect first, then adapt the blueprint for your next Articulate Storyline 360 course.</p>
      </div>
    </section>

    <section class="eng-list-sec">
      <div class="eng-list">
        <NuxtLink v-for="game in CARDS" :key="game.id" :to="game.href" class="eng-row">
          <div class="eng-row__num br-meta">{{ game.num }}</div>
          <div class="eng-row__art" aria-hidden="true">
            <BrandMark :id="game.id" :size="76" />
          </div>
          <div class="eng-row__body">
            <span class="eng-row__tag br-meta">{{ game.meta }}</span>
            <h2 class="eng-row__name br-display">{{ game.name }}</h2>
            <p class="eng-row__line">{{ game.line }}</p>
            <div v-if="ENGAGE_ID_BLUEPRINTS[game.id]" class="eng-bp">
              <div><span class="br-meta eng-bp__k">Science</span><p>{{ ENGAGE_ID_BLUEPRINTS[game.id]!.cogPrinciple }}</p></div>
              <div><span class="br-meta eng-bp__k eng-bp__k--cobalt">Storyline 360</span><p>{{ ENGAGE_ID_BLUEPRINTS[game.id]!.storylineTip }}</p></div>
            </div>
          </div>
          <span class="eng-row__go br-meta">
            <span>Play</span>
            <EdSignalIcon name="arrow" />
          </span>
        </NuxtLink>

        <NuxtLink to="/engage/word-of-the-day" class="eng-row">
          <div class="eng-row__num br-meta">04</div>
          <div class="eng-row__art" aria-hidden="true">
            <div class="eng-tiles">
              <span class="eng-tile eng-tile--y">W</span>
              <span class="eng-tile">O</span>
              <span class="eng-tile eng-tile--y">D</span>
            </div>
          </div>
          <div class="eng-row__body">
            <span class="eng-row__tag br-meta">{{ hydrated && solvedToday ? 'Solved today' : 'Daily recall' }}</span>
            <h2 class="eng-row__name br-display">Word of the Day</h2>
            <p class="eng-row__line">Put the letters in the right order to make today's word. Use the clue to help you.</p>
            <div class="eng-bp">
              <div><span class="br-meta eng-bp__k">Science</span><p>{{ ENGAGE_ID_BLUEPRINTS['word-of-the-day']!.cogPrinciple }}</p></div>
              <div><span class="br-meta eng-bp__k eng-bp__k--cobalt">Storyline 360</span><p>{{ ENGAGE_ID_BLUEPRINTS['word-of-the-day']!.storylineTip }}</p></div>
            </div>
          </div>
          <span class="eng-row__go br-meta">
            <span>{{ hydrated && solvedToday ? 'View' : 'Play' }}</span>
            <EdSignalIcon name="arrow" />
          </span>
        </NuxtLink>
      </div>

      <div class="eng-feedback">
        <BrandEngage title="Engage · Entertrainer" prompt="Which game did you play? Tell us your score, or tell us what you saw." />
      </div>
    </section>
  </div>
</template>

<style scoped>
.eng {
  min-height: 100dvh;
  background: var(--paper);
  color: var(--ink);
}

.eng-hero {
  position: relative;
  overflow: hidden;
  min-height: clamp(320px, 46svh, 460px);
  display: grid;
  align-items: end;
  background: #060812;
  color: #f5f2ea;
  padding: calc(96px + var(--safe-top, 0px)) clamp(18px, 4vw, 48px) clamp(38px, 5vw, 60px);
}
.eng-hero__scrim {
  position: absolute;
  inset: 0;
  z-index: 1;
  background: linear-gradient(180deg, rgba(6, 8, 18, 0.35) 0%, rgba(6, 8, 18, 0.85) 100%);
  pointer-events: none;
}
.eng-hero__inner {
  position: relative;
  z-index: 2;
  max-width: 1200px;
  width: 100%;
  margin: 0 auto;
  display: grid;
  gap: 12px;
}
.eng-hero__kicker { color: #78a6ff; font-size: 11px; }
.eng-hero__title { margin: 0; font-size: clamp(36px, 6.2vw, 72px); line-height: 0.94; color: #ffffff; }
.eng-hero__title em { font-style: italic; color: #ffd43b; }
.eng-hero__sub { margin: 0; font: 400 clamp(15px, 1.7vw, 18px)/1.5 var(--font-ui); color: rgba(245, 242, 234, 0.82); max-width: 56ch; }

.eng-list-sec {
  max-width: 1200px;
  margin: 0 auto;
  padding: clamp(24px, 4vw, 48px) clamp(16px, 4vw, 48px) clamp(64px, 8vw, 100px);
  display: grid;
  gap: 36px;
}

.eng-list { display: grid; }
.eng-row {
  display: grid;
  grid-template-columns: 44px 160px minmax(0, 1fr) auto;
  gap: 24px;
  align-items: center;
  padding: clamp(24px, 3.5vw, 34px) 10px;
  border-bottom: 1px solid var(--line-strong);
  color: var(--ink);
  text-decoration: none;
  transition: background-color 0.2s ease, padding-inline 0.22s var(--br-ease);
}
.eng-row:hover {
  background: color-mix(in srgb, var(--accent) 12%, transparent);
  padding-inline: 18px;
}
.eng-row__num { color: var(--accent-text); font-size: 11px; }
.eng-row__art { display: grid; place-items: center; }

.eng-tiles { display: flex; gap: 6px; }
.eng-tile {
  width: 40px;
  height: 46px;
  border-radius: 8px;
  border: 1.5px solid var(--ink);
  background: var(--paper);
  color: var(--ink);
  display: grid;
  place-items: center;
  font: 800 20px/1 var(--font-ui);
}
.eng-tile--y { background: var(--accent); color: #111114; border-color: #111114; }

.eng-row__body { display: grid; gap: 8px; min-width: 0; }
.eng-row__tag { color: var(--cobalt); font-size: 10.5px; }
.eng-row__name { margin: 0; font-size: clamp(28px, 4vw, 42px); line-height: 0.98; }
.eng-row__line { margin: 0; font: 400 15px/1.5 var(--font-ui); color: var(--ink-soft); max-width: 58ch; }

.eng-bp {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px 20px;
  padding-top: 10px;
  border-top: 1px solid var(--line);
  margin-top: 4px;
}
.eng-bp__k { display: block; color: var(--accent-text); font-size: 9.5px; margin-bottom: 3px; }
.eng-bp__k--cobalt { color: var(--cobalt); }
.eng-bp p { margin: 0; font: 400 13px/1.45 var(--font-ui); color: var(--ink-soft); }

.eng-row__go {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 44px;
  padding: 0 18px;
  border-radius: 999px;
  background: var(--accent);
  color: #111114;
  font-weight: 700;
  font-size: 11px;
}
.eng-row__go :deep(.ps-icon) { width: 14px; height: 14px; }

@media (max-width: 820px) {
  .eng-row { grid-template-columns: 1fr; gap: 14px; padding: 24px 0; }
  .eng-row:hover { padding-inline: 0; }
  .eng-row__num { display: none; }
  .eng-row__art { justify-items: start; }
  .eng-bp { grid-template-columns: 1fr; }
  .eng-row__go { justify-self: start; }
}
</style>
