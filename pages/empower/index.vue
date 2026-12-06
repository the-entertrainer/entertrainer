<script setup lang="ts">
import { LLM_SKILLS } from '~/content/skills'

useSeoMeta({
  title: 'Empower · Skills Catalogue · Entertrainer',
  description: 'Portable LLM skills with real output and pipeline previews you can launch in one tap.',
  ogTitle: 'Empower · Skills Catalogue',
  ogDescription: 'Portable LLM skills with real output and pipeline previews you can launch in one tap.'
})
</script>

<template>
  <div class="emp">
    <div class="emp__wrap">
      <header class="emp__head">
        <div>
          <span class="br-meta emp__kicker">Portable Agent Skills · Built &amp; Tested</span>
          <div class="emp__title-row">
            <h1 class="emp__title br-display">Skills</h1>
            <span class="br-meta emp__count">{{ LLM_SKILLS.length }}</span>
          </div>
        </div>
        <p class="emp__sub">Watch real outputs, inspect how each skill runs step by step, and launch directly in your LLM.</p>
      </header>

      <div class="emp__list" role="list" aria-label="Skills catalogue">
        <article v-for="skill in LLM_SKILLS" :key="skill.slug" class="emp__row" role="listitem">
          <div class="emp__info">
            <div class="emp__top">
              <span class="br-meta emp__cat">{{ skill.tier }} · {{ skill.category }}</span>
              <NuxtLink :to="`/empower/${skill.slug}`" class="br-meta emp__more">Details →</NuxtLink>
            </div>
            <h2 class="emp__name br-display">
              <NuxtLink :to="`/empower/${skill.slug}`" class="emp__link">{{ skill.name }}</NuxtLink>
            </h2>
            <p class="emp__tag">{{ skill.tagline }}</p>
            <ul class="emp__hi">
              <li v-for="h in skill.highlights.slice(0, 3)" :key="h">{{ h }}</li>
            </ul>
            <div class="emp__launch">
              <EdSkillLaunchBar :skill="skill" />
            </div>
          </div>

          <div class="emp__preview">
            <EdSkillPreviewStage :skill="skill" />
          </div>
        </article>
      </div>
    </div>
  </div>
</template>

<style scoped>
.emp { background: var(--paper); color: var(--ink); padding: 22px var(--hub-gutter, 16px) 92px; }
.emp__wrap { max-width: 1120px; margin: 0 auto; display: grid; gap: 20px; }
.emp__head { display: grid; gap: 8px; }
.emp__kicker { color: var(--accent-text); display: block; margin-bottom: 4px; }
.emp__title-row { display: flex; align-items: baseline; gap: 10px; }
.emp__title { font-size: clamp(30px, 4.4vw, 48px); margin: 0; line-height: 1; }
.emp__count { color: var(--muted); }
.emp__sub { margin: 0; font: 400 15px/1.5 var(--font-ui); color: var(--muted); max-width: 62ch; }

.emp__list { display: grid; gap: 18px; }
.emp__row {
  padding: 20px;
  border-radius: 18px;
  background: var(--br-ink);
  color: var(--br-paper);
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1.12fr);
  gap: 20px;
  align-items: start;
}
@media (max-width: 880px) {
  .emp__row { grid-template-columns: 1fr; padding: 16px; gap: 16px; }
}
.emp__info { display: grid; align-content: start; gap: 10px; }
.emp__top { display: flex; justify-content: space-between; align-items: center; gap: 10px; }
.emp__cat { color: var(--br-sun); }
.emp__more { color: rgba(247, 241, 228, 0.78); text-decoration: none; }
.emp__more:hover { color: #FFD43B; }
.emp__name { font-size: clamp(26px, 3.2vw, 36px); margin: 0; line-height: 1.02; }
.emp__link { color: var(--br-paper); text-decoration: none; }
.emp__tag {
  margin: 0;
  font: 400 14.5px/1.48 var(--font-ui);
  color: rgba(247, 241, 228, 0.82);
}
.emp__hi {
  margin: 2px 0 4px;
  padding-left: 16px;
  display: grid;
  gap: 5px;
  font: 400 13px/1.4 var(--font-ui);
  color: rgba(247, 241, 228, 0.68);
}
.emp__launch { margin-top: 4px; }
.emp__preview { width: 100%; }
</style>
