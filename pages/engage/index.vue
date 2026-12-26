<script setup lang="ts">
import { ENGAGE_ID_BLUEPRINTS } from '~/content/cogsci-storyline'
const { hover, pop } = usePlayfulSfx()

const CABINETS = [
  { id: 'stack', num: '01', name: 'Stack', href: '/engage/stack', tag: 'Timing & precision', color: '#FFD43B' },
  { id: 'word-of-the-day', num: '02', name: 'Word of the Day', href: '/engage/word-of-the-day', tag: 'Active recall', color: '#F67499' },
  { id: 'afterimage', num: '03', name: 'Afterimage', href: '/engage/afterimage', tag: 'Visual perception', color: '#32DAC8' },
  { id: 'mind-reader', num: '04', name: 'Mind Reader', href: '/engage/read-my-mind', tag: 'Number logic', color: '#8FCAF0' }
]

useSeoMeta({
  title: 'Cognitive Arcade · Entertrainer',
  description: 'Step into the pastel arcade lounge to play four one-minute cognitive psychology games and inspect their learning recipes.'
})
</script>

<template>
  <GameRoomShell
    room="arcade"
    speaker="Arcade Host"
    companion-tip="Pick any glowing arcade cabinet to play a 1-minute experiment and unlock its cognitive principle."
  >
    <div class="arc">
      <section class="arc-head" aria-label="Cognitive Arcade Lounge">
        <img src="/game/sprites/arcade-cab.png" alt="Pastel arcade cabinet" class="arc-head__prop" width="90" height="106" />
        <div class="arc-head__copy">
          <span class="arc-tag">COGNITIVE ARCADE LOUNGE &middot; 4 PLAYABLE MACHINES</span>
          <h1>Brain Games &amp; Optical Labs</h1>
          <p>Step up to any cabinet below. Play for 60 seconds, then borrow the cognitive mechanic engraved on its brass plaque.</p>
        </div>
      </section>

      <section class="arc-floor" aria-label="Arcade cabinets">
        <NuxtLink
          v-for="cab in CABINETS"
          :key="cab.id"
          :to="cab.href"
          class="arc-cab"
          @mouseenter="hover()"
          @click="pop()"
        >
          <!-- Glowing CRT Marquee Header -->
          <div class="arc-cab__marquee" :style="{ background: cab.color }">
            <span class="arc-cab__num">CAB {{ cab.num }}</span>
            <span class="arc-cab__genre">{{ cab.tag }}</span>
          </div>

          <!-- Inner CRT Screen Bezel -->
          <div class="arc-cab__screen">
            <div class="arc-cab__emblem">
              <BrandMark v-if="cab.id !== 'word-of-the-day'" :id="cab.id" :size="48" />
              <span v-else class="arc-tiles" aria-hidden="true"><i>W</i><i class="is-r">O</i><i>D</i></span>
            </div>
            <h2>{{ cab.name }}</h2>
          </div>

          <!-- Copper Plaque Details -->
          <div v-if="ENGAGE_ID_BLUEPRINTS[cab.id]" class="arc-cab__plaque">
            <p><small>Brain Science</small>{{ ENGAGE_ID_BLUEPRINTS[cab.id]!.cogPrinciple }}</p>
            <p><small>Design Pattern</small>{{ ENGAGE_ID_BLUEPRINTS[cab.id]!.storylineTip }}</p>
          </div>

          <span class="arc-cab__coin">Insert Coin &middot; Play {{ cab.name }} &rarr;</span>
        </NuxtLink>
      </section>
    </div>
  </GameRoomShell>
</template>

<style scoped>
.arc {
  max-width: 1000px;
  margin: 0 auto;
  display: grid;
  gap: 26px;
}

.arc-head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 18px;
  padding: 16px 22px;
  border-radius: 20px;
  background: rgba(255, 249, 238, 0.94);
  border: 3px solid #18141E;
  box-shadow: 0 7px 0 #18141E;
}
.arc-head__prop { width: 78px; height: auto; object-fit: contain; flex-shrink: 0; }
.arc-head__copy { display: grid; gap: 4px; max-width: 56ch; }
.arc-tag {
  font-family: var(--font-sc-mono);
  font-size: 10.5px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #B42D52;
}
.arc-head__copy h1 {
  margin: 0;
  font-family: 'Anton', sans-serif;
  font-weight: 400;
  font-size: clamp(32px, 4.8vw, 48px);
  line-height: 1;
  color: #18141E;
}
.arc-head__copy p { margin: 4px 0 0; font-size: 15px; line-height: 1.5; color: #362C33; }

.arc-floor {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 18px;
}

.arc-cab {
  display: flex;
  flex-direction: column;
  border-radius: 22px;
  overflow: hidden;
  background: #231C35;
  color: #FFF9EE;
  border: 3.5px solid #18141E;
  box-shadow: 0 9px 0 #18141E, 0 18px 34px rgba(0, 0, 0, 0.34);
  text-decoration: none;
  transition: transform 0.22s cubic-bezier(0.34, 1.56, 0.64, 1);
}
.arc-cab:hover { transform: translateY(-5px) scale(1.01); }

.arc-cab__marquee {
  padding: 9px 16px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  color: #18141E;
  border-bottom: 3px solid #18141E;
  font-family: var(--font-sc-mono);
  font-size: 10.5px;
  font-weight: 800;
  text-transform: uppercase;
}

.arc-cab__screen {
  margin: 14px 14px 0;
  padding: 16px;
  border-radius: 14px;
  background: #141020;
  border: 2.5px solid #3C3258;
  display: flex;
  align-items: center;
  gap: 14px;
}
.arc-cab__emblem {
  width: 58px;
  height: 58px;
  border-radius: 12px;
  background: #FFF9EE;
  display: grid;
  place-items: center;
  flex-shrink: 0;
}
.arc-cab__screen h2 {
  margin: 0;
  font-family: 'Anton', sans-serif;
  font-weight: 400;
  font-size: clamp(24px, 3vw, 30px);
  letter-spacing: 0.01em;
  color: #FFFFFF;
}

.arc-cab__plaque {
  padding: 14px 16px;
  display: grid;
  gap: 10px;
}
.arc-cab__plaque p {
  margin: 0;
  display: grid;
  gap: 2px;
  font-size: 13px;
  line-height: 1.48;
  color: #DED5EB;
}
.arc-cab__plaque small {
  font-family: var(--font-sc-mono);
  font-size: 9.5px;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #FFD43B;
}

.arc-cab__coin {
  margin: auto 14px 14px;
  padding: 9px 14px;
  border-radius: 12px;
  background: #FFD43B;
  color: #18141E;
  border: 2px solid #18141E;
  font-family: 'Nunito', sans-serif;
  font-weight: 800;
  font-size: 13px;
  text-align: center;
}

.arc-tiles { display: flex; gap: 3px; }
.arc-tiles i {
  font-style: normal;
  width: 15px;
  height: 20px;
  border-radius: 4px;
  background: #FFDDE6;
  border: 1.5px solid #18141E;
  display: grid;
  place-items: center;
  font-family: 'Anton', sans-serif;
  font-size: 10px;
  color: #18141E;
}
.arc-tiles i.is-r { background: #FFD43B; }

@media (max-width: 760px) {
  .arc-floor { grid-template-columns: 1fr; }
}
</style>
