<script setup lang="ts">
import { LLM_SKILLS } from '~/content/skills'

useSeoMeta({
  title: 'CASE FILE 002 · Empower · Entertrainer',
  description: 'Articulate Storyline 360 GSAP blueprints and portable AI skills for instructional designers.'
})
</script>

<template>
  <div class="cf2">
    <div class="cf2__wrap">
      <section class="cf2__hero">
        <span class="cf2__kicker">CASE FILE 002 / STORYLINE 360 &amp; {{ LLM_SKILLS.length }} AI SKILLS</span>
        <h1 class="cf2__title">001 INTERACTION LAB</h1>
        <p class="cf2__sub">LIVE GSAP RECIPES. REAL GETPLAYER() TRIGGERS.</p>
        <EdStorylineStudio />
      </section>

      <section class="cf2__skills" aria-label="Portable AI skills">
        <h2 class="cf2__title">002 PORTABLE SKILL.MD</h2>
        <p class="cf2__sub">TOOL-AGNOSTIC MARKDOWN. CLAUDE, CHATGPT, GEMINI.</p>

        <div class="cf2__list">
          <NuxtLink
            v-for="(skill, idx) in LLM_SKILLS"
            :key="skill.slug"
            :to="`/empower/${skill.slug}`"
            class="cf2__row"
          >
            <span class="cf2__num">00{{ idx + 1 }}</span>
            <div class="cf2__thumb">
              <img :src="skill.preview.thumbGif" :alt="skill.name" width="320" height="180" loading="lazy" />
            </div>
            <div class="cf2__body">
              <h3>{{ skill.name }}</h3>
              <p>{{ skill.tagline }}</p>
            </div>
            <span class="cf2__go">OPEN &rarr;</span>
          </NuxtLink>
        </div>
      </section>
    </div>
  </div>
</template>

<style scoped>
.cf2 {
  min-height: 100dvh;
  background: #000000;
  color: #ffffff;
  padding: calc(88px + var(--safe-top, 0px)) clamp(16px, 4vw, 56px) 96px;
}
.cf2__wrap { max-width: 1180px; margin: 0 auto; display: grid; gap: clamp(56px, 8vw, 96px); }
.cf2__hero, .cf2__skills { display: grid; gap: 18px; border-top: 1px solid rgba(255, 255, 255, 0.28); padding-top: 22px; }
.cf2__kicker { font-family: var(--font-ks-meta); font-size: 10px; letter-spacing: 0.16em; color: rgba(255, 255, 255, 0.65); }
.cf2__title {
  margin: 0;
  font-family: var(--font-ks-display);
  font-weight: 900;
  font-style: italic;
  font-size: clamp(22px, 3vw, 34px);
  text-decoration: underline;
  text-underline-offset: 6px;
  text-decoration-thickness: 2px;
}
.cf2__sub {
  margin: 0;
  font-family: var(--font-ks-display);
  font-weight: 300;
  font-size: clamp(11px, 1.3vw, 14px);
  letter-spacing: 0.3em;
  color: rgba(255, 255, 255, 0.72);
}

.cf2__list { display: grid; border-top: 1px solid rgba(255, 255, 255, 0.22); }
.cf2__row {
  display: grid;
  grid-template-columns: 52px 210px minmax(0, 1fr) auto;
  gap: 20px;
  align-items: center;
  padding: 20px 8px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.22);
  color: #ffffff;
  text-decoration: none;
  transition: background-color 0.2s ease, padding-inline 0.22s ease;
}
.cf2__row:hover { background: rgba(255, 255, 255, 0.06); padding-inline: 16px; }
.cf2__num { font-family: var(--font-ks-meta); font-size: 11px; color: #1fd626; }
.cf2__thumb { aspect-ratio: 16 / 9; overflow: hidden; border: 1px solid rgba(255, 255, 255, 0.2); background: #111; }
.cf2__thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.cf2__body { display: grid; gap: 4px; }
.cf2__body h3 { margin: 0; font-family: var(--font-ks-meta); font-size: 16px; font-weight: 500; }
.cf2__body p { margin: 0; font-family: var(--font-ks-display); font-size: 14px; color: rgba(255, 255, 255, 0.72); }
.cf2__go { font-family: var(--font-ks-meta); font-size: 10px; letter-spacing: 0.16em; text-decoration: underline; text-underline-offset: 4px; }

@media (max-width: 780px) {
  .cf2__row { grid-template-columns: 1fr; gap: 12px; padding: 18px 0; }
  .cf2__row:hover { padding-inline: 0; }
}
</style>
