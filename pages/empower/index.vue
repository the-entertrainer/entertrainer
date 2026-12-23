<script setup lang="ts">
import { LLM_SKILLS } from '~/content/skills'

useSeoMeta({
  title: 'Empower · Entertrainer',
  description: 'AI skills for Claude, ChatGPT, and Gemini.',
  ogTitle: 'Empower · Entertrainer',
  ogDescription: 'AI skills for Claude, ChatGPT, and Gemini.'
})
</script>

<template>
  <div class="emp">
    <div class="emp__wrap">
      <header class="emp__head">
        <p class="br-meta emp__kicker">Empower · {{ LLM_SKILLS.length }} AI Skills</p>
        <h1 class="emp__title br-display">Useful AI skills</h1>
        <p class="emp__intro">Copy a skill into Claude, ChatGPT, or Gemini and start right away.</p>
      </header>

      <div class="emp__grid">
        <NuxtLink
          v-for="skill in LLM_SKILLS"
          :key="skill.slug"
          :to="`/empower/${skill.slug}`"
          class="emp__card"
        >
          <div class="emp__thumb">
            <img :src="skill.preview.thumbGif" :alt="skill.name" loading="lazy" />
          </div>
          <div class="emp__body">
            <h2 class="emp__name">{{ skill.name }}</h2>
            <p class="emp__tag">{{ skill.tagline }}</p>
            <span class="emp__cta">Open skill</span>
          </div>
        </NuxtLink>
      </div>
    </div>
  </div>
</template>

<style scoped>
.emp {
  min-height: calc(100dvh - 58px);
  background: var(--paper);
  color: var(--ink);
  padding: clamp(20px, 3vw, 36px) var(--shell-gutter) 84px;
}

.emp__wrap {
  max-width: var(--shell-max);
  margin: 0 auto;
  display: grid;
  gap: 24px;
}

.emp__head { display: grid; gap: 8px; }
.emp__kicker { margin: 0; color: var(--accent-text); }
.emp__title {
  margin: 0;
  font-size: clamp(32px, 5vw, 50px);
  line-height: 0.98;
  color: var(--ink);
}
.emp__intro {
  margin: 0;
  color: var(--ink-soft);
  font: 400 16px/1.5 var(--font-ui);
  max-width: 54ch;
}

.emp__grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 16px;
}
@media (max-width: 640px) {
  .emp__grid { grid-template-columns: 1fr; }
}

.emp__card {
  display: grid;
  align-content: start;
  border-radius: var(--r-card);
  overflow: hidden;
  background: var(--surface-elevated);
  color: var(--ink);
  border: 1px solid var(--line);
  box-shadow: var(--shadow-card);
  text-decoration: none;
  transition: transform 0.2s var(--br-ease), border-color 0.2s ease, box-shadow 0.22s ease;
}
.emp__card:hover {
  transform: translateY(-2px);
  border-color: var(--accent);
  box-shadow: var(--shadow-card-hover);
}

.emp__thumb {
  aspect-ratio: 16 / 9;
  background: var(--surface-sunken);
  overflow: hidden;
  border-bottom: 1px solid var(--line);
}
.emp__thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.emp__body {
  padding: 16px 18px 18px;
  display: grid;
  gap: 6px;
  justify-items: start;
}
.emp__name {
  margin: 0;
  font: 700 17px/1.2 var(--font-mono);
  color: var(--accent-text);
}
.emp__tag {
  margin: 0 0 8px;
  font: 400 14.5px/1.45 var(--font-ui);
  color: var(--ink-soft);
}
.emp__cta {
  display: inline-flex;
  align-items: center;
  min-height: var(--btn-h);
  padding: 0 18px;
  border-radius: var(--r-pill);
  background: var(--accent);
  color: var(--accent-ink);
  font: 700 13.5px/1 var(--font-ui);
}
</style>
