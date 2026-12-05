<script setup lang="ts">
import { LLM_SKILLS } from '~/content/skills'

useSeoMeta({
  title: 'Empower · Any LLM Skills · Entertrainer',
  description: 'Portable skills for Claude, ChatGPT, Gemini, and Perplexity — launch any skill in one tap.',
  ogTitle: 'Empower · Any LLM Skills',
  ogDescription: 'Portable skills for any LLM, from basic to advanced.'
})

const tiers = [
  { level: '01 · Basic', title: 'Foundations', desc: 'Clear prompting and reliable first-pass answers.' },
  { level: '02 · Intermediate', title: 'Editorial & Workflows', desc: 'Style guides, document polish, and critique.' },
  { level: '03 · Advanced', title: 'Agent Systems', desc: 'Multi-step skills, audits, and tool pipelines.' }
]
</script>

<template>
  <div class="emp">
    <div class="emp__wrap">
      <header class="emp__head">
        <span class="br-meta emp__kicker">Empower · Any LLM Skills</span>
        <h1 class="emp__title br-display">Skills for any LLM.</h1>
        <p class="emp__dek">Open any skill directly in Claude, ChatGPT, Gemini, or Perplexity with one tap.</p>
      </header>

      <article v-for="skill in LLM_SKILLS" :key="skill.slug" class="emp__feat" data-fold-sheet data-tilt-3d>
        <div class="emp__feat-top">
          <span class="br-meta emp__badge">{{ skill.category }}</span>
          <NuxtLink :to="`/empower/${skill.slug}`" class="br-meta emp__detail">Details</NuxtLink>
        </div>
        <h2 class="emp__feat-title br-display">
          <NuxtLink :to="`/empower/${skill.slug}`" class="emp__feat-link">{{ skill.name }}</NuxtLink>
        </h2>
        <p class="emp__feat-desc">{{ skill.tagline }}</p>
        <EdSkillLaunchBar :skill="skill" />
      </article>

      <div class="emp__tiers">
        <article v-for="t in tiers" :key="t.level" class="emp__tier" data-tilt-3d>
          <span class="br-meta emp__lvl">{{ t.level }}</span>
          <h3 class="emp__name br-display">{{ t.title }}</h3>
          <p class="emp__sum">{{ t.desc }}</p>
        </article>
      </div>
    </div>
  </div>
</template>

<style scoped>
.emp { background: var(--paper); color: var(--ink); padding: 18px var(--hub-gutter, 16px) 84px; }
.emp__wrap { max-width: 960px; margin: 0 auto; display: grid; gap: 16px; }
.emp__kicker { color: var(--accent-text); display: block; margin-bottom: 6px; }
.emp__title { font-size: clamp(32px, 5.2vw, 56px); margin: 0; line-height: 0.96; }
.emp__dek { margin: 8px 0 0; font: 400 15px/1.45 var(--font-ui); color: var(--muted); }
.emp__feat {
  padding: 20px; border-radius: 16px;
  background: var(--br-ink); color: var(--br-paper);
  display: grid; gap: 12px;
}
.emp__feat-top { display: flex; justify-content: space-between; align-items: center; gap: 10px; }
.emp__badge { color: var(--br-sun); }
.emp__detail { color: rgba(247, 241, 228, 0.78); text-decoration: none; border-bottom: 1px solid currentColor; padding-bottom: 2px; }
.emp__detail:hover { color: #FFD43B; }
.emp__feat-title { font-size: clamp(28px, 4vw, 40px); margin: 0; }
.emp__feat-link { color: var(--br-paper); text-decoration: none; }
.emp__feat-desc { margin: 0; font: 400 14.5px/1.5 var(--font-ui); color: rgba(247, 241, 228, 0.82); max-width: 56ch; }
.emp__tiers { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }
@media (max-width: 720px) { .emp__tiers { grid-template-columns: 1fr; } }
.emp__tier { padding: 14px 16px; border-radius: 12px; background: var(--paper-2); border: 1px solid var(--line); display: grid; gap: 4px; }
.emp__lvl { color: var(--accent-text); }
.emp__name { font-size: 19px; margin: 0; }
.emp__sum { margin: 0; font: 400 13.5px/1.4 var(--font-ui); color: var(--muted); }
</style>
