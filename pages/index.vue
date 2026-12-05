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
const playerRef = ref<{ seekTo: (sec: number) => void } | null>(null)
const activeFolio = useState<string>('fold-active-folio', () => 'A1 Front page')

function jumpTo(sec: number) {
  playerRef.value?.seekTo(sec)
}

function scrollToTop() {
  if (import.meta.client) window.scrollTo({ top: 0, behavior: 'smooth' })
}

let io: IntersectionObserver | null = null
onMounted(() => {
  const sections = document.querySelectorAll<HTMLElement>('[data-roll-folio]')
  if (!sections.length) return
  io = new IntersectionObserver((entries) => {
    for (const entry of entries) {
      if (entry.isIntersecting) {
        const f = entry.target.getAttribute('data-roll-folio')
        if (f) activeFolio.value = f
      }
    }
  }, { rootMargin: '-35% 0px -55% 0px', threshold: 0 })
  sections.forEach((el) => io!.observe(el))
})
onBeforeUnmount(() => io?.disconnect())
</script>

<template>
  <div class="press-roll">
    <!-- ================================================================== -->
    <!-- SHEET 1: A1 FRONT PAGE                                             -->
    <!-- ================================================================== -->
    <FoldPressSheet
      folio="A1 Front page"
      :show-cutline="false"
      ear-left-label="Edition · Vol. I"
      ear-left-val="Naveen Jose"
      ear-left-sub="Instructional Designer"
      ear-right-label="Price: Attention"
      ear-right-val="EN · हिन्दी"
      ear-right-sub="One continuous roll"
    >
      <div class="half--top">
        <section class="band roll-front" aria-labelledby="front-hed">
          <div class="roll-front__copy">
            <p class="band__label">A1 · Front page · Manifesto</p>
            <h2 id="front-hed" class="band__hed band__hed--banner">
              Learning people actually remember.
            </h2>
            <p class="band__deck">
              Entertrainer is not a typo. It’s a manifesto. If it doesn’t hold attention, it can’t transfer knowledge.
            </p>
            <div class="roll-actions">
              <NuxtLink to="/elevate" class="press-link press-link--fill">Watch Elevate</NuxtLink>
              <NuxtLink to="/empower" class="press-link">Open LLM Skills</NuxtLink>
              <NuxtLink to="/engage" class="press-link">Play Stack</NuxtLink>
            </div>
          </div>

          <figure class="press-plate roll-front__plate" data-tilt-3d>
            <div class="roll-front__ht">
              <ClientOnly>
                <FoldHalftoneCanvas scene="snake" duo="yellow" :pitch="6" />
              </ClientOnly>
            </div>
            <figcaption class="press-plate__cap">
              <span>Fig. 01 · Coiled Serpent-e · 45° Halftone Screen</span>
              <span>Ink + Yellow Duotone</span>
            </figcaption>
          </figure>
        </section>
      </div>

      <div class="fold" aria-hidden="true" />

      <div class="half--low">
        <section class="band roll-index" data-fold-sheet aria-label="In this edition">
          <div class="roll-index__col">
            <p class="band__label">A2 · Elevate</p>
            <p class="band__deck">Animated explainers tracing real prompts step by step with live English &amp; Hindi CC.</p>
          </div>
          <div class="roll-index__col band__col-rule">
            <p class="band__label">A3 · Empower</p>
            <p class="band__deck">Universal skills for Claude, ChatGPT, Gemini, and Perplexity — launched in one click.</p>
          </div>
          <div class="roll-index__col band__col-rule">
            <p class="band__label">A4 · Engage</p>
            <p class="band__deck">Stack — a 3D WebGL timing arcade designed for pure focus and flow.</p>
          </div>
        </section>
      </div>
    </FoldPressSheet>

    <!-- ================================================================== -->
    <!-- SHEET 2: A2 ELEVATE (ON THE CONTINUOUS ROLL)                       -->
    <!-- ================================================================== -->
    <FoldPressSheet
      v-if="flagshipVideo"
      folio="A2 Elevate"
      :show-flag="false"
    >
      <section class="band roll-el" data-fold-sheet aria-labelledby="roll-el-hed">
        <div class="roll-el__head">
          <p class="band__label">A2 · Elevate · Episode 01 · {{ flagshipVideo.tracks.en.duration }} EN / {{ flagshipVideo.tracks.hi.duration }} हिन्दी</p>
          <h2 id="roll-el-hed" class="band__hed">{{ flagshipVideo.title }}</h2>
          <p class="band__deck">{{ flagshipVideo.summary }}</p>
        </div>

        <div class="roll-el__player">
          <EdElevateVideoPlayer ref="playerRef" :video="flagshipVideo" />
        </div>

        <div class="roll-el__side band__col-rule">
          <figure class="press-plate roll-el__ht">
            <div class="roll-el__ht-in">
              <ClientOnly>
                <FoldHalftoneCanvas scene="llm" duo="yellow" :pitch="5" />
              </ClientOnly>
            </div>
            <figcaption class="press-plate__cap">
              <span>Fig. 02 · Token → Attention → Reply</span>
              <span>Live Press Plate</span>
            </figcaption>
          </figure>
          <p class="band__label" style="margin-top: 16px;">Scene Index</p>
          <ol class="roll-chs">
            <li v-for="(ch, i) in flagshipVideo.chapters" :key="ch.label">
              <button type="button" class="roll-ch-btn" @click="jumpTo(ch.time)">
                <span>0{{ i + 1 }}</span>
                <span>{{ ch.label }}</span>
                <span>{{ ch.time }}s</span>
              </button>
            </li>
          </ol>
          <NuxtLink :to="`/elevate/${flagshipVideo.slug}`" class="press-link" style="margin-top: 12px;">
            Open full-screen screening
          </NuxtLink>
        </div>
      </section>
    </FoldPressSheet>

    <!-- ================================================================== -->
    <!-- SHEET 3: A3 EMPOWER (ON THE CONTINUOUS ROLL)                       -->
    <!-- ================================================================== -->
    <FoldPressSheet
      v-if="flagshipSkill"
      folio="A3 Empower"
      :show-flag="false"
    >
      <section class="band roll-emp" data-fold-sheet aria-labelledby="roll-emp-hed">
        <div class="roll-emp__copy">
          <p class="band__label">A3 · Empower · {{ flagshipSkill.tier }} · {{ flagshipSkill.category }}</p>
          <h2 id="roll-emp-hed" class="band__hed">{{ flagshipSkill.name }}</h2>
          <p class="band__deck">{{ flagshipSkill.summary }}</p>
          <EdSkillLaunchBar :skill="flagshipSkill" />
          <div style="margin-top: 16px;">
            <NuxtLink :to="`/empower/${flagshipSkill.slug}`" class="press-link">
              Read full skill sheet
            </NuxtLink>
          </div>
        </div>

        <figure class="press-plate roll-emp__plate band__col-rule" data-tilt-3d>
          <div class="roll-emp__ht">
            <ClientOnly>
              <FoldHalftoneCanvas scene="pencil" duo="cyan" :pitch="5" />
            </ClientOnly>
          </div>
          <figcaption class="press-plate__cap">
            <span>Fig. 03 · Editorial Blue Pencil &amp; Manuscript</span>
            <span>Cyan + Ink Halftone</span>
          </figcaption>
        </figure>
      </section>
    </FoldPressSheet>

    <!-- ================================================================== -->
    <!-- SHEET 4: A4 ENGAGE (ON THE CONTINUOUS ROLL)                        -->
    <!-- ================================================================== -->
    <FoldPressSheet folio="A4 Engage" :show-flag="false">
      <section class="band roll-eng" data-fold-sheet aria-labelledby="roll-eng-hed">
        <div class="roll-eng__copy">
          <p class="band__label">A4 · Engage · 3D WebGL Arcade</p>
          <h2 id="roll-eng-hed" class="band__hed">Stack</h2>
          <p class="band__deck">
            One slab glides across the tower. Drop it dead-center to keep full width — every millimeter of overhang slices off and drops into the void.
          </p>
          <NuxtLink to="/engage/stack" class="press-link press-link--fill">Play Stack 3D</NuxtLink>
        </div>

        <NuxtLink to="/engage/stack" class="press-plate roll-eng__plate band__col-rule" data-tilt-3d>
          <div class="roll-eng__ht">
            <ClientOnly>
              <FoldHalftoneCanvas scene="stack" duo="ember" :pitch="5" />
            </ClientOnly>
          </div>
          <div class="press-plate__cap">
            <span>Fig. 04 · Gliding Tower Slabs</span>
            <span>Tap or Space to Drop</span>
          </div>
        </NuxtLink>
      </section>
    </FoldPressSheet>

    <!-- ================================================================== -->
    <!-- SHEET 5: A5 COLOPHON (CLOSING NOTE)                                -->
    <!-- ================================================================== -->
    <FoldPressSheet folio="A5 Colophon" :show-flag="false">
      <section class="band roll-col" data-fold-sheet aria-labelledby="roll-col-hed">
        <figure class="press-plate roll-col__portrait" data-tilt-3d>
          <img src="/about/naveen-portrait.jpg" alt="Naveen Jose" loading="lazy" decoding="async">
          <figcaption class="press-plate__cap">
            <span>Naveen Jose</span>
            <span>Editor &amp; Designer</span>
          </figcaption>
        </figure>

        <div class="roll-col__copy band__col-rule">
          <p class="band__label">A5 · Last Page · Colophon</p>
          <h2 id="roll-col-hed" class="band__hed">Hi, I’m Naveen.</h2>
          <p class="band__deck">
            Hospitality roots. Storytelling craft. Instructional design. At Club Mahindra I turned service training into comic strips. Engagement jumped, and I have been building story-first learning ever since.
          </p>
          <div class="roll-actions">
            <NuxtLink to="/about" class="press-link">The longer route</NuxtLink>
            <button type="button" class="press-link press-link--fill" @click="scrollToTop">Read it again from the top</button>
          </div>
        </div>
      </section>
    </FoldPressSheet>

    <div class="press-roll-end" aria-hidden="true" />
  </div>
</template>

<style scoped>
.roll-front { align-items: stretch; }
.roll-front__copy { grid-column: span 3; display: flex; flex-direction: column; justify-content: center; }
.roll-front__plate { grid-column: span 3; display: flex; flex-direction: column; }
.roll-front__ht { flex: 1; min-height: clamp(280px, 44vh, 460px); }
.roll-actions { display: flex; flex-wrap: wrap; gap: 10px; }

.roll-index__col { grid-column: span 2; }

.roll-el__head { grid-column: 1 / -1; }
.roll-el__player { grid-column: span 4; }
.roll-el__side { grid-column: span 2; display: flex; flex-direction: column; }
.roll-el__ht-in { height: 120px; }
.roll-chs { list-style: none; margin: 0; padding: 0; display: grid; gap: 6px; }
.roll-ch-btn {
  width: 100%;
  display: grid;
  grid-template-columns: 24px 1fr auto;
  align-items: center;
  gap: 8px;
  padding: 7px 9px;
  border: 1px solid var(--fold-rule);
  background: var(--fold-paper);
  color: var(--ink);
  font: 600 12px/1.2 var(--font-ui);
  text-align: left;
  cursor: pointer;
}
.roll-ch-btn:hover { background: #ffd43b; color: #2d2926; border-color: #2d2926; }

.roll-emp__copy { grid-column: span 3; display: flex; flex-direction: column; justify-content: center; }
.roll-emp__plate { grid-column: span 3; display: flex; flex-direction: column; }
.roll-emp__ht { flex: 1; min-height: 240px; }

.roll-eng__copy { grid-column: span 3; display: flex; flex-direction: column; justify-content: center; }
.roll-eng__plate { grid-column: span 3; display: flex; flex-direction: column; text-decoration: none; color: inherit; }
.roll-eng__ht { flex: 1; min-height: 230px; }

.roll-col__portrait { grid-column: span 2; }
.roll-col__portrait img { width: 100%; aspect-ratio: 4 / 5; object-fit: cover; display: block; filter: grayscale(0.45) contrast(1.08); }
.roll-col__copy { grid-column: span 4; display: flex; flex-direction: column; justify-content: center; }

@media (max-width: 1020px) {
  .roll-front__copy, .roll-front__plate,
  .roll-index__col,
  .roll-el__player, .roll-el__side,
  .roll-emp__copy, .roll-emp__plate,
  .roll-eng__copy, .roll-eng__plate,
  .roll-col__portrait, .roll-col__copy {
    grid-column: span 4;
  }
}
@media (max-width: 680px) {
  .roll-front__copy, .roll-front__plate,
  .roll-index__col,
  .roll-el__player, .roll-el__side,
  .roll-emp__copy, .roll-emp__plate,
  .roll-eng__copy, .roll-eng__plate,
  .roll-col__portrait, .roll-col__copy {
    grid-column: span 2;
  }
}
</style>
