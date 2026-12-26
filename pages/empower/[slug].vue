<script setup lang="ts">
import { getLlmSkill } from '~/content/skills'

const route = useRoute()
const { isNight } = useStudioMood()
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
  <GameRoomShell
    room="workshop"
    speaker="Archivist"
    :companion-tip="`Tome open: ${skill.name}. Drop its Markdown directly into your workflow.`"
  >
    <div class="sk">
      <div class="sk__wrap">
        <NuxtLink to="/empower#portable-skills" class="sk__back br-meta">
          <EdSignalIcon name="arrow-left" />
          <span>Workshop Shelf</span>
        </NuxtLink>

        <header class="sk__head">
          <p class="br-meta sk__kicker">Portable SKILL.md</p>
          <h1 class="sk__title">{{ skill.name }}</h1>
          <p class="sk__tag">{{ skill.tagline }}</p>
        </header>

        <EdSkillPreviewStage :skill="skill" />

        <div class="sk__launch">
          <EdSkillLaunchBar :skill="skill" />
        </div>
      </div>
    </div>
  </GameRoomShell>
</template>

<style scoped>
.sk {
  padding: clamp(6px, 2vw, 18px) var(--shell-gutter) 20px;
}

.sk__wrap {
  max-width: 840px;
  margin: 0 auto;
  padding: clamp(18px, 3vw, 28px);
  border-radius: 22px;
  background: #FFF9EE;
  color: #18141E;
  border: 3.5px solid #18141E;
  box-shadow: 0 9px 0 #18141E;
  display: grid;
  gap: 20px;
}

.sk__back {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 44px;
  padding: 0 14px 0 10px;
  border-radius: var(--r-pill);
  border: 1px solid var(--line-strong);
  background: var(--paper);
  color: var(--ink);
  text-decoration: none;
  justify-self: start;
  transition: border-color 0.16s ease, background-color 0.16s ease;
}
.sk__back :deep(.ps-icon) { width: 15px; height: 15px; }
.sk__back:hover { border-color: var(--ink); background: var(--surface); }

.sk__head {
  display: grid;
  gap: 6px;
  padding-bottom: 14px;
  border-bottom: 2px solid var(--ink);
}
.sk__kicker { margin: 0; color: var(--accent-text); }

.sk__title {
  margin: 0;
  font: 700 clamp(26px, 4.8vw, 44px)/1.06 var(--font-mono);
  letter-spacing: -0.03em;
  color: var(--ink);
}

.sk__tag {
  margin: 0;
  font: 400 16px/1.5 var(--font-ui);
  color: var(--ink-soft);
}

.sk__launch {
  padding: 20px;
  border-radius: var(--r-panel);
  background: var(--surface);
  border: 1px solid var(--line-strong);
  color: var(--ink);
}

@media (prefers-reduced-motion: reduce) {
  .sk__back { transition: none; }
}
html[data-reduce-motion="on"] .sk__back { transition: none; }
</style>
