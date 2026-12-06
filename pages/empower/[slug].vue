<script setup lang="ts">
import { getLlmSkill, LLM_SKILLS } from '~/content/skills'

const route = useRoute()
const skill = computed(() => getLlmSkill(String(route.params.slug || '')) ?? LLM_SKILLS[0]!)

useSeoMeta({
  title: () => `${skill.value.name} · Empower · Entertrainer`,
  description: () => skill.value.tagline,
  ogTitle: () => `${skill.value.name} · Any LLM Skill`,
  ogDescription: () => skill.value.tagline
})
</script>

<template>
  <div class="sk">
    <div class="sk__wrap">
      <NuxtLink to="/empower" class="sk__back br-meta">
        <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">
          <path d="M15 18l-6-6 6-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
        </svg>
        <span>All skills</span>
      </NuxtLink>

      <header class="sk__head">
        <span class="br-meta sk__kicker">{{ skill.tier }} · {{ skill.category }}</span>
        <h1 class="sk__title br-display">{{ skill.name }}</h1>
        <p class="sk__desc">{{ skill.description }}</p>
      </header>

      <div class="sk__showcase">
        <EdSkillPreviewStage :skill="skill" />
      </div>

      <div class="sk__launch">
        <EdSkillLaunchBar :skill="skill" />
      </div>

      <section class="sk__box" aria-label="What this skill does">
        <p class="br-meta sk__box-h">What it does</p>
        <ul class="sk__list">
          <li v-for="h in skill.highlights" :key="h">{{ h }}</li>
        </ul>
      </section>
    </div>
  </div>
</template>

<style scoped>
.sk { background: var(--paper); color: var(--ink); padding: 18px var(--hub-gutter, 16px) 84px; }
.sk__wrap { max-width: 920px; margin: 0 auto; display: grid; gap: 18px; }
.sk__back { display: inline-flex; align-items: center; gap: 6px; color: var(--ink); text-decoration: none; justify-self: start; }
.sk__kicker { color: var(--accent-text); display: block; margin-bottom: 6px; }
.sk__title { font-size: clamp(34px, 5vw, 56px); margin: 0; line-height: 0.96; }
.sk__desc { margin: 10px 0 0; font: 400 15.5px/1.55 var(--font-ui); color: var(--muted); max-width: 62ch; }
.sk__showcase { width: 100%; }
.sk__launch { padding: 20px; border-radius: 16px; background: var(--br-ink); color: var(--br-paper); }
.sk__box { padding: 18px 20px; border-radius: 14px; background: var(--paper-2); border: 1px solid var(--line); }
.sk__box-h { color: var(--muted); margin: 0 0 10px; }
.sk__list { margin: 0; padding-left: 18px; display: grid; gap: 8px; font: 400 14.5px/1.45 var(--font-ui); }
</style>
