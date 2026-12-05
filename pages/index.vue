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
const activeFolio = useState<string>('fold-active-folio', () => 'Page 1 · Front')

const editionDate = computed(() =>
  new Intl.DateTimeFormat('en-GB', {
    weekday: 'long',
    day: 'numeric',
    month: 'long',
    year: 'numeric'
  }).format(new Date())
)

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
  }, { rootMargin: '-30% 0px -60% 0px', threshold: 0 })
  sections.forEach((el) => io!.observe(el))
})
onBeforeUnmount(() => io?.disconnect())
</script>

<template>
  <div class="press-roll">
    <!-- ================================================================== -->
    <!-- PAGE 1 · FRONT PAGE (ABOVE & BELOW THE FOLD)                       -->
    <!-- ================================================================== -->
    <FoldPressSheet
      id="roll-front"
      folio="Page 1 · Front"
      :show-cutline="false"
      ear-left-label="Gurugram · India"
      ear-left-val="Naveen Jose"
      ear-left-sub="Instructional Designer"
      ear-right-label="Edition No. 1"
      ear-right-val="Free. Unfold to read."
      ear-right-sub="EN · हिन्दी"
    >
      <!-- Sub-masthead date / motto / edition rule bar -->
      <div class="flag-subbar">
        <span>{{ editionDate }}</span>
        <span>If it doesn’t hold attention, it can’t transfer knowledge.</span>
        <span>First edition</span>
      </div>

      <!-- Full-width two-line inverted banner headline -->
      <div class="banner-block">
        <h2 class="banner-line1 cmyk-hed">Learning people</h2>
        <span class="banner-line2 cmyk-hed">actually remember</span>
        <p class="banner-deck">
          Entertrainer is not a typo. It’s a manifesto — short animated explainers, universal LLM skills, and 3D focus games.
        </p>
      </div>

      <!-- ABOVE THE FOLD: 2/3 Halftone Hero + 1/3 Dark Plate Lead & INDEX -->
      <section class="band front-grid" aria-label="Above the fold">
        <figure class="press-plate front-grid__hero" data-tilt-3d>
          <div class="front-grid__ht">
            <ClientOnly>
              <FoldHalftoneCanvas scene="snake" duo="yellow" :pitch="6" />
            </ClientOnly>
          </div>
          <div class="cmyk-strip" aria-hidden="true"><i /><i /><i /><i /></div>
          <figcaption class="press-plate__cap">
            <span>Coiled Serpent-e · 45° Halftone Screen</span>
            <span>Ink + Yellow Plate</span>
          </figcaption>
        </figure>

        <aside class="front-grid__side band__col-rule">
          <div class="plate-box">
            <span>Elevate</span>
            <span>Page 2</span>
          </div>
          <div class="plate-bar plate-bar--y" aria-hidden="true" />
          <h3 v-if="flagshipVideo" class="band__hed band__hed--sm" data-cmyk-snap>
            {{ flagshipVideo.title }}
          </h3>
          <p v-if="flagshipVideo" class="band__deck">
            {{ flagshipVideo.summary }}
          </p>
          <NuxtLink to="/elevate" class="press-link press-link--fill" style="margin-bottom: 18px;">
            Watch Page 2
          </NuxtLink>

          <div class="front-index">
            <p class="front-index__title">INDEX</p>
            <ul>
              <li><NuxtLink to="/"><span>Front page</span><span>1</span></NuxtLink></li>
              <li><NuxtLink to="/elevate"><span>Elevate · LLM Movie</span><span>2</span></NuxtLink></li>
              <li><NuxtLink to="/empower"><span>Empower · master-chief</span><span>3</span></NuxtLink></li>
              <li><NuxtLink to="/engage"><span>Engage · Stack 3D</span><span>4</span></NuxtLink></li>
              <li><NuxtLink to="/about"><span>Colophon · Naveen Jose</span><span>Last</span></NuxtLink></li>
            </ul>
          </div>
        </aside>
      </section>

      <!-- PHYSICAL HORIZONTAL FOLD CREASE -->
      <div class="fold" aria-hidden="true"><span class="fold__tag">FOLD</span></div>

      <!-- BELOW THE FOLD: 3-Column Broadsheet Stories -->
      <section class="band below-three" data-fold-unfold aria-label="Below the fold">
        <article class="b3-col">
          <div class="plate-bar plate-bar--y" aria-hidden="true" />
          <p class="band__label">Page 2 · Elevate</p>
          <h3 class="band__hed band__hed--sm" data-cmyk-snap>How AI answers one real sentence</h3>
          <p class="band__deck" data-ink-print>
            Follow “Why is the sky blue?” through tokenization, embeddings, attention, and next-token prediction in English and Hindi.
          </p>
          <NuxtLink to="/elevate" class="press-link">Watch film</NuxtLink>
        </article>

        <article class="b3-col band__col-rule">
          <div class="plate-bar plate-bar--c" aria-hidden="true" />
          <p class="band__label">Page 3 · Empower</p>
          <h3 class="band__hed band__hed--sm" data-cmyk-snap>master-chief editorial skill</h3>
          <p class="band__deck" data-ink-print>
            Grounded in the latest Microsoft Writing Style Guide. Launches directly into Claude, ChatGPT, Gemini, or Perplexity in one click.
          </p>
          <NuxtLink to="/empower" class="press-link">Open skill</NuxtLink>
        </article>

        <article class="b3-col band__col-rule">
          <div class="plate-bar plate-bar--f" aria-hidden="true" />
          <p class="band__label">Page 4 · Engage</p>
          <h3 class="band__hed band__hed--sm" data-cmyk-snap>Stack 3D timing arcade</h3>
          <p class="band__deck" data-ink-print>
            Drop moving slabs cleanly onto the tower. Every millimeter of overhang slices away as rhythm and speed build.
          </p>
          <NuxtLink to="/engage/stack" class="press-link">Play Stack</NuxtLink>
        </article>
      </section>
    </FoldPressSheet>

    <!-- ================================================================== -->
    <!-- PAGE 2 · ELEVATE (CONTINUOUS ROLL)                                 -->
    <!-- ================================================================== -->
    <FoldPressSheet v-if="flagshipVideo" id="roll-elevate" folio="Page 2 · Elevate" :show-flag="false">
      <section class="band roll-el" data-fold-sheet aria-labelledby="roll-el-hed">
        <div class="roll-el__head">
          <div class="plate-bar plate-bar--y" aria-hidden="true" />
          <p class="band__label">Page 2 · The Yellow Plate · {{ flagshipVideo.tracks.en.duration }} EN / {{ flagshipVideo.tracks.hi.duration }} हिन्दी</p>
          <h2 id="roll-el-hed" class="band__hed" data-cmyk-snap>{{ flagshipVideo.title }}</h2>
          <p class="band__deck" data-ink-print>{{ flagshipVideo.summary }}</p>
        </div>

        <div class="roll-el__player">
          <EdElevateVideoPlayer ref="playerRef" :video="flagshipVideo" />
        </div>

        <div class="roll-el__side band__col-rule">
          <figure class="press-plate">
            <div class="roll-el__ht-in">
              <ClientOnly><FoldHalftoneCanvas scene="llm" duo="yellow" :pitch="5" /></ClientOnly>
            </div>
            <figcaption class="press-plate__cap"><span>Token → Attention → Reply</span><span>45° Plate</span></figcaption>
          </figure>
          <p class="band__label" style="margin-top: 14px;">Scene Index</p>
          <ol class="roll-chs">
            <li v-for="(ch, i) in flagshipVideo.chapters" :key="ch.label">
              <button type="button" class="roll-ch-btn" @click="jumpTo(ch.time)">
                <span>0{{ i + 1 }}</span><span>{{ ch.label }}</span><span>{{ ch.time }}s</span>
              </button>
            </li>
          </ol>
          <NuxtLink :to="`/elevate/${flagshipVideo.slug}`" class="press-link" style="margin-top: 12px;">
            Open screening page
          </NuxtLink>
        </div>
      </section>
    </FoldPressSheet>

    <!-- ================================================================== -->
    <!-- PAGE 3 · EMPOWER (CONTINUOUS ROLL)                                 -->
    <!-- ================================================================== -->
    <FoldPressSheet v-if="flagshipSkill" id="roll-empower" folio="Page 3 · Empower" :show-flag="false">
      <section class="band roll-emp" data-fold-sheet aria-labelledby="roll-emp-hed">
        <div class="roll-emp__copy">
          <div class="plate-bar plate-bar--c" aria-hidden="true" />
          <p class="band__label">Page 3 · The Cyan Plate · {{ flagshipSkill.tier }} · {{ flagshipSkill.category }}</p>
          <h2 id="roll-emp-hed" class="band__hed" data-cmyk-snap>{{ flagshipSkill.name }}</h2>
          <p class="band__deck" data-ink-print>{{ flagshipSkill.summary }}</p>
          <EdSkillLaunchBar :skill="flagshipSkill" />
          <div style="margin-top: 14px;">
            <NuxtLink :to="`/empower/${flagshipSkill.slug}`" class="press-link">Read full skill sheet</NuxtLink>
          </div>
        </div>

        <figure class="press-plate roll-emp__plate band__col-rule" data-tilt-3d>
          <div class="roll-emp__ht">
            <ClientOnly><FoldHalftoneCanvas scene="pencil" duo="cyan" :pitch="5" /></ClientOnly>
          </div>
          <div class="cmyk-strip" aria-hidden="true"><i /><i /><i /><i /></div>
          <figcaption class="press-plate__cap"><span>Editorial Blue Pencil &amp; Manuscript</span><span>Cyan Plate</span></figcaption>
        </figure>
      </section>
    </FoldPressSheet>

    <!-- ================================================================== -->
    <!-- PAGE 4 · ENGAGE (CONTINUOUS ROLL)                                  -->
    <!-- ================================================================== -->
    <FoldPressSheet id="roll-engage" folio="Page 4 · Engage" :show-flag="false">
      <section class="band roll-eng" data-fold-sheet aria-labelledby="roll-eng-hed">
        <div class="roll-eng__copy">
          <div class="plate-bar plate-bar--f" aria-hidden="true" />
          <p class="band__label">Page 4 · Back Page · 3D Arcade</p>
          <h2 id="roll-eng-hed" class="band__hed" data-cmyk-snap>Stack</h2>
          <p class="band__deck" data-ink-print>
            One slab glides across the tower. Drop it dead-center to keep full width — every millimeter of overhang slices off and drops into the void.
          </p>
          <NuxtLink to="/engage/stack" class="press-link press-link--fill">Play Stack 3D</NuxtLink>
        </div>

        <NuxtLink to="/engage/stack" class="press-plate roll-eng__plate band__col-rule" data-tilt-3d>
          <div class="roll-eng__ht">
            <ClientOnly><FoldHalftoneCanvas scene="stack" duo="ember" :pitch="5" /></ClientOnly>
          </div>
          <div class="press-plate__cap"><span>Gliding Tower Slabs</span><span>Tap or Space</span></div>
        </NuxtLink>
      </section>
    </FoldPressSheet>

    <!-- ================================================================== -->
    <!-- LAST PAGE · COLOPHON                                               -->
    <!-- ================================================================== -->
    <FoldPressSheet id="roll-colophon" folio="Last Page · Colophon" :show-flag="false">
      <section class="band roll-col" data-fold-sheet aria-labelledby="roll-col-hed">
        <figure class="press-plate roll-col__portrait" data-tilt-3d>
          <img src="/about/naveen-portrait.jpg" alt="Naveen Jose" loading="lazy" decoding="async">
          <figcaption class="press-plate__cap"><span>Naveen Jose</span><span>Editor &amp; Designer</span></figcaption>
        </figure>

        <div class="roll-col__copy band__col-rule">
          <p class="band__label">Last Page · Colophon</p>
          <h2 id="roll-col-hed" class="band__hed" data-cmyk-snap>Hi, I’m Naveen.</h2>
          <p class="band__deck" data-ink-print>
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
.front-grid { align-items: stretch; }
.front-grid__hero { grid-column: span 4; display: flex; flex-direction: column; }
.front-grid__ht { flex: 1; min-height: clamp(240px, 34vh, 330px); }
.front-grid__side { grid-column: span 2; display: flex; flex-direction: column; }

.front-index {
  margin-top: 14px;
  border-top: 2px solid var(--fold-rule-strong);
  padding-top: 8px;
}
.front-index__title {
  margin: 0 0 6px;
  font: 700 10.5px/1 var(--font-mono);
  letter-spacing: 0.12em;
  text-transform: uppercase;
}
.front-index ul { list-style: none; margin: 0; padding: 0; }
.front-index li a {
  display: flex;
  justify-content: space-between;
  padding: 5px 0;
  border-bottom: 1px dotted var(--fold-rule);
  text-decoration: none;
  color: var(--ink);
  font: 600 12.5px/1.2 var(--font-ui);
}
.front-index li a:hover { text-decoration: underline; }

.b3-col { grid-column: span 2; display: flex; flex-direction: column; }
.b3-col .press-link { margin-top: auto; align-self: flex-start; }

.roll-el__head { grid-column: 1 / -1; }
.roll-el__player { grid-column: span 4; }
.roll-el__side { grid-column: span 2; display: flex; flex-direction: column; }
.roll-el__ht-in { height: 118px; }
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
.roll-emp__ht { flex: 1; min-height: 220px; }

.roll-eng__copy { grid-column: span 3; display: flex; flex-direction: column; justify-content: center; }
.roll-eng__plate { grid-column: span 3; display: flex; flex-direction: column; text-decoration: none; color: inherit; }
.roll-eng__ht { flex: 1; min-height: 230px; }

.roll-col__portrait { grid-column: span 2; }
.roll-col__portrait img { width: 100%; aspect-ratio: 4 / 5; object-fit: cover; display: block; filter: grayscale(0.45) contrast(1.08); }
.roll-col__copy { grid-column: span 4; display: flex; flex-direction: column; justify-content: center; }
.roll-actions { display: flex; flex-wrap: wrap; gap: 10px; }

@media (max-width: 1020px) {
  .front-grid__hero, .front-grid__side,
  .b3-col,
  .roll-el__player, .roll-el__side,
  .roll-emp__copy, .roll-emp__plate,
  .roll-eng__copy, .roll-eng__plate,
  .roll-col__portrait, .roll-col__copy {
    grid-column: span 4;
  }
}
@media (max-width: 680px) {
  .front-grid__hero, .front-grid__side,
  .b3-col,
  .roll-el__player, .roll-el__side,
  .roll-emp__copy, .roll-emp__plate,
  .roll-eng__copy, .roll-eng__plate,
  .roll-col__portrait, .roll-col__copy {
    grid-column: span 2;
  }
}
</style>
