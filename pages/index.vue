<script setup lang="ts">
import { ELEVATE_VIDEOS } from '~/content/elevate-videos'
import { LLM_SKILLS } from '~/content/skills'

useSeoMeta({
  title: 'Entertrainer — Learning people actually remember',
  description: 'Entertrainer is not a typo. It is a manifesto. Animated explainers on how AI works, universal LLM skills, and 3D focus games by Naveen Jose.',
  ogTitle: 'Entertrainer — Learning people actually remember',
  ogDescription: 'If it does not hold attention, it cannot teach. Animated explainers, LLM skills, and 3D games by Naveen Jose.',
  ogUrl: 'https://www.entertrainer.in/'
})

const flagshipVideo = ELEVATE_VIDEOS[0]
const flagshipSkill = LLM_SKILLS[0]
</script>

<template>
  <FoldPressSheet
    folio="A1 Front page"
    :show-cutline="false"
    ear-left-label="Edition · Vol. I"
    ear-left-val="Naveen Jose"
    ear-left-sub="Instructional Designer"
    ear-right-label="Price: Attention"
    ear-right-val="EN · हिन्दी"
    ear-right-sub="Elevate · Empower · Engage"
  >
    <!-- ── ABOVE THE FOLD ─────────────────────────────────────────────────── -->
    <div class="half--top">
      <section class="band front-lead" aria-labelledby="front-hed">
        <div class="front-lead__copy">
          <p class="band__kicker"><i aria-hidden="true" /> A1 · Front Page · Manifesto</p>
          <h2 id="front-hed" class="front-lead__hed">
            Learning people actually remember.
          </h2>
          <p class="front-lead__deck">
            Entertrainer is not a typo. It’s a manifesto. If it doesn’t hold attention, it can’t transfer knowledge.
          </p>
          <div class="front-lead__actions">
            <NuxtLink to="/elevate" class="fold-cta">
              <span>Watch Elevate</span>
              <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /></svg>
            </NuxtLink>
            <NuxtLink to="/empower" class="fold-cta fold-cta--ghost">Open LLM Skills</NuxtLink>
            <NuxtLink to="/engage" class="fold-cta fold-cta--ghost">Play Stack</NuxtLink>
          </div>
          <dl class="front-lead__index">
            <div>
              <dt>A2 Elevate</dt>
              <dd>Animated explainers · EN + हिन्दी CC</dd>
            </div>
            <div>
              <dt>A3 Empower</dt>
              <dd>One-click skills for any LLM</dd>
            </div>
            <div>
              <dt>A4 Engage</dt>
              <dd>3D WebGL timing arcade</dd>
            </div>
          </dl>
        </div>

        <figure class="fold-fig front-lead__stage" data-tilt-3d>
          <div class="front-lead__canvas">
            <ClientOnly>
              <BrandFoldStage3D />
              <template #fallback>
                <div class="front-lead__fallback">
                  <EdWordmark variant="mark" :size="120" />
                </div>
              </template>
            </ClientOnly>
          </div>
          <figcaption class="fold-fig__cap">
            <span>Fig. 01 · Coiled Serpent-e Monolith</span>
            <span>Interactive 3D · Move / Scroll</span>
          </figcaption>
        </figure>
      </section>
    </div>

    <!-- ── THE PHYSICAL FOLD CREASE ───────────────────────────────────────── -->
    <div class="fold" aria-hidden="true" />

    <!-- ── BELOW THE FOLD ─────────────────────────────────────────────────── -->
    <div class="half--low">
      <!-- Band 1: A2 Elevate (Flagship Animated Movie) -->
      <section v-if="flagshipVideo" class="band front-elevate" data-fold-sheet aria-labelledby="el-hed">
        <div class="front-elevate__media">
          <NuxtLink :to="`/elevate/${flagshipVideo.slug}`" class="fold-fig front-vid-card" data-tilt-3d>
            <div class="front-vid-card__frame">
              <img :src="flagshipVideo.poster" :alt="flagshipVideo.title" loading="lazy" decoding="async">
              <span class="front-vid-card__play" aria-hidden="true">
                <svg viewBox="0 0 24 24" width="22" height="22"><polygon points="7,4 20,12 7,20" fill="currentColor" /></svg>
              </span>
            </div>
            <div class="fold-fig__cap">
              <span>Fig. 02 · Ep. 01 Animated Explainer</span>
              <span>{{ flagshipVideo.tracks.en.duration }} EN · {{ flagshipVideo.tracks.hi.duration }} हिन्दी</span>
            </div>
          </NuxtLink>
        </div>

        <div class="front-elevate__copy band__col-rule">
          <p class="band__kicker"><i aria-hidden="true" /> A2 · Elevate · Watch</p>
          <h2 id="el-hed" class="band__hed">{{ flagshipVideo.title }}</h2>
          <p class="band__deck">{{ flagshipVideo.summary }}</p>
          <ol class="front-chapters">
            <li v-for="(ch, i) in flagshipVideo.chapters" :key="ch.label">
              <span class="front-chapters__n">0{{ i + 1 }}</span>
              <span>{{ ch.label }}</span>
            </li>
          </ol>
          <NuxtLink :to="`/elevate/${flagshipVideo.slug}`" class="fold-cta">
            <span>Watch with real-time CC</span>
            <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /></svg>
          </NuxtLink>
        </div>
      </section>

      <!-- Band 2: A3 Empower & A4 Engage (2-Column Broadsheet Spread) -->
      <section class="band front-split" data-fold-sheet aria-label="Empower and Engage">
        <article v-if="flagshipSkill" class="front-split__col">
          <p class="band__kicker"><i aria-hidden="true" /> A3 · Empower · Any LLM Skills</p>
          <h2 class="band__hed band__hed--sm">{{ flagshipSkill.name }}</h2>
          <p class="band__deck">{{ flagshipSkill.summary }}</p>
          <div class="front-skill-box" data-tilt-3d>
            <EdSkillLaunchBar :skill="flagshipSkill" />
          </div>
          <div class="front-split__foot">
            <NuxtLink :to="`/empower/${flagshipSkill.slug}`" class="fold-cta fold-cta--ghost">
              <span>Read full skill sheet</span>
              <svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /></svg>
            </NuxtLink>
          </div>
        </article>

        <article class="front-split__col band__col-rule">
          <p class="band__kicker"><i aria-hidden="true" /> A4 · Engage · Play</p>
          <h2 class="band__hed band__hed--sm">Stack</h2>
          <p class="band__deck">
            A 3D WebGL block-stacking arcade built for pure timing, focus, and muscle memory. Drop each slab cleanly or watch the overhang slice away.
          </p>
          <NuxtLink to="/engage/stack" class="fold-fig front-stack-card" data-tilt-3d>
            <div class="front-stack-card__art" aria-hidden="true">
              <span class="st-slab st-slab--1" />
              <span class="st-slab st-slab--2" />
              <span class="st-slab st-slab--3" />
              <span class="st-slab st-slab--4" />
            </div>
            <div class="fold-fig__cap">
              <span>Fig. 03 · 3D Three.js Arcade</span>
              <span>Tap or Space to drop</span>
            </div>
          </NuxtLink>
          <div class="front-split__foot">
            <NuxtLink to="/engage/stack" class="fold-cta">
              <span>Play Stack</span>
              <svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /></svg>
            </NuxtLink>
          </div>
        </article>
      </section>

      <!-- Band 3: A5 Colophon / The Person Behind It -->
      <section class="band front-me" data-fold-sheet aria-labelledby="me-hed">
        <figure class="fold-fig front-me__portrait" data-tilt-3d>
          <img src="/about/naveen-portrait.jpg" alt="Naveen Jose" loading="lazy" decoding="async">
          <figcaption class="fold-fig__cap">
            <span>Naveen Jose</span>
            <span>Editor &amp; Designer</span>
          </figcaption>
        </figure>
        <div class="front-me__copy band__col-rule">
          <p class="band__kicker"><i aria-hidden="true" /> A5 · Colophon · The Person Behind It</p>
          <h2 id="me-hed" class="band__hed">Hi, I’m Naveen.</h2>
          <p class="front-me__lede">Hospitality roots. Storytelling craft. Instructional design.</p>
          <p class="band__deck">
            At Club Mahindra I turned service training into comic strips. Engagement jumped, and I have been building story-first learning ever since.
          </p>
          <NuxtLink to="/about" class="fold-cta fold-cta--ghost">
            <span>The longer route</span>
            <svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /></svg>
          </NuxtLink>
        </div>
      </section>
    </div>
  </FoldPressSheet>
</template>

<style scoped>
/* Front Lead Band (6 cols desktop: 3 copy + 3 3D stage) */
.front-lead {
  align-items: stretch;
  padding-block: clamp(18px, 2.8vw, 34px);
}
.front-lead__copy {
  grid-column: span 3;
  display: flex;
  flex-direction: column;
  justify-content: center;
}
.front-lead__hed {
  font-family: var(--font-display);
  font-weight: 800;
  font-size: clamp(36px, 5vw, 76px);
  line-height: 0.92;
  letter-spacing: -0.05em;
  margin: 0 0 16px;
  color: var(--ink);
}
.front-lead__deck {
  font: 400 clamp(16px, 1.45vw, 20px)/1.45 var(--font-ui);
  color: var(--muted);
  margin: 0 0 22px;
  max-width: 42ch;
}
.front-lead__actions {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 24px;
}
.front-lead__index {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 12px;
  margin: 0;
  padding-top: 16px;
  border-top: 1px solid var(--fold-rule);
}
.front-lead__index dt {
  font: 700 10.5px/1.2 var(--font-mono);
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--ink);
  margin-bottom: 4px;
}
.front-lead__index dd {
  margin: 0;
  font: 400 12px/1.35 var(--font-ui);
  color: var(--muted);
}

.front-lead__stage {
  grid-column: span 3;
  margin: 0;
  display: flex;
  flex-direction: column;
}
.front-lead__canvas {
  position: relative;
  flex: 1;
  min-height: clamp(300px, 44vh, 460px);
  background: radial-gradient(circle at 50% 48%, rgba(255, 212, 59, 0.14), transparent 68%);
}
.front-lead__fallback {
  position: absolute;
  inset: 0;
  display: grid;
  place-items: center;
}

/* Band 1: Elevate */
.front-elevate__media { grid-column: span 3; }
.front-elevate__copy { grid-column: span 3; display: flex; flex-direction: column; justify-content: center; }
.front-vid-card { display: block; text-decoration: none; color: inherit; }
.front-vid-card__frame { position: relative; aspect-ratio: 16 / 9; background: #161618; overflow: hidden; }
.front-vid-card__frame img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform 0.45s cubic-bezier(0.22, 1, 0.36, 1); }
.front-vid-card:hover .front-vid-card__frame img { transform: scale(1.04); }
.front-vid-card__play {
  position: absolute;
  left: 50%;
  top: 50%;
  translate: -50% -50%;
  width: 56px;
  height: 56px;
  border-radius: 50%;
  background: rgba(22, 22, 24, 0.84);
  border: 2px solid #FFD43B;
  color: #FFD43B;
  display: grid;
  place-items: center;
}
.front-chapters {
  list-style: none;
  margin: 0 0 20px;
  padding: 0;
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 8px 16px;
}
.front-chapters li {
  display: flex;
  align-items: baseline;
  gap: 8px;
  font: 500 13px/1.3 var(--font-ui);
  color: var(--ink);
  padding-bottom: 6px;
  border-bottom: 1px dotted var(--fold-rule);
}
.front-chapters__n {
  font: 700 10.5px/1 var(--font-mono);
  color: var(--muted);
}

/* Band 2: Empower & Engage Split */
.front-split__col {
  grid-column: span 3;
  display: flex;
  flex-direction: column;
}
.front-skill-box {
  background: #161618;
  color: #FFFFFF;
  padding: 18px;
  border-radius: 4px;
  border: 1px solid var(--fold-rule);
}
.front-split__foot { margin-top: 16px; }
.front-stack-card { display: block; text-decoration: none; color: inherit; }
.front-stack-card__art {
  height: 190px;
  background: #161618;
  display: grid;
  place-items: center;
  position: relative;
  overflow: hidden;
}
.st-slab {
  position: absolute;
  height: 22px;
  border-radius: 2px;
  border: 1px solid rgba(255, 255, 255, 0.2);
  transform: perspective(500px) rotateX(48deg) rotateZ(-32deg);
}
.st-slab--1 { width: 132px; background: #FFD43B; translate: 0 36px; }
.st-slab--2 { width: 118px; background: #FFFAF0; translate: -4px 12px; }
.st-slab--3 { width: 102px; background: #E8542A; translate: 6px -12px; }
.st-slab--4 { width: 88px; background: #FFD43B; translate: -2px -36px; }

/* Band 3: Naveen Colophon */
.front-me__portrait { grid-column: span 2; margin: 0; }
.front-me__portrait img { width: 100%; aspect-ratio: 4 / 5; object-fit: cover; display: block; filter: grayscale(0.18) contrast(1.04); }
.front-me__copy { grid-column: span 4; display: flex; flex-direction: column; justify-content: center; }
.front-me__lede {
  font: 700 clamp(18px, 1.8vw, 24px)/1.25 var(--font-display);
  letter-spacing: -0.03em;
  color: var(--ink);
  margin: 0 0 12px;
}

/* Tablet (4 cols) & Mobile (2 cols) */
@media (max-width: 1020px) {
  .front-lead__copy,
  .front-lead__stage,
  .front-elevate__media,
  .front-elevate__copy,
  .front-split__col,
  .front-me__portrait,
  .front-me__copy {
    grid-column: span 4;
  }
  .band__col-rule {
    border-left: 0;
    padding-left: 0;
    border-top: 1px solid var(--fold-rule);
    padding-top: 22px;
  }
}
@media (max-width: 680px) {
  .front-lead__copy,
  .front-lead__stage,
  .front-elevate__media,
  .front-elevate__copy,
  .front-split__col,
  .front-me__portrait,
  .front-me__copy {
    grid-column: span 2;
  }
  .front-lead__index { grid-template-columns: 1fr; gap: 8px; }
  .front-chapters { grid-template-columns: 1fr; }
}
</style>
