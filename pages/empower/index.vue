<script setup lang="ts">
useSeoMeta({
  title: 'Empower · Any LLM Skills · Entertrainer',
  description: 'Practical skills for any LLM — Claude, ChatGPT, or Gemini — from basic everyday workflows to advanced systems.',
  ogTitle: 'Empower · Any LLM Skills',
  ogDescription: 'Universal LLM skills from basic to advanced.'
})

const tiers = [
  {
    level: '01 · Basic',
    title: 'Foundations',
    summary: 'Clear prompting, context framing, and getting reliable answers on the first try with any LLM.'
  },
  {
    level: '02 · Intermediate',
    title: 'Everyday Workflows',
    summary: 'Structured critique, research synthesis, document drafting, and repeatable personal templates.'
  },
  {
    level: '03 · Advanced',
    title: 'Systems & Agent Skills',
    summary: 'Reusable skill packages, verification gates, multi-step pipelines, and custom tool orchestration.'
  }
]
</script>

<template>
  <div class="emp">
    <div class="emp__wrap">
      <header class="emp__head">
        <span class="br-meta emp__kicker">Empower · Any LLM</span>
        <h1 class="emp__title br-display">Skills for any LLM.</h1>
        <p class="emp__dek">Practical, portable skills that work across Claude, ChatGPT, and Gemini — from basic habits to advanced workflows. Curated skill packs are landing here next.</p>
      </header>

      <div class="emp__tiers">
        <article v-for="t in tiers" :key="t.level" class="emp__tier">
          <span class="br-meta emp__lvl">{{ t.level }}</span>
          <h2 class="emp__name br-display">{{ t.title }}</h2>
          <p class="emp__sum">{{ t.summary }}</p>
        </article>
      </div>
    </div>
  </div>
</template>

<style scoped>
.emp { background: var(--paper); color: var(--ink); min-height: calc(100dvh - var(--nav-h, 55px)); padding: clamp(28px, 5vw, 56px) var(--hub-gutter, 21px) 96px; }
.emp__wrap { max-width: 1080px; margin: 0 auto; }
.emp__kicker { color: var(--accent-text); display: block; margin-bottom: 10px; }
.emp__title { font-size: clamp(42px, 6.4vw, 84px); margin: 0; line-height: 0.96; }
.emp__dek { margin: 16px 0 40px; max-width: 52ch; font: 400 18px/1.55 var(--font-ui); color: var(--muted); }
.emp__tiers { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 18px; }
@media (max-width: 820px) { .emp__tiers { grid-template-columns: 1fr; } }
.emp__tier {
  padding: 26px; border-radius: 14px;
  background: var(--paper-2); border: 1px solid var(--line-strong);
  display: grid; gap: 10px; align-content: start;
}
.emp__lvl { color: var(--accent-text); }
.emp__name { font-size: 28px; margin: 0; }
.emp__sum { margin: 0; font: 400 15px/1.55 var(--font-ui); color: var(--muted); }
</style>
