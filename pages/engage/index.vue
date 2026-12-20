<script setup lang="ts">
useSeoMeta({
  title: 'Engage · Entertrainer',
  description: 'Play Stack, Word of the Day and Afterimage.',
  ogTitle: 'Engage · Entertrainer',
  ogDescription: 'Play Stack, Word of the Day and Afterimage.'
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
        <!-- 01 · Stack -->
        <NuxtLink to="/engage/stack" class="eng__card">
          <div class="eng__visual" aria-hidden="true">
            <svg viewBox="0 0 320 150" class="eng__svg">
              <rect x="64" y="108" width="192" height="22" rx="5" fill="#161618" />
              <rect x="78" y="82" width="164" height="22" rx="5" fill="#2A2823" />
              <rect x="94" y="56" width="132" height="22" rx="5" fill="#FFD43B" />
              <rect x="118" y="30" width="106" height="22" rx="5" fill="#E8542A" />
            </svg>
          </div>
          <div class="eng__body">
            <span class="br-meta eng__tag">3D Arcade</span>
            <h2 class="eng__name">Stack</h2>
            <p class="eng__line">Tap to drop. Only the overlap stays.</p>
            <span class="eng__cta">Play Stack</span>
          </div>
        </NuxtLink>

        <!-- 02 · Word of the Day -->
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

        <!-- 03 · Afterimage -->
        <NuxtLink to="/engage/afterimage" class="eng__card">
          <div class="eng__visual eng__visual--after" aria-hidden="true">
            <svg viewBox="0 0 320 150" class="eng__svg">
              <rect width="320" height="150" fill="#F7F1E4" />
              <rect width="320" height="86" fill="#2F5BD8" />
              <circle cx="272" cy="34" r="17" fill="#FFD43B" />
              <g fill="#12110F">
                <circle cx="72" cy="74" r="34" />
                <circle cx="160" cy="62" r="42" />
                <circle cx="248" cy="74" r="34" />
                <rect x="68" y="96" width="8" height="30" />
                <rect x="156" y="96" width="8" height="30" />
                <rect x="244" y="96" width="8" height="30" />
              </g>
              <g stroke="#F7F1E4" stroke-width="1.6" opacity="0.5">
                <path d="M48 58 L84 92 M62 50 L98 86 M128 42 L172 88 M146 36 L190 82 M224 58 L260 92 M238 50 L274 86" />
              </g>
              <rect y="122" width="320" height="4" fill="#12110F" />
              <circle cx="160" cy="75" r="6" fill="#E8112D" stroke="#F7F1E4" stroke-width="2" />
            </svg>
          </div>
          <div class="eng__body">
            <span class="br-meta eng__tag">Optical Illusion</span>
            <h2 class="eng__name">Afterimage</h2>
            <p class="eng__line">Stare at the dot. See colours that are not there.</p>
            <span class="eng__cta">Play Afterimage</span>
          </div>
        </NuxtLink>
      </div>
    </div>
  </div>
</template>

<style scoped>
.eng { background: var(--paper); color: var(--ink); padding: 20px var(--shell-gutter) 92px; max-width: var(--shell-max); margin: 0 auto; }
.eng__wrap { max-width: 1180px; margin: 0 auto; display: grid; gap: 18px; }
.eng__title { font-size: clamp(32px, 5vw, 52px); margin: 0; line-height: 0.96; }
.eng__grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 16px; }
@media (max-width: 1020px) { .eng__grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 700px) { .eng__grid { grid-template-columns: 1fr; } }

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
  min-height: 36px;
  padding: 0 14px;
  border-radius: 999px;
  background: #FFD43B;
  color: #161618;
  font: 700 13px/1 var(--font-ui);
}
</style>
