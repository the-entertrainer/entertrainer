<script setup lang="ts">
import { LLM_SKILLS } from '~/content/skills'
const { hover, pop } = usePlayfulSfx()

useSeoMeta({
  title: 'Rise Studio & AI Skills · Entertrainer',
  description: 'Free visual WYSIWYG code block creator for Articulate Rise 360, plus portable AI skills for any model.'
})
</script>

<template>
  <div class="em">
    <section class="em-head" aria-label="Rise Code Block Studio introduction">
      <div class="em-head__copy">
        <span class="em-eyebrow">Plate II &middot; Free visual builder</span>
        <h1>Rise Code Block Studio</h1>
        <p>
          Design custom Articulate Rise 360 code blocks visually, without writing HTML or CSS. Start from a template, refine copy and color in real time, preview on phone or desktop, and copy the finished code in one click.
        </p>
      </div>
      <div class="em-head__art">
        <img
          src="/art/art-rise.jpg"
          alt="Watercolor illustration of translucent vellum layout cards, wooden ruler, mechanical pencil, and a curled golden snake"
          width="480"
          height="360"
        />
      </div>
    </section>

    <section id="rise-studio" class="em-studio" aria-label="Visual Rise 360 code block editor">
      <ScRiseBlockStudio />
    </section>

    <section id="portable-skills" class="em-skills" aria-label="Portable AI skills">
      <div class="em-skills__head">
        <span class="em-eyebrow">Plate IV &middot; {{ LLM_SKILLS.length }} portable SKILL.MD playbooks</span>
        <h2>Portable AI Skills</h2>
        <p>Tool-agnostic Markdown instructions you can drop into any assistant for clearer writing, visual explainers, and structured learning scripts.</p>
      </div>

      <div class="em-list">
        <NuxtLink
          v-for="(skill, idx) in LLM_SKILLS"
          :key="skill.slug"
          :to="`/empower/${skill.slug}`"
          class="em-row"
          @mouseenter="hover()"
          @click="pop()"
        >
          <span class="em-row__num">0{{ idx + 1 }}</span>
          <div class="em-row__thumb">
            <img :src="skill.preview.thumbGif" :alt="skill.name" width="240" height="135" loading="lazy" />
          </div>
          <div class="em-row__copy">
            <h3>{{ skill.name }}</h3>
            <p>{{ skill.tagline }}</p>
          </div>
          <span class="em-row__cta">Open &rarr;</span>
        </NuxtLink>
      </div>
    </section>
  </div>
</template>

<style scoped>
.em {
  max-width: 1120px;
  margin: 0 auto;
  padding: clamp(20px, 4vw, 40px) clamp(20px, 4.5vw, 40px) clamp(40px, 6vw, 64px);
  display: grid;
  gap: clamp(36px, 5vw, 60px);
}

.em-head {
  max-width: 980px;
  margin: 0 auto;
  width: 100%;
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
  gap: clamp(20px, 4vw, 48px);
  align-items: center;
}
.em-head__copy { display: grid; gap: 10px; }
.em-eyebrow {
  font-family: var(--font-sc-mono);
  font-size: 11px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #C23B65;
}
.em-head__copy h1 {
  margin: 0;
  font-family: var(--font-sc-display);
  font-weight: 500;
  font-size: clamp(34px, 5vw, 52px);
  line-height: 1.05;
  letter-spacing: -0.025em;
  color: #231C22;
}
.em-head__copy p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 15.5px;
  line-height: 1.65;
  color: #463E45;
  max-width: 50ch;
}
.em-head__art {
  display: grid;
  place-items: center;
  aspect-ratio: 4 / 3;
}
.em-head__art img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  mix-blend-mode: multiply;
  display: block;
}

.em-studio {
  scroll-margin-top: 24px;
  padding-top: 24px;
  border-top: 1px solid rgba(35, 28, 34, 0.12);
}

.em-skills {
  max-width: 980px;
  margin: 0 auto;
  width: 100%;
  display: grid;
  gap: 20px;
  scroll-margin-top: 24px;
  padding-top: 24px;
  border-top: 1px solid rgba(35, 28, 34, 0.12);
}
.em-skills__head { display: grid; gap: 6px; max-width: 58ch; }
.em-skills__head h2 {
  margin: 2px 0 0;
  font-family: var(--font-sc-display);
  font-weight: 500;
  font-size: clamp(28px, 4vw, 38px);
  letter-spacing: -0.02em;
  color: #231C22;
}
.em-skills__head p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 15px;
  line-height: 1.6;
  color: #655A63;
}

.em-list { display: grid; border-top: 1px solid rgba(35, 28, 34, 0.14); }
.em-row {
  display: grid;
  grid-template-columns: 32px 156px minmax(0, 1fr) auto;
  gap: 12px 20px;
  align-items: center;
  padding: 18px 4px;
  border-bottom: 1px solid rgba(35, 28, 34, 0.14);
  text-decoration: none;
  color: #231C22;
  transition: padding-inline 0.25s var(--sc-ease), color 0.2s ease;
}
.em-row:hover { padding-inline: 12px 2px; color: #C23B65; }
.em-row__num {
  font-family: var(--font-sc-mono);
  font-size: 11px;
  color: #C23B65;
  opacity: 0.8;
}
.em-row__thumb {
  aspect-ratio: 16 / 9;
  border-radius: 8px;
  overflow: hidden;
  border: 1px solid rgba(35, 28, 34, 0.12);
  background: #F6ECEE;
}
.em-row__thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.em-row__copy { display: grid; gap: 3px; min-width: 0; }
.em-row__copy h3 {
  margin: 0;
  font-family: var(--font-sc-mono);
  font-size: 15px;
  font-weight: 500;
}
.em-row__copy p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 13.5px;
  line-height: 1.5;
  color: #655A63;
}
.em-row__cta {
  font-family: var(--font-sc-body);
  font-size: 13px;
  font-weight: 500;
  white-space: nowrap;
  opacity: 0.72;
}
.em-row:hover .em-row__cta { opacity: 1; }

@media (max-width: 760px) {
  .em-head { grid-template-columns: 1fr; }
  .em-row { grid-template-columns: 1fr; gap: 10px; }
  .em-row__num { display: none; }
  .em-row__thumb { width: min(100%, 240px); }
}
</style>
