<script setup lang="ts">
import { LLM_SKILLS } from '~/content/skills'
import { MIND_GLITCH_VIDEOS } from '~/content/elevate-videos'
import { STORYLINE_RECIPES } from '~/content/cogsci-storyline'
import { SNAKE_BODY_PATH, SNAKE_HEAD_PATH, SNAKE_TONGUE_PATH } from '~/utils/brandMark'

const isOpen = ref(false)
const spread = ref(0)
const TOTAL_SPREADS = 5
const activeHotspot = ref<string | null>(null)
const chunkItems = ref(4)

const chunkState = computed(() => {
  if (chunkItems.value <= 4) return { label: 'OPTIMAL', note: 'Working memory holds this effortlessly.' }
  if (chunkItems.value <= 6) return { label: 'STRETCHING', note: 'Chunk into pairs or reveal progressively.' }
  return { label: 'OVERLOAD', note: 'Split across layers before adding a quiz.' }
})

function toggleOpen() {
  isOpen.value = !isOpen.value
  activeHotspot.value = null
}
function nextSpread() {
  spread.value = (spread.value + 1) % TOTAL_SPREADS
  activeHotspot.value = null
}
function prevSpread() {
  spread.value = (spread.value - 1 + TOTAL_SPREADS) % TOTAL_SPREADS
  activeHotspot.value = null
}
</script>

<template>
  <section class="ksb" aria-label="Interactive field sketchbook">
    <!-- Torn white paper tab sticking out the right edge, just like Kyoosang Choi -->
    <NuxtLink to="/engage" class="ksb__archive-tab" aria-label="Open Entertrainer Visual Archive">
      <span>Entertrainer's</span>
      <span>Visual Archive</span>
    </NuxtLink>

    <!-- Right-side mono metadata + vertical scroll arrows -->
    <div class="ksb__margin-meta" aria-hidden="true">
      <div class="ksb__arrows">
        <span>&#8593;</span>
        <span>&#8595;</span>
      </div>
      <p class="ksb__caption">&larr; Cognitive Science &amp; Storyline<br />(2024-2026)</p>
    </div>

    <!-- CLOSED: Distressed black sticker-bombed notebook -->
    <div v-if="!isOpen" class="ksb__cover-wrap">
      <button type="button" class="ksb__cover" @click="toggleOpen">
        <!-- Layered tactile stickers -->
        <span class="stk stk--future">OUR<br />FUTURE</span>
        <span class="stk stk--hello">
          <small>HELLO</small>
          <em>my name is</em>
          <strong>entertrainer</strong>
        </span>
        <span class="stk stk--pill">4 &plusmn; 1</span>
        <span class="stk stk--gold">STORYLINE 360</span>
        <span class="stk stk--history">OUR<br />CRAFT</span>
        <span class="stk stk--snake" aria-hidden="true">
          <svg viewBox="0 0 240 240" width="94" height="94">
            <path :d="SNAKE_BODY_PATH" fill="#FFD43B" />
            <g transform="translate(106,122) rotate(180)">
              <path :d="SNAKE_TONGUE_PATH" fill="none" stroke="#E8352E" stroke-width="3" stroke-linecap="round" />
              <path :d="SNAKE_HEAD_PATH" fill="#FFD43B" />
            </g>
          </svg>
        </span>
        <span class="stk stk--mono">DUAL CODING</span>
        <span class="stk stk--red">GSAP + JS</span>
        <span class="stk stk--bottom">LEARNING DESIGN &amp; MOTION LAB</span>

        <!-- Iconic masking tape CTA -->
        <span class="ksb__tape">CLICK TO OPEN</span>
      </button>
    </div>

    <!-- OPEN: 5-Spread Interactive Physical Book -->
    <div v-else class="ksb__book-stage">
      <div class="ksb__book-top">
        <span class="ksb__spread-label">SPREAD 0{{ spread + 1 }} / 0{{ TOTAL_SPREADS }}</span>
        <button type="button" class="ksb__close" @click="toggleOpen">CLOSE NOTEBOOK &times;</button>
      </div>

      <div class="ksb__spread-wrap">
        <button type="button" class="ksb__nav" aria-label="Previous spread" @click="prevSpread">&#9665;</button>

        <article class="ksb__book">
          <!-- Spread 1: Identity & Manifesto -->
          <template v-if="spread === 0">
            <div class="ksb__page ksb__page--paper">
              <div class="clip-card">
                <div class="clip-card__top">
                  <span>entertrainer.in</span>
                  <span>ID / COGSCI</span>
                </div>
                <strong>entertrainer</strong>
                <small>LEARNING EXPERIENCE STUDIO</small>
                <p>Cognitive science turned into live interactive systems.</p>
              </div>

              <div class="pass-stub">
                <div class="pass-stub__hdr"><span>ORIGIN</span><span>DESTINATION</span></div>
                <div class="pass-stub__route"><span>THEORY</span><span>&rarr;</span><span>ACTION</span></div>
                <div class="pass-stub__meta"><span>SEAT 04A</span><span>LOAD: OPTIMAL</span></div>
              </div>

              <p class="page-note">
                Hi! We build learning experiences that respect how working memory, attention, and perception actually work.
              </p>

              <button
                type="button"
                class="hotspot"
                style="bottom: 28px; right: 24px;"
                aria-label="Inspect brand note"
                @mouseenter="activeHotspot = 's1'"
                @focus="activeHotspot = 's1'"
                @mouseleave="activeHotspot = null"
                @click="activeHotspot = activeHotspot === 's1' ? null : 's1'"
              />
              <span v-if="activeHotspot === 's1'" class="hotspot-tip" style="bottom: 52px; right: 16px;">
                "Entertrainer is not a typo." Coiled snake mark = learning loops.
              </span>
            </div>

            <div class="ksb__page ksb__page--dark">
              <span class="pg-serif">MIND</span>
              <div class="pg-emblem" aria-hidden="true">
                <svg viewBox="0 0 240 240" width="150" height="150">
                  <path :d="SNAKE_BODY_PATH" fill="#E6E5E1" />
                  <g transform="translate(106,122) rotate(180)">
                    <path :d="SNAKE_TONGUE_PATH" fill="none" stroke="#E8352E" stroke-width="3" stroke-linecap="round" />
                    <path :d="SNAKE_HEAD_PATH" fill="#E6E5E1" />
                  </g>
                </svg>
              </div>
              <p class="pg-sub"><em>Ideas</em> into <strong>MOTION</strong></p>
            </div>
          </template>

          <!-- Spread 2: Elevate / Case File 001 Manila Folder -->
          <template v-else-if="spread === 1">
            <div class="ksb__page ksb__page--paper">
              <span class="pg-kicker">01 &middot; ELEVATE</span>
              <h3 class="pg-heading">BUILDING MINDS.<br />SHARPENING CRAFT.</h3>
              <p class="page-note">
                {{ MIND_GLITCH_VIDEOS.length }} bilingual psychology shorts in English and Hindi, each paired with an instructional design rule and Storyline 360 trigger recipe.
              </p>
              <div class="badge-grid">
                <span>Storyline 360</span>
                <span>GSAP</span>
                <span>Three.js</span>
                <span>EN / हिन्दी</span>
                <span>Working Memory</span>
                <span>Dual Coding</span>
              </div>
            </div>

            <div class="ksb__page ksb__page--dark">
              <NuxtLink to="/elevate" class="kraft-folder">
                <span class="kraft-tab">CASE FILE 001</span>
                <div class="kraft-body">
                  <strong>MIND GLITCH</strong>
                  <small>BILINGUAL SHORTS + ID PLAYBOOK</small>
                  <span class="kraft-stamp">OPEN FILE</span>
                </div>
              </NuxtLink>
              <span class="pg-foot-note">*click folder to inspect /elevate</span>
            </div>
          </template>

          <!-- Spread 3: Interactive Cognitive Load Ink Diagram -->
          <template v-else-if="spread === 2">
            <div class="ksb__page ksb__page--paper">
              <span class="pg-kicker">02 &middot; LIVE LAB</span>
              <h3 class="pg-heading">WORKING MEMORY<br />LIMIT: {{ chunkItems }} ITEMS</h3>
              <input
                v-model.number="chunkItems"
                type="range"
                min="1"
                max="9"
                class="ink-slider"
                aria-label="Working memory items"
              />
              <div class="chunk-dots">
                <i
                  v-for="n in 9"
                  :key="n"
                  :class="{ on: n <= chunkItems, warn: n <= chunkItems && chunkItems > 6 }"
                >{{ n }}</i>
              </div>
              <p class="page-note"><strong>{{ chunkState.label }}:</strong> {{ chunkState.note }}</p>
            </div>

            <div class="ksb__page ksb__page--dark">
              <span class="pg-kicker pg-kicker--light">RETENTION CURVE</span>
              <svg viewBox="0 0 280 150" class="ink-chart" aria-label="Spaced repetition vs cramming curve">
                <line x1="20" y1="130" x2="265" y2="130" stroke="rgba(255,255,255,0.28)" stroke-width="1" />
                <line x1="20" y1="16" x2="20" y2="130" stroke="rgba(255,255,255,0.28)" stroke-width="1" />
                <path d="M20 26 Q85 112 260 124" fill="none" stroke="rgba(255,255,255,0.42)" stroke-width="1.5" stroke-dasharray="4 4" />
                <path d="M20 26 Q55 72 80 68 L82 28 Q125 60 165 56 L167 24 Q215 44 260 36" fill="none" stroke="#1FD626" stroke-width="2.2" />
                <text x="180" y="22" fill="#1FD626" font-family="monospace" font-size="9">SPACED RETRIEVAL</text>
                <text x="172" y="114" fill="rgba(255,255,255,0.55)" font-family="monospace" font-size="9">ONE-OFF CRAM</text>
              </svg>
              <p class="pg-foot-note">Retrieval resets forgetting before it hits baseline.</p>
            </div>
          </template>

          <!-- Spread 4: Empower · Storyline 360 & Portable AI Skills -->
          <template v-else-if="spread === 3">
            <div class="ksb__page ksb__page--paper">
              <span class="pg-kicker">03 &middot; EMPOWER</span>
              <h3 class="pg-heading">{{ STORYLINE_RECIPES.length }} STORYLINE 360<br />GSAP BLUEPRINTS</h3>
              <ul class="ink-list">
                <li v-for="(r, i) in STORYLINE_RECIPES" :key="r.id">
                  <span>0{{ i + 1 }}</span> {{ r.title }}
                </li>
              </ul>
              <NuxtLink to="/empower" class="ink-link">OPEN CASE FILE 002 &rarr;</NuxtLink>
            </div>

            <div class="ksb__page ksb__page--dark">
              <span class="pg-kicker pg-kicker--light">{{ LLM_SKILLS.length }} PORTABLE SKILL.MD</span>
              <ul class="ink-list ink-list--dark">
                <li v-for="(sk, i) in LLM_SKILLS" :key="sk.slug">
                  <NuxtLink :to="`/empower/${sk.slug}`">
                    <span>0{{ i + 1 }}</span> {{ sk.name }}
                  </NuxtLink>
                </li>
              </ul>
              <p class="pg-foot-note">Works in Claude, ChatGPT, and Gemini.</p>
            </div>
          </template>

          <!-- Spread 5: Engage · 1-Minute Labs -->
          <template v-else>
            <div class="ksb__page ksb__page--paper">
              <span class="pg-kicker">04 &middot; ENGAGE</span>
              <h3 class="pg-heading">PLAY FIRST.<br />STEAL THE TRICK.</h3>
              <div class="stub-grid">
                <NuxtLink to="/engage/stack" class="stub"><span>01</span><strong>Stack</strong><small>Motor timing</small></NuxtLink>
                <NuxtLink to="/engage/word-of-the-day" class="stub"><span>02</span><strong>Word of the Day</strong><small>Active recall</small></NuxtLink>
                <NuxtLink to="/engage/afterimage" class="stub"><span>03</span><strong>Afterimage</strong><small>Color adaptation</small></NuxtLink>
                <NuxtLink to="/engage/read-my-mind" class="stub"><span>04</span><strong>Mind Reader</strong><small>Number logic</small></NuxtLink>
              </div>
            </div>

            <div class="ksb__page ksb__page--dark">
              <span class="pg-serif pg-serif--sm">ARCHIVE</span>
              <p class="page-note page-note--light">
                Explore the full white-gallery mosaic of interactive perception and memory labs.
              </p>
              <NuxtLink to="/engage" class="ink-link ink-link--light">ENTER VISUAL ARCHIVE &rarr;</NuxtLink>
            </div>
          </template>
        </article>

        <button type="button" class="ksb__nav" aria-label="Next spread" @click="nextSpread">&#9655;</button>
      </div>

      <p class="ksb__hint">*hover green dots to reveal notes &middot; use arrows to flip spreads</p>
    </div>
  </section>
</template>

<style scoped>
.ksb {
  position: relative;
  width: 100%;
  min-height: clamp(540px, 82svh, 760px);
  background: #000000;
  color: #ffffff;
  display: grid;
  place-items: center;
  padding: clamp(56px, 8vw, 96px) clamp(16px, 4vw, 48px);
  overflow: hidden;
}

.ksb__archive-tab {
  position: absolute;
  top: 28px;
  right: 0;
  z-index: 5;
  background: #efefef;
  color: #111111;
  font-family: var(--font-ks-meta);
  font-size: 10px;
  line-height: 1.35;
  padding: 10px 22px 10px 16px;
  text-decoration: none;
  display: grid;
  clip-path: polygon(4% 0, 100% 0, 100% 100%, 2% 100%, 0 78%, 3% 54%, 1% 24%);
  box-shadow: -6px 8px 24px rgba(0, 0, 0, 0.45);
  transition: transform 0.25s ease;
}
.ksb__archive-tab:hover { transform: translateX(-6px); }

.ksb__margin-meta {
  position: absolute;
  right: clamp(20px, 6vw, 96px);
  top: 52%;
  transform: translateY(-50%);
  display: grid;
  gap: 28px;
  justify-items: center;
  color: rgba(255, 255, 255, 0.67);
  font-family: var(--font-ks-meta);
  font-size: 10px;
  line-height: 1.45;
  text-align: center;
  pointer-events: none;
}
.ksb__arrows { display: grid; gap: 6px; font-size: 18px; opacity: 0.72; }
.ksb__caption { margin: 0; }

/* Closed Notebook */
.ksb__cover-wrap { position: relative; z-index: 2; }
.ksb__cover {
  position: relative;
  width: min(86vw, 396px);
  aspect-ratio: 430 / 593;
  border: 1px solid rgba(255, 255, 255, 0.14);
  border-radius: 6px 14px 14px 6px;
  background:
    radial-gradient(circle at 20% 24%, rgba(255, 255, 255, 0.08), transparent 46%),
    radial-gradient(circle at 80% 80%, rgba(255, 212, 59, 0.08), transparent 40%),
    linear-gradient(90deg, #1b1b1c 0%, #101011 4%, #181819 5.5%, #121213 100%);
  box-shadow: 0 34px 80px rgba(0, 0, 0, 0.8), inset 0 0 0 1px rgba(255, 255, 255, 0.06);
  cursor: pointer;
  overflow: hidden;
  padding: 0;
  transition: transform 0.35s cubic-bezier(.19, 1, .22, 1);
}
.ksb__cover:hover { transform: rotate(-1.2deg) scale(1.02); }

.stk {
  position: absolute;
  font-family: var(--font-ks-display);
  font-weight: 900;
  user-select: none;
  pointer-events: none;
}
.stk--future {
  top: 22px; left: 22px;
  background: #173a5e; color: #ffd43b;
  font-size: 20px; line-height: 0.92; padding: 10px 8px;
  transform: rotate(-90deg); transform-origin: top left;
  top: 122px; left: 18px; letter-spacing: 0.04em;
}
.stk--hello {
  top: 24px; right: 20px;
  width: 170px; background: #ffffff; color: #111111;
  border-radius: 10px; overflow: hidden; display: grid; text-align: center;
  border: 2px solid #e8352e; transform: rotate(2deg);
}
.stk--hello small { background: #e8352e; color: #fff; font-size: 16px; letter-spacing: 0.14em; padding: 4px 0 1px; }
.stk--hello em { background: #e8352e; color: #fff; font-style: normal; font-size: 8px; padding-bottom: 4px; }
.stk--hello strong { font-family: var(--font-ks-script); font-size: 19px; padding: 12px 4px; font-weight: 400; }

.stk--pill {
  top: 146px; left: 82px;
  background: #1fd626; color: #000000;
  padding: 5px 12px; font-family: var(--font-ks-meta); font-size: 12px;
  transform: rotate(-12deg);
}
.stk--gold {
  top: 164px; right: 28px;
  background: #ffd43b; color: #111111;
  font-size: 11px; letter-spacing: 0.08em; padding: 7px 10px;
  transform: rotate(9deg);
}
.stk--snake {
  bottom: 108px; left: 38px;
  transform: rotate(-14deg);
  filter: drop-shadow(0 6px 12px rgba(0, 0, 0, 0.6));
}
.stk--mono {
  bottom: 168px; right: 28px;
  background: #e6e5e1; color: #111111;
  font-family: var(--font-ks-meta); font-size: 10px; padding: 6px 9px;
  transform: rotate(-6deg);
}
.stk--red {
  bottom: 72px; left: 108px;
  background: #e8352e; color: #ffffff;
  font-size: 13px; padding: 7px 14px; letter-spacing: 0.06em;
  transform: rotate(15deg);
}
.stk--history {
  bottom: 58px; right: 20px;
  background: #173a5e; color: #ffd43b;
  font-size: 18px; line-height: 0.94; padding: 9px 10px;
  transform: rotate(90deg);
}
.stk--bottom {
  bottom: 14px; left: 16px; right: 16px;
  font-family: var(--font-ks-meta); font-size: 9px; letter-spacing: 0.2em;
  color: rgba(255, 255, 255, 0.65); text-align: center;
}

.ksb__tape {
  position: absolute;
  left: 50%; top: 48%;
  transform: translate(-50%, -50%) rotate(-3.5deg);
  background: #d8d5cc;
  color: #111111;
  font-family: var(--font-ks-script);
  font-size: 18px;
  padding: 12px 24px;
  white-space: nowrap;
  box-shadow: 0 10px 24px rgba(0, 0, 0, 0.55);
  clip-path: polygon(0 6%, 98% 0, 100% 94%, 2% 100%);
  transition: transform 0.22s ease, background-color 0.22s ease;
}
.ksb__cover:hover .ksb__tape {
  background: #ffd43b;
  transform: translate(-50%, -50%) rotate(-1deg) scale(1.04);
}

/* Open 5-Spread Journal */
.ksb__book-stage { width: 100%; max-width: 980px; display: grid; gap: 16px; z-index: 2; }
.ksb__book-top {
  display: flex; justify-content: space-between; align-items: center;
  font-family: var(--font-ks-meta); font-size: 10px; letter-spacing: 0.16em;
  color: rgba(255, 255, 255, 0.72);
}
.ksb__close {
  border: 1px solid rgba(255, 255, 255, 0.3);
  background: transparent; color: #ffffff;
  font-family: var(--font-ks-meta); font-size: 10px; letter-spacing: 0.14em;
  padding: 8px 12px; cursor: pointer;
}
.ksb__close:hover { background: #ffffff; color: #000000; }

.ksb__spread-wrap {
  display: grid;
  grid-template-columns: 44px minmax(0, 1fr) 44px;
  gap: 12px;
  align-items: center;
}
.ksb__nav {
  width: 44px; height: 44px;
  border: 0; background: transparent; color: #ffffff;
  font-size: 20px; cursor: pointer; opacity: 0.8;
  transition: opacity 0.18s ease, transform 0.18s ease;
}
.ksb__nav:hover { opacity: 1; transform: scale(1.15); }

.ksb__book {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  min-height: 490px;
  border: 1px solid rgba(255, 255, 255, 0.22);
  box-shadow: 0 32px 90px rgba(0, 0, 0, 0.85);
}
.ksb__page {
  position: relative;
  padding: clamp(22px, 3.2vw, 36px);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 16px;
}
.ksb__page--paper {
  background: #e6e5e1;
  color: #181818;
  border-right: 1px solid rgba(0, 0, 0, 0.18);
}
.ksb__page--dark {
  background: #0c0c0d;
  color: #ffffff;
  align-items: center;
  justify-content: center;
  text-align: center;
}

.clip-card {
  background: #f4f3ef;
  border: 1px solid rgba(0, 0, 0, 0.16);
  padding: 16px;
  display: grid; gap: 4px;
  transform: rotate(2.5deg);
  box-shadow: 0 8px 18px rgba(0, 0, 0, 0.12);
}
.clip-card__top { display: flex; justify-content: space-between; font-family: var(--font-ks-meta); font-size: 9px; opacity: 0.65; }
.clip-card strong { font-family: var(--font-ks-serif); font-size: 24px; font-weight: 400; }
.clip-card small { font-family: var(--font-ks-meta); font-size: 9px; letter-spacing: 0.14em; }
.clip-card p { margin: 4px 0 0; font-size: 12px; opacity: 0.8; }

.pass-stub {
  background: #ffffff;
  border: 1px dashed rgba(0, 0, 0, 0.28);
  padding: 12px 14px;
  font-family: var(--font-ks-meta);
  display: grid; gap: 6px;
  transform: rotate(-1.5deg);
}
.pass-stub__hdr, .pass-stub__meta { display: flex; justify-content: space-between; font-size: 9px; opacity: 0.62; }
.pass-stub__route { display: flex; justify-content: space-between; font-size: 16px; font-weight: 500; }

.pg-kicker { font-family: var(--font-ks-meta); font-size: 10px; letter-spacing: 0.22em; color: #555; }
.pg-kicker--light { color: rgba(255, 255, 255, 0.65); align-self: flex-start; }
.pg-heading { margin: 0; font-family: var(--font-ks-display); font-weight: 900; font-style: italic; font-size: clamp(22px, 2.8vw, 32px); line-height: 0.98; }
.page-note { margin: 0; font-family: var(--font-ks-display); font-size: 13.5px; line-height: 1.5; color: #222; }
.page-note--light { color: rgba(255, 255, 255, 0.78); max-width: 28ch; }
.pg-serif { font-family: var(--font-ks-serif); font-size: clamp(40px, 5vw, 66px); letter-spacing: 0.08em; line-height: 1; }
.pg-serif--sm { font-size: clamp(30px, 3.8vw, 48px); }
.pg-sub { margin: 0; font-family: var(--font-ks-serif); font-size: 18px; }
.pg-sub em { font-family: var(--font-ks-script); font-size: 16px; font-style: normal; margin-right: 4px; }
.pg-foot-note { margin: 0; font-family: var(--font-ks-meta); font-size: 9.5px; color: rgba(255, 255, 255, 0.56); letter-spacing: 0.06em; }

.hotspot {
  position: absolute; width: 14px; height: 14px; border-radius: 50%;
  border: 0; background: #1fd626; cursor: pointer;
  box-shadow: 0 0 0 4px rgba(31, 214, 38, 0.25);
}
.hotspot-tip {
  position: absolute; max-width: 210px;
  background: #000000; color: #ffffff; border: 2px solid #ffffff;
  font-family: var(--font-ks-meta); font-size: 10px; line-height: 1.4;
  padding: 8px 10px; z-index: 5;
}

.badge-grid { display: flex; flex-wrap: wrap; gap: 6px; }
.badge-grid span {
  border: 1px solid #111; padding: 5px 8px;
  font-family: var(--font-ks-meta); font-size: 10px;
}

.kraft-folder {
  display: grid; width: min(100%, 280px); text-decoration: none;
  transition: transform 0.25s ease;
}
.kraft-folder:hover { transform: translateY(-4px) rotate(-1deg); }
.kraft-tab {
  justify-self: start; background: #c69749; color: #181207;
  font-family: var(--font-ks-meta); font-size: 10px; padding: 6px 14px;
}
.kraft-body {
  background: #c69749; color: #181207; padding: 26px 20px;
  display: grid; gap: 10px; text-align: left;
  border-top: 1px solid rgba(0, 0, 0, 0.22);
}
.kraft-body strong { font-family: var(--font-ks-display); font-weight: 900; font-size: 26px; line-height: 0.96; }
.kraft-body small { font-family: var(--font-ks-meta); font-size: 9.5px; letter-spacing: 0.1em; }
.kraft-stamp {
  justify-self: start; margin-top: 8px;
  border: 2px solid #b52e28; color: #b52e28;
  font-family: var(--font-ks-meta); font-size: 10px; font-weight: 700;
  padding: 4px 8px; transform: rotate(-4deg);
}

.ink-slider { width: 100%; accent-color: #111111; cursor: pointer; }
.chunk-dots { display: grid; grid-template-columns: repeat(9, 1fr); gap: 4px; }
.chunk-dots i {
  font-style: normal; aspect-ratio: 1; display: grid; place-items: center;
  border: 1px solid rgba(0, 0, 0, 0.2); font-family: var(--font-ks-meta); font-size: 10px;
}
.chunk-dots i.on { background: #111111; color: #e6e5e1; border-color: #111111; }
.chunk-dots i.warn { background: #e8352e; color: #ffffff; border-color: #e8352e; }
.ink-chart { width: 100%; height: auto; }

.ink-list { list-style: none; padding: 0; margin: 0; display: grid; gap: 10px; width: 100%; text-align: left; }
.ink-list li {
  border-bottom: 1px solid rgba(0, 0, 0, 0.18); padding-bottom: 8px;
  font-family: var(--font-ks-display); font-size: 13px; display: flex; gap: 10px;
}
.ink-list li span { font-family: var(--font-ks-meta); font-size: 10px; opacity: 0.6; }
.ink-list--dark li { border-bottom-color: rgba(255, 255, 255, 0.18); }
.ink-list--dark a { color: #ffffff; text-decoration: none; display: flex; gap: 10px; width: 100%; }
.ink-list--dark a:hover { color: #ffd43b; }

.ink-link {
  font-family: var(--font-ks-meta); font-size: 10.5px; letter-spacing: 0.16em;
  color: #111111; text-decoration: underline; text-underline-offset: 4px;
}
.ink-link--light { color: #ffffff; }

.stub-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }
.stub {
  border: 1px solid rgba(0, 0, 0, 0.25); background: #f4f3ef; padding: 12px;
  text-decoration: none; color: #111111; display: grid; gap: 3px;
}
.stub:hover { background: #111111; color: #ffffff; }
.stub span { font-family: var(--font-ks-meta); font-size: 9px; opacity: 0.6; }
.stub strong { font-family: var(--font-ks-serif); font-size: 16px; font-weight: 400; }
.stub small { font-family: var(--font-ks-meta); font-size: 9px; opacity: 0.72; }

.ksb__hint {
  margin: 0; text-align: center;
  font-family: var(--font-ks-meta); font-size: 10px; letter-spacing: 0.12em;
  color: rgba(255, 255, 255, 0.52);
}

@media (max-width: 960px) {
  .ksb__margin-meta { display: none; }
}
@media (max-width: 720px) {
  .ksb__archive-tab { top: 14px; font-size: 9px; padding: 8px 16px 8px 12px; }
  .ksb__book { grid-template-columns: 1fr; min-height: 0; }
  .ksb__page--paper { border-right: 0; border-bottom: 1px solid rgba(0, 0, 0, 0.18); }
  .ksb__spread-wrap { grid-template-columns: 1fr; }
  .ksb__nav { width: 100%; background: rgba(255, 255, 255, 0.06); border: 1px solid rgba(255, 255, 255, 0.16); }
}
</style>
