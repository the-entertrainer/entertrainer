<script setup lang="ts">
import { MIND_GLITCH_VIDEOS } from '~/content/elevate-videos'
import { ELEVATE_ID_INSIGHTS, ENGAGE_ID_BLUEPRINTS } from '~/content/cogsci-storyline'
import { LLM_SKILLS } from '~/content/skills'
import { VEDIC_QUOTES } from '~/utils/vedicQuotes'

import { useThemeStore } from '~/stores/theme'

useSeoMeta({
  title: 'Entertrainer',
  description: 'Immersive 3D cognitive science, Mind Glitch shorts, portable AI skills, and Articulate Storyline 360 blueprints.',
  ogTitle: 'Entertrainer',
  ogDescription: 'Immersive 3D cognitive science, Mind Glitch shorts, portable AI skills, and Articulate Storyline 360 blueprints.'
})

const theme = useThemeStore()
const isDark = computed(() => theme.theme === 'dark')
const root = ref<HTMLElement | null>(null)
const heroRef = ref<HTMLElement | null>(null)
const { run } = useMotion(root)

// Live WebGL hero drive & scroll progress
const coreEnergy = ref(0.42)
const energyMode = ref<0 | 1 | 2>(1)
const ENERGY_LEVELS = [
  { label: 'Calm', value: 0.16 },
  { label: 'Active', value: 0.42 },
  { label: 'Surge', value: 0.88 }
]
const scrollProgress = ref(0)
const liveFps = ref(60)
const onSolarisReady = (fps: number) => {
  if (fps > 10 && fps <= 240) liveFps.value = fps
}
function setEnergy(idx: 0 | 1 | 2) {
  energyMode.value = idx
  coreEnergy.value = ENERGY_LEVELS[idx]!.value
}

// Rotating Vedic quote inside sleek museum HUD
const quoteIdx = ref(0)
const quotePaused = ref(false)
const activeQuote = computed(() => VEDIC_QUOTES[quoteIdx.value] ?? VEDIC_QUOTES[0]!)
let quoteTimer: ReturnType<typeof setInterval> | undefined

// Elevate cinema episode state
const activeEp = ref(0)
const currentEp = computed(() => MIND_GLITCH_VIDEOS[activeEp.value] ?? MIND_GLITCH_VIDEOS[0]!)
const currentInsight = computed(() => ELEVATE_ID_INSIGHTS[currentEp.value.slug])
function stepEp(dir: number) {
  const n = MIND_GLITCH_VIDEOS.length
  activeEp.value = (activeEp.value + dir + n) % n
}

const ENGAGE_LABS = [
  { id: 'stack', num: '01', name: 'Stack', href: '/engage/stack', tag: 'Motor Timing' },
  { id: 'word-of-the-day', num: '02', name: 'Word of the Day', href: '/engage/word-of-the-day', tag: 'Active Recall' },
  { id: 'afterimage', num: '03', name: 'Afterimage', href: '/engage/afterimage', tag: 'Sensory Bias' },
  { id: 'mind-reader', num: '04', name: 'Mind Reader', href: '/engage/read-my-mind', tag: 'Number Logic' }
]

const TICKER_TOP = [
  'COGNITIVE LOAD THEORY',
  'WORKING MEMORY 4 ± 1',
  'EBBINGHAUS SPACING CURVE',
  'PAIVIO DUAL CODING',
  'ZEIGARNIK LOOP',
  'ARTICULATE STORYLINE 360'
]
const TICKER_BOT = [
  'GSAP MOTION TRIGGERS',
  'PROGRESSIVE DISCLOSURE',
  'CONFIDENCE CALIBRATION',
  'BILINGUAL MIND GLITCH',
  'PORTABLE AI SKILLS',
  'ENTERTRAINER.IN'
]

let scrollRaf = 0
function handleScroll() {
  if (scrollRaf) return
  scrollRaf = requestAnimationFrame(() => {
    scrollRaf = 0
    const h = heroRef.value?.offsetHeight || window.innerHeight
    scrollProgress.value = Math.max(0, Math.min(1, window.scrollY / Math.max(1, h)))
  })
}

onMounted(() => {
  handleScroll()
  window.addEventListener('scroll', handleScroll, { passive: true })

  quoteTimer = setInterval(() => {
    if (quotePaused.value || document.hidden) return
    quoteIdx.value = (quoteIdx.value + 1) % VEDIC_QUOTES.length
  }, 6800)

  void run((m) => {
    const { gsap, k, d } = m
    if (!m.late) {
      gsap.from('.hero__reveal', {
        y: 34 * d,
        opacity: 0,
        duration: 0.9 * k,
        stagger: 0.08 * k,
        ease: 'ink',
        clearProps: 'transform,opacity'
      })
      gsap.from('.hero__ghost-word', {
        scale: 1.08,
        opacity: 0,
        duration: 1.2 * k,
        ease: 'ink',
        clearProps: 'transform,opacity'
      })
    }

    gsap.utils.toArray<HTMLElement>('.act__reveal').forEach((el) => {
      gsap.from(el, {
        y: 32 * d,
        duration: 0.8 * k,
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
  cancelAnimationFrame(scrollRaf)
  clearInterval(quoteTimer)
  window.removeEventListener('scroll', handleScroll)
})
</script>

<template>
  <div ref="root" class="home" :class="{ 'is-dark': isDark }">
    <!-- ══════════════════════════════════════════════════════════════════
         ACT 00 · FULL-BLEED 3D HERO (Short 1 Fibrous Core + Short 2 Depth Sandwich)
         ══════════════════════════════════════════════════════════════════ -->
    <section ref="heroRef" class="hero" aria-label="Entertrainer 3D hero">
      <!-- Back layer: monumental edge-to-edge kinetic display type -->
      <div
        class="hero__ghost"
        aria-hidden="true"
        :style="{ transform: `translate3d(0, ${scrollProgress * 64}px, 0) scale(${1 + scrollProgress * 0.08})` }"
      >
        <span class="hero__ghost-word">ENTERTRAINER</span>
      </div>

      <!-- Mid layer: live Three.js SolarisCore (plasma core + coiled ouroboros torus + 440 fibrous strands) -->
      <div class="hero__gl">
        <BrandSolarisCore
          :energy="coreEnergy"
          :scroll-progress="scrollProgress"
          @ready="onSolarisReady"
        />
      </div>

      <!-- Soft edge vignette for razor contrast on HUD -->
      <div class="hero__vignette" aria-hidden="true" />

      <!-- Foreground museum HUD -->
      <div class="hero__hud">
        <div class="hero__top">
          <div class="hero__pill hero__reveal br-meta">
            <span class="hero__dot" aria-hidden="true" />
            <span>CogSci · Storyline 360 · EN / हिन्दी</span>
          </div>

          <div class="hero__controls hero__reveal" role="group" aria-label="3D core energy">
            <span class="hero__fps br-meta">WEBGL · {{ liveFps }} FPS</span>
            <div class="hero__modes">
              <button
                v-for="(m, idx) in ENERGY_LEVELS"
                :key="m.label"
                type="button"
                class="hero__mode"
                :class="{ 'is-active': energyMode === idx }"
                @click="setEnergy(idx as 0 | 1 | 2)"
              >
                {{ m.label }}
              </button>
            </div>
          </div>
        </div>

        <div class="hero__bottom">
          <div class="hero__copy">
            <h1 class="hero__title br-display hero__reveal">
              Where learning<br />science <em class="hero__italic">starts moving.</em>
            </h1>
            <p class="hero__sub hero__reveal">
              Immersive cognitive psychology and ready-to-paste Articulate Storyline 360 interactions built for instructional designers.
            </p>
            <div class="hero__ctas hero__reveal">
              <a href="#cogsci-lab" class="hero__btn hero__btn--gold">
                <span>Enter the CogSci Lab</span>
                <EdSignalIcon name="arrow" />
              </a>
              <NuxtLink to="/empower#storyline-studio" class="hero__btn hero__btn--glass">
                <span>Storyline 360 Studio</span>
                <EdSignalIcon name="arrow" />
              </NuxtLink>
            </div>
          </div>

          <figure class="hero__quote hero__reveal" aria-live="off">
            <blockquote class="hero__quote-text">{{ activeQuote.en }}</blockquote>
            <figcaption class="hero__quote-meta br-meta">
              <span>{{ activeQuote.source }}</span>
              <button
                type="button"
                class="hero__quote-btn"
                :aria-label="quotePaused ? 'Resume verse rotation' : 'Pause verse rotation'"
                @click="quotePaused = !quotePaused"
              >
                <EdSignalIcon :name="quotePaused ? 'play' : 'pause'" />
              </button>
            </figcaption>
          </figure>
        </div>
      </div>
    </section>

    <!-- ══════════════════════════════════════════════════════════════════
         ACT 01 · FULL-BLEED OBSIDIAN MANIFESTO + DUAL MARQUEE
         ══════════════════════════════════════════════════════════════════ -->
    <section class="manifesto" aria-label="Studio manifesto">
      <div class="marquee-band" aria-hidden="true">
        <div class="marquee-track">
          <span v-for="(item, i) in [...TICKER_TOP, ...TICKER_TOP]" :key="`t-${i}`" class="marquee-item br-meta">
            {{ item }} <i class="marquee-sep" />
          </span>
        </div>
      </div>

      <div class="manifesto__inner act__reveal">
        <span class="br-meta manifesto__kicker">The Thesis · entertrainer.in</span>
        <h2 class="br-display manifesto__statement">
          Most e-learning puts minds to sleep. We build <em>visceral cognitive models</em> and living Storyline code that make ideas impossible to ignore.
        </h2>
        <div class="manifesto__stats">
          <div class="mstat">
            <span class="mstat__num br-display">03</span>
            <span class="mstat__lbl br-meta">Live 3D WebGL engines</span>
          </div>
          <div class="mstat">
            <span class="mstat__num br-display">04</span>
            <span class="mstat__lbl br-meta">Storyline 360 GSAP blueprints</span>
          </div>
          <div class="mstat">
            <span class="mstat__num br-display">{{ LLM_SKILLS.length }}</span>
            <span class="mstat__lbl br-meta">Portable AI SKILL.md files</span>
          </div>
          <div class="mstat">
            <span class="mstat__num br-display">{{ MIND_GLITCH_VIDEOS.length }}</span>
            <span class="mstat__lbl br-meta">Bilingual Mind Glitch shorts</span>
          </div>
        </div>
      </div>

      <div class="marquee-band marquee-band--rev" aria-hidden="true">
        <div class="marquee-track marquee-track--rev">
          <span v-for="(item, i) in [...TICKER_BOT, ...TICKER_BOT]" :key="`b-${i}`" class="marquee-item br-meta">
            {{ item }} <i class="marquee-sep marquee-sep--ember" />
          </span>
        </div>
      </div>
    </section>

    <!-- ══════════════════════════════════════════════════════════════════
         ACT 02 · INTERACTIVE COGSCI PLAYGROUND (Full-Bleed Open Stage)
         ══════════════════════════════════════════════════════════════════ -->
    <section id="cogsci-lab" class="cogsci-band" aria-label="Interactive Cognitive Science Lab">
      <div class="cogsci-band__inner act__reveal">
        <EdCogSciPlayground />
      </div>
    </section>

    <!-- ══════════════════════════════════════════════════════════════════
         ACT 03 · ELEVATE — MIND GLITCH CINEMA (Full-Bleed Dark Theater)
         ══════════════════════════════════════════════════════════════════ -->
    <section class="cinema" aria-label="Elevate: Mind Glitch shorts">
      <div class="cinema__glow" aria-hidden="true" />
      <div class="cinema__inner act__reveal">
        <header class="act-head act-head--dark">
          <div>
            <span class="br-meta act-num act-num--gold">01 · Elevate · Mind Glitch Cinema</span>
            <h2 class="br-display act-title">Bilingual psychology films with an ID playbook</h2>
          </div>
          <NuxtLink to="/elevate" class="act-link act-link--dark br-meta">
            <span>All {{ MIND_GLITCH_VIDEOS.length }} shorts</span>
            <EdSignalIcon name="arrow" />
          </NuxtLink>
        </header>

        <div class="cinema__stage">
          <NuxtLink
            :key="currentEp.slug"
            :to="`/elevate/${currentEp.slug}`"
            class="cinema__screen"
            :aria-label="`Watch ${currentEp.title}`"
          >
            <img
              :src="currentEp.poster"
              :alt="currentEp.title"
              width="960"
              height="540"
              loading="lazy"
            />
            <div class="cinema__screen-scrim" aria-hidden="true" />
            <span class="cinema__tag br-meta">EP {{ String(activeEp + 1).padStart(2, '0') }} · {{ currentEp.tracks.en.duration }} · EN / हिन्दी</span>
            <span class="cinema__play" aria-hidden="true">
              <EdSignalIcon name="play" />
            </span>
          </NuxtLink>

          <div class="cinema__meta">
            <h3 class="br-display cinema__ep-title">
              <NuxtLink :to="`/elevate/${currentEp.slug}`">{{ currentEp.title }}</NuxtLink>
            </h3>
            <p class="cinema__ep-dek">{{ currentEp.dek }}</p>

            <div v-if="currentInsight" class="cinema__insight">
              <span class="br-meta cinema__insight-k">Instructional Design Rule</span>
              <p>{{ currentInsight.designRule }}</p>
            </div>

            <div class="cinema__controls" role="tablist" aria-label="Select episode" @keydown.left.prevent="stepEp(-1)" @keydown.right.prevent="stepEp(1)">
              <button
                v-for="(ep, idx) in MIND_GLITCH_VIDEOS"
                :key="ep.slug"
                type="button"
                role="tab"
                class="cinema__ep-btn br-meta"
                :class="{ 'is-active': idx === activeEp }"
                :aria-selected="idx === activeEp"
                :aria-label="`Episode ${idx + 1}: ${ep.title}`"
                @click="activeEp = idx"
              >
                {{ String(idx + 1).padStart(2, '0') }}
              </button>
              <NuxtLink :to="`/elevate/${currentEp.slug}`" class="cinema__watch-btn">
                <span>Watch episode</span>
                <EdSignalIcon name="arrow" />
              </NuxtLink>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ══════════════════════════════════════════════════════════════════
         ACT 04 · EMPOWER — FULL-BLEED EMBER WAVE 3D TERRAIN (Short 2!)
         ══════════════════════════════════════════════════════════════════ -->
    <section class="ember-act" aria-label="Empower: Storyline 360 and AI skills">
      <BrandEmberWaveStage variant="ember" :intensity="1.08" />
      <div class="ember-act__scrim" aria-hidden="true" />

      <div class="ember-act__inner act__reveal">
        <header class="act-head act-head--dark">
          <div>
            <span class="br-meta act-num act-num--gold">02 · Empower · Storyline 360 &amp; AI Skills</span>
            <h2 class="br-display act-title">Build interactive courses that feel alive</h2>
          </div>
          <NuxtLink to="/empower" class="act-link act-link--dark br-meta">
            <span>Open Empower studio</span>
            <EdSignalIcon name="arrow" />
          </NuxtLink>
        </header>

        <div class="ember-act__grid">
          <div class="ember-glass ember-glass--hero">
            <span class="br-meta ember-kicker">Articulate Storyline 360 + GSAP</span>
            <h3 class="br-display ember-h3">Four live interactive sandboxes ready to paste</h3>
            <p class="ember-p">
              Test progressive load bars, confidence calibration sliders, kinetic choice cards, and Zeigarnik commitments directly in your browser. Inspect every variable and copy the exact JavaScript trigger.
            </p>
            <NuxtLink to="/empower#storyline-studio" class="hero__btn hero__btn--gold">
              <span>Launch Storyline Studio</span>
              <EdSignalIcon name="arrow" />
            </NuxtLink>
          </div>

          <div class="ember-skills">
            <NuxtLink
              v-for="(sk, idx) in LLM_SKILLS"
              :key="sk.slug"
              :to="`/empower/${sk.slug}`"
              class="ember-sk"
            >
              <span class="ember-sk__num br-meta">{{ String(idx + 1).padStart(2, '0') }}</span>
              <span class="ember-sk__body">
                <span class="ember-sk__name">{{ sk.name }}</span>
                <span class="ember-sk__tag">{{ sk.tagline }}</span>
              </span>
              <span class="ember-sk__arrow" aria-hidden="true">
                <EdSignalIcon name="arrow" />
              </span>
            </NuxtLink>
          </div>
        </div>
      </div>
    </section>

    <!-- ══════════════════════════════════════════════════════════════════
         ACT 05 · ENGAGE — SPATIAL 1-MINUTE COGNITIVE LABS
         ══════════════════════════════════════════════════════════════════ -->
    <section class="engage-act" aria-label="Engage: One-minute cognitive labs">
      <div class="engage-act__inner act__reveal">
        <header class="act-head">
          <div>
            <span class="br-meta act-num">03 · Engage · 1-Minute Labs</span>
            <h2 class="br-display act-title">Play the mechanic. Steal the insight.</h2>
          </div>
          <NuxtLink to="/engage" class="act-link br-meta">
            <span>All 4 blueprints</span>
            <EdSignalIcon name="arrow" />
          </NuxtLink>
        </header>

        <div class="portal-list">
          <NuxtLink
            v-for="lab in ENGAGE_LABS"
            :key="lab.id"
            :to="lab.href"
            class="portal"
            data-cursor="Play"
          >
            <span class="portal__num br-meta">{{ lab.num }}</span>
            <span class="portal__main">
              <span class="portal__title br-display">{{ lab.name }}</span>
              <span v-if="ENGAGE_ID_BLUEPRINTS[lab.id]" class="portal__sci">
                {{ ENGAGE_ID_BLUEPRINTS[lab.id]!.cogPrinciple }}
              </span>
            </span>
            <span class="portal__art" aria-hidden="true">
              <BrandMark v-if="lab.id !== 'word-of-the-day'" :id="lab.id" :size="60" />
              <span v-else class="portal__tiles">
                <i class="is-y">W</i><i>O</i><i class="is-y">D</i>
              </span>
            </span>
            <span class="portal__go br-meta">
              <span>{{ lab.tag }}</span>
              <EdSignalIcon name="arrow" />
            </span>
          </NuxtLink>
        </div>
      </div>
    </section>
  </div>
</template>

<style scoped>
.home {
  width: 100%;
  overflow-x: clip;
  background: var(--paper);
  color: var(--ink);
}

/* ── ACT 00 · Full-Bleed 3D Hero Stage ──────────────────────────────────── */
.hero {
  position: relative;
  width: 100%;
  min-height: 100svh;
  display: grid;
  overflow: hidden;
  background: #f2f0eb;
  color: #111114;
  transition: background-color 0.3s ease, color 0.3s ease;
}

.home.is-dark .hero {
  background: #050507;
  color: #f5f2ea;
}

.hero__ghost {
  position: absolute;
  inset: 0;
  display: grid;
  place-items: center;
  z-index: 1;
  pointer-events: none;
  user-select: none;
  will-change: transform;
  padding-inline: clamp(10px, 2vw, 28px);
}

.hero__ghost-word {
  font-family: var(--font-ui);
  font-weight: 800;
  font-size: clamp(34px, 10.6vw, 186px);
  line-height: 0.85;
  letter-spacing: -0.052em;
  text-transform: uppercase;
  white-space: nowrap;
  color: rgba(17, 17, 20, 0.08);
}

.home.is-dark .hero__ghost-word {
  color: rgba(255, 255, 255, 0.11);
}

.hero__gl {
  position: absolute;
  inset: 0;
  z-index: 2;
}

.hero__vignette {
  position: absolute;
  inset: 0;
  z-index: 3;
  pointer-events: none;
  background: linear-gradient(
    180deg,
    rgba(242, 240, 235, 0.42) 0%,
    rgba(242, 240, 235, 0) 24%,
    rgba(242, 240, 235, 0) 52%,
    rgba(242, 240, 235, 0.9) 100%
  );
}

.home.is-dark .hero__vignette {
  background: linear-gradient(
    180deg,
    rgba(5, 5, 7, 0.56) 0%,
    rgba(5, 5, 7, 0) 24%,
    rgba(5, 5, 7, 0) 50%,
    rgba(5, 5, 7, 0.94) 100%
  );
}

.hero__hud {
  position: relative;
  z-index: 4;
  width: 100%;
  max-width: 1360px;
  margin: 0 auto;
  min-height: 100svh;
  padding:
    calc(76px + var(--safe-top, 0px))
    clamp(16px, 4vw, 48px)
    calc(clamp(20px, 4vw, 40px) + var(--safe-bottom, 0px));
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 24px;
}

.hero__top {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}

.hero__pill {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 8px 13px;
  border-radius: 999px;
  border: 1px solid rgba(17, 17, 20, 0.16);
  background: rgba(255, 255, 255, 0.64);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  font-size: 10.5px;
}
.home.is-dark .hero__pill {
  background: rgba(9, 9, 12, 0.62);
  border-color: rgba(255, 255, 255, 0.18);
  color: #f5f2ea;
}

.hero__dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: #ff4d2a;
  box-shadow: 0 0 12px #ff4d2a;
}

.hero__controls {
  display: inline-flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  padding: 4px 5px 4px 12px;
  border-radius: 999px;
  border: 1px solid rgba(17, 17, 20, 0.16);
  background: rgba(255, 255, 255, 0.64);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
}
.home.is-dark .hero__controls {
  background: rgba(9, 9, 12, 0.62);
  border-color: rgba(255, 255, 255, 0.18);
  color: #f5f2ea;
}

.hero__fps { font-size: 10px; opacity: 0.72; }
.hero__modes { display: inline-flex; gap: 3px; }
.hero__mode {
  border: 0;
  border-radius: 999px;
  padding: 7px 11px;
  min-height: 30px;
  background: transparent;
  color: inherit;
  font: 600 10.5px/1 var(--font-mono);
  letter-spacing: 0.06em;
  text-transform: uppercase;
  cursor: pointer;
  transition: background-color 0.18s ease, color 0.18s ease;
}
.hero__mode.is-active {
  background: #111114;
  color: #ffd43b;
}
.home.is-dark .hero__mode.is-active {
  background: #ffd43b;
  color: #111114;
}

.hero__bottom {
  display: grid;
  grid-template-columns: minmax(0, 1.3fr) minmax(0, 0.7fr);
  align-items: end;
  gap: 24px 36px;
}

.hero__copy { display: grid; gap: 14px; justify-items: start; }

.hero__title {
  margin: 0;
  font-size: clamp(34px, 6vw, 82px);
  line-height: 0.94;
  letter-spacing: -0.042em;
}
.hero__italic {
  font-style: italic;
  color: #d93818;
  font-variation-settings: "opsz" 144, "SOFT" 100, "WONK" 1;
}
.home.is-dark .hero__italic { color: #ffd43b; }

.hero__sub {
  margin: 0;
  font: 400 clamp(15px, 1.5vw, 18px)/1.48 var(--font-ui);
  max-width: 48ch;
  opacity: 0.88;
}

.hero__ctas { display: flex; flex-wrap: wrap; gap: 10px; }

.hero__btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  min-height: 48px;
  padding: 0 22px;
  border-radius: 999px;
  font: 700 13.5px/1 var(--font-ui);
  text-decoration: none;
  transition: transform 0.22s var(--br-ease), background-color 0.18s ease, border-color 0.18s ease;
}
.hero__btn :deep(.ps-icon) { width: 15px; height: 15px; }
.hero__btn:hover { transform: translateY(-2px); }

.hero__btn--gold {
  background: #ffd43b;
  color: #111114;
  border: 1px solid #ffd43b;
}
.hero__btn--gold:hover { background: #f2bc00; }

.hero__btn--glass {
  background: rgba(255, 255, 255, 0.72);
  color: #111114;
  border: 1px solid rgba(17, 17, 20, 0.22);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
}
.home.is-dark .hero__btn--glass {
  background: rgba(255, 255, 255, 0.1);
  color: #f5f2ea;
  border-color: rgba(255, 255, 255, 0.24);
}

.hero__quote {
  margin: 0;
  justify-self: end;
  width: 100%;
  max-width: 390px;
  padding: 16px 18px;
  border-radius: 18px;
  border: 1px solid rgba(17, 17, 20, 0.14);
  background: rgba(255, 255, 255, 0.72);
  backdrop-filter: blur(18px) saturate(1.3);
  -webkit-backdrop-filter: blur(18px) saturate(1.3);
  display: grid;
  gap: 10px;
}
.home.is-dark .hero__quote {
  background: rgba(9, 9, 12, 0.72);
  border-color: rgba(255, 255, 255, 0.16);
  color: #f5f2ea;
}
.hero__quote-inner { display: grid; gap: 10px; }
.hero__quote-text {
  margin: 0;
  font: 500 15.5px/1.42 var(--font-display);
  font-variation-settings: "opsz" 48, "SOFT" 40;
}
.hero__quote-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  font-size: 10px;
  opacity: 0.72;
}
.hero__quote-btn {
  display: grid;
  place-items: center;
  width: 32px;
  height: 32px;
  border-radius: 999px;
  border: 1px solid color-mix(in srgb, currentColor 22%, transparent);
  background: transparent;
  color: inherit;
  cursor: pointer;
}
.hero__quote-btn :deep(.ps-icon) { width: 13px; height: 13px; }

.qfade-enter-active, .qfade-leave-active { transition: opacity 0.45s ease, transform 0.45s ease; }
.qfade-enter-from { opacity: 0; transform: translateY(8px); }
.qfade-leave-to { opacity: 0; transform: translateY(-8px); }

/* ── ACT 01 · Obsidian Manifesto & Marquee ──────────────────────────────── */
.manifesto {
  background: #060608;
  color: #f5f2ea;
  width: 100%;
  overflow: hidden;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
}

.marquee-band {
  width: 100%;
  overflow: hidden;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  padding: 13px 0;
}
.marquee-band--rev {
  border-bottom: 0;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
}

.marquee-track {
  display: flex;
  width: max-content;
  animation: marquee-left 34s linear infinite;
}
.marquee-track--rev {
  animation: marquee-right 38s linear infinite;
}

.marquee-item {
  display: inline-flex;
  align-items: center;
  gap: 20px;
  margin-right: 20px;
  color: rgba(245, 242, 234, 0.72);
  font-size: 11px;
  white-space: nowrap;
}
.marquee-sep {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: #ffd43b;
}
.marquee-sep--ember { background: #ff4d2a; }

@keyframes marquee-left { from { transform: translateX(0); } to { transform: translateX(-50%); } }
@keyframes marquee-right { from { transform: translateX(-50%); } to { transform: translateX(0); } }

.manifesto__inner {
  max-width: 1280px;
  margin: 0 auto;
  padding: clamp(56px, 8vw, 112px) clamp(18px, 4vw, 48px);
  display: grid;
  gap: clamp(28px, 4.5vw, 52px);
}
.manifesto__kicker { color: #ffd43b; font-size: 11px; }
.manifesto__statement {
  margin: 0;
  font-size: clamp(28px, 4.9vw, 64px);
  line-height: 1.03;
  letter-spacing: -0.036em;
  max-width: 24ch;
  text-wrap: balance;
}
.manifesto__statement em {
  font-style: italic;
  color: #ff6347;
}

.manifesto__stats {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 16px 28px;
  padding-top: 28px;
  border-top: 1px solid rgba(255, 255, 255, 0.14);
}
.mstat { display: grid; gap: 6px; }
.mstat__num { font-size: clamp(34px, 5vw, 58px); color: #ffd43b; line-height: 0.95; }
.mstat__lbl { font-size: 10.5px; color: rgba(245, 242, 234, 0.68); }

/* ── Shared Act Headers ─────────────────────────────────────────────────── */
.act-head {
  display: flex;
  flex-wrap: wrap;
  align-items: flex-end;
  justify-content: space-between;
  gap: 14px;
  padding-bottom: 18px;
  border-bottom: 1px solid var(--line-strong);
}
.act-head--dark { border-bottom-color: rgba(255, 255, 255, 0.18); }
.act-num { display: block; font-size: 11px; color: var(--accent-text); margin-bottom: 8px; }
.act-num--gold { color: #ffd43b; }
.act-title { margin: 0; font-size: clamp(28px, 4.4vw, 52px); line-height: 0.98; letter-spacing: -0.035em; }
.act-link {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  min-height: 44px;
  color: var(--ink);
  text-decoration: none;
  font-size: 11px;
}
.act-link--dark { color: #f5f2ea; }
.act-link :deep(.ps-icon) { width: 15px; height: 15px; transition: transform 0.2s ease; }
.act-link:hover :deep(.ps-icon) { transform: translateX(4px); }

/* ── ACT 02 · CogSci Full-Bleed Band ────────────────────────────────────── */
.cogsci-band {
  width: 100%;
  background: var(--paper);
  color: var(--ink);
  padding: clamp(56px, 7.5vw, 96px) clamp(18px, 4vw, 48px);
}
.cogsci-band__inner {
  max-width: 1280px;
  margin: 0 auto;
}

/* ── ACT 03 · Elevate Obsidian Cinema ───────────────────────────────────── */
.cinema {
  position: relative;
  width: 100%;
  background: #060608;
  color: #f5f2ea;
  overflow: hidden;
  padding: clamp(60px, 8vw, 112px) clamp(18px, 4vw, 48px);
}
.cinema__glow {
  position: absolute;
  width: 680px;
  height: 680px;
  right: -180px;
  top: -160px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(255, 112, 0, 0.22), transparent 65%);
  pointer-events: none;
}
.cinema__inner {
  position: relative;
  z-index: 1;
  max-width: 1280px;
  margin: 0 auto;
  display: grid;
  gap: clamp(28px, 4vw, 44px);
}

.cinema__stage {
  display: grid;
  grid-template-columns: minmax(0, 1.35fr) minmax(0, 0.85fr);
  gap: clamp(24px, 4vw, 48px);
  align-items: center;
}

.cinema__screen {
  position: relative;
  display: block;
  aspect-ratio: 16 / 9;
  border-radius: 18px;
  overflow: hidden;
  border: 1px solid rgba(255, 255, 255, 0.16);
  background: #121216;
  text-decoration: none;
}
.cinema__screen img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.65s var(--br-ease);
}
.cinema__screen:hover img { transform: scale(1.04); }
.cinema__screen-scrim {
  position: absolute;
  inset: 0;
  background: linear-gradient(180deg, rgba(6, 6, 8, 0.18) 0%, rgba(6, 6, 8, 0.58) 100%);
}
.cinema__tag {
  position: absolute;
  left: 14px;
  top: 14px;
  padding: 6px 11px;
  border-radius: 999px;
  background: rgba(6, 6, 8, 0.72);
  border: 1px solid rgba(255, 255, 255, 0.18);
  color: #f5f2ea;
  font-size: 10px;
  backdrop-filter: blur(8px);
}
.cinema__play {
  position: absolute;
  left: 50%;
  top: 50%;
  translate: -50% -50%;
  width: 68px;
  height: 68px;
  border-radius: 999px;
  background: #ffd43b;
  color: #111114;
  display: grid;
  place-items: center;
  box-shadow: 0 12px 40px rgba(255, 212, 59, 0.35);
  transition: transform 0.25s var(--br-ease);
}
.cinema__play :deep(.ps-icon) { width: 22px; height: 22px; }
.cinema__screen:hover .cinema__play { transform: scale(1.1); }

.cinema__meta { display: grid; gap: 16px; }
.cinema__ep-title { margin: 0; font-size: clamp(26px, 3.4vw, 42px); line-height: 1.02; }
.cinema__ep-title a { color: #f5f2ea; text-decoration: none; }
.cinema__ep-title a:hover { color: #ffd43b; }
.cinema__ep-dek { margin: 0; font: 400 15.5px/1.55 var(--font-ui); color: rgba(245, 242, 234, 0.74); }
.cinema__insight {
  border-left: 2px solid #ffd43b;
  padding: 8px 0 8px 14px;
  display: grid;
  gap: 5px;
}
.cinema__insight-k { color: #ffd43b; font-size: 10px; }
.cinema__insight p { margin: 0; font: 400 14.5px/1.5 var(--font-ui); color: rgba(245, 242, 234, 0.88); }

.cinema__controls {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
  margin-top: 6px;
}
.cinema__ep-btn {
  min-width: 44px;
  height: 44px;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.22);
  background: transparent;
  color: #f5f2ea;
  font-size: 11px;
  cursor: pointer;
  transition: background-color 0.18s ease, color 0.18s ease, border-color 0.18s ease;
}
.cinema__ep-btn.is-active {
  background: #ffd43b;
  color: #111114;
  border-color: #ffd43b;
  font-weight: 700;
}
.cinema__watch-btn {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  min-height: 44px;
  padding: 0 18px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.1);
  border: 1px solid rgba(255, 255, 255, 0.22);
  color: #f5f2ea;
  font: 700 13px/1 var(--font-ui);
  text-decoration: none;
  margin-left: auto;
}
.cinema__watch-btn :deep(.ps-icon) { width: 14px; height: 14px; }
.cinema__watch-btn:hover { background: #ffd43b; color: #111114; border-color: #ffd43b; }

/* ── ACT 04 · Empower Ember Wave 3D Terrain Band ────────────────────────── */
.ember-act {
  position: relative;
  width: 100%;
  background: #070506;
  color: #f5f2ea;
  overflow: hidden;
  padding: clamp(68px, 9vw, 128px) clamp(18px, 4vw, 48px);
}
.ember-act__scrim {
  position: absolute;
  inset: 0;
  z-index: 1;
  background: linear-gradient(180deg, rgba(6, 6, 8, 0.72) 0%, rgba(6, 6, 8, 0.32) 48%, rgba(6, 6, 8, 0.78) 100%);
  pointer-events: none;
}
.ember-act__inner {
  position: relative;
  z-index: 2;
  max-width: 1280px;
  margin: 0 auto;
  display: grid;
  gap: clamp(28px, 4vw, 44px);
}

.ember-act__grid {
  display: grid;
  grid-template-columns: minmax(0, 0.92fr) minmax(0, 1.08fr);
  gap: clamp(20px, 3.5vw, 36px);
  align-items: start;
}

.ember-glass {
  border-radius: 22px;
  border: 1px solid rgba(255, 255, 255, 0.18);
  background: rgba(9, 7, 8, 0.62);
  backdrop-filter: blur(22px) saturate(1.3);
  -webkit-backdrop-filter: blur(22px) saturate(1.3);
  padding: clamp(24px, 3.5vw, 38px);
  display: grid;
  gap: 16px;
  justify-items: start;
}
.ember-kicker { color: #ffd43b; font-size: 10.5px; }
.ember-h3 { margin: 0; font-size: clamp(26px, 3.4vw, 38px); line-height: 1.02; }
.ember-p { margin: 0; font: 400 15.5px/1.55 var(--font-ui); color: rgba(245, 242, 234, 0.82); }

.ember-skills {
  border-radius: 22px;
  border: 1px solid rgba(255, 255, 255, 0.16);
  background: rgba(9, 7, 8, 0.56);
  backdrop-filter: blur(20px) saturate(1.25);
  -webkit-backdrop-filter: blur(20px) saturate(1.25);
  overflow: hidden;
  display: grid;
}

.ember-sk {
  display: grid;
  grid-template-columns: 36px minmax(0, 1fr) auto;
  gap: 14px;
  align-items: center;
  padding: 18px 22px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.12);
  text-decoration: none;
  color: #f5f2ea;
  transition: background-color 0.2s ease, padding-inline 0.22s var(--br-ease);
}
.ember-sk:last-child { border-bottom: 0; }
.ember-sk:hover { background: rgba(255, 212, 59, 0.14); padding-inline: 28px 22px; }
.ember-sk__num { color: #ffd43b; font-size: 11px; }
.ember-sk__body { display: grid; gap: 3px; min-width: 0; }
.ember-sk__name { font: 700 15px/1.2 var(--font-mono); color: #ffffff; }
.ember-sk__tag { font: 400 13.5px/1.4 var(--font-ui); color: rgba(245, 242, 234, 0.72); }
.ember-sk__arrow :deep(.ps-icon) { width: 16px; height: 16px; color: #ffd43b; }

/* ── ACT 05 · Engage Spatial Portals ────────────────────────────────────── */
.engage-act {
  width: 100%;
  background: var(--paper);
  color: var(--ink);
  padding: clamp(64px, 8.5vw, 112px) clamp(18px, 4vw, 48px);
}
.engage-act__inner {
  max-width: 1280px;
  margin: 0 auto;
  display: grid;
  gap: clamp(24px, 3.8vw, 40px);
}

.portal-list { display: grid; }
.portal {
  display: grid;
  grid-template-columns: 44px minmax(0, 1fr) 92px 150px;
  gap: 20px;
  align-items: center;
  padding: clamp(20px, 3vw, 30px) 8px;
  border-bottom: 1px solid var(--line-strong);
  text-decoration: none;
  color: var(--ink);
  transition: background-color 0.2s ease, padding-inline 0.24s var(--br-ease);
}
.portal:first-child { border-top: 1px solid var(--line-strong); }
.portal:hover {
  background: color-mix(in srgb, var(--accent) 16%, transparent);
  padding-inline: 18px;
}
.portal__num { color: var(--accent-text); font-size: 11px; }
.portal__main { display: grid; gap: 5px; min-width: 0; }
.portal__title { font-size: clamp(26px, 3.8vw, 44px); line-height: 1; }
.portal__sci { font: 400 14.5px/1.45 var(--font-ui); color: var(--ink-soft); max-width: 58ch; }
.portal__art { display: grid; place-items: center; }
.portal__tiles { display: flex; gap: 4px; }
.portal__tiles i {
  font-style: normal;
  width: 26px;
  height: 30px;
  border-radius: 6px;
  border: 1.5px solid var(--ink);
  display: grid;
  place-items: center;
  font: 800 13px/1 var(--font-ui);
}
.portal__tiles i.is-y { background: var(--accent); color: #111114; border-color: #111114; }
.portal__go {
  display: inline-flex;
  align-items: center;
  justify-content: flex-end;
  gap: 8px;
  font-size: 10.5px;
  color: var(--ink);
}
.portal__go :deep(.ps-icon) { width: 15px; height: 15px; }

/* ── Mobile Responsive ──────────────────────────────────────────────────── */
@media (max-width: 920px) {
  .hero__gl {
    bottom: auto;
    height: 58svh;
  }
  .hero__ghost {
    bottom: auto;
    height: 52svh;
  }
  .hero__vignette {
    background: linear-gradient(
      180deg,
      rgba(242, 240, 235, 0.25) 0%,
      rgba(242, 240, 235, 0) 32%,
      rgba(242, 240, 235, 0.88) 54%,
      #f2f0eb 66%
    );
  }
  .home.is-dark .hero__vignette {
    background: linear-gradient(
      180deg,
      rgba(5, 5, 7, 0.35) 0%,
      rgba(5, 5, 7, 0) 30%,
      rgba(5, 5, 7, 0.9) 54%,
      #050507 66%
    );
  }
  .hero__bottom { grid-template-columns: 1fr; align-items: start; gap: 16px; }
  .hero__quote { justify-self: start; max-width: none; }
  .manifesto__stats { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .cinema__stage { grid-template-columns: 1fr; }
  .ember-act__grid { grid-template-columns: 1fr; }
  .portal { grid-template-columns: 36px minmax(0, 1fr) auto; gap: 12px; }
  .portal__art { display: none; }
}

@media (max-width: 600px) {
  .hero__controls { display: none; }
  .hero__ghost-word { font-size: clamp(32px, 11.4vw, 56px); }
  .hero__title { font-size: clamp(32px, 9.5vw, 44px); }
  .hero__ctas { width: 100%; }
  .hero__btn { flex: 1 1 auto; padding: 0 16px; }
  .portal { grid-template-columns: 1fr auto; }
  .portal__num { display: none; }
  .portal__go span { display: none; }
  .cinema__watch-btn { width: 100%; justify-content: center; margin-left: 0; }
}

@media (prefers-reduced-motion: reduce) {
  .marquee-track, .marquee-track--rev { animation: none; }
  .portal, .ember-sk, .cinema__screen img, .cinema__play { transition: none; }
}
html[data-reduce-motion="on"] .marquee-track,
html[data-reduce-motion="on"] .marquee-track--rev { animation: none; }
</style>
