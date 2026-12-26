<script setup lang="ts">
const { pop, hover, boop } = usePlayfulSfx()
const { say } = useGameWorld()
const revealTypo = ref(false)

useSeoMeta({
  title: 'Moon Study · About Entertrainer (Naveen Jose)',
  description: 'Meet Naveen Jose inside the Entertrainer Study: instructional designer and cognitive learning engineer crafting interactive stories, labs, and Rise 360 tools.'
})

const TOOLS = [
  'Articulate Rise 360',
  'Cognitive Psychology',
  'Visual Code Blocks',
  'Bilingual Storytelling',
  'AI Workflows',
  'UX & Accessibility'
]

function toggleTypoNote() {
  pop()
  revealTypo.value = !revealTypo.value
  if (revealTypo.value) {
    say('Naveen Jose', 'Entertrainer is not a typo. Curiosity first.')
  }
}
</script>

<template>
  <GameRoomShell
    room="loft"
    speaker="Naveen Jose"
    companion-tip="Good training should feel like exploring a world, never clicking Next until a bar hits 100%."
  >
    <div class="stu">
      <section class="stu-wrap" aria-label="Designer Moon Window Study">
        <div class="stu-top">
          <div class="stu-portrait" @click="boop()">
            <img
              src="/game/sprites/moon-frame.png"
              alt="Ornate moon window frame"
              class="stu-portrait__frame"
              width="140"
              height="180"
            />
            <img
              src="/game/char/snake-wave.png"
              alt="Entertrainer coiled snake waving"
              class="stu-portrait__snake"
              width="140"
              height="140"
            />
          </div>

          <div class="stu-bio">
            <span class="stu-tag">MOON WINDOW STUDY &middot; STUDIO LOG</span>
            <h1>Entertrainer</h1>
            <button type="button" class="stu-name-btn" @mouseenter="hover()" @click="toggleTypoNote">
              <span>Naveen Jose</span>
              <small>i</small>
            </button>
            <p v-if="revealTypo" class="stu-typo">Entertrainer is not a typo.</p>
            <p class="stu-role">Instructional Designer &amp; Learning Engineer</p>
          </div>
        </div>

        <article class="stu-journal">
          <p>
            Good training should never feel like clicking Next until a progress bar reaches 100%. I combine cognitive psychology, visual storytelling, and practical front-end engineering so learners notice, think, and remember.
          </p>
          <p>
            Everything inside these rooms is built to be touched and adapted: five bilingual <em>Mind Glitch</em> psychology shorts in English and Hindi, four one-minute playable brain experiments, portable AI skill grimoires, and a free Canva-like visual code block builder for Articulate Rise 360.
          </p>
          <p>
            I work with instructional designers, L&amp;D teams, and educators who care deeply about attention, timing, and learner delight. Reach me on
            <a href="https://linkedin.com/in/entertrainer" target="_blank" rel="noopener noreferrer" @mouseenter="hover()">LinkedIn</a>
            or write directly to
            <a href="mailto:mail@entertrainer.in" @mouseenter="hover()">mail@entertrainer.in</a>.
          </p>

          <div class="stu-stamps">
            <span v-for="t in TOOLS" :key="t">{{ t }}</span>
          </div>

          <p class="stu-signoff">~ Curiosity first ~</p>
        </article>
      </section>
    </div>
  </GameRoomShell>
</template>

<style scoped>
.stu {
  max-width: 760px;
  margin: 0 auto;
}
.stu-wrap {
  display: grid;
  gap: 24px;
}

.stu-top {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 20px 32px;
  padding: 20px 24px;
  border-radius: 22px;
  background: rgba(255, 249, 238, 0.95);
  border: 3px solid #18141E;
  box-shadow: 0 8px 0 #18141E;
}

.stu-portrait {
  position: relative;
  width: 114px;
  height: 126px;
  display: grid;
  place-items: center;
  cursor: pointer;
  flex-shrink: 0;
}
.stu-portrait__frame {
  width: 100%;
  height: 100%;
  object-fit: contain;
  display: block;
}
.stu-portrait__snake {
  position: absolute;
  width: 64px;
  height: auto;
  bottom: 0;
  right: -10px;
  filter: drop-shadow(0 4px 8px rgba(24, 20, 30, 0.25));
  transition: transform 0.25s cubic-bezier(0.34, 1.56, 0.64, 1);
}
.stu-portrait:hover .stu-portrait__snake { transform: scale(1.1) rotate(-4deg); }

.stu-bio { display: grid; gap: 4px; }
.stu-tag {
  font-family: var(--font-sc-mono);
  font-size: 10.5px;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: #B42D52;
}
.stu-bio h1 {
  margin: 0;
  font-family: 'Anton', sans-serif;
  font-weight: 400;
  font-size: clamp(38px, 5vw, 54px);
  line-height: 0.98;
  color: #18141E;
}
.stu-name-btn {
  border: 0;
  padding: 0;
  background: transparent;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font-family: 'Nunito', sans-serif;
  font-weight: 800;
  font-size: 22px;
  color: #6B565E;
  cursor: pointer;
  justify-self: start;
}
.stu-name-btn small {
  width: 20px;
  height: 20px;
  border-radius: 50%;
  background: #18141E;
  color: #FFD43B;
  font-family: var(--font-sc-mono);
  font-size: 11px;
  display: grid;
  place-items: center;
}
.stu-typo { margin: 2px 0; font-weight: 800; font-size: 14px; color: #B42D52; }
.stu-role { margin: 6px 0 0; font-size: 17px; font-weight: 700; color: #18141E; }

.stu-journal {
  display: grid;
  gap: 20px;
  padding: clamp(22px, 4vw, 34px);
  border-radius: 22px;
  background: #FFF9EE;
  color: #18141E;
  border: 3px solid #18141E;
  box-shadow: 0 9px 0 #18141E;
}
.stu-journal p {
  margin: 0;
  font-size: clamp(16px, 1.8vw, 18.5px);
  line-height: 1.65;
  color: #362C33;
}
.stu-journal a {
  color: #18141E;
  font-weight: 800;
  text-decoration: underline;
  text-decoration-color: #F67499;
  text-decoration-thickness: 2.5px;
  text-underline-offset: 4px;
}
.stu-stamps { display: flex; flex-wrap: wrap; gap: 8px; }
.stu-stamps span {
  padding: 5px 12px;
  border-radius: 999px;
  background: #FFDDE6;
  border: 2px solid #18141E;
  box-shadow: 0 3px 0 #18141E;
  font-family: var(--font-sc-mono);
  font-size: 11px;
  font-weight: 700;
}
.stu-signoff { color: #B42D52 !important; font-weight: 800; }
</style>
