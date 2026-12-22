<script setup lang="ts">
import { MIND_GLITCH_VIDEOS } from '~/content/elevate-videos'
import { LLM_SKILLS } from '~/content/skills'

useSeoMeta({
  title: 'Entertrainer',
  description: 'Mind Glitch shorts, AI skills, and daily games.',
  ogTitle: 'Entertrainer',
  ogDescription: 'Mind Glitch shorts, AI skills, and daily games.'
})

type SectionKey = 'elevate' | 'empower' | 'engage'

const activeSection = ref<SectionKey | null>(null)

function toggleSection(key: SectionKey) {
  activeSection.value = activeSection.value === key ? null : key
}

const sections: {
  key: SectionKey
  num: string
  title: string
  hint: string
  plain: string
  to: string
  cta: string
}[] = [
  {
    key: 'elevate',
    num: '01',
    title: 'Elevate',
    hint: `Mind Glitch · ${MIND_GLITCH_VIDEOS.length} Shorts · EN / हिन्दी`,
    plain: 'Watch short videos about how your mind works',
    to: '/elevate',
    cta: 'Open Elevate'
  },
  {
    key: 'empower',
    num: '02',
    title: 'Empower',
    hint: `${LLM_SKILLS.length} AI Skills`,
    plain: 'Useful AI skills you can copy and use today',
    to: '/empower',
    cta: 'Open Empower'
  },
  {
    key: 'engage',
    num: '03',
    title: 'Engage',
    hint: 'Stack · Word of the Day · Afterimage · Mind Reader',
    plain: 'Play a one-minute game, right here',
    to: '/engage',
    cta: 'Open Engage'
  }
]
</script>

<template>
  <div class="hm">
    <!-- Hero: Perfected Sun + Hazy Rotating Verse -->
    <section class="hm__hero" aria-label="Entertrainer">
      <h1 class="hm__sr">Entertrainer — Mind Glitch shorts, AI skills, and daily games</h1>
      <div class="hm__sun-stage">
        <BrandSun class="hm__sun" />
        <div class="hm__quote">
          <BrandSunQuote />
        </div>
      </div>
    </section>

    <!-- Single-Hub Interactive Links: One tap reveals dynamic preview + CTA button -->
    <section class="hm__hub" aria-label="Explore Entertrainer">
      <div
        v-for="sec in sections"
        :key="sec.key"
        class="hm__row"
        :class="{ 'is-open': activeSection === sec.key }"
      >
        <button
          type="button"
          class="hm__trigger"
          :aria-expanded="activeSection === sec.key"
          :aria-controls="`preview-${sec.key}`"
          @click="toggleSection(sec.key)"
        >
          <span class="hm__num br-meta">{{ sec.num }}</span>
          <span class="hm__titles"><span class="hm__name br-display">{{ sec.title }}</span><span class="hm__plain">{{ sec.plain }}</span></span>
          <span class="hm__hint br-meta">{{ sec.hint }}</span>
          <span class="hm__chev" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="18" height="18">
              <path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" />
            </svg>
          </span>
        </button>

        <div
          :id="`preview-${sec.key}`"
          class="hm__drawer"
          :class="{ 'is-open': activeSection === sec.key }"
          :inert="activeSection !== sec.key || undefined"
          :aria-hidden="activeSection !== sec.key"
        >
          <div class="hm__drawer-inner">
            <!-- ELEVATE: Flashy Mind Glitch Episode Strip -->
            <div v-if="sec.key === 'elevate'" class="hm__preview hm__preview--elevate">
              <div class="hm__ep-strip">
                <NuxtLink
                  v-for="(ep, idx) in MIND_GLITCH_VIDEOS"
                  :key="ep.slug"
                  :to="`/elevate/${ep.slug}`"
                  class="hm__ep"
                  :style="{ '--i': idx }"
                >
                  <div class="hm__ep-media">
                    <img :src="ep.poster" :alt="ep.title" loading="lazy" />
                    <span class="hm__ep-badge br-meta">EP {{ String(idx + 1).padStart(2, '0') }}</span>
                    <span class="hm__ep-play" aria-hidden="true">
                      <svg viewBox="0 0 24 24" width="16" height="16">
                        <path d="M8 5.5v13l11-6.5z" fill="currentColor" />
                      </svg>
                    </span>
                  </div>
                  <span class="hm__ep-title">{{ ep.title }}</span>
                </NuxtLink>
              </div>
              <div class="hm__bar">
                <span class="br-meta hm__bar-note">Mind Glitch · EN &amp; हिन्दी</span>
                <NuxtLink :to="sec.to" class="hm__cta">
                  <span>{{ sec.cta }}</span>
                  <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">
                    <path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" />
                  </svg>
                </NuxtLink>
              </div>
            </div>

            <!-- EMPOWER: Dynamic Minimal Skills Strip -->
            <div v-else-if="sec.key === 'empower'" class="hm__preview hm__preview--empower">
              <div class="hm__sk-grid">
                <NuxtLink
                  v-for="(sk, idx) in LLM_SKILLS"
                  :key="sk.slug"
                  :to="`/empower/${sk.slug}`"
                  class="hm__sk"
                  :style="{ '--i': idx }"
                >
                  <span class="hm__sk-name">{{ sk.name }}</span>
                  <span class="hm__sk-tag">{{ sk.tagline }}</span>
                </NuxtLink>
              </div>
              <div class="hm__bar">
                <span class="br-meta hm__bar-note">Works in Claude, ChatGPT &amp; Gemini</span>
                <NuxtLink :to="sec.to" class="hm__cta">
                  <span>{{ sec.cta }}</span>
                  <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">
                    <path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" />
                  </svg>
                </NuxtLink>
              </div>
            </div>

            <!-- ENGAGE: Dynamic Live Mini Game Tiles -->
            <div v-else class="hm__preview hm__preview--engage">
              <div class="hm__gm-grid">
                <NuxtLink to="/engage/stack" class="hm__gm" style="--i: 0">
                  <div class="hm__gm-vis hm__gm-vis--stack" aria-hidden="true">
                    <span class="hm__blk hm__blk--1" />
                    <span class="hm__blk hm__blk--2" />
                    <span class="hm__blk hm__blk--3" />
                  </div>
                  <div class="hm__gm-info">
                    <span class="hm__gm-name">Stack</span>
                    <span class="hm__gm-sub">3D Arcade</span>
                  </div>
                </NuxtLink>
                <NuxtLink to="/engage/word-of-the-day" class="hm__gm" style="--i: 1">
                  <div class="hm__gm-vis hm__gm-vis--wotd" aria-hidden="true">
                    <span class="hm__tile hm__tile--y">W</span>
                    <span class="hm__tile">O</span>
                    <span class="hm__tile hm__tile--y">D</span>
                  </div>
                  <div class="hm__gm-info">
                    <span class="hm__gm-name">Word of the Day</span>
                    <span class="hm__gm-sub">Daily Puzzle</span>
                  </div>
                </NuxtLink>
                <NuxtLink to="/engage/afterimage" class="hm__gm" style="--i: 2">
                  <div class="hm__gm-vis hm__gm-vis--after" aria-hidden="true">
                    <span class="hm__ring" />
                    <span class="hm__ring hm__ring--in" />
                    <span class="hm__dot" />
                  </div>
                  <div class="hm__gm-info">
                    <span class="hm__gm-name">Afterimage</span>
                    <span class="hm__gm-sub">Optical Illusion</span>
                  </div>
                </NuxtLink>
                <NuxtLink to="/engage/read-my-mind" class="hm__gm" style="--i: 3">
                  <div class="hm__gm-vis hm__gm-vis--mind" aria-hidden="true">
                    <span class="hm__eye" />
                  </div>
                  <div class="hm__gm-info">
                    <span class="hm__gm-name">Mind Reader</span>
                    <span class="hm__gm-sub">Number Trick</span>
                  </div>
                </NuxtLink>
              </div>
              <div class="hm__bar">
                <span class="br-meta hm__bar-note">Instant browser play</span>
                <NuxtLink :to="sec.to" class="hm__cta">
                  <span>{{ sec.cta }}</span>
                  <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">
                    <path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" />
                  </svg>
                </NuxtLink>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<style scoped>
.hm__sr { position: absolute; width: 1px; height: 1px; overflow: hidden; clip: rect(0 0 0 0); white-space: nowrap; }
.hm {
  min-height: calc(var(--fl-vh, 100dvh) - 60px);
  background: var(--paper);
  color: var(--ink);
  display: flex;
  flex-direction: column;
  align-items: center;
  padding: clamp(14px, 3vw, 40px) max(clamp(14px, 4vw, 32px), env(safe-area-inset-left, 0px)) calc(clamp(36px, 6vw, 72px) + env(safe-area-inset-bottom, 0px)) max(clamp(14px, 4vw, 32px), env(safe-area-inset-right, 0px));
  gap: clamp(24px, 4vw, 44px);
}

/* Hero Sun + Quote */
.hm__hero {
  width: 100%;
  max-width: 780px;
  display: grid;
  place-items: center;
  padding-top: clamp(6px, 2vw, 22px);
}

.hm__sun-stage {
  position: relative;
  width: 100%;
  display: grid;
  place-items: center;
  min-height: min(clamp(240px, 38vw, 396px), 52svh);
}

.hm__sun {
  grid-area: 1 / 1;
  justify-self: center;
  margin-inline: auto;
}

.hm__quote {
  grid-area: 1 / 1;
  position: relative;
  z-index: 2;
  width: min(88vw, 660px);
  margin-inline: auto;
  justify-self: center;
  padding: 0 10px;
  box-sizing: border-box;
}

/* Single-Home Interactive Hub */
.hm__hub {
  width: 100%;
  max-width: 760px;
  display: grid;
  gap: 12px;
}

.hm__row {
  border-radius: 18px;
  border: 1px solid color-mix(in srgb, var(--ink) 16%, transparent);
  background: color-mix(in srgb, var(--paper-2) 72%, var(--paper));
  overflow: hidden;
  transition:
    border-color 0.28s cubic-bezier(0.22, 1, 0.36, 1),
    box-shadow 0.32s cubic-bezier(0.22, 1, 0.36, 1),
    transform 0.24s cubic-bezier(0.22, 1, 0.36, 1);
}

.hm__row:hover {
  border-color: color-mix(in srgb, var(--ink) 38%, transparent);
}

.hm__row.is-open {
  border-color: #FFD43B;
  background: #111114;
  color: #F7F1E4;
  box-shadow: 0 18px 46px rgba(0, 0, 0, 0.18), 0 0 0 1px rgba(255, 212, 59, 0.24);
}

.hm__trigger {
  width: 100%;
  border: 0;
  background: transparent;
  color: inherit;
  cursor: pointer;
  padding: clamp(16px, 2.4vw, 22px) clamp(18px, 2.8vw, 26px);
  display: grid;
  grid-template-columns: auto 1fr auto auto;
  align-items: center;
  gap: 14px;
  text-align: left;
}

.hm__num {
  color: var(--muted);
  font-size: 11px;
  letter-spacing: 0.14em;
}
.hm__row.is-open .hm__num {
  color: #FFD43B;
}

.hm__name {
  font-size: clamp(24px, 3.6vw, 34px);
  line-height: 1;
  letter-spacing: -0.025em;
}

.hm__hint {
  color: var(--muted);
  font-size: 11px;
  letter-spacing: 0.08em;
  white-space: nowrap;
}
.hm__row.is-open .hm__hint {
  color: rgba(247, 241, 228, 0.65);
}

.hm__chev {
  width: 32px;
  height: 32px;
  border-radius: 999px;
  display: grid;
  place-items: center;
  border: 1px solid color-mix(in srgb, currentColor 20%, transparent);
  transition: transform 0.34s cubic-bezier(0.22, 1, 0.36, 1), background-color 0.22s ease, color 0.22s ease;
}

.hm__row.is-open .hm__chev {
  transform: rotate(180deg);
  background: #FFD43B;
  color: #141416;
  border-color: #FFD43B;
}

/* Smooth Dynamic Drawer */
.hm__drawer {
  visibility: hidden;
  display: grid;
  grid-template-rows: 0fr;
  opacity: 0;
  transition:
    grid-template-rows 0.38s cubic-bezier(0.22, 1, 0.36, 1),
    opacity 0.28s ease;
}
.hm__drawer.is-open {
  visibility: visible;
  grid-template-rows: 1fr;
  opacity: 1;
}
.hm__drawer-inner {
  min-height: 0;
  overflow: hidden;
}

.hm__preview {
  padding: 2px clamp(18px, 2.8vw, 26px) 22px;
  display: grid;
  gap: 16px;
}

/* Elevate Episode Preview Cards */
.hm__ep-strip {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
}

.hm__ep {
  display: grid;
  gap: 7px;
  text-decoration: none;
  color: #F7F1E4;
  opacity: 0;
  transform: translateY(14px) scale(0.97);
  transition: transform 0.22s ease;
}
.hm__drawer.is-open .hm__ep {
  animation: hm-pop 0.44s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  animation-delay: calc(var(--i) * 75ms + 60ms);
}
.hm__ep:hover {
  transform: translateY(-3px);
}

.hm__ep-media {
  position: relative;
  aspect-ratio: 16 / 9;
  border-radius: 11px;
  overflow: hidden;
  border: 1px solid rgba(255, 255, 255, 0.14);
  background: #070709;
}
.hm__ep-media img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.35s ease;
}
.hm__ep:hover .hm__ep-media img {
  transform: scale(1.06);
}
.hm__ep-badge {
  position: absolute;
  top: 7px;
  left: 7px;
  padding: 3px 7px;
  border-radius: 999px;
  background: rgba(14, 14, 18, 0.82);
  color: #FFD43B;
  font-size: 9.5px;
  letter-spacing: 0.1em;
}
.hm__ep-play {
  position: absolute;
  right: 8px;
  bottom: 8px;
  width: 30px;
  height: 30px;
  border-radius: 999px;
  background: #FFD43B;
  color: #141416;
  display: grid;
  place-items: center;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.38);
}
.hm__ep-title {
  font: 600 13px/1.25 var(--font-ui);
  color: #FFFFFF;
}

/* Empower Skills Preview Grid */
.hm__sk-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
}
.hm__sk {
  display: grid;
  gap: 4px;
  padding: 13px 14px;
  border-radius: 12px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.11);
  text-decoration: none;
  color: #FFFFFF;
  opacity: 0;
  transform: translateY(12px);
  transition: border-color 0.2s ease, background-color 0.2s ease;
}
.hm__drawer.is-open .hm__sk {
  animation: hm-pop 0.4s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  animation-delay: calc(var(--i) * 60ms + 50ms);
}
.hm__sk:hover {
  border-color: #FFD43B;
  background: rgba(255, 212, 59, 0.09);
}
.hm__sk-name {
  font: 700 14px/1.2 var(--font-mono);
  color: #FFD43B;
}
.hm__sk-tag {
  font: 400 12.5px/1.35 var(--font-ui);
  color: rgba(247, 241, 228, 0.78);
}

/* Engage Games Preview Grid */
.hm__gm-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 220px), 1fr));
  gap: 12px;
}
.hm__gm {
  display: flex;
  align-items: center;
  gap: 14px;
  padding: 14px;
  border-radius: 12px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.11);
  text-decoration: none;
  color: #FFFFFF;
  opacity: 0;
  transform: translateY(12px);
  transition: border-color 0.2s ease, background-color 0.2s ease;
}
.hm__drawer.is-open .hm__gm {
  animation: hm-pop 0.4s cubic-bezier(0.22, 1, 0.36, 1) forwards;
  animation-delay: calc(var(--i) * 75ms + 50ms);
}
.hm__gm:hover {
  border-color: #FFD43B;
  background: rgba(255, 212, 59, 0.09);
}
.hm__gm-vis {
  width: 56px;
  height: 44px;
  border-radius: 9px;
  background: #F6F0E2;
  display: flex;
  align-items: center;
  justify-content: center;
  flex: none;
}
.hm__gm-vis--stack {
  flex-direction: column;
  gap: 3px;
}
.hm__blk {
  height: 7px;
  border-radius: 2px;
  display: block;
}
.hm__blk--1 { width: 22px; background: #E8542A; }
.hm__blk--2 { width: 32px; background: #FFD43B; }
.hm__blk--3 { width: 40px; background: #161618; }

.hm__gm-vis--wotd { gap: 3px; }
.hm__gm-vis--after { position: relative; }
.hm__ring {
  position: absolute;
  width: 34px;
  height: 34px;
  border: 2.5px solid #161618;
  border-radius: 50%;
}
.hm__ring--in { width: 19px; height: 19px; }
.hm__dot {
  position: absolute;
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: #E8112D;
}
.hm__tile {
  width: 15px;
  height: 18px;
  border-radius: 3px;
  border: 1.5px solid #161618;
  background: #FFFFFF;
  color: #161618;
  display: grid;
  place-items: center;
  font: 800 9px/1 var(--font-ui);
}
.hm__tile--y { background: #FFD43B; }

.hm__gm-info { display: grid; gap: 2px; }
.hm__gm-name { font: 700 15px/1.15 var(--font-ui); color: #FFFFFF; }
.hm__gm-sub { font: 500 11.5px/1.2 var(--font-mono); color: rgba(247, 241, 228, 0.62); text-transform: uppercase; letter-spacing: 0.08em; }

/* Bottom Preview Bar + CTA Button */
.hm__bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding-top: 10px;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
}
.hm__bar-note {
  color: rgba(247, 241, 228, 0.58);
  font-size: 11px;
}
.hm__cta {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  min-height: 44px;
  padding: 0 16px;
  border-radius: 999px;
  background: #FFD43B;
  color: #141416;
  text-decoration: none;
  font: 700 13.5px/1 var(--font-ui);
  transition: transform 0.16s ease, background-color 0.16s ease;
}
.hm__cta:hover {
  background: #FFE270;
  transform: translateX(2px);
}

@keyframes hm-pop {
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}



.hm__titles { display: grid; gap: 3px; min-width: 0; }
.hm__plain { font: 500 clamp(13px, 1.6vw, 14.5px)/1.35 var(--font-ui); color: var(--muted); text-wrap: pretty; }
.hm__row.is-open .hm__plain { color: rgba(247, 241, 228, 0.72); }
.hm__eye { width: 30px; height: 18px; border: 2.5px solid #161618; border-radius: 999px; position: relative; }
.hm__eye::after { content: ''; position: absolute; inset: 50% auto auto 50%; width: 8px; height: 8px; border-radius: 50%; background: #161618; translate: -50% -50%; }
.hm__trigger { min-height: 72px; }
.hm__trigger:active { transform: scale(.995); }
@media (max-width: 640px) {
  .hm { gap: clamp(14px, 3.5vw, 22px); }
  .hm__hint { display: none; }
  .hm__trigger { grid-template-columns: auto 1fr auto; min-height: 76px; padding: 16px; }
  .hm__name { font-size: clamp(25px, 7.4vw, 32px); }
  /* Episodes become a thumb-swipe strip, not a tall stack. */
  .hm__ep-strip { display: flex; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; margin-inline: -16px; padding-inline: 16px; padding-bottom: 4px; }
  .hm__ep-strip::-webkit-scrollbar { display: none; }
  .hm__ep { flex: 0 0 min(78%, 300px); scroll-snap-align: start; }
  .hm__sk-grid, .hm__gm-grid { grid-template-columns: 1fr; }
  .hm__bar { flex-direction: column; align-items: stretch; }
  .hm__bar-note { text-align: center; }
  .hm__cta { justify-content: center; min-height: 52px; font-size: 15px; }
  .hm__quote { width: min(92vw, 660px); }
}
@media (max-height: 500px) and (orientation: landscape) {
  .hm__sun-stage { min-height: min(300px, 62svh); }
  .hm__hub { max-width: 860px; }
}

@media (prefers-reduced-motion: reduce) {
  .hm__drawer,
  .hm__chev,
  .hm__ep,
  .hm__sk,
  .hm__gm {
    animation: none !important;
    transition: none !important;
    opacity: 1 !important;
    transform: none !important;
  }
}
</style>
