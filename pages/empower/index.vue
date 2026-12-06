<script setup lang="ts">
import { LLM_SKILLS } from '~/content/skills'

useSeoMeta({
  title: 'Empower · Skills Catalogue · Entertrainer',
  description: 'Portable LLM skills with silent preview thumbnails and one-tap launch.',
  ogTitle: 'Empower · Skills Catalogue',
  ogDescription: 'Portable LLM skills with silent preview thumbnails and one-tap launch.'
})

const openSlug = ref<string | null>(null)

function toggle(slug: string) {
  openSlug.value = openSlug.value === slug ? null : slug
}
</script>

<template>
  <div class="emp">
    <div class="emp__wrap">
      <header class="emp__head">
        <div>
          <span class="br-meta emp__kicker">Portable Agent Skills · Tap to expand</span>
          <div class="emp__title-row">
            <h1 class="emp__title br-display">Skills</h1>
            <span class="br-meta emp__count">{{ LLM_SKILLS.length }}</span>
          </div>
        </div>
      </header>

      <div class="emp__list" role="list" aria-label="Skills catalogue">
        <article
          v-for="skill in LLM_SKILLS"
          :key="skill.slug"
          class="emp__item"
          :class="{ 'is-open': openSlug === skill.slug }"
          role="listitem"
        >
          <button
            type="button"
            class="emp__summary"
            :aria-expanded="openSlug === skill.slug"
            :aria-controls="`skill-panel-${skill.slug}`"
            @click="toggle(skill.slug)"
          >
            <img
              :src="skill.preview.thumbGif"
              :alt="`${skill.name} silent preview`"
              class="emp__thumb"
              loading="lazy"
              decoding="async"
            >
            <div class="emp__meta">
              <span class="br-meta emp__cat">{{ skill.tier }} · {{ skill.category }}</span>
              <h2 class="emp__name br-display">{{ skill.name }}</h2>
              <p class="emp__tag">{{ skill.tagline }}</p>
            </div>
            <span class="emp__chev" aria-hidden="true">
              <svg viewBox="0 0 24 24" width="18" height="18">
                <path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" />
              </svg>
            </span>
          </button>

          <div
            v-if="openSlug === skill.slug"
            :id="`skill-panel-${skill.slug}`"
            class="emp__body"
          >
            <div class="emp__info">
              <ul class="emp__hi">
                <li v-for="h in skill.highlights" :key="h">{{ h }}</li>
              </ul>
              <EdSkillLaunchBar :skill="skill" />
              <NuxtLink :to="`/empower/${skill.slug}`" class="br-meta emp__full">
                Open dedicated page →
              </NuxtLink>
            </div>
            <div class="emp__stage">
              <EdSkillPreviewStage :skill="skill" />
            </div>
          </div>
        </article>
      </div>
    </div>
  </div>
</template>

<style scoped>
.emp { background: var(--paper); color: var(--ink); padding: 20px var(--hub-gutter, 16px) 92px; }
.emp__wrap { max-width: 980px; margin: 0 auto; display: grid; gap: 16px; }
.emp__head { display: grid; gap: 6px; }
.emp__kicker { color: var(--accent-text); display: block; margin-bottom: 4px; }
.emp__title-row { display: flex; align-items: baseline; gap: 10px; }
.emp__title { font-size: clamp(28px, 4.2vw, 44px); margin: 0; line-height: 1; }
.emp__count { color: var(--muted); }

.emp__list { display: grid; gap: 10px; }
.emp__item {
  border-radius: 16px;
  background: var(--br-ink);
  color: var(--br-paper);
  border: 1px solid rgba(255, 255, 255, 0.08);
  overflow: hidden;
  transition: border-color 0.18s ease;
}
.emp__item:hover,
.emp__item.is-open {
  border-color: rgba(255, 212, 59, 0.45);
}

.emp__summary {
  width: 100%;
  padding: 12px 16px;
  border: 0;
  background: transparent;
  color: inherit;
  text-align: left;
  cursor: pointer;
  display: grid;
  grid-template-columns: 112px minmax(0, 1fr) 28px;
  gap: 14px;
  align-items: center;
}
@media (max-width: 600px) {
  .emp__summary {
    grid-template-columns: 88px minmax(0, 1fr) 24px;
    padding: 10px 12px;
    gap: 10px;
  }
}

.emp__thumb {
  width: 112px;
  height: 64px;
  object-fit: cover;
  border-radius: 9px;
  background: #0B0B0D;
  border: 1px solid rgba(255, 255, 255, 0.16);
  display: block;
}
@media (max-width: 600px) {
  .emp__thumb { width: 88px; height: 52px; }
}

.emp__meta { display: grid; gap: 3px; min-width: 0; }
.emp__cat { color: var(--br-sun); font-size: 10.5px; }
.emp__name { font-size: clamp(20px, 2.5vw, 26px); margin: 0; line-height: 1.05; color: var(--br-paper); }
.emp__tag {
  margin: 0;
  font: 400 13.5px/1.35 var(--font-ui);
  color: rgba(247, 241, 228, 0.74);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.emp__chev {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  color: rgba(247, 241, 228, 0.65);
  transition: transform 0.2s ease, color 0.15s ease;
}
.emp__item.is-open .emp__chev {
  transform: rotate(180deg);
  color: #FFD43B;
}

.emp__body {
  padding: 4px 16px 18px;
  border-top: 1px solid rgba(255, 255, 255, 0.08);
  display: grid;
  grid-template-columns: minmax(0, 0.95fr) minmax(0, 1.15fr);
  gap: 18px;
  align-items: start;
}
@media (max-width: 820px) {
  .emp__body {
    grid-template-columns: 1fr;
    padding: 8px 12px 16px;
    gap: 14px;
  }
}

.emp__info { display: grid; gap: 12px; padding-top: 10px; }
.emp__hi {
  margin: 0;
  padding-left: 16px;
  display: grid;
  gap: 6px;
  font: 400 13.5px/1.4 var(--font-ui);
  color: rgba(247, 241, 228, 0.78);
}
.emp__full {
  color: rgba(247, 241, 228, 0.72);
  text-decoration: none;
  justify-self: start;
}
.emp__full:hover { color: #FFD43B; }
.emp__stage { padding-top: 10px; }
</style>
