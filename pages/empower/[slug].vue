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
  background: var(--paper);
  color: var(--ink);
  padding: clamp(18px, 3vw, 32px) clamp(16px, 3vw, 28px) 84px;
}

.sk__wrap {
  max-width: 820px;
  margin: 0 auto;
  display: grid;
  gap: 16px;
}

.sk__back {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  color: var(--muted);
  text-decoration: none;
  justify-self: start;
}
.sk__back:hover { color: var(--ink); }

.sk__head {
  display: grid;
  gap: 4px;
}

.sk__title {
  margin: 0;
  font: 800 clamp(28px, 4.5vw, 44px)/1.05 var(--font-mono);
  letter-spacing: -0.03em;
}

.sk__tag {
  margin: 0;
  font: 400 15px/1.45 var(--font-ui);
  color: var(--muted);
}

.sk__launch {
  padding: 18px;
  border-radius: 14px;
  background: var(--br-ink);
  color: var(--br-paper);
}
</style>
