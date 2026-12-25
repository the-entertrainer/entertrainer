<script setup lang="ts">
import { LLM_SKILLS } from '~/content/skills'
const { hover, pop } = usePlayfulSfx()

useSeoMeta({
  title: 'Rise Code Block Studio & AI Skills · Entertrainer',
  description: 'Free Canva-like visual WYSIWYG builder for Articulate Rise 360 custom code blocks, plus portable AI skills.'
})
</script>

<template>
  <div class="sc-pg">
    <section class="sc-pg__hero sc-pg__hero--sky">
      <div class="sc-pg__hero-copy">
        <span class="sc-badge" style="background: #8FCAF0;">FREE WEB APP &middot; NO HTML NEEDED</span>
        <h1>Rise Code Block Studio</h1>
        <p>Design custom Articulate Rise 360 code blocks visually like Canva. Pick a starting template, edit text and colors live, preview on mobile, and copy the entire code in one click.</p>
      </div>
      <div class="sc-pg__hero-art">
        <img src="/art/card-storyline.jpg" alt="Illustrated Articulate Rise interactive block builder cards with smiling golden snake" width="480" height="360" />
      </div>
    </section>

    <section id="rise-studio" class="sc-studio-frame">
      <ScRiseBlockStudio />
    </section>

    <section id="portable-skills" class="sc-list-sec">
      <div class="sc-skills-head">
        <div>
          <span class="sc-badge" style="background: #FFD43B;">{{ LLM_SKILLS.length }} PORTABLE SKILL.MD</span>
          <h2>Portable AI Skills</h2>
        </div>
        <div class="sc-skills-art">
          <img src="/art/card-skills.jpg" alt="Friendly pastel robot handing out AI skill scrolls" width="220" height="165" />
        </div>
      </div>

      <div class="sc-sk-grid">
        <NuxtLink
          v-for="(skill, idx) in LLM_SKILLS"
          :key="skill.slug"
          :to="`/empower/${skill.slug}`"
          class="sc-sk-card"
          @mouseenter="hover()"
          @click="pop()"
        >
          <span class="sc-sk-num">0{{ idx + 1 }}</span>
          <div class="sc-sk-thumb">
            <img :src="skill.preview.thumbGif" :alt="skill.name" width="320" height="180" loading="lazy" />
          </div>
          <div class="sc-sk-body">
            <h3>{{ skill.name }}</h3>
            <p>{{ skill.tagline }}</p>
            <span class="sc-sk-cta">Open skill &rarr;</span>
          </div>
        </NuxtLink>
      </div>
    </section>
  </div>
</template>

<style scoped>
.sc-pg { max-width: 1240px; margin: 0 auto; padding: clamp(20px, 4vw, 40px) clamp(16px, 4vw, 36px) 56px; display: grid; gap: 36px; }
.sc-pg__hero {
  border: 2.5px solid #1F1D2B; box-shadow: 0 7px 0 #1F1D2B; border-radius: 28px;
  padding: clamp(20px, 3.5vw, 32px); display: grid; grid-template-columns: 1.2fr 0.8fr; gap: 24px; align-items: center;
}
.sc-pg__hero--sky { background: #E6F5FE; }
.sc-pg__hero-copy { display: grid; justify-items: start; gap: 10px; }
.sc-pg__hero-copy h1 { margin: 0; font-family: var(--font-sc-display); font-size: clamp(32px, 5vw, 50px); line-height: 1.02; color: #1F1D2B; }
.sc-pg__hero-copy p { margin: 0; font-family: var(--font-sc-body); font-size: 16px; line-height: 1.5; color: #3E3A52; max-width: 52ch; }
.sc-pg__hero-art { aspect-ratio: 4 / 3; border-radius: 20px; overflow: hidden; border: 2px solid #1F1D2B; background: #FFF8F3; }
.sc-pg__hero-art img { width: 100%; height: 100%; object-fit: cover; display: block; }

.sc-badge { display: inline-flex; padding: 5px 12px; border-radius: 999px; border: 2px solid #1F1D2B; font-family: var(--font-sc-mono); font-size: 10.5px; font-weight: 600; color: #1F1D2B; }

.sc-studio-frame {
  background: #FFFFFF; border: 2.5px solid #1F1D2B; box-shadow: 0 7px 0 #1F1D2B;
  border-radius: 26px; padding: clamp(14px, 2.5vw, 24px); overflow: hidden;
}

.sc-list-sec { display: grid; gap: 20px; }
.sc-skills-head { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 16px; }
.sc-skills-head h2 { margin: 8px 0 0; font-family: var(--font-sc-display); font-size: clamp(26px, 3.8vw, 38px); }
.sc-skills-art { width: 180px; aspect-ratio: 4 / 3; border-radius: 18px; overflow: hidden; border: 2px solid #1F1D2B; background: #FFF8F3; }
.sc-skills-art img { width: 100%; height: 100%; object-fit: cover; display: block; }

.sc-sk-grid { display: grid; gap: 14px; }
.sc-sk-card {
  display: grid; grid-template-columns: 44px 200px minmax(0, 1fr); gap: 18px; align-items: center;
  background: #FFFFFF; border: 2.5px solid #1F1D2B; box-shadow: 0 5px 0 #1F1D2B; border-radius: 22px;
  padding: 14px 18px; text-decoration: none; color: #1F1D2B;
  transition: transform 0.2s var(--sc-ease), box-shadow 0.2s ease, background-color 0.2s ease;
}
.sc-sk-card:hover { transform: translate(-2px, -3px); box-shadow: 0 8px 0 #1F1D2B; background: #FEF6D8; }
.sc-sk-num { font-family: var(--font-sc-mono); font-size: 13px; font-weight: 600; color: #855E00; }
.sc-sk-thumb { aspect-ratio: 16 / 9; border-radius: 12px; overflow: hidden; border: 2px solid #1F1D2B; background: #FCEEE6; }
.sc-sk-thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.sc-sk-body { display: grid; gap: 4px; }
.sc-sk-body h3 { margin: 0; font-family: var(--font-sc-mono); font-size: 17px; font-weight: 600; }
.sc-sk-body p { margin: 0; font-family: var(--font-sc-body); font-size: 14px; color: #3E3A52; }
.sc-sk-cta { font-family: var(--font-sc-display); font-weight: 700; font-size: 14px; text-decoration: underline; text-decoration-color: #34D1BF; text-decoration-thickness: 2px; text-underline-offset: 4px; }

@media (max-width: 780px) {
  .sc-pg__hero, .sc-sk-card { grid-template-columns: 1fr; }
  .sc-sk-num { display: none; }
  .sc-skills-art { display: none; }
}
</style>
