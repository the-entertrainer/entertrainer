<script setup lang="ts">
const CARDS = [
  { id: 'stack', name: 'Stack', href: '/engage/stack', meta: 'Tap and stack blocks', line: 'Tap to drop each block. Only the part that lands on the tower stays. Stack as high as you can.' },
  { id: 'afterimage', name: 'Afterimage', href: '/engage/afterimage', meta: 'An eye trick with colour', line: 'Stare at the red dot for one minute. Then you will see colours that are not really there.' },
  { id: 'mind-reader', name: 'Mind Reader', href: '/engage/read-my-mind', meta: 'A number trick', line: 'Think of a number from 10 to 99. We will show you the picture you are looking at.' }
]
useSeoMeta({
  title: 'Engage · Entertrainer',
  description: 'Pick a game to play. Stack blocks, find today’s word, try an eye trick, or let us read your mind.',
  ogTitle: 'Engage · Entertrainer',
  ogDescription: 'Pick a game to play. Stack blocks, find today’s word, try an eye trick, or let us read your mind.'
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
      <div class="eng__head">
        <p class="eng__kicker">Engage</p>
        <h1 class="eng__title br-display">Pick a game to play</h1>
        <p class="eng__intro">Each game takes about a minute. Tap a game, and it will tell you what to do, one step at a time.</p>
      </div>

      <div class="eng__grid">
        <NuxtLink v-for="game in CARDS" :key="game.id" :to="game.href" class="eng__card">
          <div class="eng__visual" aria-hidden="true">
            <BrandMark :id="game.id" :size="96" />
          </div>
          <div class="eng__body">
            <span class="eng__tag">{{ game.meta }}</span>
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
            <span class="eng__tag">{{ hydrated && solvedToday ? 'You solved today’s word' : 'A new word every day' }}</span>
            <h2 class="eng__name">Word of the Day</h2>
            <p class="eng__line">Put the letters in the right order to make today’s word. Use the clue to help you.</p>
            <span class="eng__cta">{{ hydrated && solvedToday ? 'See today’s word' : 'Play today’s word' }}</span>
          </div>
        </NuxtLink>
      </div>

      <BrandEngage title="Engage · Entertrainer" prompt="Which game did you play? Tell us your score, or tell us what you saw." />
    </div>
  </div>
</template>

<style scoped>
.eng { background: var(--paper); color: var(--ink); padding: 20px var(--shell-gutter) 92px; max-width: var(--shell-max); margin: 0 auto; }
.eng__wrap { max-width: 1180px; margin: 0 auto; display: grid; gap: 18px; }
.eng__head { display: grid; gap: 8px; }
.eng__kicker { margin: 0; font: 700 15px/1.3 var(--font-ui); color: var(--muted); }
.eng__intro { margin: 0; color: var(--ink); font: 400 17px/1.5 var(--font-ui); max-width: 52ch; }
.eng__title { font-size: clamp(32px, 5vw, 48px); margin: 0; line-height: 1.05; letter-spacing: -0.01em; }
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
.eng__tag { color: #FFD43B; font: 700 14px/1.35 var(--font-ui); }
.eng__name { margin: 0; font: 700 27px/1.15 var(--font-display); letter-spacing: -0.01em; color: #FFFFFF; }
.eng__line { margin: 0 0 8px; font: 400 16px/1.5 var(--font-ui); color: rgba(255, 255, 255, 0.92); }
.eng__cta {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  padding: 0 18px;
  border-radius: 999px;
  background: #FFD43B;
  color: #161618;
  font: 700 15px/1 var(--font-ui);
}
</style>
