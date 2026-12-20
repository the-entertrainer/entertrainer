<script setup lang="ts">
import { LLM_SKILLS } from '~/content/skills'
import { APPS } from '~/content/family'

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
        <h1 class="emp__title br-display">Empower</h1>
      </header>

      <nav class="emp__apps" aria-label="Empower apps">
        <NuxtLink v-for="app in APPS" :key="app.id" :to="app.href" class="emp__app">
          <BrandMark :id="app.id" :size="44" />
          <span class="emp__app-name">{{ app.name }}</span>
          <span class="emp__app-line">{{ app.line }}</span>
        </NuxtLink>
      </nav>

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
          </div>
        </NuxtLink>
      </div>
    </div>
  </div>
</template>

<style scoped>
.emp {
  background: var(--paper);
  color: var(--ink);
  padding: clamp(20px, 3vw, 36px) var(--shell-gutter) 84px;
  max-width: var(--shell-max);
  margin: 0 auto;
}

.emp__wrap {
  max-width: 100%;
  margin: 0 auto;
  display: grid;
  gap: 20px;
}

.emp__title {
  margin: 0;
  font-size: clamp(32px, 5vw, 50px);
  line-height: 0.96;
}

.emp__apps { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; }
@media (max-width: 700px) { .emp__apps { grid-template-columns: 1fr; } }
.emp__app { display: grid; gap: 8px; padding: 18px; border: 1.5px solid var(--ink); border-radius: 16px; color: var(--ink); text-decoration: none; background: var(--paper); }
.emp__app:hover { box-shadow: 5px 5px 0 var(--ink); }
.emp__app-name { font: 800 22px/1 var(--font-ui); }
.emp__app-line { font-size: 14px; color: var(--muted); }
.emp__grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}
@media (max-width: 640px) {
  .emp__grid { grid-template-columns: 1fr; }
}

.emp__card {
  display: grid;
  align-content: start;
  border-radius: 15px;
  overflow: hidden;
  background: var(--br-ink);
  color: #FFFFFF;
  border: 1px solid var(--line-strong);
  text-decoration: none;
  transition: transform 0.18s ease, border-color 0.18s ease;
}
.emp__card:hover {
  transform: translateY(-2px);
  border-color: #FFD43B;
}

.emp__thumb {
  aspect-ratio: 16 / 9;
  background: #0D0D10;
  overflow: hidden;
}
.emp__thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.emp__body {
  padding: 14px 16px 16px;
  display: grid;
  gap: 4px;
}
.emp__name {
  margin: 0;
  font: 700 17px/1.2 var(--font-mono);
  color: #FFD43B;
}
.emp__tag {
  margin: 0;
  font: 400 13.5px/1.4 var(--font-ui);
  color: rgba(255, 255, 255, 0.78);
}
</style>
