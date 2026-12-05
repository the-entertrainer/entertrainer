<script setup lang="ts">
import { LLM_SKILLS } from '~/content/skills'

const route = useRoute()
const slug = computed(() => String(route.params.slug || ''))
const skill = computed(() => LLM_SKILLS.find((s) => s.slug === slug.value) ?? LLM_SKILLS[0])

useSeoMeta({
  title: () => `${skill.value.name} — Empower · Entertrainer`,
  description: () => skill.value.summary,
  ogTitle: () => `${skill.value.name} — Any LLM Skill`,
  ogDescription: () => skill.value.summary,
  ogUrl: () => `https://www.entertrainer.in/empower/${skill.value.slug}`
})
</script>

<template>
  <FoldPressSheet folio="A3.1 Skill Sheet" :show-flag="false">
    <section class="band sk">
      <div class="sk__bar">
        <NuxtLink to="/empower" class="sk__back">
          <svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /></svg>
          <span>All Empower Skills</span>
        </NuxtLink>
        <span class="sk__meta">{{ skill.tier }} · {{ skill.category }}</span>
      </div>

      <div class="sk__copy">
        <h1 class="band__hed">{{ skill.name }}</h1>
        <p class="band__deck">{{ skill.summary }}</p>
        <div class="sk__launch" data-tilt-3d>
          <EdSkillLaunchBar :skill="skill" />
        </div>
      </div>

      <div class="sk__prompt band__col-rule">
        <p class="band__kicker"><i aria-hidden="true" /> Preset Starter Prompt</p>
        <pre class="sk__code">{{ skill.starterPrompt }}</pre>
      </div>
    </section>
  </FoldPressSheet>
</template>

<style scoped>
.sk { padding-top: 16px; }
.sk__bar {
  grid-column: 1 / -1;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  padding-bottom: 10px;
  border-bottom: 1px solid var(--fold-rule);
}
.sk__back {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  text-decoration: none;
  color: var(--ink);
  font: 700 11px/1 var(--font-mono);
  letter-spacing: 0.08em;
  text-transform: uppercase;
}
.sk__meta {
  font: 600 11px/1 var(--font-mono);
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--muted);
}
.sk__copy { grid-column: span 3; }
.sk__launch {
  background: var(--fold-paper-shade);
  color: var(--ink);
  padding: 18px;
  border-radius: 0;
  border: 1px solid var(--fold-rule);
}
.sk__prompt { grid-column: span 3; }
.sk__code {
  margin: 0;
  padding: 16px;
  border: 1px solid var(--fold-rule);
  border-radius: 3px;
  background: var(--fold-paper-shade);
  font: 400 13px/1.55 var(--font-mono);
  white-space: pre-wrap;
  word-break: break-word;
  color: var(--ink);
}

@media (max-width: 1020px) {
  .sk__copy, .sk__prompt { grid-column: span 4; }
}
@media (max-width: 680px) {
  .sk__copy, .sk__prompt { grid-column: span 2; }
}
</style>
