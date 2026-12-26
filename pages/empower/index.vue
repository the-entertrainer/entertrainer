<script setup lang="ts">
import { LLM_SKILLS } from '~/content/skills'
const { hover, pop } = usePlayfulSfx()
const { isNight } = useStudioMood()

useSeoMeta({
  title: 'Rise Studio & AI Skills · Entertrainer',
  description: 'Free visual WYSIWYG code block creator for Articulate Rise 360, plus portable AI skills for any model.'
})
</script>

<template>
  <ScSpatialStage
    mascot-tip="Build Articulate Rise 360 blocks visually, or grab a portable AI skill."
    guide-art="/art/art-skills.png"
    guide-alt="Portable AI skills playbooks"
  >
    <div class="em" :class="{ 'is-night': isNight }">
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
            src="/art/art-rise.png"
            alt="Illustration of translucent vellum layout cards, wooden ruler, mechanical pencil, and a curled golden snake"
            width="527"
            height="459"
          />
        </div>
      </section>

      <section id="rise-studio" class="em-studio" aria-label="Visual Rise 360 code block editor">
        <div class="em-studio-shell">
          <ScRiseBlockStudio />
        </div>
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
              <img :src="skill.preview.thumbGif" :alt="skill.name" width="240" height="135" />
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
  </ScSpatialStage>
</template>

<style scoped>
.em {
  max-width: 1140px;
  margin: 0 auto;
  padding: clamp(18px, 3.5vw, 36px) clamp(16px, 4.5vw, 36px) 36px;
  display: grid;
  gap: clamp(32px, 5vw, 52px);
}

.em-head {
  max-width: 1000px;
  margin: 0 auto;
  width: 100%;
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(0, 0.85fr);
  gap: clamp(20px, 4vw, 44px);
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
.em.is-night .em-eyebrow { color: #FFD43B; }
.em-head__copy h1 {
  margin: 0;
  font-family: 'Anton', var(--font-sc-display), sans-serif;
  font-weight: 400;
  font-size: clamp(40px, 5.4vw, 60px);
  line-height: 0.98;
  letter-spacing: -0.015em;
  color: #18141E;
}
.em.is-night .em-head__copy h1 { color: #FFFFFF; }
.em-head__copy p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 16px;
  line-height: 1.65;
  color: #362C33;
  max-width: 50ch;
}
.em.is-night .em-head__copy p { color: #E2D9EE; }
.em-head__art {
  display: grid;
  place-items: center;
  aspect-ratio: 4 / 3;
}
.em-head__art img {
  width: 88%;
  height: 88%;
  object-fit: contain;
  display: block;
  filter: drop-shadow(0 14px 20px rgba(24, 20, 30, 0.18));
  animation: em-float 5.2s ease-in-out infinite;
}

.em-studio {
  scroll-margin-top: 24px;
}
.em-studio-shell {
  padding: clamp(10px, 2vw, 18px);
  border-radius: 24px;
  background: #FFFDFC;
  color: #18141E;
  border: 3px solid #18141E;
  box-shadow: 0 9px 0 #18141E;
}
.em.is-night .em-studio-shell {
  border-color: rgba(255, 255, 255, 0.25);
  box-shadow: 0 9px 0 #09070E;
}

.em-skills {
  max-width: 1000px;
  margin: 0 auto;
  width: 100%;
  display: grid;
  gap: 20px;
  scroll-margin-top: 24px;
}
.em-skills__head { display: grid; gap: 6px; max-width: 58ch; }
.em-skills__head h2 {
  margin: 2px 0 0;
  font-family: 'Anton', var(--font-sc-display), sans-serif;
  font-weight: 400;
  font-size: clamp(30px, 4.2vw, 42px);
  letter-spacing: -0.01em;
  color: #18141E;
}
.em.is-night .em-skills__head h2 { color: #FFFFFF; }
.em-skills__head p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 15px;
  line-height: 1.6;
  color: #362C33;
}
.em.is-night .em-skills__head p { color: #C5B9D6; }

.em-list { display: grid; gap: 12px; }
.em-row {
  display: grid;
  grid-template-columns: 32px 156px minmax(0, 1fr) auto;
  gap: 12px 20px;
  align-items: center;
  padding: 14px 18px;
  border-radius: 16px;
  background: #FFFDFC;
  border: 2.5px solid #18141E;
  box-shadow: 0 5px 0 #18141E;
  text-decoration: none;
  color: #18141E;
  transition: transform 0.22s cubic-bezier(0.34, 1.56, 0.64, 1), border-color 0.2s ease;
}
.em.is-night .em-row {
  background: #272238;
  color: #FDF4F5;
  border-color: rgba(255, 255, 255, 0.2);
  box-shadow: 0 5px 0 #09070E;
}
.em-row:hover { transform: translateY(-3px); border-color: #C23B65; }
.em.is-night .em-row:hover { border-color: #FFD43B; }
.em-row__num {
  font-family: var(--font-sc-mono);
  font-size: 11px;
  font-weight: 700;
  color: #C23B65;
}
.em.is-night .em-row__num { color: #FFD43B; }
.em-row__thumb {
  aspect-ratio: 16 / 9;
  border-radius: 10px;
  overflow: hidden;
  border: 2px solid #18141E;
  background: #F6ECEE;
}
.em-row__thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.em-row__copy { display: grid; gap: 3px; min-width: 0; }
.em-row__copy h3 {
  margin: 0;
  font-family: var(--font-sc-mono);
  font-size: 15px;
  font-weight: 700;
}
.em-row__copy p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 13.5px;
  line-height: 1.5;
  color: #463E45;
}
.em.is-night .em-row__copy p { color: #C5B9D6; }
.em-row__cta {
  font-family: var(--font-sc-body);
  font-size: 13px;
  font-weight: 700;
  white-space: nowrap;
  color: #C23B65;
}
.em.is-night .em-row__cta { color: #FFD43B; }

@keyframes em-float { 0%, 100% { translate: 0 0; } 50% { translate: 0 -8px; } }

@media (max-width: 760px) {
  .em-head { grid-template-columns: 1fr; }
  .em-row { grid-template-columns: 1fr; gap: 10px; }
  .em-row__num { display: none; }
  .em-row__thumb { width: min(100%, 240px); }
}
@media (prefers-reduced-motion: reduce) {
  .em-head__art img { animation: none !important; }
}
html[data-reduce-motion="on"] .em-head__art img { animation: none !important; }
</style>
