<script setup lang="ts">
import { MIND_GLITCH_VIDEOS } from '~/content/elevate-videos'
import { LLM_SKILLS } from '~/content/skills'

useSeoMeta({
  title: 'Entertrainer',
  description: 'Short psychology videos, portable AI skills, and one-minute games for people who design how minds learn.',
  ogTitle: 'Entertrainer',
  ogDescription: 'Short psychology videos, portable AI skills, and one-minute games for people who design how minds learn.'
})

type SectionKey = 'elevate' | 'empower' | 'engage'

const activeSection = ref<SectionKey | null>('elevate')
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
  if (
    window.matchMedia('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'
  ) {
    quoteY.value = 0
    return
  }
  const p = Math.max(0, Math.min(1, window.scrollY / Math.max(420, window.innerHeight * 0.85)))
  quoteY.value = Number((p * -16).toFixed(2))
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
    plain: 'Short films on attention, memory, and judgment',
    to: '/elevate',
    cta: 'Open Elevate'
  },
  {
    key: 'empower',
    num: '02',
    title: 'Empower',
    hint: `${LLM_SKILLS.length} AI Skills`,
    plain: 'Portable skills you can paste into any AI tool',
    to: '/empower',
    cta: 'Open Empower'
  },
  {
    key: 'engage',
    num: '03',
    title: 'Engage',
    hint: '4 quick games',
    plain: 'Test your timing, recall, and perception in a minute',
    to: '/engage',
    cta: 'Open Engage'
  }
]
</script>

<template>
  <div class="hm">
    <!-- Hero: Living 3D Sun + Rotating Vedic Verse -->
    <section class="hm__hero" aria-label="Entertrainer">
      <h1 class="hm__sr">Entertrainer: Mind Glitch shorts, AI skills, and daily games</h1>
      <div class="hm__sun-stage">
        <BrandSun class="hm__sun" />
        <div class="hm__quote" :style="{ '--quote-y': `${quoteY}px` }">
          <BrandSunQuote />
        </div>
      </div>
      <div class="hm__lead">
        <p class="hm__thesis">For people who design how minds learn.</p>
        <span class="hm__rule" aria-hidden="true" />
      </div>
    </section>

    <!-- Editorial Index Drawers: hairline rules, high contrast, zero shadow clutter -->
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
          <span class="hm__titles">
            <span class="hm__name br-display">{{ sec.title }}</span>
            <span class="hm__plain">{{ sec.plain }}</span>
          </span>
          <span class="hm__hint br-meta">{{ sec.hint }}</span>
          <span class="hm__toggle" aria-hidden="true">
            <span class="hm__plus" />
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
            <!-- ELEVATE: Orbital episode selector -->
            <div v-if="sec.key === 'elevate'" class="hm__preview hm__preview--elevate">
              <div class="hm__orbit">
                <NuxtLink
                  :key="MIND_GLITCH_VIDEOS[activeEp].slug"
                  :to="`/elevate/${MIND_GLITCH_VIDEOS[activeEp].slug}`"
                  class="hm__sun-ep"
                  :aria-label="`Watch: ${MIND_GLITCH_VIDEOS[activeEp].title}`"
                >
                  <img
                    :src="MIND_GLITCH_VIDEOS[activeEp].poster"
                    :alt="MIND_GLITCH_VIDEOS[activeEp].title"
                    width="640"
                    height="360"
                    loading="lazy"
                  />
                  <span class="hm__ep-meta br-meta">
                    EP {{ String(activeEp + 1).padStart(2, '0') }} · {{ MIND_GLITCH_VIDEOS[activeEp].tracks.en.duration }}
                  </span>
                  <span class="hm__ep-play" aria-hidden="true">
                    <EdSignalIcon name="play" />
                  </span>
                </NuxtLink>

                <div :key="`copy-${activeEp}`" class="hm__sun-copy">
                  <span class="br-meta hm__sun-meta">Mind Glitch · EN &amp; हिन्दी</span>
                  <NuxtLink :to="`/elevate/${MIND_GLITCH_VIDEOS[activeEp].slug}`" class="hm__sun-title">
                    {{ MIND_GLITCH_VIDEOS[activeEp].title }}
                  </NuxtLink>
                  <p class="hm__sun-dek">{{ MIND_GLITCH_VIDEOS[activeEp].dek }}</p>
                </div>

                <div
                  class="hm__orbit-ring"
                  role="tablist"
                  aria-label="Choose an episode"
                  @keydown.left.prevent="stepEp(-1)"
                  @keydown.right.prevent="stepEp(1)"
                >
                  <svg class="hm__orbit-arc" viewBox="0 0 320 40" preserveAspectRatio="none" aria-hidden="true">
                    <path
                      d="M6 34 Q160 -20 314 34"
                      fill="none"
                      stroke="currentColor"
                      stroke-width="1.5"
                      stroke-linecap="round"
                      stroke-dasharray="0.1 6.5"
                      vector-effect="non-scaling-stroke"
                    />
                  </svg>
                  <button
                    v-for="(ep, idx) in MIND_GLITCH_VIDEOS"
                    :key="ep.slug"
                    type="button"
                    role="tab"
                    class="hm__planet"
                    :class="{ 'is-active': idx === activeEp }"
                    :style="{
                      '--x': `${MIND_GLITCH_VIDEOS.length > 1 ? (idx / (MIND_GLITCH_VIDEOS.length - 1)) * 100 : 50}%`,
                      '--y': `${MIND_GLITCH_VIDEOS.length > 1 ? Math.sin((idx / (MIND_GLITCH_VIDEOS.length - 1)) * Math.PI) * -18 : -10}px`
                    }"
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
                <span class="br-meta hm__bar-note">Tap a point on the arc to switch episodes</span>
                <NuxtLink :to="sec.to" class="hm__cta">
                  <span>{{ sec.cta }}</span>
                  <EdSignalIcon name="arrow" />
                </NuxtLink>
              </div>
            </div>

            <!-- EMPOWER: Hairline editorial index rows -->
            <div v-else-if="sec.key === 'empower'" class="hm__preview hm__preview--empower">
              <div class="hm__sk-list">
                <NuxtLink
                  v-for="(sk, idx) in LLM_SKILLS"
                  :key="sk.slug"
                  :to="`/empower/${sk.slug}`"
                  class="hm__sk"
                  :style="{ '--i': idx }"
                >
                  <span class="hm__sk-idx br-meta">{{ String(idx + 1).padStart(2, '0') }}</span>
                  <span class="hm__sk-body">
                    <span class="hm__sk-name">{{ sk.name }}</span>
                    <span class="hm__sk-tag">{{ sk.tagline }}</span>
                  </span>
                  <span class="hm__sk-go" aria-hidden="true">
                    <EdSignalIcon name="arrow" />
                  </span>
                </NuxtLink>
              </div>

              <div class="hm__bar">
                <span class="br-meta hm__bar-note">Portable Markdown for Claude, ChatGPT, and Gemini</span>
                <NuxtLink :to="sec.to" class="hm__cta">
                  <span>{{ sec.cta }}</span>
                  <EdSignalIcon name="arrow" />
                </NuxtLink>
              </div>
            </div>

            <!-- ENGAGE: Tactile 2x2 mobile lab tiles -->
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
                    <span class="hm__gm-sub br-meta">Timing</span>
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
                    <span class="hm__gm-sub br-meta">Recall</span>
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
                    <span class="hm__gm-sub br-meta">Perception</span>
                  </div>
                </NuxtLink>

                <NuxtLink to="/engage/read-my-mind" class="hm__gm" style="--i: 3">
                  <div class="hm__gm-vis hm__gm-vis--mind" aria-hidden="true">
                    <span class="hm__eye" />
                  </div>
                  <div class="hm__gm-info">
                    <span class="hm__gm-name">Mind Reader</span>
                    <span class="hm__gm-sub br-meta">Logic</span>
                  </div>
                </NuxtLink>
              </div>

              <div class="hm__bar">
                <span class="br-meta hm__bar-note">Instant browser play, no sign-up</span>
                <NuxtLink :to="sec.to" class="hm__cta">
                  <span>{{ sec.cta }}</span>
                  <EdSignalIcon name="arrow" />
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
.hm__sr {
  position: absolute;
  width: 1px;
  height: 1px;
  overflow: hidden;
  clip: rect(0 0 0 0);
  white-space: nowrap;
}

.hm {
  min-height: calc(var(--fl-vh, 100dvh) - 60px);
  background: var(--paper);
  color: var(--ink);
  display: flex;
  flex-direction: column;
  align-items: center;
  padding:
    clamp(10px, 2.5vw, 32px)
    max(clamp(16px, 4.5vw, 36px), env(safe-area-inset-left, 0px))
    calc(clamp(44px, 7vw, 80px) + env(safe-area-inset-bottom, 0px))
    max(clamp(16px, 4.5vw, 36px), env(safe-area-inset-right, 0px));
  gap: clamp(18px, 3vw, 34px);
}

/* ── Hero Sun + Verse + Thesis ─────────────────────────────────────────── */
.hm__hero {
  width: 100%;
  max-width: 820px;
  display: grid;
  justify-items: center;
  gap: clamp(10px, 2vw, 18px);
}

.hm__sun-stage {
  position: relative;
  width: 100%;
  display: grid;
  place-items: center;
  min-height: min(clamp(236px, 40vw, 390px), 48svh);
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
  width: min(90vw, 660px);
  margin-inline: auto;
  justify-self: center;
  padding: 0 8px;
  box-sizing: border-box;
  transform: translate3d(0, var(--quote-y, 0px), 0);
  will-change: transform;
}

.hm__lead {
  display: grid;
  justify-items: center;
  gap: 12px;
  text-align: center;
  padding-inline: 8px;
}

.hm__thesis {
  margin: 0;
  font: 500 clamp(14px, 2.2vw, 16px)/1.4 var(--font-ui);
  letter-spacing: -0.01em;
  color: var(--ink-soft);
  max-width: 38ch;
  text-wrap: balance;
}

.hm__rule {
  display: block;
  width: 36px;
  height: 3px;
  border-radius: 999px;
  background: var(--accent);
}

/* ── Editorial Index Hub ───────────────────────────────────────────────── */
.hm__hub {
  width: 100%;
  max-width: 780px;
  border-top: 2px solid var(--ink);
}

.hm__row {
  position: relative;
  border-bottom: 1px solid var(--line-strong);
  transition: background-color 0.25s ease;
}

.hm__row::before {
  content: '';
  position: absolute;
  left: 0;
  top: 0;
  bottom: 0;
  width: 4px;
  background: var(--accent);
  transform: scaleY(0);
  transform-origin: top;
  transition: transform 0.36s var(--br-ease);
}

.hm__row.is-open::before {
  transform: scaleY(1);
}

.hm__row.is-open {
  background: color-mix(in srgb, var(--surface) 62%, var(--paper));
}

.hm__trigger {
  width: 100%;
  border: 0;
  background: transparent;
  color: inherit;
  cursor: pointer;
  padding: clamp(18px, 2.8vw, 24px) clamp(10px, 2.4vw, 18px) clamp(18px, 2.8vw, 24px) clamp(14px, 2.8vw, 22px);
  display: grid;
  grid-template-columns: 32px 1fr auto auto;
  align-items: center;
  gap: 12px 16px;
  text-align: left;
  min-height: 76px;
}

.hm__trigger:focus-visible {
  outline: 3px solid var(--focus);
  outline-offset: -3px;
}

.hm__num {
  color: var(--muted);
  font-size: 11px;
  letter-spacing: 0.14em;
  align-self: start;
  padding-top: 7px;
}

.hm__row.is-open .hm__num {
  color: var(--accent-text);
}

.hm__titles {
  display: grid;
  gap: 4px;
  min-width: 0;
}

.hm__name {
  font-size: clamp(28px, 5vw, 42px);
  line-height: 0.96;
  letter-spacing: -0.035em;
  color: var(--ink);
  transition: transform 0.28s var(--br-ease);
}

.hm__trigger:hover .hm__name {
  transform: translateX(3px);
}

.hm__plain {
  font: 400 clamp(13.5px, 1.8vw, 15px)/1.4 var(--font-ui);
  color: var(--ink-soft);
  text-wrap: pretty;
}

.hm__hint {
  color: var(--muted);
  font-size: 10.5px;
  letter-spacing: 0.1em;
  white-space: nowrap;
}

/* Crisp architectural plus-to-minus toggle */
.hm__toggle {
  width: 40px;
  height: 40px;
  border-radius: 999px;
  display: grid;
  place-items: center;
  border: 1px solid var(--line-strong);
  transition: background-color 0.22s ease, border-color 0.22s ease;
}

.hm__row.is-open .hm__toggle {
  background: var(--accent);
  border-color: var(--accent);
}

.hm__plus {
  position: relative;
  width: 14px;
  height: 14px;
  display: block;
}

.hm__plus::before,
.hm__plus::after {
  content: '';
  position: absolute;
  left: 50%;
  top: 50%;
  background: var(--ink);
  border-radius: 2px;
  translate: -50% -50%;
  transition: transform 0.3s var(--br-ease), opacity 0.24s ease;
}

.hm__plus::before { width: 14px; height: 2px; }
.hm__plus::after  { width: 2px; height: 14px; }

.hm__row.is-open .hm__plus::before { background: var(--accent-ink); }
.hm__row.is-open .hm__plus::after {
  background: var(--accent-ink);
  transform: rotate(90deg) scaleY(0);
  opacity: 0;
}

/* ── Smooth Drawer ─────────────────────────────────────────────────────── */
.hm__drawer {
  visibility: hidden;
  display: grid;
  grid-template-rows: 0fr;
  opacity: 0;
  transition: grid-template-rows 0.42s var(--br-ease), opacity 0.28s ease, visibility 0.42s;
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
  padding: 2px clamp(14px, 2.8vw, 22px) 24px clamp(14px, 2.8vw, 22px);
  display: grid;
  gap: 18px;
}

/* ── Elevate Orbit ─────────────────────────────────────────────────────── */
.hm__orbit {
  display: grid;
  gap: 14px;
}

.hm__sun-ep {
  position: relative;
  display: block;
  border-radius: var(--r-panel);
  overflow: hidden;
  border: 1px solid var(--line-strong);
  background: var(--surface-sunken);
  animation: hm-rise 0.48s var(--br-ease) both;
}

.hm__sun-ep img {
  width: 100%;
  height: auto;
  aspect-ratio: 16 / 9;
  object-fit: cover;
  display: block;
  transition: transform 0.5s var(--br-ease);
}

.hm__sun-ep:hover img {
  transform: scale(1.03);
}

.hm__ep-meta {
  position: absolute;
  left: 12px;
  bottom: 12px;
  padding: 5px 10px;
  border-radius: 6px;
  background: rgba(22, 22, 24, 0.86);
  color: #FFFFFF;
  font-size: 10.5px;
}

.hm__ep-play {
  position: absolute;
  right: 12px;
  bottom: 12px;
  width: 46px;
  height: 46px;
  border-radius: 999px;
  background: var(--accent);
  color: var(--accent-ink);
  display: grid;
  place-items: center;
  transition: transform 0.24s var(--br-ease);
}

.hm__sun-ep:hover .hm__ep-play {
  transform: scale(1.08);
}

.hm__ep-play :deep(.ps-icon) {
  width: 18px;
  height: 18px;
}

.hm__sun-copy {
  display: grid;
  gap: 5px;
  animation: hm-rise 0.48s var(--br-ease) 55ms both;
}

.hm__sun-meta {
  color: var(--accent-text);
  font-size: 10.5px;
  letter-spacing: 0.12em;
}

.hm__sun-title {
  font-family: var(--font-display);
  font-variation-settings: "opsz" 144, "SOFT" 30, "WONK" 1;
  font-weight: 700;
  font-size: clamp(24px, 5vw, 34px);
  line-height: 1.04;
  letter-spacing: -0.028em;
  color: var(--ink);
  text-decoration: none;
  text-wrap: balance;
}

.hm__sun-title:hover {
  text-decoration: underline;
  text-decoration-color: var(--accent);
  text-decoration-thickness: 3px;
  text-underline-offset: 4px;
}

.hm__sun-dek {
  margin: 0;
  font: 400 14.5px/1.5 var(--font-ui);
  color: var(--ink-soft);
  max-width: 54ch;
  text-wrap: pretty;
}

@keyframes hm-rise {
  from { opacity: 0; transform: translateY(14px); }
  to { opacity: 1; transform: none; }
}

.hm__orbit-ring {
  position: relative;
  height: 60px;
  margin-top: 2px;
  color: var(--line-strong);
}

.hm__orbit-arc {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 40px;
}

.hm__planet {
  position: absolute;
  left: var(--x);
  top: 28px;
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
.hm__planet:last-of-type  { translate: calc(-100% + 8px) var(--y); }

.hm__planet-dot {
  width: 11px;
  height: 11px;
  border-radius: 50%;
  border: 1.8px solid currentColor;
  background: var(--paper);
  transition: background-color 0.2s ease, transform 0.24s var(--br-ease), border-color 0.2s ease;
}

.hm__planet:hover .hm__planet-dot { transform: scale(1.28); }
.hm__planet.is-active { color: var(--accent-text); }
.hm__planet.is-active .hm__planet-dot {
  background: var(--accent);
  border-color: var(--accent);
  transform: scale(1.45);
  box-shadow: 0 0 0 5px color-mix(in srgb, var(--accent) 26%, transparent);
}

.hm__planet-num { font-size: 10px; letter-spacing: 0.1em; }

.hm__planet:focus-visible,
.hm__sun-ep:focus-visible {
  outline: 3px solid var(--focus);
  outline-offset: 3px;
  border-radius: 10px;
}

/* ── Empower Editorial List ────────────────────────────────────────────── */
.hm__sk-list {
  border-top: 1px solid var(--line);
}

.hm__sk {
  display: grid;
  grid-template-columns: 28px 1fr auto;
  align-items: center;
  gap: 12px;
  padding: 14px 4px;
  border-bottom: 1px solid var(--line);
  text-decoration: none;
  color: var(--ink);
  opacity: 0;
  transform: translateY(10px);
  transition: background-color 0.18s ease, padding-inline 0.22s var(--br-ease);
}

.hm__drawer.is-open .hm__sk {
  animation: hm-rise 0.4s var(--br-ease) forwards;
  animation-delay: calc(var(--i) * 50ms + 40ms);
}

.hm__sk:hover {
  background: color-mix(in srgb, var(--accent) 14%, transparent);
  padding-inline: 10px;
}

.hm__sk-idx {
  color: var(--muted);
  font-size: 10.5px;
}

.hm__sk-body {
  display: grid;
  gap: 3px;
  min-width: 0;
}

.hm__sk-name {
  font: 600 14.5px/1.2 var(--font-mono);
  color: var(--accent-text);
}

.hm__sk-tag {
  font: 400 13.5px/1.4 var(--font-ui);
  color: var(--ink-soft);
}

.hm__sk-go {
  color: var(--muted);
  display: grid;
  place-items: center;
  transition: transform 0.2s var(--br-ease), color 0.2s ease;
}

.hm__sk:hover .hm__sk-go {
  color: var(--ink);
  transform: translateX(3px);
}

.hm__sk-go :deep(.ps-icon) { width: 16px; height: 16px; }

/* ── Engage Lab Grid ───────────────────────────────────────────────────── */
.hm__gm-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
}

.hm__gm {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 14px;
  border-radius: 12px;
  background: var(--paper);
  border: 1px solid var(--line-strong);
  text-decoration: none;
  color: var(--ink);
  opacity: 0;
  transform: translateY(10px);
  transition: border-color 0.2s ease, background-color 0.2s ease;
}

.hm__drawer.is-open .hm__gm {
  animation: hm-rise 0.4s var(--br-ease) forwards;
  animation-delay: calc(var(--i) * 55ms + 40ms);
}

.hm__gm:hover {
  border-color: var(--ink);
  background: color-mix(in srgb, var(--accent) 16%, var(--paper));
}

.hm__gm-vis {
  width: 52px;
  height: 42px;
  border-radius: 8px;
  background: var(--surface);
  border: 1px solid var(--line);
  display: flex;
  align-items: center;
  justify-content: center;
  flex: none;
}

.hm__gm-vis--stack { flex-direction: column; gap: 3px; }
.hm__blk { height: 6px; border-radius: 2px; display: block; }
.hm__blk--1 { width: 20px; background: transparent; border: 1.8px solid var(--ink); box-sizing: border-box; }
.hm__blk--2 { width: 30px; background: var(--accent); }
.hm__blk--3 { width: 38px; background: var(--ink); }

.hm__gm-vis--wotd { gap: 3px; }
.hm__tile {
  width: 14px;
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

.hm__gm-vis--after { position: relative; }
.hm__ring { position: absolute; width: 30px; height: 30px; border: 2px solid var(--ink); border-radius: 50%; }
.hm__ring--in { width: 17px; height: 17px; }
.hm__dot { position: absolute; width: 7px; height: 7px; border-radius: 50%; background: #E02D18; }

.hm__eye {
  width: 28px;
  height: 17px;
  border: 2px solid var(--ink);
  border-radius: 999px;
  position: relative;
}
.hm__eye::after {
  content: '';
  position: absolute;
  inset: 50% auto auto 50%;
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--ink);
  translate: -50% -50%;
}

.hm__gm-info { display: grid; gap: 2px; min-width: 0; }
.hm__gm-name { font: 700 14.5px/1.15 var(--font-ui); color: var(--ink); }
.hm__gm-sub { font-size: 10px; color: var(--muted); }

/* ── Bottom Drawer Bar ─────────────────────────────────────────────────── */
.hm__bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding-top: 6px;
}

.hm__bar-note {
  color: var(--muted);
  font-size: 10.5px;
}

.hm__cta {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  min-height: 46px;
  padding: 0 20px;
  border-radius: var(--r-pill);
  background: var(--accent);
  color: var(--accent-ink);
  text-decoration: none;
  font: 700 14px/1 var(--font-ui);
  transition: transform 0.2s var(--br-ease), background-color 0.16s ease;
}

.hm__cta :deep(.ps-icon) { width: 16px; height: 16px; }
.hm__cta:hover {
  background: var(--accent-strong);
  transform: translateX(2px);
}

/* ── Mobile Craft ──────────────────────────────────────────────────────── */
@media (max-width: 640px) {
  .hm { gap: 18px; padding-top: 6px; }
  .hm__hint { display: none; }
  .hm__trigger {
    grid-template-columns: 26px 1fr auto;
    padding: 18px 8px 18px 12px;
    gap: 10px;
  }
  .hm__num { padding-top: 5px; }
  .hm__name { font-size: clamp(28px, 8.6vw, 36px); }
  .hm__toggle { width: 38px; height: 38px; }
  .hm__preview { padding: 2px 10px 22px 12px; }
  .hm__gm-grid { grid-template-columns: 1fr; }
  .hm__bar { flex-direction: column; align-items: stretch; gap: 10px; }
  .hm__bar-note { text-align: center; }
  .hm__cta { justify-content: center; min-height: 50px; font-size: 15px; }
  .hm__quote { width: min(94vw, 660px); }
}

@media (max-height: 500px) and (orientation: landscape) {
  .hm__sun-stage { min-height: min(290px, 60svh); }
  .hm__hub { max-width: 860px; }
}

/* ── Reduced Motion (OS + Settings → Motion: Off) ──────────────────────── */
@media (prefers-reduced-motion: reduce) {
  .hm__quote { transform: none; }
  .hm__drawer,
  .hm__row::before,
  .hm__name,
  .hm__plus::before,
  .hm__plus::after,
  .hm__sk,
  .hm__gm,
  .hm__sun-ep,
  .hm__sun-ep img,
  .hm__sun-copy,
  .hm__planet-dot {
    animation: none !important;
    transition: none !important;
  }
  .hm__sk,
  .hm__gm {
    opacity: 1 !important;
    transform: none !important;
  }
}

html[data-reduce-motion="on"] .hm__quote { transform: none; }
html[data-reduce-motion="on"] .hm__drawer,
html[data-reduce-motion="on"] .hm__row::before,
html[data-reduce-motion="on"] .hm__name,
html[data-reduce-motion="on"] .hm__plus::before,
html[data-reduce-motion="on"] .hm__plus::after,
html[data-reduce-motion="on"] .hm__sk,
html[data-reduce-motion="on"] .hm__gm,
html[data-reduce-motion="on"] .hm__sun-ep,
html[data-reduce-motion="on"] .hm__sun-ep img,
html[data-reduce-motion="on"] .hm__sun-copy,
html[data-reduce-motion="on"] .hm__planet-dot {
  animation: none !important;
  transition: none !important;
}
html[data-reduce-motion="on"] .hm__sk,
html[data-reduce-motion="on"] .hm__gm {
  opacity: 1 !important;
  transform: none !important;
}
</style>
