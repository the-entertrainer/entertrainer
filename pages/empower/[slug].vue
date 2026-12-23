<script setup lang="ts">
import { getLlmSkill } from '~/content/skills'

const route = useRoute()
const found = computed(() => getLlmSkill(String(route.params.slug || '')))
if (!found.value) {
  throw createError({ statusCode: 404, statusMessage: 'Skill not found', fatal: true })
}
const skill = computed(() => found.value!)

useSeoMeta({
  title: () => `${skill.value.name} · Empower · Entertrainer`,
  description: () => skill.value.tagline,
  ogTitle: () => `${skill.value.name} · Entertrainer`,
  ogDescription: () => skill.value.tagline
})
</script>

<template>
  <div class="sk">
    <div class="sk__wrap">
      <NuxtLink to="/empower" class="sk__back br-meta">
        <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">
          <path d="M15 18l-6-6 6-6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" />
        </svg>
        <span>Empower</span>
      </NuxtLink>

      <header class="sk__head">
        <h1 class="sk__title">{{ skill.name }}</h1>
        <p class="sk__tag">{{ skill.tagline }}</p>
      </header>

      <EdSkillPreviewStage :skill="skill" />

      <div class="sk__launch">
        <EdSkillLaunchBar :skill="skill" />
      </div>
    </div>
  </div>
</template>

<style scoped>
.sk {
  min-height: calc(100dvh - 58px);
  background: var(--paper);
  color: var(--ink);
  padding: clamp(20px, 3vw, 34px) var(--shell-gutter) 84px;
}

.sk__wrap {
  max-width: 820px;
  margin: 0 auto;
  display: grid;
  gap: 18px;
}

.sk__back {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: var(--btn-h);
  padding: 0 14px 0 10px;
  border-radius: var(--r-pill);
  border: 1px solid var(--line-strong);
  background: var(--surface-elevated);
  color: var(--ink);
  text-decoration: none;
  justify-self: start;
  transition: border-color 0.16s ease, background-color 0.16s ease;
}
.sk__back:hover { border-color: var(--ink); background: var(--surface); }

.sk__head {
  display: grid;
  gap: 6px;
}

.sk__title {
  margin: 0;
  font: 700 clamp(28px, 4.5vw, 44px)/1.06 var(--font-mono);
  letter-spacing: -0.03em;
  color: var(--ink);
}

.sk__tag {
  margin: 0;
  font: 400 15.5px/1.5 var(--font-ui);
  color: var(--ink-soft);
}

.sk__launch {
  padding: 20px;
  border-radius: var(--r-card);
  background: var(--surface-elevated);
  border: 1px solid var(--line);
  box-shadow: var(--shadow-card);
  color: var(--ink);
}
</style>
