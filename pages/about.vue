<script setup lang="ts">
const { pop, hover, boop } = usePlayfulSfx()
const revealTypo = ref(false)

useSeoMeta({
  title: 'About · Entertrainer (Naveen Jose)',
  description: 'Naveen Jose is an instructional designer and cognitive learning engineer crafting Rise 360 tools, bilingual Mind Glitch films, and playable experiments.'
})

const TOOLS = [
  'Articulate Rise 360',
  'Cognitive Psychology',
  'Visual Code Blocks',
  'Bilingual Storytelling',
  'AI Workflows',
  'UX & Accessibility'
]
</script>

<template>
  <div class="ab-page">
    <section id="about" class="ab-wrap">
      <div class="ab-head">
        <div class="ab-avatar" @click="boop()">
          <img
            src="/art/hero-mascot.png"
            alt="Golden coiled Entertrainer snake mascot in round glasses"
            width="596"
            height="564"
          />
        </div>

        <div class="ab-info">
          <h1 class="ab-name">Entertrainer</h1>
          <button type="button" class="ab-real" @mouseenter="hover()" @click="pop(); revealTypo = !revealTypo">
            <span>Naveen Jose</span>
            <svg viewBox="0 0 85 85" width="18" height="18" aria-hidden="true">
              <path fill="currentColor" d="M42.5.003C19.028.003 0 19.031 0 42.503s19.028 42.5 42.5 42.5S85 65.976 85 42.503 65.972.003 42.5.003zm-.212 66.267s-1.972 1.311-3.32 1.305l-.191.087.003-.087a4.316 4.316 0 0 1-.855-.125l-.426-.105c-2.354-.584-3.6-2.918-3.014-5.271l3.277-13.211 1.479-5.967c1.376-5.54-4.363 1.178-5.54-1.374-.777-1.687 4.464-5.227 8.293-7.896 0 0 1.97-1.309 3.319-1.304.121-.056.192-.087.192-.087l-.005.087c.285.013.57.053.857.124l.426.106a4.39 4.39 0 0 1 3.204 5.318l-3.276 13.212-1.482 5.967c-1.374 5.54 4.27-1.204 5.446 1.351.777 1.685-4.559 5.201-8.387 7.87zm8.306-41.294a6.147 6.147 0 1 1-11.933-2.961 6.147 6.147 0 0 1 11.933 2.961z" />
            </svg>
          </button>
          <p v-if="revealTypo" class="ab-note">Entertrainer is not a typo.</p>
          <p class="ab-role">Instructional Designer &amp; Learning Engineer</p>
        </div>
      </div>

      <article class="ab-article">
        <p>
          Good training should never feel like clicking Next until a progress bar reaches 100%. I combine cognitive psychology, visual storytelling, and practical front-end engineering so learners notice, think, and remember.
        </p>
        <p>
          Everything in this studio is designed to be touched and adapted: five bilingual <em>Mind Glitch</em> psychology shorts in English and Hindi, four one-minute playable brain experiments, portable AI skill playbooks, and a free Canva-like visual code block builder for Articulate Rise 360.
        </p>
        <p>
          I work with instructional designers, L&amp;D teams, and educators who care deeply about attention, timing, and learner delight. Reach me on
          <a href="https://linkedin.com/in/entertrainer" target="_blank" rel="noopener noreferrer" @mouseenter="hover()">LinkedIn</a>
          or write directly to
          <a href="mailto:mail@entertrainer.in" @mouseenter="hover()">mail@entertrainer.in</a>.
        </p>

        <div class="ab-tags">
          <span v-for="t in TOOLS" :key="t">{{ t }}</span>
        </div>

        <p class="ab-peace">~ Curiosity first ~</p>
      </article>
    </section>

    <div class="ab-peek" aria-hidden="true">
      <img src="/art/hero-mascot.png" alt="" width="596" height="564" />
    </div>
  </div>
</template>

<style scoped>
.ab-page {
  min-height: 100dvh;
  background: #FFDDE6;
  color: #18141E;
  font-family: 'Nunito', var(--font-sc-body), sans-serif;
  position: relative;
  overflow: hidden;
  padding: clamp(72px, 11vw, 125px) clamp(22px, 5vw, 32px) clamp(140px, 16vw, 180px);
}

.ab-wrap {
  max-width: 700px;
  margin: 0 auto;
  position: relative;
  z-index: 2;
}

.ab-head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 28px 46px;
  margin-bottom: 52px;
}

.ab-avatar {
  width: clamp(160px, 28vw, 224px);
  aspect-ratio: 1;
  border-radius: 50%;
  background: #EF99B1;
  overflow: hidden;
  display: grid;
  place-items: center;
  cursor: pointer;
  padding: 18px;
  transition: transform 0.35s cubic-bezier(0.34, 1.56, 0.64, 1);
}
.ab-avatar:hover { transform: scale(1.04) rotate(-2deg); }
.ab-avatar img { width: 100%; height: 100%; object-fit: contain; display: block; }

.ab-info { display: grid; gap: 4px; }
.ab-name {
  margin: 0;
  font-family: 'Nunito', sans-serif;
  font-weight: 900;
  font-size: clamp(34px, 4.5vw, 44px);
  line-height: 1.1;
  color: #362C33;
}
.ab-real {
  border: 0;
  padding: 0;
  background: transparent;
  display: inline-flex;
  align-items: center;
  gap: 10px;
  font-family: 'Nunito', sans-serif;
  font-weight: 700;
  font-size: clamp(22px, 3vw, 26px);
  color: #7D5E69;
  cursor: pointer;
  justify-self: start;
}
.ab-real:hover { color: #18141E; }
.ab-note {
  margin: 4px 0 0;
  font-size: 14px;
  font-weight: 700;
  color: #C23B65;
}
.ab-role {
  margin: 12px 0 0;
  font-size: clamp(18px, 2.2vw, 22px);
  font-weight: 500;
  color: #362C33;
}

.ab-article {
  display: grid;
  gap: 28px;
}
.ab-article p {
  margin: 0;
  font-size: clamp(17px, 2vw, 20px);
  line-height: 1.65;
  color: #6B565E;
}
.ab-article a {
  color: #18141E;
  font-weight: 700;
  text-decoration: underline;
  text-decoration-color: #F67499;
  text-decoration-thickness: 2.5px;
  text-underline-offset: 4px;
}
.ab-article a:hover { color: #C23B65; }

.ab-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}
.ab-tags span {
  padding: 6px 14px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.72);
  border: 1.5px solid rgba(24, 20, 30, 0.14);
  font-family: var(--font-sc-mono);
  font-size: 11px;
  font-weight: 600;
  color: #362C33;
}
.ab-peace {
  color: #C23B65 !important;
  font-weight: 700;
}

.ab-peek {
  position: fixed;
  right: clamp(16px, 5vw, 56px);
  bottom: -44px;
  width: clamp(110px, 12vw, 150px);
  pointer-events: none;
  opacity: 0.92;
  z-index: 1;
}
.ab-peek img { width: 100%; height: auto; display: block; }

@media (max-width: 767px) {
  .ab-peek { display: none; }
}
</style>
