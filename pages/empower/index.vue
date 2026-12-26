<script setup lang="ts">
import { LLM_SKILLS } from '~/content/skills'
const { hover, pop } = usePlayfulSfx()

useSeoMeta({
  title: 'Inventor Workshop · Rise Studio & AI Grimoires · Entertrainer',
  description: 'Step into the Inventor Workshop to design custom Articulate Rise 360 code blocks visually or study four portable AI grimoires.'
})
</script>

<template>
  <GameRoomShell
    room="workshop"
    speaker="Workshop Master"
    companion-tip="Craft custom Rise 360 blocks on the wooden drafting bench below, or open an AI Grimoire tome."
  >
    <div class="ws">
      <!-- Workshop Wall Sign -->
      <section class="ws-banner" aria-label="Workshop Entrance">
        <img src="/game/sprites/rise-easel.png" alt="Drafting easel with pastel Rise wireframes" class="ws-banner__prop" width="90" height="128" />
        <div class="ws-banner__copy">
          <span class="ws-tag">CRAFT LOFT &middot; ZERO HTML CODING NEEDED</span>
          <h1>Inventor Workshop: Rise Block Studio</h1>
          <p>
            Pick a blueprint card, customize every label and palette right on the workbench, preview desktop or phone, and copy your ready-to-paste Rise 360 code block in one click.
          </p>
        </div>
      </section>

      <!-- Physical Drafting Table Surface housing the live Canva-like Studio -->
      <section id="rise-studio" class="ws-bench" aria-label="Visual Rise 360 Drafting Bench">
        <div class="ws-bench__rim" aria-hidden="true">
          <span>BLUEPRINT DRAFTING BENCH &middot; LIVE RISE 360 STUDIO</span>
        </div>
        <div class="ws-bench__surface">
          <ScRiseBlockStudio />
        </div>
      </section>

      <!-- Grimoire Shelf Section -->
      <section id="portable-skills" class="ws-shelf" aria-label="AI Grimoire Shelf">
        <div class="ws-shelf__head">
          <img src="/game/sprites/grimoire-shelf.png" alt="Carved oak shelf of glowing spellbooks" width="100" height="124" />
          <div>
            <span class="ws-tag">UPPER BOOKCASE &middot; {{ LLM_SKILLS.length }} PORTABLE SKILL TOMES</span>
            <h2>AI Grimoire Collection</h2>
            <p>Open any tome below to inspect and copy tool-agnostic Markdown instructions into your own AI assistant.</p>
          </div>
        </div>

        <div class="ws-tomes">
          <NuxtLink
            v-for="(skill, idx) in LLM_SKILLS"
            :key="skill.slug"
            :to="`/empower/${skill.slug}`"
            class="ws-tome"
            @mouseenter="hover()"
            @click="pop()"
          >
            <span class="ws-tome__idx">TOME 0{{ idx + 1 }}</span>
            <div class="ws-tome__thumb">
              <img :src="skill.preview.thumbGif" :alt="skill.name" width="240" height="135" />
            </div>
            <div class="ws-tome__copy">
              <h3>{{ skill.name }}</h3>
              <p>{{ skill.tagline }}</p>
            </div>
            <span class="ws-tome__open">Inspect Tome &rarr;</span>
          </NuxtLink>
        </div>
      </section>
    </div>
  </GameRoomShell>
</template>

<style scoped>
.ws {
  max-width: 1140px;
  margin: 0 auto;
  display: grid;
  gap: 28px;
}

.ws-banner {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 18px;
  padding: 16px 22px;
  border-radius: 20px;
  background: rgba(255, 249, 238, 0.94);
  border: 3px solid #18141E;
  box-shadow: 0 7px 0 #18141E;
}
.ws-banner__prop { width: 76px; height: auto; object-fit: contain; flex-shrink: 0; }
.ws-banner__copy { display: grid; gap: 4px; max-width: 60ch; }
.ws-tag {
  font-family: var(--font-sc-mono);
  font-size: 10.5px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #B42D52;
}
.ws-banner__copy h1 {
  margin: 0;
  font-family: 'Anton', sans-serif;
  font-weight: 400;
  font-size: clamp(30px, 4.6vw, 46px);
  line-height: 1;
  color: #18141E;
}
.ws-banner__copy p {
  margin: 4px 0 0;
  font-size: 15px;
  line-height: 1.5;
  color: #362C33;
}

/* Workbench Table Mount */
.ws-bench {
  scroll-margin-top: 84px;
  border-radius: 24px;
  background: #6D472B;
  padding: 10px;
  border: 3.5px solid #18141E;
  box-shadow: 0 10px 0 #18141E, 0 22px 44px rgba(0, 0, 0, 0.35);
  display: grid;
  gap: 8px;
}
.ws-bench__rim {
  padding: 2px 10px;
  font-family: var(--font-sc-mono);
  font-size: 10.5px;
  font-weight: 700;
  letter-spacing: 0.1em;
  color: #FFE4A3;
}
.ws-bench__surface {
  border-radius: 16px;
  background: #FFFDFC;
  border: 2.5px solid #18141E;
  padding: clamp(8px, 1.5vw, 14px);
  color: #18141E;
}

/* Grimoire Shelf */
.ws-shelf {
  scroll-margin-top: 84px;
  padding: 20px 22px;
  border-radius: 22px;
  background: rgba(255, 249, 238, 0.94);
  border: 3px solid #18141E;
  box-shadow: 0 8px 0 #18141E;
  display: grid;
  gap: 18px;
}
.ws-shelf__head {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 16px;
}
.ws-shelf__head img { width: 78px; height: auto; object-fit: contain; }
.ws-shelf__head h2 {
  margin: 2px 0 4px;
  font-family: 'Anton', sans-serif;
  font-weight: 400;
  font-size: clamp(26px, 3.6vw, 34px);
  color: #18141E;
}
.ws-shelf__head p { margin: 0; font-size: 14.5px; color: #362C33; max-width: 56ch; }

.ws-tomes { display: grid; gap: 10px; }
.ws-tome {
  display: grid;
  grid-template-columns: 74px 148px minmax(0, 1fr) auto;
  gap: 12px 18px;
  align-items: center;
  padding: 12px 16px;
  border-radius: 16px;
  background: #FFFFFF;
  color: #18141E;
  border: 2.5px solid #18141E;
  box-shadow: 0 4px 0 #18141E;
  text-decoration: none;
  transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1), background-color 0.2s ease;
}
.ws-tome:hover { transform: translateY(-3px); background: #FFF2C6; }
.ws-tome__idx { font-family: var(--font-sc-mono); font-size: 10.5px; font-weight: 700; color: #B42D52; }
.ws-tome__thumb {
  aspect-ratio: 16 / 9;
  border-radius: 8px;
  overflow: hidden;
  border: 2px solid #18141E;
}
.ws-tome__thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.ws-tome__copy h3 { margin: 0 0 3px; font-family: var(--font-sc-mono); font-size: 15px; font-weight: 700; }
.ws-tome__copy p { margin: 0; font-size: 13.5px; color: #463E45; line-height: 1.45; }
.ws-tome__open {
  padding: 6px 12px;
  border-radius: 999px;
  background: #FFD43B;
  border: 2px solid #18141E;
  font-family: 'Nunito', sans-serif;
  font-weight: 800;
  font-size: 12px;
  white-space: nowrap;
}

@media (max-width: 780px) {
  .ws-tome { grid-template-columns: 1fr; gap: 8px; }
  .ws-tome__thumb { width: min(100%, 220px); }
  .ws-tome__open { justify-self: start; }
}
</style>
