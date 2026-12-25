<script setup lang="ts">
import { LLM_SKILLS } from '~/content/skills'

useSeoMeta({
  title: 'Empower · Entertrainer',
  description: 'Articulate Storyline 360 GSAP blueprints and portable AI skills for instructional designers.',
  ogTitle: 'Empower · Entertrainer',
  ogDescription: 'Articulate Storyline 360 GSAP blueprints and portable AI skills for instructional designers.'
})
</script>

<template>
  <div class="emp">
    <!-- Full-Bleed Molten Ember 3D Wave Hero -->
    <section class="emp-hero" aria-label="Empower studio introduction">
      <BrandEmberWaveStage variant="ember" :intensity="1.15" />
      <div class="emp-hero__scrim" aria-hidden="true" />
      <div class="emp-hero__inner">
        <span class="br-meta emp-hero__kicker">02 · Empower · Storyline 360 &amp; {{ LLM_SKILLS.length }} AI Skills</span>
        <h1 class="emp-hero__title br-display">
          Elevate your course<br />design &amp; <em>AI workflow.</em>
        </h1>
        <p class="emp-hero__sub">
          Test live Articulate Storyline 360 GSAP interactivities right here, inspect every variable and trigger, and copy tool-agnostic Markdown skills into any LLM.
        </p>
        <div class="emp-hero__ctas">
          <a href="#storyline-studio" class="emp-cta-btn emp-cta-btn--gold">
            <span>Open Storyline 360 Studio</span>
            <EdSignalIcon name="arrow" />
          </a>
          <a href="#portable-skills" class="emp-cta-btn emp-cta-btn--glass">
            <span>Browse AI Skills</span>
            <EdSignalIcon name="arrow" />
          </a>
        </div>
      </div>
    </section>

    <!-- Live Interactive Storyline 360 Studio -->
    <section class="emp-band">
      <div class="emp-band__inner">
        <EdStorylineStudio />
      </div>
    </section>

    <!-- Portable AI Skills Directory -->
    <section id="portable-skills" class="emp-skills" aria-label="Portable AI skills">
      <div class="emp-skills__inner">
        <div class="emp-sec-head">
          <div>
            <span class="br-meta emp-sec-kicker">Tool-agnostic SKILL.md</span>
            <h2 class="br-display emp-sec-title">Portable AI Skills</h2>
          </div>
          <span class="br-meta emp-sec-meta">Claude · ChatGPT · Gemini · Any LLM</span>
        </div>

        <div class="emp-list">
          <NuxtLink
            v-for="(skill, idx) in LLM_SKILLS"
            :key="skill.slug"
            :to="`/empower/${skill.slug}`"
            class="emp-row"
          >
            <span class="br-meta emp-row__num">{{ String(idx + 1).padStart(2, '0') }}</span>
            <div class="emp-row__thumb">
              <img :src="skill.preview.thumbGif" :alt="skill.name" width="320" height="180" loading="lazy" />
            </div>
            <div class="emp-row__body">
              <h3 class="emp-row__name">{{ skill.name }}</h3>
              <p class="emp-row__tag">{{ skill.tagline }}</p>
            </div>
            <span class="emp-row__go br-meta">
              <span>Open</span>
              <EdSignalIcon name="arrow" />
            </span>
          </NuxtLink>
        </div>
      </div>
    </section>
  </div>
</template>

<style scoped>
.emp {
  background: var(--paper);
  color: var(--ink);
  min-height: 100dvh;
}

.emp-hero {
  position: relative;
  overflow: hidden;
  min-height: clamp(390px, 58svh, 560px);
  display: grid;
  align-items: end;
  background: #070506;
  color: #f5f2ea;
  padding: calc(96px + var(--safe-top, 0px)) clamp(18px, 4vw, 48px) clamp(44px, 6vw, 68px);
}
.emp-hero__scrim {
  position: absolute;
  inset: 0;
  z-index: 1;
  background: linear-gradient(180deg, rgba(6, 6, 8, 0.45) 0%, rgba(6, 6, 8, 0.25) 45%, rgba(6, 6, 8, 0.86) 100%);
  pointer-events: none;
}
.emp-hero__inner {
  position: relative;
  z-index: 2;
  max-width: 1200px;
  width: 100%;
  margin: 0 auto;
  display: grid;
  gap: 14px;
  justify-items: start;
}
.emp-hero__kicker { color: #ffd43b; font-size: 11px; }
.emp-hero__title { margin: 0; font-size: clamp(36px, 6.2vw, 72px); line-height: 0.94; color: #ffffff; }
.emp-hero__title em { font-style: italic; color: #ffd43b; }
.emp-hero__sub { margin: 0; font: 400 clamp(15px, 1.7vw, 18px)/1.5 var(--font-ui); color: rgba(245, 242, 234, 0.84); max-width: 56ch; }
.emp-hero__ctas { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 6px; }
.emp-cta-btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  min-height: 46px;
  padding: 0 20px;
  border-radius: 999px;
  font: 700 13.5px/1 var(--font-ui);
  text-decoration: none;
}
.emp-cta-btn :deep(.ps-icon) { width: 15px; height: 15px; }
.emp-cta-btn--gold { background: #ffd43b; color: #111114; }
.emp-cta-btn--glass {
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.25);
  color: #ffffff;
  backdrop-filter: blur(10px);
}

.emp-band {
  padding: clamp(44px, 6vw, 76px) clamp(16px, 4vw, 48px);
}
.emp-band__inner { max-width: 1200px; margin: 0 auto; }

.emp-skills {
  padding: clamp(20px, 3vw, 36px) clamp(16px, 4vw, 48px) clamp(64px, 8vw, 108px);
}
.emp-skills__inner { max-width: 1200px; margin: 0 auto; display: grid; gap: 18px; }
.emp-sec-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-end;
  gap: 10px 16px;
  padding-bottom: 14px;
  border-bottom: 1px solid var(--line-strong);
}
.emp-sec-kicker { display: block; color: var(--cobalt); font-size: 10.5px; margin-bottom: 6px; }
.emp-sec-title { margin: 0; font-size: clamp(26px, 4vw, 40px); line-height: 1; }
.emp-sec-meta { color: var(--muted); font-size: 10.5px; }

.emp-list { display: grid; }
.emp-row {
  display: grid;
  grid-template-columns: 38px 210px minmax(0, 1fr) auto;
  gap: 20px;
  align-items: center;
  padding: 20px 8px;
  border-bottom: 1px solid var(--line-strong);
  text-decoration: none;
  color: var(--ink);
  transition: background-color 0.2s ease, padding-inline 0.22s var(--br-ease);
}
.emp-row:hover {
  background: color-mix(in srgb, var(--accent) 14%, transparent);
  padding-inline: 16px;
}
.emp-row__num { color: var(--accent-text); font-size: 11px; }
.emp-row__thumb {
  aspect-ratio: 16 / 9;
  border-radius: 10px;
  overflow: hidden;
  background: var(--surface-sunken);
  border: 1px solid var(--line);
}
.emp-row__thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.emp-row__body { display: grid; gap: 4px; min-width: 0; }
.emp-row__name { margin: 0; font: 700 clamp(17px, 2vw, 21px)/1.2 var(--font-mono); color: var(--accent-text); }
.emp-row__tag { margin: 0; font: 400 14.5px/1.48 var(--font-ui); color: var(--ink-soft); max-width: 54ch; }
.emp-row__go {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 10.5px;
  color: var(--ink);
}
.emp-row__go :deep(.ps-icon) { width: 15px; height: 15px; }

@media (max-width: 780px) {
  .emp-row { grid-template-columns: 1fr; gap: 12px; padding: 18px 0; }
  .emp-row:hover { padding-inline: 0; }
  .emp-row__num { display: none; }
}
</style>
