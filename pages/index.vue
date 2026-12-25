<script setup lang="ts">
import { MIND_GLITCH_VIDEOS } from '~/content/elevate-videos'
import { LLM_SKILLS } from '~/content/skills'

const { hover, pop } = usePlayfulSfx()

useSeoMeta({
  title: 'Entertrainer · Naveen Jose',
  description: 'An instructional designer and learning engineer building playful cognitive science, Mind Glitch shorts, Storyline 360 blueprints, and AI skills.'
})

const SHOWCASE = [
  {
    id: 'elevate',
    badge: `${MIND_GLITCH_VIDEOS.length} SHORTS · EN / हिन्दी`,
    title: 'Mind Glitch Films',
    copy: 'Short animated psychology stories in English and Hindi, each paired with a practical instructional design takeaway.',
    art: '/art/card-mind-glitch.jpg',
    to: '/elevate',
    bg: '#FDE8EF',
    pill: '#F67499',
    cta: 'Watch films'
  },
  {
    id: 'rise',
    badge: 'FREE APP · ZERO HTML',
    title: 'Rise Code Block Studio',
    copy: 'A Canva-like visual WYSIWYG builder for Articulate Rise 360 code blocks. Pick from 8 templates, customize visually, and copy in one click.',
    art: '/art/card-storyline.jpg',
    to: '/empower#rise-studio',
    bg: '#E6F5FE',
    pill: '#8FCAF0',
    cta: 'Launch app'
  },
  {
    id: 'skills',
    badge: `${LLM_SKILLS.length} PORTABLE SKILL.MD`,
    title: 'Portable AI Skills',
    copy: 'Tool-agnostic Markdown playbooks for explainer videos, animated shorts, and plain-language editing across any LLM.',
    art: '/art/card-skills.jpg',
    to: '/empower#portable-skills',
    bg: '#FEF6D8',
    pill: '#FFD43B',
    cta: 'Browse skills'
  },
  {
    id: 'games',
    badge: '4 ONE-MINUTE LABS',
    title: 'Cognitive Science Labs',
    copy: 'Play Stack, Word of the Day, Afterimage, and Mind Reader in your browser, then steal the underlying learning mechanic for your next module.',
    art: '/art/card-games.jpg',
    to: '/engage',
    bg: '#E3FAF6',
    pill: '#34D1BF',
    cta: 'Play labs'
  }
]

const TOOLS = [
  'Articulate Rise 360',
  'Cognitive Psychology',
  'Visual Code Blocks',
  'AI Workflows',
  'Bilingual Video',
  'UX & Accessibility'
]
</script>

<template>
  <div class="sc-home">
    <!-- 1. PLAYFUL MASCOT HERO (Sumatrancat Centerpiece!) -->
    <section class="sc-hero" aria-label="Introduction">
      <div class="sc-hero__mascot">
        <ScHeroMascot />
      </div>

      <div class="sc-hero__copy">
        <span class="sc-hero__chip">Naveen Jose &middot; entertrainer</span>
        <h1 class="sc-hero__title">
          Making learning feel <span class="sc-hl sc-hl--rose">delightfully</span> <span class="sc-hl sc-hl--sky">alive.</span>
        </h1>
        <p class="sc-hero__bio">
          I am an instructional designer and learning engineer building playful cognitive science tools, including a free visual code block creator for Articulate Rise 360.
        </p>
        <p class="sc-hero__contact">
          Available for Rise 360 systems, e-learning craft, and creative ID projects. Reach me on
          <a href="https://linkedin.com/in/entertrainer" target="_blank" rel="noopener noreferrer" @mouseenter="hover()">LinkedIn</a>
          or by
          <a href="mailto:mail@entertrainer.in" @mouseenter="hover()">email</a>.
        </p>
      </div>
    </section>

    <!-- 2. ILLUSTRATED WORK SHOWCASE (4 Tactile Gen-AI Art Cards) -->
    <section class="sc-work" aria-label="Explore the studio">
      <div class="sc-sec-head">
        <h2>Pick something fun to explore</h2>
        <p>Every card opens with its own interactive tools, videos, or playable labs.</p>
      </div>

      <div class="sc-grid">
        <NuxtLink
          v-for="item in SHOWCASE"
          :key="item.id"
          :to="item.to"
          class="sc-card"
          :style="{ background: item.bg }"
          @mouseenter="hover()"
          @click="pop()"
        >
          <div class="sc-card__art">
            <img :src="item.art" :alt="item.title" width="640" height="480" loading="lazy" />
          </div>
          <div class="sc-card__body">
            <span class="sc-card__badge" :style="{ background: item.pill }">{{ item.badge }}</span>
            <h3>{{ item.title }}</h3>
            <p>{{ item.copy }}</p>
            <span class="sc-card__cta">{{ item.cta }} &rarr;</span>
          </div>
        </NuxtLink>
      </div>
    </section>

    <!-- 3. INTERACTIVE COGSCI PLAYGROUND (Embedded live lab!) -->
    <section class="sc-lab-sec" aria-label="Try a quick cognitive science lab">
      <div class="sc-sec-head">
        <h2>Try a 20-second cognitive science check</h2>
        <p>Adjust working memory load, spacing intervals, and dual coding live.</p>
      </div>
      <div class="sc-lab-frame">
        <EdCogSciPlayground />
      </div>
    </section>

    <!-- 4. ABOUT STUDIO SECTION (Preserved About Details + Gen-AI Desk Art) -->
    <section id="about" class="sc-about" aria-label="About Naveen Jose and Entertrainer">
      <div class="sc-about__card">
        <div class="sc-about__art">
          <img
            src="/art/about-studio.jpg"
            alt="Cozy illustrated instructional designer desk with headphones, laptop, sketchbook, teacup, and sleeping golden snake"
            width="640"
            height="480"
            loading="lazy"
          />
        </div>
        <div class="sc-about__body">
          <span class="sc-card__badge" style="background: #FFD43B;">ABOUT &middot; ENTERTRAINER</span>
          <h2>Entertrainer is not a typo.</h2>
          <p>
            Good training should never feel like clicking Next until the bar hits 100%. I blend cognitive science, visual storytelling, and practical front-end engineering so learners actually notice, think, and remember.
          </p>
          <div class="sc-chips">
            <span v-for="t in TOOLS" :key="t">{{ t }}</span>
          </div>
          <div class="sc-about__ctas">
            <a href="mailto:mail@entertrainer.in" class="sc-btn sc-btn--rose" @click="pop()">Say hello &rarr;</a>
            <a href="https://linkedin.com/in/entertrainer" target="_blank" rel="noopener noreferrer" class="sc-btn sc-btn--white" @click="pop()">LinkedIn</a>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<style scoped>
.sc-home {
  width: 100%;
  max-width: 1180px;
  margin: 0 auto;
  padding: clamp(20px, 4vw, 44px) clamp(16px, 4vw, 36px) 56px;
  display: grid;
  gap: clamp(52px, 7vw, 88px);
}

/* 1. Mascot Hero */
.sc-hero {
  display: grid;
  justify-items: center;
  text-align: center;
  gap: 20px;
  padding-top: clamp(4px, 2vw, 18px);
}
.sc-hero__mascot {
  width: min(84vw, 360px);
}
.sc-hero__copy {
  display: grid;
  justify-items: center;
  gap: 14px;
  max-width: 680px;
}
.sc-hero__chip {
  display: inline-flex;
  padding: 6px 14px;
  border-radius: 999px;
  background: #FFFFFF;
  border: 2px solid #1F1D2B;
  box-shadow: 0 3px 0 #1F1D2B;
  font-family: var(--font-sc-mono);
  font-size: 11.5px;
  font-weight: 600;
  color: #1F1D2B;
}
.sc-hero__title {
  margin: 0;
  font-family: var(--font-sc-display);
  font-weight: 700;
  font-size: clamp(34px, 6.2vw, 62px);
  line-height: 1.04;
  letter-spacing: -0.025em;
  color: #1F1D2B;
}
.sc-hl {
  display: inline-block;
  padding: 0 10px;
  border-radius: 14px;
  border: 2.5px solid #1F1D2B;
  box-shadow: 0 4px 0 #1F1D2B;
  line-height: 1.08;
}
.sc-hl--rose { background: #F67499; transform: rotate(-1.5deg); }
.sc-hl--sky { background: #8FCAF0; transform: rotate(1.2deg); }

.sc-hero__bio {
  margin: 4px 0 0;
  font-family: var(--font-sc-body);
  font-size: clamp(16px, 2vw, 19px);
  line-height: 1.55;
  color: #3E3A52;
  max-width: 54ch;
}
.sc-hero__contact {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 15px;
  line-height: 1.5;
  color: #5C5570;
}
.sc-hero__contact a {
  color: #1F1D2B;
  font-weight: 700;
  text-decoration: underline;
  text-decoration-color: #F67499;
  text-decoration-thickness: 2.5px;
  text-underline-offset: 4px;
}
.sc-hero__contact a:hover { background: #FFD43B; text-decoration-color: #1F1D2B; }

/* Section Head */
.sc-sec-head {
  display: grid;
  gap: 6px;
  margin-bottom: 20px;
}
.sc-sec-head h2 {
  margin: 0;
  font-family: var(--font-sc-display);
  font-weight: 700;
  font-size: clamp(26px, 4vw, 38px);
  line-height: 1.08;
  color: #1F1D2B;
}
.sc-sec-head p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 15.5px;
  color: #5C5570;
}

/* 2. Illustrated Work Grid */
.sc-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 24px;
}
.sc-card {
  display: flex;
  flex-direction: column;
  border: 2.5px solid #1F1D2B;
  box-shadow: 0 7px 0 #1F1D2B;
  border-radius: 26px;
  padding: 16px;
  gap: 16px;
  text-decoration: none;
  color: #1F1D2B;
  transition: transform 0.24s var(--sc-ease), box-shadow 0.24s ease;
}
.sc-card:hover {
  transform: translate(-2px, -5px) rotate(-0.5deg);
  box-shadow: 0 12px 0 #1F1D2B;
}
.sc-card:active {
  transform: translate(0, 2px);
  box-shadow: 0 3px 0 #1F1D2B;
}
.sc-card__art {
  aspect-ratio: 4 / 3;
  border-radius: 18px;
  overflow: hidden;
  border: 2px solid #1F1D2B;
  background: #FFF8F3;
}
.sc-card__art img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.45s var(--sc-ease);
}
.sc-card:hover .sc-card__art img { transform: scale(1.045); }

.sc-card__body {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  gap: 8px;
  padding: 0 4px 6px;
  flex: 1;
}
.sc-card__badge {
  display: inline-flex;
  padding: 4px 11px;
  border-radius: 999px;
  border: 2px solid #1F1D2B;
  font-family: var(--font-sc-mono);
  font-size: 10.5px;
  font-weight: 600;
  color: #1F1D2B;
}
.sc-card__body h3 {
  margin: 0;
  font-family: var(--font-sc-display);
  font-weight: 700;
  font-size: clamp(22px, 2.8vw, 28px);
  line-height: 1.08;
}
.sc-card__body p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 14.5px;
  line-height: 1.5;
  color: #3E3A52;
}
.sc-card__cta {
  margin-top: auto;
  padding-top: 6px;
  font-family: var(--font-sc-display);
  font-weight: 700;
  font-size: 15px;
  text-decoration: underline;
  text-decoration-thickness: 2px;
  text-underline-offset: 4px;
}

/* 3. Embedded Lab Frame */
.sc-lab-frame {
  background: #FFFFFF;
  border: 2.5px solid #1F1D2B;
  box-shadow: 0 7px 0 #1F1D2B;
  border-radius: 26px;
  padding: clamp(14px, 3vw, 28px);
  overflow: hidden;
}

/* 4. About Studio Card */
.sc-about__card {
  background: #FFFFFF;
  border: 2.5px solid #1F1D2B;
  box-shadow: 0 8px 0 #1F1D2B;
  border-radius: 28px;
  padding: clamp(18px, 3vw, 28px);
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.1fr);
  gap: clamp(20px, 4vw, 36px);
  align-items: center;
}
.sc-about__art {
  aspect-ratio: 4 / 3;
  border-radius: 20px;
  overflow: hidden;
  border: 2px solid #1F1D2B;
  background: #FFF8F3;
}
.sc-about__art img { width: 100%; height: 100%; object-fit: cover; display: block; }
.sc-about__body { display: grid; justify-items: start; gap: 12px; }
.sc-about__body h2 { margin: 0; font-family: var(--font-sc-display); font-size: clamp(26px, 3.6vw, 36px); line-height: 1.06; }
.sc-about__body p { margin: 0; font-family: var(--font-sc-body); font-size: 15.5px; line-height: 1.55; color: #3E3A52; }

.sc-chips { display: flex; flex-wrap: wrap; gap: 7px; }
.sc-chips span {
  padding: 5px 12px;
  border-radius: 999px;
  background: #FCEEE6;
  border: 1.5px solid #1F1D2B;
  font-family: var(--font-sc-mono);
  font-size: 11px;
  font-weight: 500;
}

.sc-about__ctas { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 6px; }
.sc-btn {
  display: inline-flex; align-items: center; min-height: 44px; padding: 0 20px;
  border-radius: 999px; border: 2.5px solid #1F1D2B; box-shadow: 0 4px 0 #1F1D2B;
  font-family: var(--font-sc-display); font-weight: 600; font-size: 14.5px;
  color: #1F1D2B; text-decoration: none;
  transition: transform 0.16s var(--sc-ease), box-shadow 0.16s ease;
}
.sc-btn:hover { transform: translateY(-2px); box-shadow: 0 6px 0 #1F1D2B; }
.sc-btn--rose { background: #F67499; }
.sc-btn--white { background: #FFFFFF; }

@media (max-width: 820px) {
  .sc-grid, .sc-about__card { grid-template-columns: 1fr; }
}
@media (prefers-reduced-motion: reduce) {
  .sc-card, .sc-card__art img, .sc-btn { transition: none; }
}
</style>
