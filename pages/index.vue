<script setup lang="ts">
import { MIND_GLITCH_VIDEOS } from '~/content/elevate-videos'
import { LLM_SKILLS } from '~/content/skills'

const { hover, pop } = usePlayfulSfx()

useSeoMeta({
  title: 'Entertrainer · Naveen Jose',
  description: 'Instructional designer and learning engineer crafting bilingual psychology shorts, a free visual Articulate Rise 360 code block studio, cognitive labs, and portable AI skills.'
})

const DEFAULT_PLATE = {
  art: '/art/hero-mascot.jpg',
  alt: 'Watercolor illustration of a golden coiled Entertrainer snake in round glasses perched on pastel books',
  caption: ''
}

const INDEX_ITEMS = [
  {
    id: 'films',
    num: '01',
    title: 'Mind Glitch',
    desc: `${MIND_GLITCH_VIDEOS.length} bilingual psychology shorts in English and Hindi`,
    to: '/elevate',
    art: '/art/art-films.jpg',
    alt: 'Watercolor illustration of a vintage 16mm film projector casting rose light onto a sketchbook',
    caption: 'Plate I. Mind Glitch shorts & ID notes'
  },
  {
    id: 'rise',
    num: '02',
    title: 'Rise Studio',
    desc: 'Free visual code block creator for Articulate Rise 360',
    to: '/empower#rise-studio',
    art: '/art/art-rise.jpg',
    alt: 'Watercolor illustration of translucent vellum layout cards, wooden ruler, and a curled golden snake',
    caption: 'Plate II. Rise 360 Code Block Studio'
  },
  {
    id: 'labs',
    num: '03',
    title: 'Cognitive Labs',
    desc: 'Four one-minute perception and memory experiments',
    to: '/engage',
    art: '/art/art-labs.jpg',
    alt: 'Watercolor illustration of pastel wooden blocks, magnifying glass over optical disc, and blank ivory tiles',
    caption: 'Plate III. Four playable cognitive labs'
  },
  {
    id: 'skills',
    num: '04',
    title: 'AI Skills',
    desc: `${LLM_SKILLS.length} portable Markdown playbooks for any model`,
    to: '/empower#portable-skills',
    art: '/art/art-rise.jpg',
    alt: 'Watercolor illustration of translucent layout sheets, pencil, and a curled golden snake',
    caption: 'Plate IV. Portable AI Skills'
  }
]

const activePlate = ref<{ art: string; alt: string; caption: string }>(DEFAULT_PLATE)

function previewItem(item: (typeof INDEX_ITEMS)[number]) {
  activePlate.value = { art: item.art, alt: item.alt, caption: item.caption }
  hover()
}

function resetPlate() {
  activePlate.value = DEFAULT_PLATE
}
</script>

<template>
  <div class="sh">
    <section class="sh-cover" aria-label="Introduction">
      <div class="sh-stage">
        <ScHeroMascot
          :active-art="activePlate.art"
          :active-alt="activePlate.alt"
          :active-caption="activePlate.caption"
        />
      </div>

      <div class="sh-intro">
        <span class="sh-eyebrow">Naveen Jose &middot; entertrainer.in</span>
        <h1 class="sh-title">
          Making learning feel quiet, clear, and <em>alive</em>.
        </h1>
        <p class="sh-bio">
          I am an instructional designer and learning engineer exploring how people actually pay attention, think, and remember. Everything here is free to read, play, and adapt into your own courses, including a visual code block creator for Articulate Rise 360.
        </p>
        <p class="sh-contact">
          Open to Rise 360 design systems and learning craft collaborations. Find me on
          <a href="https://linkedin.com/in/entertrainer" target="_blank" rel="noopener noreferrer" @mouseenter="hover()">LinkedIn</a>
          or write by
          <a href="mailto:mail@entertrainer.in" @mouseenter="hover()">email</a>.
        </p>
      </div>
    </section>

    <section class="sh-index" aria-label="Studio index" @mouseleave="resetPlate">
      <span class="sh-index__label">Selected work</span>
      <nav class="sh-list" aria-label="Main sections">
        <NuxtLink
          v-for="item in INDEX_ITEMS"
          :key="item.id"
          :to="item.to"
          class="sh-row"
          @mouseenter="previewItem(item)"
          @focus="previewItem(item)"
          @blur="resetPlate"
          @click="pop()"
        >
          <span class="sh-row__num">{{ item.num }}</span>
          <span class="sh-row__title">{{ item.title }}</span>
          <span class="sh-row__desc">{{ item.desc }}</span>
          <span class="sh-row__arrow" aria-hidden="true">&rarr;</span>
        </NuxtLink>
      </nav>
    </section>

    <section id="about" class="sh-about" aria-label="About Entertrainer">
      <span class="sh-about__label">Note</span>
      <p class="sh-about__text">
        <em>Entertrainer is not a typo.</em> Good training should never feel like clicking Next until a bar hits 100%. I combine cognitive psychology, quiet visual storytelling, and practical front-end craft so learners notice what matters.
      </p>
    </section>
  </div>
</template>

<style scoped>
.sh {
  width: 100%;
  max-width: 760px;
  margin: 0 auto;
  padding: clamp(14px, 3.5vw, 32px) clamp(20px, 5vw, 36px) clamp(28px, 5vw, 48px);
  display: grid;
  gap: clamp(44px, 7vw, 72px);
}

.sh-cover {
  display: grid;
  justify-items: center;
  text-align: center;
  gap: clamp(16px, 2.8vw, 24px);
}

.sh-stage {
  width: min(86vw, 390px);
}

.sh-intro {
  display: grid;
  justify-items: center;
  gap: 12px;
  max-width: 58ch;
}

.sh-eyebrow {
  font-family: var(--font-sc-mono);
  font-size: 11px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #C23B65;
}

.sh-title {
  margin: 0;
  font-family: var(--font-sc-display);
  font-weight: 500;
  font-variation-settings: "opsz" 96, "SOFT" 40;
  font-size: clamp(32px, 5.4vw, 52px);
  line-height: 1.08;
  letter-spacing: -0.025em;
  color: #231C22;
}
.sh-title em {
  font-style: italic;
  color: #C23B65;
}

.sh-bio {
  margin: 4px 0 0;
  font-family: var(--font-sc-body);
  font-size: clamp(15px, 1.8vw, 16.5px);
  line-height: 1.65;
  color: #463E45;
  max-width: 54ch;
}

.sh-contact {
  margin: 2px 0 0;
  font-family: var(--font-sc-body);
  font-size: 14.5px;
  line-height: 1.6;
  color: #655A63;
}
.sh-contact a {
  color: #231C22;
  font-weight: 500;
  text-decoration: none;
  border-bottom: 1.5px solid #F67499;
  padding-bottom: 1px;
  transition: color 0.2s ease, border-color 0.2s ease;
}
.sh-contact a:hover {
  color: #C23B65;
  border-bottom-color: #C23B65;
}

/* Quiet Hairline Work Index */
.sh-index {
  display: grid;
  gap: 12px;
}

.sh-index__label,
.sh-about__label {
  font-family: var(--font-sc-mono);
  font-size: 10.5px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #655A63;
}

.sh-list {
  display: grid;
  border-top: 1px solid rgba(35, 28, 34, 0.14);
}

.sh-row {
  display: grid;
  grid-template-columns: 34px 175px minmax(0, 1fr) 20px;
  align-items: baseline;
  gap: 6px 16px;
  padding: clamp(14px, 2.2vw, 20px) 4px;
  border-bottom: 1px solid rgba(35, 28, 34, 0.14);
  text-decoration: none;
  color: #231C22;
  transition: padding-inline 0.28s var(--sc-ease), color 0.2s ease;
}

.sh-row:hover,
.sh-row:focus-visible {
  padding-inline: 12px 2px;
  color: #C23B65;
  outline: none;
  box-shadow: none;
}

.sh-row__num {
  font-family: var(--font-sc-mono);
  font-size: 11px;
  color: #C23B65;
  opacity: 0.78;
}

.sh-row__title {
  font-family: var(--font-sc-display);
  font-weight: 500;
  font-size: clamp(20px, 2.8vw, 25px);
  letter-spacing: -0.015em;
  line-height: 1.15;
}

.sh-row__desc {
  font-family: var(--font-sc-body);
  font-size: 13.5px;
  line-height: 1.45;
  color: #655A63;
}

.sh-row__arrow {
  font-family: var(--font-sc-body);
  font-size: 15px;
  justify-self: end;
  opacity: 0.5;
  transition: transform 0.25s var(--sc-ease), opacity 0.2s ease;
}
.sh-row:hover .sh-row__arrow {
  transform: translateX(4px);
  opacity: 1;
}

/* Quiet About Colophon */
.sh-about {
  display: grid;
  grid-template-columns: 90px minmax(0, 1fr);
  gap: 8px 24px;
  align-items: baseline;
  max-width: 68ch;
  margin: 0 auto;
  width: 100%;
}

.sh-about__text {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 14.5px;
  line-height: 1.7;
  color: #463E45;
}
.sh-about__text em {
  font-family: var(--font-sc-display);
  font-style: italic;
  font-size: 15.5px;
  color: #231C22;
}

@media (max-width: 680px) {
  .sh-row {
    grid-template-columns: 28px minmax(0, 1fr) 18px;
    gap: 2px 12px;
  }
  .sh-row__desc {
    grid-column: 2;
    font-size: 13px;
  }
  .sh-row__arrow {
    grid-row: 1;
    grid-column: 3;
  }
  .sh-about {
    grid-template-columns: 1fr;
  }
}

@media (prefers-reduced-motion: reduce) {
  .sh-row, .sh-row__arrow { transition: none; }
}
html[data-reduce-motion="on"] .sh-row,
html[data-reduce-motion="on"] .sh-row__arrow { transition: none; }
</style>
