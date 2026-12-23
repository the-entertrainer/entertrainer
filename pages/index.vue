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
/* Elevate orbit: one episode in the sun at a time, the rest on its ring. */
const activeEp = ref(0)
const quoteY = ref(0)
let quoteRaf = 0
function stepEp(dir: number) {
  const n = MIND_GLITCH_VIDEOS.length
  activeEp.value = (activeEp.value + dir + n) % n
}

function toggleSection(key: SectionKey) {
  activeSection.value = activeSection.value === key ? null : key
}

function updateQuoteParallax() {
  quoteRaf = 0
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches || document.documentElement.getAttribute('data-reduce-motion') === 'on') {
    quoteY.value = 0
    return
  }
  const p = Math.max(0, Math.min(1, window.scrollY / Math.max(420, window.innerHeight * 0.85)))
  quoteY.value = Number((p * -18).toFixed(2))
}

function onScroll() {
  if (!quoteRaf) quoteRaf = requestAnimationFrame(updateQuoteParallax)
}

onMounted(() => {
  updateQuoteParallax()
  window.addEventListener('scroll', onScroll, { passive: true })
})
onBeforeUnmount(() => {
  cancelAnimationFrame(quoteRaf)
  window.removeEventListener('scroll', onScroll)
})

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
        <div class="hm__quote" :style="{ '--quote-y': `${quoteY}px` }">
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
              <path d="M6 9l6 6 6-6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" />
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
            <!-- ELEVATE: episodes in orbit around the sun. One sits in
                 the light, the rest wait on the ring. Tap a point on
                 the ring (or use arrow keys) to bring the next one in. -->
            <div v-if="sec.key === 'elevate'" class="hm__preview hm__preview--elevate">
              <div class="hm__orbit">
                <NuxtLink
                  :key="MIND_GLITCH_VIDEOS[activeEp].slug"
                  :to="`/elevate/${MIND_GLITCH_VIDEOS[activeEp].slug}`"
                  class="hm__sun-ep"
                  :aria-label="`Watch: ${MIND_GLITCH_VIDEOS[activeEp].title}`"
                >
                  <span class="hm__sun-disc" aria-hidden="true" />
                  <img :src="MIND_GLITCH_VIDEOS[activeEp].poster" :alt="MIND_GLITCH_VIDEOS[activeEp].title" loading="lazy" />
                  <span class="hm__ep-play" aria-hidden="true">
                    <svg viewBox="0 0 24 24" width="18" height="18">
                      <path d="M8 5.5v13l11-6.5z" fill="currentColor" />
                    </svg>
                  </span>
                </NuxtLink>
                <div class="hm__sun-copy" :key="`copy-${activeEp}`">
                  <span class="br-meta hm__sun-meta">Mind Glitch · Episode {{ activeEp + 1 }} of {{ MIND_GLITCH_VIDEOS.length }} · {{ MIND_GLITCH_VIDEOS[activeEp].tracks.en.duration }} · EN &amp; हिन्दी</span>
                  <span class="hm__sun-title">{{ MIND_GLITCH_VIDEOS[activeEp].title }}</span>
                  <span class="hm__sun-dek">{{ MIND_GLITCH_VIDEOS[activeEp].dek }}</span>
                </div>
                <div
                  class="hm__orbit-ring"
                  role="tablist"
                  aria-label="Choose an episode"
                  @keydown.left.prevent="stepEp(-1)"
                  @keydown.right.prevent="stepEp(1)"
                >
                  <svg class="hm__orbit-arc" viewBox="0 0 320 44" preserveAspectRatio="none" aria-hidden="true">
                    <path d="M6 40 Q160 -26 314 40" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-dasharray="0.1 7" vector-effect="non-scaling-stroke" />
                  </svg>
                  <button
                    v-for="(ep, idx) in MIND_GLITCH_VIDEOS"
                    :key="ep.slug"
                    type="button"
                    role="tab"
                    class="hm__planet"
                    :class="{ 'is-active': idx === activeEp }"
                    :style="{ '--x': `${MIND_GLITCH_VIDEOS.length > 1 ? (idx / (MIND_GLITCH_VIDEOS.length - 1)) * 100 : 50}%`, '--y': `${MIND_GLITCH_VIDEOS.length > 1 ? Math.sin((idx / (MIND_GLITCH_VIDEOS.length - 1)) * Math.PI) * -22 : -12}px` }"
                    :aria-selected="idx === activeEp"
                    :aria-label="`Episode ${idx + 1}: ${ep.title}`"
                    @click="activeEp = idx"
                  >
                    <span class="hm__planet-dot" aria-hidden="true" />
                    <span class="hm__planet-num br-meta" aria-hidden="true">{{ String(idx + 1).padStart(2, '0') }}</span>
                  </button>
                </div>
              </div>
              <div class="hm__bar">
                <span class="br-meta hm__bar-note">Tap a point on the ring for the next one</span>
                <NuxtLink :to="sec.to" class="hm__cta">
                  <span>{{ sec.cta }}</span>
                  <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">
                    <path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" />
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
                    <path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" />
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
                    <path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" />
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
  transform: translate3d(0, var(--quote-y, 0px), 0);
  will-change: transform;
}

/* Single-Home Interactive Hub */
.hm__hub {
  width: 100%;
  max-width: 760px;
  display: grid;
  gap: 12px;
}

.hm__row {
  border-radius: var(--r-card);
  border: 1px solid var(--line);
  background: var(--surface-elevated);
  color: var(--ink);
  box-shadow: var(--shadow-card);
  overflow: hidden;
  transition:
    border-color 0.24s var(--br-ease),
    box-shadow 0.28s var(--br-ease),
    background-color 0.22s ease;
}

.hm__row:hover {
  border-color: var(--line-strong);
  box-shadow: var(--shadow-card-hover);
}

.hm__row.is-open {
  border-color: var(--accent);
  background: var(--surface-elevated);
  color: var(--ink);
  box-shadow: var(--shadow-card-hover), 0 0 0 1px color-mix(in srgb, var(--accent) 45%, transparent);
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
  min-height: 72px;
}
.hm__trigger:active { transform: scale(.995); }

.hm__num {
  color: var(--muted);
  font-size: 11px;
  letter-spacing: 0.14em;
}
.hm__row.is-open .hm__num {
  color: var(--accent-text);
}

.hm__name {
  font-size: clamp(24px, 3.6vw, 34px);
  line-height: 1;
  letter-spacing: -0.025em;
  color: var(--ink);
}

.hm__hint {
  color: var(--muted);
  font-size: 11px;
  letter-spacing: 0.08em;
  white-space: nowrap;
}

.hm__chev {
  width: 34px;
  height: 34px;
  border-radius: 999px;
  display: grid;
  place-items: center;
  border: 1px solid var(--line-strong);
  color: var(--ink);
  transition: transform 0.34s var(--br-ease), background-color 0.22s ease, color 0.22s ease, border-color 0.22s ease;
}

.hm__row.is-open .hm__chev {
  transform: rotate(180deg);
  background: var(--accent);
  color: var(--accent-ink);
  border-color: var(--accent);
}

/* Smooth Dynamic Drawer */
.hm__drawer {
  visibility: hidden;
  display: grid;
  grid-template-rows: 0fr;
  opacity: 0;
  transition:
    grid-template-rows 0.38s var(--br-ease),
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
  padding: 4px clamp(18px, 2.8vw, 26px) 22px;
  display: grid;
  gap: 16px;
}

/* Elevate orbit: one episode in the sun, the rest on its ring */
.hm__orbit { display: grid; gap: 14px; }
.hm__sun-ep {
  position: relative;
  display: block;
  border-radius: var(--r-panel);
  overflow: hidden;
  border: 1px solid var(--line);
  background: var(--surface-sunken);
  animation: hm-sunrise 0.5s var(--br-ease) both;
}
.hm__sun-ep img {
  width: 100%;
  aspect-ratio: 16 / 9;
  object-fit: cover;
  display: block;
  transition: transform 0.4s ease;
}
.hm__sun-ep:hover img { transform: scale(1.03); }
.hm__sun-disc {
  position: absolute;
  inset: auto auto -46% -8%;
  width: 46%;
  aspect-ratio: 1;
  border-radius: 50%;
  background: var(--accent);
  opacity: 0.88;
  pointer-events: none;
}
.hm__ep-play {
  position: absolute;
  right: 12px;
  bottom: 12px;
  width: 44px;
  height: 44px;
  border-radius: 999px;
  background: var(--accent);
  color: var(--accent-ink);
  display: grid;
  place-items: center;
  box-shadow: 0 6px 18px rgba(0, 0, 0, 0.28);
}
.hm__sun-copy { display: grid; gap: 5px; animation: hm-sunrise 0.5s var(--br-ease) 60ms both; }
.hm__sun-meta { color: var(--accent-text); font-size: 10.5px; letter-spacing: 0.1em; }
.hm__sun-title {
  font-family: var(--font-display);
  font-variation-settings: "opsz" 144, "SOFT" 30, "WONK" 1;
  font-size: clamp(24px, 4.6vw, 34px);
  line-height: 1.05;
  letter-spacing: -0.025em;
  color: var(--ink);
  text-wrap: balance;
}
.hm__sun-dek { font: 400 14.5px/1.48 var(--font-ui); color: var(--ink-soft); max-width: 52ch; text-wrap: pretty; }
@keyframes hm-sunrise {
  from { opacity: 0; transform: translateY(16px); }
  to { opacity: 1; transform: none; }
}
/* The ring: a dotted orbit arc, episodes as points of light on it */
.hm__orbit-ring {
  position: relative;
  height: 64px;
  margin-top: 2px;
  color: var(--line-strong);
}
.hm__orbit-arc { position: absolute; inset: 0; width: 100%; height: 44px; }
.hm__planet {
  position: absolute;
  left: var(--x);
  top: 34px;
  translate: -50% var(--y);
  min-width: 44px;
  min-height: 44px;
  border: 0;
  background: transparent;
  cursor: pointer;
  display: grid;
  justify-items: center;
  align-content: start;
  gap: 5px;
  padding: 4px 2px;
  color: var(--muted);
}
.hm__planet:first-of-type { translate: -8px var(--y); }
.hm__planet:last-of-type { translate: calc(-100% + 8px) var(--y); }
.hm__planet-dot {
  width: 11px;
  height: 11px;
  border-radius: 50%;
  border: 1.9px solid currentColor;
  background: var(--surface-elevated);
  transition: background-color 0.2s ease, transform 0.2s ease, border-color 0.2s ease;
}
.hm__planet:hover .hm__planet-dot { transform: scale(1.25); }
.hm__planet.is-active { color: var(--accent-text); }
.hm__planet.is-active .hm__planet-dot {
  background: var(--accent);
  border-color: var(--accent);
  transform: scale(1.45);
  box-shadow: 0 0 0 6px color-mix(in srgb, var(--accent) 26%, transparent);
}
.hm__planet-num { font-size: 10px; letter-spacing: 0.1em; }
.hm__planet:focus-visible, .hm__sun-ep:focus-visible {
  outline: 3px solid var(--focus);
  outline-offset: 3px;
  border-radius: 12px;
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
  padding: 14px 16px;
  border-radius: var(--r-media);
  background: var(--surface);
  border: 1px solid var(--line);
  text-decoration: none;
  color: var(--ink);
  opacity: 0;
  transform: translateY(12px);
  transition: border-color 0.2s ease, background-color 0.2s ease;
}
.hm__drawer.is-open .hm__sk {
  animation: hm-pop 0.4s var(--br-ease) forwards;
  animation-delay: calc(var(--i) * 60ms + 50ms);
}
.hm__sk:hover {
  border-color: var(--accent);
  background: color-mix(in srgb, var(--accent) 12%, var(--surface));
}
.hm__sk-name {
  font: 700 14px/1.2 var(--font-mono);
  color: var(--accent-text);
}
.hm__sk-tag {
  font: 400 13px/1.38 var(--font-ui);
  color: var(--ink-soft);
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
  border-radius: var(--r-media);
  background: var(--surface);
  border: 1px solid var(--line);
  text-decoration: none;
  color: var(--ink);
  opacity: 0;
  transform: translateY(12px);
  transition: border-color 0.2s ease, background-color 0.2s ease;
}
.hm__drawer.is-open .hm__gm {
  animation: hm-pop 0.4s var(--br-ease) forwards;
  animation-delay: calc(var(--i) * 75ms + 50ms);
}
.hm__gm:hover {
  border-color: var(--accent);
  background: color-mix(in srgb, var(--accent) 12%, var(--surface));
}
.hm__gm-vis {
  width: 56px;
  height: 44px;
  border-radius: 10px;
  background: var(--surface-elevated);
  border: 1px solid var(--line);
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
.hm__blk--1 { width: 22px; background: transparent; border: 1.9px solid var(--ink); box-sizing: border-box; }
.hm__blk--2 { width: 32px; background: var(--accent); }
.hm__blk--3 { width: 40px; background: var(--ink); }

.hm__gm-vis--wotd { gap: 3px; }
.hm__gm-vis--after { position: relative; }
.hm__ring {
  position: absolute;
  width: 32px;
  height: 32px;
  border: 2.2px solid var(--ink);
  border-radius: 50%;
}
.hm__ring--in { width: 18px; height: 18px; }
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
  border: 1.5px solid var(--ink);
  background: var(--paper);
  color: var(--ink);
  display: grid;
  place-items: center;
  font: 800 9px/1 var(--font-ui);
}
.hm__tile--y { background: var(--accent); color: var(--accent-ink); border-color: var(--accent-ink); }

.hm__gm-info { display: grid; gap: 2px; }
.hm__gm-name { font: 700 15px/1.15 var(--font-ui); color: var(--ink); }
.hm__gm-sub { font: 500 11px/1.2 var(--font-mono); color: var(--muted); text-transform: uppercase; letter-spacing: 0.08em; }

/* Bottom Preview Bar + CTA Button */
.hm__bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding-top: 12px;
  border-top: 1px solid var(--line);
}
.hm__bar-note {
  color: var(--muted);
  font-size: 11px;
}
.hm__cta {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  min-height: var(--btn-h);
  padding: 0 18px;
  border-radius: var(--r-pill);
  background: var(--accent);
  color: var(--accent-ink);
  text-decoration: none;
  font: 700 13.5px/1 var(--font-ui);
  transition: transform 0.16s ease, background-color 0.16s ease;
}
.hm__cta:hover {
  background: var(--accent-strong);
  transform: translateX(2px);
}

@keyframes hm-pop {
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}

.hm__titles { display: grid; gap: 3px; min-width: 0; }
.hm__plain { font: 500 clamp(13px, 1.6vw, 14.5px)/1.35 var(--font-ui); color: var(--ink-soft); text-wrap: pretty; }
.hm__eye { width: 30px; height: 18px; border: 2.2px solid var(--ink); border-radius: 999px; position: relative; }
.hm__eye::after { content: ''; position: absolute; inset: 50% auto auto 50%; width: 8px; height: 8px; border-radius: 50%; background: var(--ink); translate: -50% -50%; }

@media (max-width: 640px) {
  .hm { gap: clamp(14px, 3.5vw, 22px); }
  .hm__hint { display: none; }
  .hm__trigger { grid-template-columns: auto 1fr auto; min-height: 76px; padding: 16px; }
  .hm__name { font-size: clamp(25px, 7.4vw, 32px); }
  .hm__sk-grid, .hm__gm-grid { grid-template-columns: 1fr; }
  .hm__bar { flex-direction: column; align-items: stretch; }
  .hm__bar-note { text-align: center; }
  .hm__cta { justify-content: center; min-height: 50px; font-size: 15px; }
  .hm__quote { width: min(92vw, 660px); }
}
@media (max-height: 500px) and (orientation: landscape) {
  .hm__sun-stage { min-height: min(300px, 62svh); }
  .hm__hub { max-width: 860px; }
}

@media (prefers-reduced-motion: reduce) {
  .hm__quote { transform: none; }
  .hm__drawer,
  .hm__chev,
  .hm__sk,
  .hm__gm,
  .hm__sun-ep,
  .hm__sun-copy {
    animation: none !important;
    transition: none !important;
    opacity: 1 !important;
    transform: none !important;
  }
}
html[data-reduce-motion="on"] .hm__quote { transform: none; }
</style>
