<script setup lang="ts">
import { LLM_SKILLS } from '~/content/skills'

useSeoMeta({
  title: 'Empower — Any LLM Skills · Entertrainer',
  description: 'Universal skills for Claude, ChatGPT, Gemini, and Perplexity — from Basic to Advanced — with one-click preset prompt launchers.',
  ogTitle: 'Empower — Any LLM Skills · Entertrainer',
  ogDescription: 'Universal skills for Claude, ChatGPT, Gemini, and Perplexity with one-click launchers.',
  ogUrl: 'https://www.entertrainer.in/empower'
})

const tiers = [
  { level: '01 · Basic', title: 'Everyday Clarity', desc: 'Crisp prompts and reusable habits for daily emails, notes, and quick summaries.' },
  { level: '02 · Intermediate', title: 'Editorial & Workflow Craft', desc: 'Style-guide editors like master-chief, structured briefs, and clean document polish.' },
  { level: '03 · Advanced', title: 'Multi-Step Systems', desc: 'Reusable playbooks, rubrics, and research pipelines portable across any LLM.' }
]
</script>

<template>
  <FoldPressSheet
    folio="A3 Empower"
    ear-left-label="Section · A3"
    ear-left-val="Empower"
    ear-left-sub="Any LLM Skills"
    ear-right-label="Compatible"
    ear-right-val="Claude · GPT · Gemini"
    ear-right-sub="One-Click Launch"
  >
    <div class="half--top">
      <section v-for="skill in LLM_SKILLS" :key="skill.slug" class="band emp-lead">
        <div class="emp-lead__copy">
          <p class="band__kicker"><i aria-hidden="true" /> {{ skill.tier }} · {{ skill.category }}</p>
          <h2 class="band__hed">
            <NuxtLink :to="`/empower/${skill.slug}`" class="emp-lead__link">{{ skill.name }}</NuxtLink>
          </h2>
          <p class="band__deck">{{ skill.summary }}</p>
          <NuxtLink :to="`/empower/${skill.slug}`" class="fold-cta fold-cta--ghost">
            <span>Inspect full skill sheet</span>
            <svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /></svg>
          </NuxtLink>
        </div>
        <div class="emp-lead__panel band__col-rule">
          <div class="emp-launch-card" data-tilt-3d>
            <EdSkillLaunchBar :skill="skill" />
          </div>
        </div>
      </section>
    </div>

    <div class="fold" aria-hidden="true" />

    <div class="half--low">
      <section class="band emp-tiers" data-fold-sheet aria-label="Skill progression tiers">
        <article
          v-for="(t, i) in tiers"
          :key="t.level"
          class="emp-tier"
          :class="{ 'band__col-rule': i > 0 }"
          data-tilt-3d
        >
          <p class="band__kicker"><i aria-hidden="true" /> {{ t.level }}</p>
          <h3 class="band__hed band__hed--sm">{{ t.title }}</h3>
          <p class="band__deck">{{ t.desc }}</p>
        </article>
      </section>
    </div>
  </FoldPressSheet>
</template>

<style scoped>
.emp-lead__copy { grid-column: span 3; display: flex; flex-direction: column; justify-content: center; }
.emp-lead__link { color: inherit; text-decoration: none; }
.emp-lead__link:hover { text-decoration: underline; text-underline-offset: 6px; }
.emp-lead__panel { grid-column: span 3; display: flex; align-items: center; }
.emp-launch-card {
  width: 100%;
  background: var(--fold-paper-shade);
  color: var(--ink);
  padding: 20px;
  border-radius: 0;
  border: 1px solid var(--fold-rule);
}
.emp-tier { grid-column: span 2; }

@media (max-width: 1020px) {
  .emp-lead__copy, .emp-lead__panel { grid-column: span 4; }
  .emp-tier { grid-column: span 4; }
}
@media (max-width: 680px) {
  .emp-lead__copy, .emp-lead__panel, .emp-tier { grid-column: span 2; }
}
</style>
