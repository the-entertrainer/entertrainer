<script setup lang="ts">
import { MIND_GLITCH_VIDEOS, getElevateVideo } from '~/content/elevate-videos'
import { ELEVATE_ID_INSIGHTS } from '~/content/cogsci-storyline'

const route = useRoute()
const { pop, hover } = usePlayfulSfx()
const { isNight, say } = useGameWorld()

useSeoMeta({
  title: 'Velvet Cinema · Mind Glitch · Entertrainer',
  description: 'Step into the velvet mini-cinema for five bilingual cognitive psychology shorts paired with course design notes.'
})

const activeSlug = ref<string>(
  typeof route.query.watch === 'string' && MIND_GLITCH_VIDEOS.some((v) => v.slug === route.query.watch)
    ? route.query.watch
    : MIND_GLITCH_VIDEOS[0]!.slug
)
const featured = computed(() => getElevateVideo(activeSlug.value) ?? MIND_GLITCH_VIDEOS[0]!)
const activeIdx = computed(() => Math.max(0, MIND_GLITCH_VIDEOS.findIndex((v) => v.slug === featured.value.slug)))
const insight = computed(() => ELEVATE_ID_INSIGHTS[featured.value.slug])

function pick(slug: string, title: string) {
  pop()
  activeSlug.value = slug
  say('Projectionist', `Loaded reel: ${title}. Take your seat.`)
  if (import.meta.client) {
    document.getElementById('screening')?.scrollIntoView({ behavior: 'smooth', block: 'start' })
  }
}
</script>

<template>
  <GameRoomShell
    room="cinema"
    speaker="Projectionist"
    companion-tip="Pick any film reel from the brass projector tray to play it on the theater screen."
  >
    <div class="cin" :class="{ 'is-night': isNight }">
      <!-- Cinema Marquee Plaque -->
      <section class="cin-marquee" aria-label="Velvet Cinema Room">
        <img src="/game/sprites/cinema-door.png" alt="Velvet Cinema marquee arch" class="cin-marquee__prop" width="96" height="110" />
        <div class="cin-marquee__copy">
          <span class="cin-tag">SCREENING ROOM &middot; {{ MIND_GLITCH_VIDEOS.length }} BILINGUAL REELS</span>
          <h1>Velvet Cinema: Mind Glitch</h1>
          <p>Animated cognitive psychology stories in English and Hindi. Select any film canister below to load the projector.</p>
        </div>
      </section>

      <!-- Physical Velvet Theater Screen -->
      <section id="screening" class="cin-stage" aria-label="Theater projection screen">
        <div class="cin-stage__frame">
          <div class="cin-stage__bar">
            <span>REEL 0{{ activeIdx + 1 }} &middot; EN / हिन्दी</span>
            <NuxtLink :to="`/elevate/${featured.slug}`" class="cin-stage__link" @mouseenter="hover()">
              Open Full Playbook &rarr;
            </NuxtLink>
          </div>

          <div class="cin-stage__screen">
            <EdElevateVideoPlayer :key="featured.slug" :video="featured" />
          </div>

          <div class="cin-stage__caption">
            <h2>{{ featured.title }}</h2>
            <p>{{ featured.dek }}</p>
          </div>
        </div>

        <!-- Director's Parchment Notebook -->
        <div v-if="insight" class="cin-notes">
          <article class="cin-note">
            <small>Cognitive Mechanism</small>
            <p>{{ insight.mechanism }}</p>
          </article>
          <article class="cin-note">
            <small>Course Design Rule</small>
            <p>{{ insight.designRule }}</p>
          </article>
          <article class="cin-note">
            <small>Authoring Idea</small>
            <p>{{ insight.storylineRecipe }}</p>
          </article>
        </div>
      </section>

      <!-- Film Canister Shelf -->
      <section class="cin-reels" aria-label="Film canisters on projector table">
        <div class="cin-reels__head">
          <img src="/art/art-films.png" alt="16mm projector" width="76" height="76" />
          <div>
            <span class="cin-tag">PROJECTOR TRAY</span>
            <h2>Swap a Film Canister</h2>
          </div>
        </div>

        <div class="cin-shelf">
          <div
            v-for="(v, i) in MIND_GLITCH_VIDEOS"
            :key="v.slug"
            class="cin-reel"
            :class="{ 'is-playing': v.slug === featured.slug }"
          >
            <button type="button" class="cin-reel__btn" @mouseenter="hover()" @click="pick(v.slug, v.title)">
              <span class="cin-reel__num">REEL 0{{ i + 1 }}</span>
              <div class="cin-reel__thumb">
                <img :src="v.poster" :alt="v.title" width="320" height="180" loading="lazy" />
                <span class="cin-reel__dur">{{ v.tracks.en.duration }}</span>
              </div>
              <div class="cin-reel__body">
                <h3>
                  {{ v.title }}
                  <em v-if="v.slug === featured.slug">Now Showing</em>
                </h3>
                <p>{{ v.dek }}</p>
              </div>
            </button>
            <NuxtLink :to="`/elevate/${v.slug}`" class="cin-reel__book" @mouseenter="hover()">
              Script &amp; Notes &rarr;
            </NuxtLink>
          </div>
        </div>
      </section>
    </div>
  </GameRoomShell>
</template>

<style scoped>
.cin {
  max-width: 980px;
  margin: 0 auto;
  display: grid;
  gap: 28px;
}

.cin-marquee {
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
.cin-marquee__prop {
  width: 72px;
  height: auto;
  object-fit: contain;
  flex-shrink: 0;
}
.cin-marquee__copy { display: grid; gap: 4px; max-width: 58ch; }
.cin-tag {
  font-family: var(--font-sc-mono);
  font-size: 10.5px;
  font-weight: 700;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #B42D52;
}
.cin-marquee__copy h1 {
  margin: 0;
  font-family: 'Anton', var(--font-sc-display), sans-serif;
  font-weight: 400;
  font-size: clamp(32px, 4.8vw, 48px);
  line-height: 1;
  color: #18141E;
}
.cin-marquee__copy p {
  margin: 4px 0 0;
  font-family: var(--font-sc-body);
  font-size: 15px;
  line-height: 1.5;
  color: #362C33;
}

/* Theater Screen Mount */
.cin-stage { display: grid; gap: 16px; scroll-margin-top: 84px; }
.cin-stage__frame {
  padding: clamp(14px, 2.5vw, 22px);
  border-radius: 22px;
  background: #23171B;
  color: #FFF9EE;
  border: 4px solid #D9A441;
  box-shadow: 0 10px 0 #140B0E, 0 22px 46px rgba(0, 0, 0, 0.45);
  display: grid;
  gap: 14px;
}
.cin-stage__bar {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 10px;
  font-family: var(--font-sc-mono);
  font-size: 11px;
  color: #FFD43B;
}
.cin-stage__link {
  padding: 5px 12px;
  border-radius: 999px;
  background: #FFD43B;
  color: #18141E;
  font-family: 'Nunito', sans-serif;
  font-weight: 800;
  font-size: 12px;
  text-decoration: none;
}
.cin-stage__screen {
  border-radius: 12px;
  overflow: hidden;
  border: 2px solid #D9A441;
  background: #0B080A;
}
.cin-stage__caption h2 {
  margin: 2px 0 4px;
  font-family: var(--font-sc-display);
  font-size: clamp(22px, 3vw, 30px);
  color: #FFF9EE;
}
.cin-stage__caption p {
  margin: 0;
  font-size: 14.5px;
  line-height: 1.55;
  color: #E7D5D9;
}

.cin-notes {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 14px;
}
.cin-note {
  padding: 14px 16px;
  border-radius: 16px;
  background: rgba(255, 249, 238, 0.95);
  border: 2.5px solid #18141E;
  box-shadow: 0 5px 0 #18141E;
  display: grid;
  gap: 5px;
}
.cin-note small {
  font-family: var(--font-sc-mono);
  font-size: 10px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: #B42D52;
}
.cin-note p { margin: 0; font-size: 13.5px; line-height: 1.52; color: #2D232A; }

/* Projector Tray Reels */
.cin-reels {
  padding: 18px 20px;
  border-radius: 22px;
  background: rgba(255, 249, 238, 0.94);
  border: 3px solid #18141E;
  box-shadow: 0 8px 0 #18141E;
  display: grid;
  gap: 16px;
}
.cin-reels__head {
  display: flex;
  align-items: center;
  gap: 14px;
}
.cin-reels__head img { width: 58px; height: auto; object-fit: contain; }
.cin-reels__head h2 {
  margin: 2px 0 0;
  font-family: 'Anton', sans-serif;
  font-weight: 400;
  font-size: 26px;
  color: #18141E;
}

.cin-shelf { display: grid; gap: 10px; }
.cin-reel {
  display: grid;
  grid-template-columns: minmax(0, 1fr) auto;
  gap: 14px;
  align-items: center;
  padding: 12px 14px;
  border-radius: 16px;
  background: #FFFFFF;
  border: 2.5px solid #18141E;
  box-shadow: 0 4px 0 #18141E;
  transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1), background-color 0.2s ease;
}
.cin-reel:hover { transform: translateY(-2px); background: #FFF5D6; }
.cin-reel.is-playing { background: #FFDDE6; border-color: #B42D52; }
.cin-reel__btn {
  border: 0;
  padding: 0;
  background: transparent;
  display: grid;
  grid-template-columns: 58px 136px minmax(0, 1fr);
  gap: 14px;
  align-items: center;
  text-align: left;
  cursor: pointer;
  color: #18141E;
}
.cin-reel__num { font-family: var(--font-sc-mono); font-size: 10.5px; font-weight: 700; color: #B42D52; }
.cin-reel__thumb {
  position: relative;
  aspect-ratio: 16 / 9;
  border-radius: 8px;
  overflow: hidden;
  border: 2px solid #18141E;
}
.cin-reel__thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.cin-reel__dur {
  position: absolute;
  right: 4px;
  bottom: 4px;
  padding: 1px 6px;
  border-radius: 999px;
  background: rgba(24, 20, 30, 0.85);
  color: #FFFFFF;
  font-family: var(--font-sc-mono);
  font-size: 9px;
}
.cin-reel__body h3 { margin: 0 0 3px; font-family: var(--font-sc-display); font-size: 18px; }
.cin-reel__body h3 em { margin-left: 8px; font-style: italic; font-size: 12px; color: #B42D52; }
.cin-reel__body p { margin: 0; font-size: 13px; color: #463E45; line-height: 1.4; }
.cin-reel__book {
  padding: 7px 12px;
  border-radius: 999px;
  background: #FFF9EE;
  border: 2px solid #18141E;
  color: #18141E;
  font-family: 'Nunito', sans-serif;
  font-weight: 800;
  font-size: 12px;
  text-decoration: none;
  white-space: nowrap;
}
.cin-reel__book:hover { background: #FFD43B; }

@media (max-width: 780px) {
  .cin-notes { grid-template-columns: 1fr; }
  .cin-reel { grid-template-columns: 1fr; }
  .cin-reel__btn { grid-template-columns: 1fr; gap: 8px; }
  .cin-reel__thumb { width: min(100%, 240px); }
  .cin-reel__book { justify-self: start; }
}
</style>
