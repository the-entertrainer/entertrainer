<script setup lang="ts">
const CARDS = [
  { id: 'steps', name: 'Stack', href: '/engage/stack', meta: '3D Arcade', line: 'Tap to drop. Only the overlap stays.' },
  { id: 'afterimage', name: 'Afterimage', href: '/engage/afterimage', meta: 'Optical Illusion', line: 'Stare at the dot. See colours that are not there.' },
  { id: 'mind-reader', name: 'Mind Reader', href: '/engage/read-my-mind', meta: 'Parlour Trick', line: 'Think of a number. We will know your mark.' }
]
useSeoMeta({
  title: 'Engage · Entertrainer',
  description: 'Play Stack, Word of the Day, Afterimage and Mind Reader.',
  ogTitle: 'Engage · Entertrainer',
  ogDescription: 'Play Stack, Word of the Day, Afterimage and Mind Reader.'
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
      <h1 class="eng__title br-display">Engage</h1>

      <div class="eng__grid">
        <NuxtLink v-for="game in CARDS" :key="game.id" :to="game.href" class="eng__card">
          <div class="eng__visual" aria-hidden="true">
            <BrandMark :id="game.id" :size="96" />
          </div>
          <div class="eng__body">
            <span class="br-meta eng__tag">{{ game.meta }}</span>
            <h2 class="eng__name">{{ game.name }}</h2>
            <p class="eng__line">{{ game.line }}</p>
            <span class="eng__cta">Play {{ game.name }}</span>
          </div>
        </NuxtLink>

        <NuxtLink to="/engage/word-of-the-day" class="eng__card">
          <div class="eng__visual eng__visual--wotd" aria-hidden="true">
            <div class="eng__tiles">
              <span class="eng__tile eng__tile--y">W</span>
              <span class="eng__tile">O</span>
              <span class="eng__tile eng__tile--y">D</span>
            </div>
          </div>
          <div class="eng__body">
            <span class="br-meta eng__tag">{{ hydrated && solvedToday ? 'Solved Today' : 'Daily Puzzle' }}</span>
            <h2 class="eng__name">Word of the Day</h2>
            <p class="eng__line">Unscramble today’s word from one clue.</p>
            <span class="eng__cta">{{ hydrated && solvedToday ? 'View Word' : 'Play Today’s Word' }}</span>
          </div>
        </NuxtLink>
      </div>

      <BrandEngage title="Engage · Entertrainer" prompt="Which one got you? Say your score, your streak, or the colour you saw." />
    </div>
  </div>
</template>

<style scoped>
.eng { background: var(--paper); color: var(--ink); padding: 20px var(--shell-gutter) 92px; max-width: var(--shell-max); margin: 0 auto; }
.eng__wrap { max-width: 1180px; margin: 0 auto; display: grid; gap: 18px; }
.eng__intro { margin: 0; color: var(--muted); font-size: 17px; }
.eng__title { font-size: clamp(32px, 5vw, 52px); margin: 0; line-height: 0.96; }
.eng__grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }
@media (max-width: 1020px) { .eng__grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 700px) { .eng__grid { grid-template-columns: 1fr; } }
@media (prefers-reduced-motion: reduce) { .eng__card { transition: none; } .eng__card:hover { transform: none; } }

.eng__card {
  display: grid;
  align-content: start;
  gap: 14px;
  padding: 16px;
  border-radius: 16px;
  background: var(--br-ink);
  color: var(--br-paper);
  text-decoration: none;
  text-align: left;
  border: 1px solid var(--line-strong);
  cursor: pointer;
  transition: transform 0.2s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.2s ease;
}
.eng__card:hover { transform: translateY(-2px); border-color: #FFD43B; }
.eng__card:focus-visible { outline: 3px solid #FFD43B; outline-offset: 3px; border-color: #FFD43B; }
.eng__card:active { transform: translateY(0); }

.eng__visual {
  aspect-ratio: 16 / 9;
  border-radius: 10px;
  background: var(--br-paper);
  display: grid;
  place-items: center;
  padding: 10px;
}
.eng__svg { width: 100%; height: auto; display: block; }
.eng__visual--after { padding: 0; overflow: hidden; background: #F7F1E4; }
.eng__visual--after .eng__svg { height: 100%; }
.eng__tiles { display: flex; gap: 10px; }
.eng__tile {
  width: 50px;
  height: 54px;
  border-radius: 10px;
  border: 2px solid #161618;
  background: #FFFFFF;
  color: #161618;
  display: grid;
  place-items: center;
  font: 800 24px/1 var(--font-ui);
}
.eng__tile--y { background: #FFD43B; }

.eng__body { display: grid; gap: 6px; justify-items: start; }
.eng__tag { color: #FFD43B; }
.eng__name { margin: 0; font: 800 24px/1.1 var(--font-ui); letter-spacing: -0.03em; color: #FFFFFF; }
.eng__line { margin: 0 0 8px; font: 400 14px/1.45 var(--font-ui); color: rgba(255, 255, 255, 0.78); }
.eng__cta {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  padding: 0 14px;
  border-radius: 999px;
  background: #FFD43B;
  color: #161618;
  font: 700 13px/1 var(--font-ui);
}
</style>
