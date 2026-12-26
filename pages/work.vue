<script setup lang="ts">
import { MIND_GLITCH_VIDEOS } from '~/content/elevate-videos'
import { LLM_SKILLS } from '~/content/skills'

const { hover, pop } = usePlayfulSfx()

useSeoMeta({
  title: 'Curio Room & Archive · Entertrainer',
  description: 'Free Articulate Rise 360 code block builder, Mind Glitch bilingual cognitive films, four playable labs, and portable AI skills.'
})

const EXHIBITS = [
  {
    name: 'Rise Code Block Studio',
    badge: 'CRAFT BENCH',
    tag: 'rise 360 studio',
    tagColor: '#2B8AC6',
    to: '/empower#rise-studio',
    img: '/game/sprites/rise-easel.png',
    desc: 'Canva-like WYSIWYG code block designer with templates & 1-click copy'
  },
  {
    name: 'Mind Glitch Films',
    badge: `${MIND_GLITCH_VIDEOS.length} REELS`,
    tag: 'velvet cinema',
    tagColor: '#B42D52',
    to: '/elevate',
    img: '/game/sprites/cinema-door.png',
    desc: 'Animated English & Hindi psychology stories + instructional design notes'
  },
  {
    name: 'Cognitive Arcade',
    badge: '4 MACHINES',
    tag: 'brain lounge',
    tagColor: '#1E9E8D',
    to: '/engage',
    img: '/game/sprites/arcade-cab.png',
    desc: 'Playable timing, recall, optical afterimage & number logic experiments'
  },
  {
    name: 'AI Grimoire Shelf',
    badge: `${LLM_SKILLS.length} TOMES`,
    tag: 'skill.md',
    tagColor: '#7C3AED',
    to: '/empower#portable-skills',
    img: '/game/sprites/grimoire-shelf.png',
    desc: 'Copy-ready Markdown skills for any AI assistant workflow'
  },
  ...MIND_GLITCH_VIDEOS.slice(0, 2).map((v, i) => ({
    name: v.title,
    badge: `REEL 0${i + 1} · ${v.tracks.en.duration}`,
    tag: 'screening',
    tagColor: '#C23B65',
    fullBleed: true,
    to: `/elevate/${v.slug}`,
    img: v.poster,
    desc: v.dek
  })),
  {
    name: 'Stack · Timing Cabinet',
    badge: 'ARCADE 01',
    tag: 'playable lab',
    tagColor: '#D97706',
    to: '/engage/stack',
    img: '/game/char/snake-hop.png',
    desc: 'Precision motor timing drill mapped to Storyline streaks'
  }
]
</script>

<template>
  <GameRoomShell
    room="loft"
    speaker="Archivist"
    companion-tip="Every wooden pedestal displays one interactive room or build inside Entertrainer."
  >
    <div class="cur">
      <section class="cur-head" aria-label="Studio Curio Room">
        <img src="/game/sprites/work-desk.png" alt="Retro CRT work monitor desk" class="cur-head__prop" width="96" height="100" />
        <div>
          <span class="cur-tag">CURIO EXHIBIT ROOM &middot; {{ EXHIBITS.length }} ARTIFACTS</span>
          <h1>Studio Exhibits &amp; Builds</h1>
          <p>Inspect any pedestal below to enter its workshop bench, screening room, or arcade cabinet.</p>
        </div>
      </section>

      <section class="cur-grid" aria-label="Exhibit pedestals">
        <NuxtLink
          v-for="item in EXHIBITS"
          :key="item.name"
          :to="item.to"
          class="cur-pedestal"
          :class="{ 'is-bleed': item.fullBleed }"
          @mouseenter="hover()"
          @click="pop()"
        >
          <div class="cur-pedestal__frame">
            <img :src="item.img" :alt="item.name" loading="lazy" />
            <span class="cur-pedestal__badge">{{ item.badge }}</span>
          </div>

          <div class="cur-pedestal__plaque">
            <span class="cur-pedestal__pill" :style="{ background: item.tagColor }">{{ item.tag }}</span>
            <h2>{{ item.name }}</h2>
            <p>{{ item.desc }}</p>
            <span class="cur-pedestal__go">Inspect &rarr;</span>
          </div>
        </NuxtLink>
      </section>
    </div>
  </GameRoomShell>
</template>

<style scoped>
.cur {
  max-width: 1120px;
  margin: 0 auto;
  display: grid;
  gap: 26px;
}

.cur-head {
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
.cur-head__prop { width: 82px; height: auto; object-fit: contain; flex-shrink: 0; }
.cur-tag {
  font-family: var(--font-sc-mono);
  font-size: 10.5px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #B42D52;
}
.cur-head h1 {
  margin: 2px 0 0;
  font-family: 'Anton', sans-serif;
  font-weight: 400;
  font-size: clamp(32px, 4.8vw, 48px);
  line-height: 1;
  color: #18141E;
}
.cur-head p { margin: 5px 0 0; font-size: 15px; color: #362C33; max-width: 54ch; }

.cur-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 20px;
}

.cur-pedestal {
  display: flex;
  flex-direction: column;
  border-radius: 22px;
  overflow: hidden;
  background: #FFF9EE;
  color: #18141E;
  border: 3px solid #18141E;
  box-shadow: 0 8px 0 #18141E;
  text-decoration: none;
  transition: transform 0.24s cubic-bezier(0.34, 1.56, 0.64, 1);
}
.cur-pedestal:hover { transform: translateY(-6px); }

.cur-pedestal__frame {
  position: relative;
  aspect-ratio: 4 / 3;
  background: radial-gradient(circle at center, #FFFDFC 0%, #EFE2CE 100%);
  border-bottom: 3px solid #18141E;
  display: grid;
  place-items: center;
  padding: 18px;
  overflow: hidden;
}
.cur-pedestal.is-bleed .cur-pedestal__frame { padding: 0; background: #141020; }
.cur-pedestal__frame img {
  max-width: 86%;
  max-height: 86%;
  object-fit: contain;
  display: block;
  transition: transform 0.36s cubic-bezier(0.34, 1.56, 0.64, 1);
}
.cur-pedestal.is-bleed .cur-pedestal__frame img {
  max-width: 100%;
  max-height: 100%;
  width: 100%;
  height: 100%;
  object-fit: cover;
}
.cur-pedestal:hover .cur-pedestal__frame img { transform: scale(1.07); }

.cur-pedestal__badge {
  position: absolute;
  top: 10px;
  right: 10px;
  padding: 3px 9px;
  border-radius: 999px;
  background: #18141E;
  color: #FFD43B;
  font-family: var(--font-sc-mono);
  font-size: 9.5px;
  font-weight: 700;
}

.cur-pedestal__plaque {
  padding: 16px 18px 18px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  flex: 1;
}
.cur-pedestal__pill {
  align-self: flex-start;
  padding: 3px 9px;
  border-radius: 999px;
  color: #FFFFFF;
  font-family: var(--font-sc-mono);
  font-size: 9.5px;
  font-weight: 700;
  text-transform: uppercase;
  border: 1.5px solid #18141E;
}
.cur-pedestal__plaque h2 {
  margin: 2px 0 0;
  font-family: var(--font-sc-display);
  font-size: 20px;
  line-height: 1.15;
}
.cur-pedestal__plaque p {
  margin: 0;
  font-size: 13.5px;
  line-height: 1.48;
  color: #463E45;
}
.cur-pedestal__go {
  margin-top: auto;
  padding-top: 8px;
  font-family: 'Nunito', sans-serif;
  font-weight: 800;
  font-size: 13px;
  color: #B42D52;
}

@media (max-width: 980px) {
  .cur-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 640px) {
  .cur-grid { grid-template-columns: 1fr; }
}
</style>
