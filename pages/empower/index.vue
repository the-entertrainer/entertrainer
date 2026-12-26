<script setup lang="ts">
import { LLM_SKILLS } from '~/content/skills'

useSeoMeta({
  title: 'Empower · Rise 360 Block Studio & AI Skills · Entertrainer',
  description: 'Free Canva-like WYSIWYG code block creator for Articulate Rise 360 and portable AI skills for any assistant.'
})
</script>

<template>
  <div class="emp">
    <div class="emp__wrap">
      <header class="emp__head">
        <p class="br-meta emp__kicker">Empower · Rise 360 Studio &amp; {{ LLM_SKILLS.length }} AI skills</p>
        <h1 class="emp__title br-display">Design Rise code blocks visually, zero HTML needed</h1>
        <p class="emp__intro">Build custom interactive Articulate Rise 360 code blocks in a live WYSIWYG editor and copy in one click, or drop portable Markdown skills into any AI assistant.</p>
      </header>

      <section id="rise-studio" class="emp__rise" aria-label="Articulate Rise 360 Visual Code Block Studio">
        <ScRiseBlockStudio />
      </section>

      <section class="emp__skills" aria-label="Portable AI skills">
        <div class="emp__sec-head">
          <h2 class="br-display emp__sec-title">Portable AI Skills</h2>
          <span class="br-meta emp__sec-meta">Tool-agnostic SKILL.md · Works everywhere</span>
        </div>

        <div class="emp__list">
          <NuxtLink
            v-for="(skill, idx) in LLM_SKILLS"
            :key="skill.slug"
            :to="`/empower/${skill.slug}`"
            class="emp__row"
          >
            <div class="emp__thumb">
              <img :src="skill.preview.thumbGif" :alt="skill.name" width="320" height="180" loading="lazy" />
            </div>
            <div class="emp__body">
              <span class="br-meta emp__num">{{ String(idx + 1).padStart(2, '0') }} · SKILL.md</span>
              <h3 class="emp__name">{{ skill.name }}</h3>
              <p class="emp__tag">{{ skill.tagline }}</p>
              <span class="emp__cta">
                <span>Open skill</span>
                <EdSignalIcon name="arrow" />
              </span>
            </div>
          </NuxtLink>
        </div>
      </section>
    </div>
  </div>
</template>

<style scoped>
.emp {
  min-height: calc(100dvh - 58px);
  background: var(--paper);
  color: var(--ink);
  padding: clamp(20px, 3vw, 36px) var(--shell-gutter) 84px;
}

.emp__wrap {
  max-width: 1000px;
  margin: 0 auto;
  display: grid;
  gap: 32px;
}

.emp__head {
  display: grid;
  gap: 10px;
  padding-bottom: 20px;
  border-bottom: 2px solid var(--ink);
}
.emp__kicker { margin: 0; color: var(--cobalt); }
.emp__title { margin: 0; font-size: clamp(32px, 5.5vw, 52px); line-height: 0.98; color: var(--ink); text-wrap: balance; }
.emp__intro { margin: 0; color: var(--ink-soft); font: 400 16px/1.52 var(--font-ui); max-width: 58ch; }

.emp__rise {
  scroll-margin-top: 84px;
}

.emp__skills { display: grid; gap: 0; }
.emp__sec-head {
  display: flex;
  flex-wrap: wrap;
  align-items: baseline;
  justify-content: space-between;
  gap: 8px 12px;
  padding-bottom: 10px;
  border-bottom: 2px solid var(--ink);
}
.emp__sec-title { margin: 0; font-size: clamp(22px, 3.2vw, 28px); color: var(--ink); }
.emp__sec-meta { color: var(--muted); font-size: 11px; }

.emp__list { display: grid; }

.emp__row {
  display: grid;
  grid-template-columns: 240px 1fr;
  gap: 20px;
  align-items: center;
  padding: 20px 4px;
  border-bottom: 1px solid var(--line-strong);
  text-decoration: none;
  color: var(--ink);
  transition: background-color 0.18s ease, padding-inline 0.22s var(--br-ease);
}

.emp__row:hover {
  background: color-mix(in srgb, var(--accent) 12%, transparent);
  padding-inline: 12px;
}

.emp__thumb {
  aspect-ratio: 16 / 9;
  border-radius: 10px;
  background: var(--surface-sunken);
  border: 1px solid var(--line);
  overflow: hidden;
}

.emp__thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.emp__body {
  display: grid;
  gap: 6px;
  justify-items: start;
}

.emp__num { color: var(--muted); font-size: 10.5px; }
.emp__name { margin: 0; font: 700 clamp(18px, 2.4vw, 22px)/1.2 var(--font-mono); color: var(--accent-text); }
.emp__tag { margin: 0 0 6px; font: 400 15px/1.48 var(--font-ui); color: var(--ink-soft); max-width: 52ch; }

.emp__cta {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  min-height: 44px;
  padding: 0 18px;
  border-radius: var(--r-pill);
  background: var(--accent);
  color: var(--accent-ink);
  font: 700 13.5px/1 var(--font-ui);
}
.emp__cta :deep(.ps-icon) { width: 15px; height: 15px; }

@media (max-width: 680px) {
  .emp__row {
    grid-template-columns: 1fr;
    gap: 14px;
    padding: 18px 0;
  }
  .emp__row:hover { padding-inline: 0; }
}

@media (prefers-reduced-motion: reduce) {
  .emp__row { transition: none; }
}
html[data-reduce-motion="on"] .emp__row { transition: none; }
</style>
