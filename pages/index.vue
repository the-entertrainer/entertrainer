<script setup lang="ts">
import { MIND_GLITCH_VIDEOS } from '~/content/elevate-videos'
import { ELEVATE_ID_INSIGHTS } from '~/content/cogsci-storyline'
import { LLM_SKILLS } from '~/content/skills'

useSeoMeta({
  title: 'Entertrainer',
  description: 'Kinetic cognitive science, Mind Glitch shorts, portable AI skills, and a visual Articulate Rise 360 code block studio.',
  ogTitle: 'Entertrainer',
  ogDescription: 'Kinetic cognitive science, Mind Glitch shorts, portable AI skills, and a visual Articulate Rise 360 code block studio.'
})

const root = ref<HTMLElement | null>(null)
const { run } = useMotion(root)

const activeEp = ref(0)
const quoteY = ref(0)
let quoteRaf = 0

const currentEp = computed(() => MIND_GLITCH_VIDEOS[activeEp.value] ?? MIND_GLITCH_VIDEOS[0]!)
const currentInsight = computed(() => ELEVATE_ID_INSIGHTS[currentEp.value.slug])

function stepEp(dir: number) {
  const n = MIND_GLITCH_VIDEOS.length
  activeEp.value = (activeEp.value + dir + n) % n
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
  quoteY.value = Number((p * -18).toFixed(2))
}

function onScroll() {
  if (!quoteRaf) quoteRaf = requestAnimationFrame(updateQuoteParallax)
}

onMounted(() => {
  updateQuoteParallax()
  window.addEventListener('scroll', onScroll, { passive: true })

  void run((m) => {
    const { gsap, ScrollTrigger, k, d } = m
    if (!m.late) {
      gsap.from('.hm__headline-word', {
        yPercent: 105 * d,
        opacity: 0,
        duration: 0.85 * k,
        stagger: 0.06 * k,
        ease: 'ink',
        clearProps: 'transform,opacity'
      })
      gsap.from('.hm__badge', {
        scale: 0.88,
        opacity: 0,
        y: 14 * d,
        duration: 0.65 * k,
        stagger: 0.08 * k,
        delay: 0.15 * k,
        ease: 'stamp',
        clearProps: 'transform,opacity'
      })
    }

    gsap.utils.toArray<HTMLElement>('.hm__chapter').forEach((el) => {
      gsap.from(el, {
        y: 26 * d,
        duration: 0.75 * k,
        ease: 'ink',
        clearProps: 'transform',
        scrollTrigger: {
          trigger: el,
          start: 'top 90%',
          once: true
        }
      })
    })
  })
})

onBeforeUnmount(() => {
  cancelAnimationFrame(quoteRaf)
  window.removeEventListener('scroll', onScroll)
})

const MARQUEE_ITEMS = [
  'COGNITIVE LOAD THEORY',
  'SPACED RETRIEVAL',
  'DUAL CODING',
  'ZEIGARNIK LOOP',
  'RISE CODE STUDIO',
  'PORTABLE AI SKILLS',
  'BILINGUAL MIND GLITCH',
  'WORKING MEMORY'
]
</script>

<template>
  <div ref="root" class="hm">
    <!-- 1. HERO: Living 3D Sun + Vedic Verse + Readymag-Style Kinetic Statement -->
    <section class="hm__hero" aria-label="Entertrainer">
      <div class="hm__sun-stage">
        <BrandSun class="hm__sun" />
        <div class="hm__quote" :style="{ '--quote-y': `${quoteY}px` }">
          <BrandSunQuote />
        </div>
      </div>

      <div class="hm__statement">
        <div class="hm__badges" aria-hidden="true">
          <span class="hm__badge hm__badge--sun">CogSci Lab</span>
          <span class="hm__badge hm__badge--cobalt">Rise 360 Studio</span>
          <span class="hm__badge">EN / हिन्दी Shorts</span>
        </div>

        <h1 class="hm__headline br-display">
          <span class="br-mask"><span class="hm__headline-word">Where learning</span></span>
          <span class="br-mask"><span class="hm__headline-word">science <em class="hm__kinetic">starts moving.</em></span></span>
        </h1>

        <p class="hm__sub">
          Playable cognitive psychology and a visual, zero-code Articulate Rise 360 block builder for instructional designers.
        </p>

        <div class="hm__hero-ctas">
          <a href="#cogsci-lab" class="hm__btn hm__btn--primary">
            <span>Try the live CogSci lab</span>
            <EdSignalIcon name="arrow" />
          </a>
          <NuxtLink to="/empower#rise-studio" class="hm__btn hm__btn--ghost">
            <span>Rise Code Block Studio</span>
            <EdSignalIcon name="arrow" />
          </NuxtLink>
        </div>
      </div>
    </section>

    <!-- 2. KINETIC TICKER STRIP -->
    <div class="hm__ticker" aria-hidden="true">
      <div class="br-marquee">
        <div class="br-marquee__track">
          <span v-for="(item, i) in [...MARQUEE_ITEMS, ...MARQUEE_ITEMS]" :key="i" class="hm__tick-item br-meta">
            {{ item }} <i class="hm__tick-dot" />
          </span>
        </div>
      </div>
    </div>

    <!-- 3. INTERACTIVE COGSCI PLAYGROUND (Tap to Try) -->
    <div id="cogsci-lab" class="hm__section">
      <EdCogSciPlayground />
    </div>

    <!-- 4. CHAPTER 01 · ELEVATE (Mind Glitch + ID Insights) -->
    <section class="hm__section hm__chapter" aria-label="Elevate: Mind Glitch shorts">
      <header class="hm__ch-head">
        <div>
          <span class="br-meta hm__ch-num">01 · Elevate · Mind Glitch</span>
          <h2 class="br-display hm__ch-title">Short psychology films with an ID playbook</h2>
        </div>
        <NuxtLink to="/elevate" class="hm__ch-link br-meta">
          <span>Open all {{ MIND_GLITCH_VIDEOS.length }} shorts</span>
          <EdSignalIcon name="arrow" />
        </NuxtLink>
      </header>

      <div class="hm__elevate-card">
        <NuxtLink
          :key="currentEp.slug"
          :to="`/elevate/${currentEp.slug}`"
          class="hm__ep-poster"
          :aria-label="`Watch ${currentEp.title}`"
        >
          <img
            :src="currentEp.poster"
            :alt="currentEp.title"
            width="640"
            height="360"
            loading="lazy"
          />
          <span class="hm__ep-badge br-meta">EP {{ String(activeEp + 1).padStart(2, '0') }} · {{ currentEp.tracks.en.duration }} · EN / हिन्दी</span>
          <span class="hm__ep-play" aria-hidden="true">
            <EdSignalIcon name="play" />
          </span>
        </NuxtLink>

        <div class="hm__ep-info">
          <h3 class="br-display hm__ep-title">
            <NuxtLink :to="`/elevate/${currentEp.slug}`">{{ currentEp.title }}</NuxtLink>
          </h3>
          <p class="hm__ep-dek">{{ currentEp.dek }}</p>

          <div v-if="currentInsight" class="hm__ep-id">
            <span class="br-meta hm__ep-id-tag">Course design takeaway</span>
            <p>{{ currentInsight.designRule }}</p>
          </div>

          <div
            class="hm__orbit-ring"
            role="tablist"
            aria-label="Choose a Mind Glitch episode"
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
      </div>
    </section>

    <!-- 5. CHAPTER 02 · EMPOWER (Rise 360 Code Block Studio + Portable AI Skills) -->
    <section class="hm__section hm__chapter" aria-label="Empower: Rise 360 Code Block Studio and AI skills">
      <header class="hm__ch-head">
        <div>
          <span class="br-meta hm__ch-num hm__ch-num--cobalt">02 · Empower · Rise 360 &amp; Skills</span>
          <h2 class="br-display hm__ch-title">Visual Rise code blocks and portable AI skills</h2>
        </div>
        <NuxtLink to="/empower" class="hm__ch-link br-meta">
          <span>Open Empower studio</span>
          <EdSignalIcon name="arrow" />
        </NuxtLink>
      </header>

      <div class="hm__empower-split">
        <div class="hm__sl-teaser">
          <span class="br-meta hm__sl-tag">Rise 360 · WYSIWYG Builder</span>
          <h3 class="br-display hm__sl-title">Design custom Rise blocks with zero code</h3>
          <p class="hm__sl-copy">Pick a visual template, edit headings, colors, steps, or cards live in a Canva-style canvas, preview on desktop or mobile, and copy the clean Rise 360 embed code in one click.</p>
          <NuxtLink to="/empower#rise-studio" class="hm__btn hm__btn--primary">
            <span>Launch Rise Block Studio</span>
            <EdSignalIcon name="arrow" />
          </NuxtLink>
        </div>

        <div class="hm__sk-list">
          <NuxtLink
            v-for="(sk, idx) in LLM_SKILLS"
            :key="sk.slug"
            :to="`/empower/${sk.slug}`"
            class="hm__sk"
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
      </div>
    </section>

    <!-- 6. CHAPTER 03 · ENGAGE (1-Minute Perception & Recall Games) -->
    <section class="hm__section hm__chapter" aria-label="Engage: One-minute games">
      <header class="hm__ch-head">
        <div>
          <span class="br-meta hm__ch-num">03 · Engage · 1-Minute Labs</span>
          <h2 class="br-display hm__ch-title">Play the mechanic, steal it for your course</h2>
        </div>
        <NuxtLink to="/engage" class="hm__ch-link br-meta">
          <span>Open all 4 labs</span>
          <EdSignalIcon name="arrow" />
        </NuxtLink>
      </header>

      <div class="hm__gm-grid">
        <NuxtLink to="/engage/stack" class="hm__gm" data-cursor="Play">
          <div class="hm__gm-vis hm__gm-vis--stack" aria-hidden="true">
            <span class="hm__blk hm__blk--1" />
            <span class="hm__blk hm__blk--2" />
            <span class="hm__blk hm__blk--3" />
          </div>
          <div class="hm__gm-info">
            <span class="hm__gm-name">Stack</span>
            <span class="hm__gm-sub br-meta">Motor Timing</span>
          </div>
        </NuxtLink>

        <NuxtLink to="/engage/word-of-the-day" class="hm__gm" data-cursor="Play">
          <div class="hm__gm-vis hm__gm-vis--wotd" aria-hidden="true">
            <span class="hm__tile hm__tile--y">W</span>
            <span class="hm__tile">O</span>
            <span class="hm__tile hm__tile--y">D</span>
          </div>
          <div class="hm__gm-info">
            <span class="hm__gm-name">Word of the Day</span>
            <span class="hm__gm-sub br-meta">Active Recall</span>
          </div>
        </NuxtLink>

        <NuxtLink to="/engage/afterimage" class="hm__gm" data-cursor="Play">
          <div class="hm__gm-vis hm__gm-vis--after" aria-hidden="true">
            <span class="hm__ring" />
            <span class="hm__ring hm__ring--in" />
            <span class="hm__dot" />
          </div>
          <div class="hm__gm-info">
            <span class="hm__gm-name">Afterimage</span>
            <span class="hm__gm-sub br-meta">Sensory Bias</span>
          </div>
        </NuxtLink>

        <NuxtLink to="/engage/read-my-mind" class="hm__gm" data-cursor="Play">
          <div class="hm__gm-vis hm__gm-vis--mind" aria-hidden="true">
            <span class="hm__eye" />
          </div>
          <div class="hm__gm-info">
            <span class="hm__gm-name">Mind Reader</span>
            <span class="hm__gm-sub br-meta">Number Logic</span>
          </div>
        </NuxtLink>
      </div>
    </section>
  </div>
</template>

<style scoped>
.hm {
  min-height: calc(var(--fl-vh, 100dvh) - 60px);
  background: var(--paper);
  color: var(--ink);
  display: flex;
  flex-direction: column;
  align-items: center;
  padding-bottom: calc(clamp(56px, 8vw, 96px) + env(safe-area-inset-bottom, 0px));
  gap: clamp(32px, 5vw, 56px);
}

/* ── 1. Kinetic Hero ───────────────────────────────────────────────────── */
.hm__hero {
  width: 100%;
  max-width: 1040px;
  padding:
    clamp(8px, 1.8vw, 20px)
    max(clamp(16px, 4.5vw, 36px), env(safe-area-inset-left, 0px))
    0
    max(clamp(16px, 4.5vw, 36px), env(safe-area-inset-right, 0px));
  display: grid;
  justify-items: center;
  gap: clamp(10px, 1.8vw, 18px);
}

.hm__sun-stage {
  position: relative;
  width: 100%;
  display: grid;
  place-items: center;
  min-height: min(clamp(228px, 34vw, 340px), 42svh);
}
.hm__sun { grid-area: 1 / 1; justify-self: center; margin-inline: auto; }
.hm__quote {
  grid-area: 1 / 1;
  position: relative;
  z-index: 2;
  width: min(86vw, 470px);
  margin-inline: auto;
  justify-self: center;
  padding: 0 8px;
  transform: translate3d(0, var(--quote-y, 0px), 0);
  will-change: transform;
}

.hm__statement {
  display: grid;
  justify-items: center;
  text-align: center;
  gap: 12px;
  max-width: 780px;
}

.hm__badges {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 8px;
}

.hm__badge {
  padding: 6px 12px;
  border-radius: 999px;
  border: 1px solid var(--line-strong);
  background: var(--surface-elevated);
  font: 600 10.5px/1 var(--font-mono);
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--ink);
  transition: transform 0.25s var(--br-ease);
}
.hm__badge:hover { transform: translateY(-2px) rotate(-1.5deg); }
.hm__badge--sun { background: var(--accent); color: var(--accent-ink); border-color: var(--accent); }
.hm__badge--cobalt { background: var(--cobalt-soft); color: var(--cobalt); border-color: color-mix(in srgb, var(--cobalt) 40%, transparent); }

.hm__headline {
  margin: 0;
  font-size: clamp(34px, 6.4vw, 68px);
  line-height: 0.96;
  letter-spacing: -0.04em;
  color: var(--ink);
}
.hm__kinetic {
  font-style: italic;
  font-variation-settings: "opsz" 144, "SOFT" 100, "WONK" 1;
  color: var(--accent-text);
  transition: letter-spacing 0.35s var(--br-ease);
}
.hm__headline:hover .hm__kinetic { letter-spacing: -0.015em; }

.hm__sub {
  margin: 0;
  font: 400 clamp(15.5px, 2vw, 18.5px)/1.5 var(--font-ui);
  color: var(--ink-soft);
  max-width: 50ch;
}

.hm__hero-ctas {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 10px;
}

.hm__btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  min-height: 48px;
  padding: 0 20px;
  border-radius: 999px;
  font: 700 14px/1 var(--font-ui);
  text-decoration: none;
  transition: transform 0.2s var(--br-ease), background-color 0.16s ease, border-color 0.16s ease;
}
.hm__btn :deep(.ps-icon) { width: 15px; height: 15px; }
.hm__btn--primary { background: var(--accent); color: var(--accent-ink); border: 1px solid var(--accent); }
.hm__btn--primary:hover { background: var(--accent-strong); transform: translateY(-2px); }
.hm__btn--ghost { background: var(--surface-elevated); color: var(--ink); border: 1px solid var(--line-strong); }
.hm__btn--ghost:hover { border-color: var(--ink); transform: translateY(-2px); }

/* ── 2. Kinetic Ticker ─────────────────────────────────────────────────── */
.hm__ticker {
  width: 100%;
  border-top: 1px solid var(--line-strong);
  border-bottom: 1px solid var(--line-strong);
  background: var(--surface);
  padding: 12px 0;
}
.hm__tick-item {
  display: inline-flex;
  align-items: center;
  gap: 16px;
  margin-right: 16px;
  color: var(--ink-soft);
  font-size: 11px;
}
.hm__tick-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--accent);
  display: inline-block;
}

/* ── Shared Section Shell ──────────────────────────────────────────────── */
.hm__section {
  width: 100%;
  max-width: 1040px;
  padding-inline: max(clamp(16px, 4.5vw, 36px), env(safe-area-inset-left, 0px)) max(clamp(16px, 4.5vw, 36px), env(safe-area-inset-right, 0px));
  display: grid;
  gap: 18px;
}

.hm__ch-head {
  display: flex;
  flex-wrap: wrap;
  align-items: flex-end;
  justify-content: space-between;
  gap: 12px;
  padding-bottom: 14px;
  border-bottom: 2px solid var(--ink);
}
.hm__ch-num { display: block; color: var(--accent-text); font-size: 11px; margin-bottom: 6px; }
.hm__ch-num--cobalt { color: var(--cobalt); }
.hm__ch-title { margin: 0; font-size: clamp(24px, 3.8vw, 38px); line-height: 1.02; color: var(--ink); }
.hm__ch-link {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 44px;
  color: var(--ink);
  text-decoration: none;
  font-size: 11px;
}
.hm__ch-link :deep(.ps-icon) { width: 15px; height: 15px; }
.hm__ch-link:hover { text-decoration: underline; text-decoration-color: var(--accent); text-decoration-thickness: 2px; text-underline-offset: 4px; }

/* ── 4. Elevate Card ───────────────────────────────────────────────────── */
.hm__elevate-card {
  border-radius: 20px;
  background: #09090B;
  color: #F5F2EA;
  border: 1px solid rgba(245, 242, 234, 0.14);
  padding: clamp(16px, 2.8vw, 26px);
  display: grid;
  grid-template-columns: 1.15fr 1fr;
  gap: 22px;
  align-items: center;
}
@media (max-width: 820px) { .hm__elevate-card { grid-template-columns: 1fr; } }

.hm__ep-poster {
  position: relative;
  display: block;
  border-radius: 14px;
  overflow: hidden;
  border: 1px solid rgba(245, 242, 234, 0.18);
  background: #121216;
}
.hm__ep-poster img {
  width: 100%;
  height: auto;
  aspect-ratio: 16 / 9;
  object-fit: cover;
  display: block;
  transition: transform 0.45s var(--br-ease);
}
.hm__ep-poster:hover img { transform: scale(1.03); }
.hm__ep-badge {
  position: absolute;
  left: 10px;
  bottom: 10px;
  padding: 4px 10px;
  border-radius: 6px;
  background: rgba(9, 9, 11, 0.86);
  color: #FFFFFF;
  font-size: 10px;
}
.hm__ep-play {
  position: absolute;
  right: 10px;
  bottom: 10px;
  width: 46px;
  height: 46px;
  border-radius: 999px;
  background: #FFD43B;
  color: #111114;
  display: grid;
  place-items: center;
}
.hm__ep-play :deep(.ps-icon) { width: 18px; height: 18px; }

.hm__ep-info { display: grid; gap: 12px; }
.hm__ep-title { margin: 0; font-size: clamp(24px, 3.6vw, 34px); line-height: 1.04; }
.hm__ep-title a { color: #F5F2EA; text-decoration: none; }
.hm__ep-title a:hover { text-decoration: underline; text-decoration-color: #FFD43B; text-underline-offset: 4px; }
.hm__ep-dek { margin: 0; font: 400 14.5px/1.5 var(--font-ui); color: #CECCC4; }

.hm__ep-id {
  border-left: 3px solid #759BFF;
  background: rgba(117, 155, 255, 0.1);
  border-radius: 0 10px 10px 0;
  padding: 10px 12px;
  display: grid;
  gap: 3px;
}
.hm__ep-id-tag { color: #9DB8FF; font-size: 10px; }
.hm__ep-id p { margin: 0; font-size: 13px; color: #F5F2EA; line-height: 1.45; }

.hm__orbit-ring { position: relative; height: 58px; margin-top: 4px; color: rgba(245, 242, 234, 0.3); }
.hm__orbit-arc { position: absolute; inset: 0; width: 100%; height: 40px; }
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
  color: #9E9EA8;
}
.hm__planet:first-of-type { translate: -8px var(--y); }
.hm__planet:last-of-type  { translate: calc(-100% + 8px) var(--y); }
.hm__planet-dot {
  width: 11px;
  height: 11px;
  border-radius: 50%;
  border: 1.8px solid currentColor;
  background: #09090B;
  transition: background-color 0.2s ease, transform 0.24s var(--br-ease), border-color 0.2s ease;
}
.hm__planet:hover .hm__planet-dot { transform: scale(1.28); }
.hm__planet.is-active { color: #FFD43B; }
.hm__planet.is-active .hm__planet-dot {
  background: #FFD43B;
  border-color: #FFD43B;
  transform: scale(1.45);
  box-shadow: 0 0 0 5px rgba(255, 212, 59, 0.26);
}
.hm__planet-num { font-size: 10px; letter-spacing: 0.1em; }

/* ── 5. Empower Split ──────────────────────────────────────────────────── */
.hm__empower-split {
  display: grid;
  grid-template-columns: 1fr 1.2fr;
  gap: 20px;
  align-items: start;
}
@media (max-width: 820px) { .hm__empower-split { grid-template-columns: 1fr; } }

.hm__sl-teaser {
  border-radius: 18px;
  background: var(--surface-elevated);
  border: 1px solid var(--line-strong);
  padding: 22px;
  display: grid;
  gap: 12px;
  justify-items: start;
}
.hm__sl-tag { color: var(--cobalt); font-size: 10.5px; }
.hm__sl-title { margin: 0; font-size: clamp(22px, 3vw, 28px); line-height: 1.06; color: var(--ink); }
.hm__sl-copy { margin: 0; font: 400 14.5px/1.5 var(--font-ui); color: var(--ink-soft); }

.hm__sk-list { border-top: 1px solid var(--line-strong); }
.hm__sk {
  display: grid;
  grid-template-columns: 28px 1fr auto;
  align-items: center;
  gap: 12px;
  padding: 13px 6px;
  border-bottom: 1px solid var(--line-strong);
  text-decoration: none;
  color: var(--ink);
  transition: background-color 0.18s ease, padding-inline 0.22s var(--br-ease);
}
.hm__sk:hover { background: color-mix(in srgb, var(--accent) 14%, transparent); padding-inline: 12px; }
.hm__sk-idx { color: var(--cobalt); font-weight: 700; font-size: 10.5px; }
.hm__sk-body { display: grid; gap: 2px; min-width: 0; }
.hm__sk-name { font: 700 14px/1.2 var(--font-mono); color: var(--ink); }
.hm__sk-tag { font: 400 13.5px/1.4 var(--font-ui); color: var(--ink-soft); }
.hm__sk-go { color: var(--muted); display: grid; place-items: center; transition: transform 0.2s var(--br-ease); }
.hm__sk-go :deep(.ps-icon) { width: 16px; height: 16px; }
.hm__sk:hover .hm__sk-go { color: var(--ink); transform: translateX(3px); }

/* ── 6. Engage Lab Grid ────────────────────────────────────────────────── */
.hm__gm-grid {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 12px;
}
@media (max-width: 860px) { .hm__gm-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); } }
@media (max-width: 520px) { .hm__gm-grid { grid-template-columns: 1fr; } }

.hm__gm {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 14px;
  border-radius: 14px;
  background: var(--surface-elevated);
  border: 1px solid var(--line-strong);
  text-decoration: none;
  color: var(--ink);
  transition: transform 0.22s var(--br-ease), border-color 0.2s ease, background-color 0.2s ease;
}
.hm__gm:hover {
  transform: translateY(-3px);
  border-color: var(--ink);
  background: color-mix(in srgb, var(--accent) 14%, var(--surface-elevated));
}
.hm__gm-vis {
  width: 54px;
  height: 44px;
  border-radius: 9px;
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
.hm__dot { position: absolute; width: 7px; height: 7px; border-radius: 50%; background: var(--ember); }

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

.hm__gm-info { display: grid; gap: 3px; min-width: 0; }
.hm__gm-name { font: 700 15px/1.15 var(--font-ui); color: var(--ink); }
.hm__gm-sub { font-size: 10px; color: var(--cobalt); }

@media (max-width: 640px) {
  .hm__hero-ctas { width: 100%; }
  .hm__btn { width: 100%; }
}

@media (prefers-reduced-motion: reduce) {
  .hm__quote { transform: none; }
  .hm__badge, .hm__kinetic, .hm__btn, .hm__ep-poster img, .hm__planet-dot, .hm__sk, .hm__sk-go, .hm__gm {
    transition: none !important;
  }
  .hm__gm:hover, .hm__btn:hover, .hm__badge:hover { transform: none; }
}
html[data-reduce-motion="on"] .hm__quote { transform: none; }
html[data-reduce-motion="on"] .hm__badge,
html[data-reduce-motion="on"] .hm__kinetic,
html[data-reduce-motion="on"] .hm__btn,
html[data-reduce-motion="on"] .hm__ep-poster img,
html[data-reduce-motion="on"] .hm__planet-dot,
html[data-reduce-motion="on"] .hm__sk,
html[data-reduce-motion="on"] .hm__sk-go,
html[data-reduce-motion="on"] .hm__gm {
  transition: none !important;
}
html[data-reduce-motion="on"] .hm__gm:hover,
html[data-reduce-motion="on"] .hm__btn:hover,
html[data-reduce-motion="on"] .hm__badge:hover { transform: none; }
</style>
