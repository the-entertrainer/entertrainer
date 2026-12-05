<script setup lang="ts">
import { LLM_SKILLS } from '~/content/skills'

useSeoMeta({
  title: 'Empower · Skills Catalogue · Entertrainer',
  description: 'Portable LLM skills you can launch in one tap.',
  ogTitle: 'Empower · Skills Catalogue',
  ogDescription: 'Portable LLM skills you can launch in one tap.'
})
</script>

<template>
  <div class="emp">
    <div class="emp__wrap">
      <header class="emp__head">
        <h1 class="emp__title br-display">Skills</h1>
        <span class="br-meta emp__count">{{ LLM_SKILLS.length }}</span>
      </header>

      <div class="emp__grid" role="list" aria-label="Skills catalogue">
        <article v-for="skill in LLM_SKILLS" :key="skill.slug" class="emp__card" role="listitem">
          <div class="emp__top">
            <span class="br-meta emp__cat">{{ skill.category }}</span>
            <NuxtLink :to="`/empower/${skill.slug}`" class="br-meta emp__more">Open →</NuxtLink>
          </div>
          <h2 class="emp__name br-display">
            <NuxtLink :to="`/empower/${skill.slug}`" class="emp__link">{{ skill.name }}</NuxtLink>
          </h2>
          <p class="emp__tag">{{ skill.tagline }}</p>
          <EdSkillLaunchBar :skill="skill" />
        </article>
      </div>
    </div>
  </div>
</template>

<style scoped>
.emp { background: var(--paper); color: var(--ink); padding: 20px var(--hub-gutter, 16px) 92px; }
.emp__wrap { max-width: 1040px; margin: 0 auto; display: grid; gap: 16px; }
.emp__head { display: flex; align-items: baseline; gap: 10px; }
.emp__title { font-size: clamp(28px, 4.2vw, 44px); margin: 0; line-height: 1; }
.emp__count { color: var(--muted); }
.emp__grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
}
@media (max-width: 760px) {
  .emp__grid { grid-template-columns: 1fr; }
}
.emp__card {
  padding: 18px;
  border-radius: 16px;
  background: var(--br-ink);
  color: var(--br-paper);
  display: grid;
  align-content: start;
  gap: 10px;
}
.emp__top { display: flex; justify-content: space-between; align-items: center; gap: 10px; }
.emp__cat { color: var(--br-sun); }
.emp__more {
  color: rgba(247, 241, 228, 0.78);
  text-decoration: none;
}
.emp__more:hover { color: #FFD43B; }
.emp__name { font-size: clamp(24px, 3vw, 32px); margin: 0; line-height: 1.05; }
.emp__link { color: var(--br-paper); text-decoration: none; }
.emp__tag {
  margin: 0;
  font: 400 14px/1.45 var(--font-ui);
  color: rgba(247, 241, 228, 0.78);
}
</style>
