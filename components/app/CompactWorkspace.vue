<script setup lang="ts">
import { MIND_GLITCH_VIDEOS } from '~/content/elevate-videos'
import { ELEVATE_ID_INSIGHTS, ENGAGE_ID_BLUEPRINTS } from '~/content/cogsci-storyline'
import { LLM_SKILLS } from '~/content/skills'

export type WorkspaceTab = 'rise' | 'cogsci' | 'films' | 'skills' | 'games'

const props = withDefaults(defineProps<{
  initialTab?: WorkspaceTab
  hideHero?: boolean
}>(), {
  initialTab: 'rise',
  hideHero: false
})

const route = useRoute()
const activeTab = ref<WorkspaceTab>(props.initialTab)
const heroPreview = ref<WorkspaceTab>('rise')
const sunPaused = ref(false)
const pulsePaused = ref(false)

const tabsWrapRef = ref<HTMLElement | null>(null)
const pillStyle = ref<{ transform: string; width: string; opacity: string }>({
  transform: 'translateX(0px)',
  width: '0px',
  opacity: '0'
})

function updateTabPill() {
  const wrap = tabsWrapRef.value
  if (!wrap) return
  const activeBtn = wrap.querySelector<HTMLElement>('.ws__tab.is-active')
  if (!activeBtn) return
  pillStyle.value = {
    transform: `translateX(${activeBtn.offsetLeft}px)`,
    width: `${activeBtn.offsetWidth}px`,
    opacity: '1'
  }
}

const activeFilmSlug = ref(MIND_GLITCH_VIDEOS[0]!.slug)
const activeSkillSlug = ref(LLM_SKILLS[0]!.slug)

const activeFilm = computed(() =>
  MIND_GLITCH_VIDEOS.find((v) => v.slug === activeFilmSlug.value) ?? MIND_GLITCH_VIDEOS[0]!
)
const activeFilmInsight = computed(() => ELEVATE_ID_INSIGHTS[activeFilm.value.slug])
const activeSkill = computed(() =>
  LLM_SKILLS.find((s) => s.slug === activeSkillSlug.value) ?? LLM_SKILLS[0]!
)

const { solvedToday, refresh } = useDailyWord()
const hydrated = ref(false)
let ro: ResizeObserver | null = null

onMounted(() => {
  refresh()
  hydrated.value = true
  syncFromRoute()
  nextTick(() => updateTabPill())
  if (tabsWrapRef.value && typeof ResizeObserver !== 'undefined') {
    ro = new ResizeObserver(() => updateTabPill())
    ro.observe(tabsWrapRef.value)
  }
})

onBeforeUnmount(() => ro?.disconnect())

function syncFromRoute() {
  const qTab = String(route.query.tab || '')
  if (qTab === 'rise' || qTab === 'cogsci' || qTab === 'films' || qTab === 'skills' || qTab === 'games') {
    activeTab.value = qTab
    return
  }
  if (route.hash === '#skills') activeTab.value = 'skills'
  else if (route.hash === '#cogsci-lab') activeTab.value = 'cogsci'
}

watch(() => [route.query.tab, route.hash], () => syncFromRoute())
watch(() => props.initialTab, (next) => { activeTab.value = next })
watch(activeTab, () => nextTick(() => updateTabPill()))

const TABS: { id: WorkspaceTab; label: string; count: string }[] = [
  { id: 'rise', label: 'Rise Studio', count: '8 templates' },
  { id: 'cogsci', label: 'CogSci Lab', count: '3 labs' },
  { id: 'films', label: 'Mind Glitch', count: '5 films' },
  { id: 'skills', label: 'AI Skills', count: '4 skills' },
  { id: 'games', label: '1-Min Games', count: '4 exercises' }
]

const GAMES = [
  { id: 'stack', name: 'Stack', href: '/engage/stack', meta: 'Motor timing', desc: 'Drop aligned blocks under time pressure. Every miss slices the overhang narrower.' },
  { id: 'word-of-the-day', name: 'Word of the Day', href: '/engage/word-of-the-day', meta: 'Active recall', desc: 'Rearrange scrambled letters from one definition clue before seeing the answer.' },
  { id: 'afterimage', name: 'Afterimage', href: '/engage/afterimage', meta: 'Visual perception', desc: 'Fixate on the dot for one minute, then watch grey paint itself in inverted colour.' },
  { id: 'mind-reader', name: 'Mind Reader', href: '/engage/read-my-mind', meta: 'Number logic', desc: 'Pick any two-digit number, run the arithmetic step, and test pattern prediction.' }
] as const

const FAQS = [
  {
    q: 'Do Articulate Rise blocks require outside scripts?',
    a: 'No. Rise Studio compiles your layout, palette, and interactions into a single self-contained HTML and CSS snippet that runs offline and inside SCORM packages.'
  },
  {
    q: 'Which AI harnesses accept the portable skill files?',
    a: 'Each skill is plain Markdown (SKILL.md) with explicit prompts, ready for Claude Code, Cursor, Gemini CLI, Codex CLI, or web chat paste.'
  },
  {
    q: 'Why pair the block builder with cognitive exercises?',
    a: 'Testing four-chunk working memory overload or rapid decay curves directly makes crowded slides obvious before you start authoring lessons.'
  },
  {
    q: 'Is an account or subscription required to use the studio?',
    a: 'No. All five modules, exported HTML snippets, video tracks, and downloaded skill files work directly in your browser without registration.'
  }
] as const

function jumpToTab(tab: WorkspaceTab) {
  activeTab.value = tab
  heroPreview.value = tab
  const el = document.getElementById('workspace')
  el?.scrollIntoView({ behavior: 'smooth', block: 'start' })
}
</script>

<template>
  <div class="cw">
    <!-- 1. HERO SPLIT (100svh, above the fold at 1440 / 1024 / 768 / 390) -->
    <section v-if="!hideHero" class="cw__hero" aria-labelledby="cw-hero-title">
      <div class="ts-wrap cw__hero-grid">
        <div class="cw__hero-copy">
          <p class="cw__hero-fact">8 Rise templates · 3 simulators · 5 bilingual films · 4 AI skills</p>
          <h1 id="cw-hero-title" class="cw__h1">Course tools backed by cognitive science</h1>
          <p class="cw__lead">
            Design custom Articulate Rise blocks visually, simulate working memory load, watch bilingual psychology shorts, and test four one-minute exercises.
          </p>
          <div class="cw__hero-actions">
            <button type="button" class="cw__btn cw__btn--primary" @click="jumpToTab('rise')">
              <span>Open studio</span>
              <EdSignalIcon name="arrow" />
            </button>
            <button type="button" class="cw__btn cw__btn--secondary" @click="jumpToTab('cogsci')">
              <span>Try memory lab</span>
            </button>
          </div>
        </div>

        <!-- Solar-Lit Obsidian App Stage (the one live WebGL visual + interactive launcher) -->
        <div class="cw__stage" aria-label="Interactive workspace preview">
          <div class="cw__stage-bar">
            <div class="cw__stage-title">
              <span class="cw__stage-dot" aria-hidden="true" />
              <span>entertrainer.workspace</span>
            </div>
            <button
              type="button"
              class="cw__pause"
              :aria-pressed="sunPaused"
              :aria-label="sunPaused ? 'Resume live sun orbital motion' : 'Pause live sun orbital motion'"
              @click="sunPaused = !sunPaused"
            >
              <EdSignalIcon :name="sunPaused ? 'play' : 'pause'" />
            </button>
          </div>

          <div class="cw__stage-body">
            <div class="cw__sun-wrap">
              <BrandSun compact :paused="sunPaused" />
            </div>

            <div class="cw__launcher">
              <div class="cw__mini-tabs" role="tablist" aria-label="Preview module">
                <button
                  v-for="tab in TABS.slice(0, 4)"
                  :key="tab.id"
                  type="button"
                  role="tab"
                  class="cw__mini-tab"
                  :class="{ 'is-on': heroPreview === tab.id }"
                  :aria-selected="heroPreview === tab.id"
                  @click="heroPreview = tab.id"
                >
                  {{ tab.label }}
                </button>
              </div>

              <Transition name="mini-swap" mode="out-in">
                <div v-if="heroPreview === 'rise'" key="rise" class="cw__mini-card">
                  <span class="cw__mini-k">Articulate Rise 360</span>
                  <strong>Key Takeaway Block</strong>
                  <p>Edit copy, accents, radius, and preview desktop or mobile before copying one snippet.</p>
                  <button type="button" class="cw__mini-go" @click="jumpToTab('rise')">
                    <span>Open Rise Studio</span>
                    <EdSignalIcon name="arrow" />
                  </button>
                </div>

                <div v-else-if="heroPreview === 'cogsci'" key="cogsci" class="cw__mini-card">
                  <span class="cw__mini-k">Working Memory Limit</span>
                  <strong>Cowan 4-Chunk Simulator</strong>
                  <p>Drag concept count from 1 to 9 and toggle grouping to watch load shift in real time.</p>
                  <button type="button" class="cw__mini-go" @click="jumpToTab('cogsci')">
                    <span>Run Memory Lab</span>
                    <EdSignalIcon name="arrow" />
                  </button>
                </div>

                <div v-else-if="heroPreview === 'films'" key="films" class="cw__mini-card">
                  <span class="cw__mini-k">EN / हिन्दी Shorts</span>
                  <strong>{{ MIND_GLITCH_VIDEOS[0]!.title }}</strong>
                  <p>Five tight bilingual episodes paired with concrete course closure rules.</p>
                  <button type="button" class="cw__mini-go" @click="jumpToTab('films')">
                    <span>Watch Mind Glitch</span>
                    <EdSignalIcon name="arrow" />
                  </button>
                </div>

                <div v-else key="skills" class="cw__mini-card">
                  <span class="cw__mini-k">Portable SKILL.md</span>
                  <strong>4 Ready Agent Skills</strong>
                  <p>Copy markdown workflows for hand-drawn explainers, widescreen scripts, and plain editing.</p>
                  <button type="button" class="cw__mini-go" @click="jumpToTab('skills')">
                    <span>Inspect AI Skills</span>
                    <EdSignalIcon name="arrow" />
                  </button>
                </div>
              </Transition>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 2. UNIFIED COMPACT APP WORKSPACE (app-frame) -->
    <section id="workspace" class="cw__sec" aria-labelledby="ws-head">
      <div class="ts-wrap cw__sec-in">
        <header class="cw__sec-head">
          <div>
            <h2 id="ws-head" class="cw__h2">Interactive workspace</h2>
            <p class="cw__sec-sub">Switch modules in place. Rise blocks, simulators, films, AI skills, and browser labs share one window.</p>
          </div>
          <span class="cw__status-pill">Local state · Instant export</span>
        </header>

        <div class="ws">
          <div class="ws__bar">
            <div ref="tabsWrapRef" class="ws__tabs" role="tablist" aria-label="Workspace modules">
              <span class="ws__pill" :style="pillStyle" aria-hidden="true" />
              <button
                v-for="tab in TABS"
                :key="tab.id"
                type="button"
                role="tab"
                class="ws__tab"
                :class="{ 'is-active': activeTab === tab.id }"
                :aria-selected="activeTab === tab.id"
                @click="activeTab = tab.id"
              >
                <span class="ws__tab-lbl">{{ tab.label }}</span>
                <span class="ws__tab-cnt">{{ tab.count }}</span>
              </button>
            </div>
          </div>

          <!-- TAB 1: RISE STUDIO -->
          <div v-show="activeTab === 'rise'" class="ws__pane ws__pane--flush">
            <ScRiseBlockStudio />
          </div>

          <!-- TAB 2: COGSCI LAB -->
          <div v-if="activeTab === 'cogsci'" class="ws__pane">
            <EdCogSciPlayground />
          </div>

          <!-- TAB 3: MIND GLITCH FILMS -->
          <div v-else-if="activeTab === 'films'" class="ws__pane ws__split">
            <div class="ws__list" role="listbox" aria-label="Mind Glitch episodes">
              <button
                v-for="(ep, idx) in MIND_GLITCH_VIDEOS"
                :key="ep.slug"
                type="button"
                role="option"
                class="ws__row"
                :class="{ 'is-on': activeFilm.slug === ep.slug }"
                :aria-selected="activeFilm.slug === ep.slug"
                @click="activeFilmSlug = ep.slug"
              >
                <span class="ws__row-num">{{ String(idx + 1).padStart(2, '0') }}</span>
                <span class="ws__row-body">
                  <strong>{{ ep.title }}</strong>
                  <small>{{ ep.tracks.en.duration }} · EN / हिन्दी</small>
                </span>
              </button>
            </div>

            <div class="ws__detail">
              <EdElevateVideoPlayer :key="activeFilm.slug" :video="activeFilm" />
              <div class="ws__film-meta">
                <div class="ws__film-title-row">
                  <h3 class="ws__h3">{{ activeFilm.title }}</h3>
                  <NuxtLink :to="`/elevate/${activeFilm.slug}`" class="ws__text-link">
                    <span>Open full episode</span>
                    <EdSignalIcon name="arrow" />
                  </NuxtLink>
                </div>
                <p class="ws__p">{{ activeFilm.dek }}</p>
                <div v-if="activeFilmInsight" class="ws__notes">
                  <div class="ws__note-box">
                    <span class="ws__note-k">Cognitive mechanism</span>
                    <p>{{ activeFilmInsight.mechanism }}</p>
                  </div>
                  <div class="ws__note-box ws__note-box--cobalt">
                    <span class="ws__note-k">Course application</span>
                    <p>{{ activeFilmInsight.designRule }}</p>
                  </div>
                </div>
              </div>
            </div>
          </div>

          <!-- TAB 4: AI SKILLS -->
          <div v-else-if="activeTab === 'skills'" class="ws__pane ws__split">
            <div class="ws__list" role="listbox" aria-label="Portable AI skills">
              <button
                v-for="(sk, idx) in LLM_SKILLS"
                :key="sk.slug"
                type="button"
                role="option"
                class="ws__row"
                :class="{ 'is-on': activeSkill.slug === sk.slug }"
                :aria-selected="activeSkill.slug === sk.slug"
                @click="activeSkillSlug = sk.slug"
              >
                <span class="ws__row-num">{{ String(idx + 1).padStart(2, '0') }}</span>
                <span class="ws__row-body">
                  <strong class="ws__mono">{{ sk.name }}</strong>
                  <small>{{ sk.tagline }}</small>
                </span>
              </button>
            </div>

            <div class="ws__detail">
              <div class="ws__film-title-row">
                <div>
                  <h3 class="ws__h3 ws__mono">{{ activeSkill.name }}</h3>
                  <p class="ws__p">{{ activeSkill.tagline }}</p>
                </div>
                <NuxtLink :to="`/empower/${activeSkill.slug}`" class="ws__text-link">
                  <span>Inspect standalone file</span>
                  <EdSignalIcon name="arrow" />
                </NuxtLink>
              </div>
              <EdSkillPreviewStage :skill="activeSkill" />
              <EdSkillLaunchBar :skill="activeSkill" />
            </div>
          </div>

          <!-- TAB 5: 1-MIN GAMES -->
          <div v-else-if="activeTab === 'games'" class="ws__pane">
            <div class="ws__games">
              <article v-for="g in GAMES" :key="g.id" class="ws__game">
                <div class="ws__game-top">
                  <div class="ws__game-mark" aria-hidden="true">
                    <BrandMark v-if="g.id !== 'word-of-the-day'" :id="g.id" :size="48" />
                    <div v-else class="ws__wotd-mini"><span>W</span><span>O</span><span>D</span></div>
                  </div>
                  <span class="ws__game-tag">
                    {{ g.id === 'word-of-the-day' && hydrated && solvedToday ? 'Solved today' : g.meta }}
                  </span>
                </div>

                <h3 class="ws__h3">{{ g.name }}</h3>
                <p class="ws__p">{{ g.desc }}</p>

                <div v-if="ENGAGE_ID_BLUEPRINTS[g.id]" class="ws__game-rule">
                  <span>Course mechanic:</span>
                  {{ ENGAGE_ID_BLUEPRINTS[g.id]!.storylineTip }}
                </div>

                <NuxtLink :to="g.href" class="cw__btn cw__btn--secondary ws__game-btn">
                  <span>Play {{ g.name }}</span>
                  <EdSignalIcon name="arrow" />
                </NuxtLink>
              </article>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 3. WORKFLOW ARCHITECTURE BAND (contrasting surface band + vector signal diagram) -->
    <section id="modules" class="cw__sec cw__sec--surface" aria-labelledby="mod-head">
      <div class="ts-wrap cw__sec-in">
        <header class="cw__sec-head">
          <div>
            <h2 id="mod-head" class="cw__h2">How the modules connect</h2>
            <p class="cw__sec-sub">Three connected stages from cognitive principle to shipped course assets.</p>
          </div>
        </header>

        <div class="cw__bento">
          <!-- Card 1: Signal Flow Vector Diagram -->
          <article class="cw__card">
            <div class="cw__card-head">
              <h3 class="cw__h3">Lesson pipeline</h3>
              <button
                type="button"
                class="cw__pause cw__pause--card"
                :aria-pressed="pulsePaused"
                :aria-label="pulsePaused ? 'Resume workflow diagram pulse' : 'Pause workflow diagram pulse'"
                @click="pulsePaused = !pulsePaused"
              >
                <EdSignalIcon :name="pulsePaused ? 'play' : 'pause'" />
              </button>
            </div>
            <p class="cw__p">Test attention limits in the simulator, shape the block visually, and paste clean HTML into Rise 360.</p>

            <div class="cw__diagram" :class="{ 'is-paused': pulsePaused }" aria-hidden="true">
              <svg viewBox="0 0 360 118" class="cw__dg-svg">
                <line x1="60" y1="58" x2="300" y2="58" class="cw__dg-track" />
                <circle r="4.5" cy="58" class="cw__dg-pulse">
                  <animate v-if="!pulsePaused" attributeName="cx" values="60;180;300" dur="3.2s" repeatCount="indefinite" />
                </circle>
                <g transform="translate(60, 58)">
                  <rect x="-46" y="-22" width="92" height="44" rx="10" class="cw__dg-node" />
                  <text y="4" text-anchor="middle" class="cw__dg-t">Principle</text>
                </g>
                <g transform="translate(180, 58)">
                  <rect x="-46" y="-22" width="92" height="44" rx="10" class="cw__dg-node cw__dg-node--core" />
                  <text y="4" text-anchor="middle" class="cw__dg-t cw__dg-t--inv">Builder</text>
                </g>
                <g transform="translate(300, 58)">
                  <rect x="-46" y="-22" width="92" height="44" rx="10" class="cw__dg-node" />
                  <text y="4" text-anchor="middle" class="cw__dg-t">Rise HTML</text>
                </g>
              </svg>
            </div>
          </article>

          <!-- Card 2: Empirical Targets -->
          <article class="cw__card">
            <h3 class="cw__h3">Memory thresholds built in</h3>
            <p class="cw__p">Practical limits encoded directly inside the simulators and feedback rules.</p>
            <dl class="cw__specs">
              <div class="cw__spec-row">
                <dt>Working memory ceiling</dt>
                <dd>4 chunks</dd>
              </div>
              <div class="cw__spec-row">
                <dt>Spaced recall horizon</dt>
                <dd>7 days</dd>
              </div>
              <div class="cw__spec-row">
                <dt>Audio and WebVTT captions</dt>
                <dd>EN / हिन्दी</dd>
              </div>
            </dl>
          </article>

          <!-- Card 3: Output Specs -->
          <article class="cw__card">
            <h3 class="cw__h3">Portable output formats</h3>
            <p class="cw__p">Take any artifact straight out of the browser into LMS software or coding agents.</p>
            <dl class="cw__specs">
              <div class="cw__spec-row">
                <dt>Articulate Rise 360</dt>
                <dd>Single HTML snippet</dd>
              </div>
              <div class="cw__spec-row">
                <dt>Agent workflows</dt>
                <dd>SKILL.md files</dd>
              </div>
              <div class="cw__spec-row">
                <dt>Film distribution</dt>
                <dd>MP4 + WebVTT</dd>
              </div>
            </dl>
          </article>
        </div>
      </div>
    </section>

    <!-- 4. CALM OPEN FAQ -->
    <section id="faq" class="cw__sec" aria-labelledby="faq-head">
      <div class="ts-wrap cw__sec-in">
        <header class="cw__sec-head">
          <div>
            <h2 id="faq-head" class="cw__h2">Questions and answers</h2>
            <p class="cw__sec-sub">Practical answers on exports, supported authoring tools, and privacy.</p>
          </div>
        </header>

        <div class="cw__faq-grid">
          <article v-for="item in FAQS" :key="item.q" class="cw__faq-item">
            <h3 class="cw__faq-q">{{ item.q }}</h3>
            <p class="cw__faq-a">{{ item.a }}</p>
          </article>
        </div>
      </div>
    </section>
  </div>
</template>

<style scoped>
.cw {
  background: var(--paper);
  color: var(--ink);
}

/* ── 1. Split Hero ──────────────────────────────────────────────────────── */
.cw__hero {
  min-height: calc(100svh - var(--ts-nav-h));
  display: grid;
  align-items: center;
  padding: clamp(28px, 4vw, 56px) 0;
  border-bottom: 1px solid var(--line);
}
.cw__hero-grid {
  display: grid;
  grid-template-columns: minmax(0, 5fr) minmax(0, 7fr);
  gap: clamp(24px, 4vw, 56px);
  align-items: center;
}
.cw__hero-copy {
  display: grid;
  gap: 18px;
  justify-items: start;
}
.cw__hero-fact {
  margin: 0;
  font: 500 13px/1.3 var(--font-ui);
  color: var(--cobalt);
  animation: ts-enter 520ms var(--ts-ease-enter) both;
}
.cw__h1 {
  margin: 0;
  font: 500 clamp(36px, 4.2vw, 60px)/1.02 var(--font-display);
  font-variation-settings: "opsz" 144, "SOFT" 24, "WONK" 1;
  letter-spacing: -0.032em;
  color: var(--ink);
  text-wrap: balance;
  animation: ts-enter 680ms var(--ts-ease-enter) both;
}
.cw__lead {
  margin: 0;
  max-width: 48ch;
  font: 400 clamp(16px, 1.4vw, 18px)/1.58 var(--font-ui);
  color: var(--ink-soft);
  animation: ts-enter 680ms 80ms var(--ts-ease-enter) both;
}
.cw__hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  margin-top: 4px;
  animation: ts-enter 680ms 140ms var(--ts-ease-enter) both;
}

.cw__btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  height: 46px;
  padding: 0 22px;
  border-radius: 10px;
  font: 600 15px/1 var(--font-ui);
  text-decoration: none;
  cursor: pointer;
  transition: background-color 150ms var(--ts-ease), border-color 150ms var(--ts-ease), transform 150ms var(--ts-ease);
}
.cw__btn :deep(.ps-icon) { width: 15px; height: 15px; }
.cw__btn--primary {
  background: var(--accent);
  color: var(--accent-ink);
  border: 1px solid var(--accent);
}
.cw__btn--secondary {
  background: var(--surface-elevated);
  color: var(--ink);
  border: 1px solid var(--line-strong);
}
.cw__btn :deep(.ps-icon) {
  transition: transform 180ms var(--ts-ease);
}
@media (hover: hover) and (pointer: fine) {
  .cw__btn--primary:hover {
    background: var(--accent-strong);
    transform: translateY(-1px);
  }
  .cw__btn--secondary:hover {
    background: var(--surface);
    border-color: var(--ink);
    transform: translateY(-1px);
  }
  .cw__btn:hover :deep(.ps-icon) {
    transform: translateX(3px);
  }
}
.cw__btn:active { transform: translateY(1px) scale(0.985); }

/* ── Obsidian Interactive Hero Stage ────────────────────────────────────── */
.cw__stage {
  border-radius: 18px;
  background: radial-gradient(120% 90% at 18% 15%, rgba(255, 190, 48, 0.14), rgba(9, 9, 11, 0) 58%), #09090B;
  border: 1px solid rgba(255, 255, 255, 0.14);
  color: #F5F2EA;
  overflow: hidden;
  box-shadow: var(--shadow-card);
  animation: ts-enter 720ms 120ms var(--ts-ease-enter) both;
}
.cw__stage-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 16px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}
.cw__stage-title {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  font: 500 12px/1 var(--font-mono);
  color: #CECCC4;
}
.cw__stage-dot {
  position: relative;
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #FFD43B;
}
.cw__stage-dot::after {
  content: "";
  position: absolute;
  inset: -4px;
  border-radius: 50%;
  border: 1.5px solid #FFD43B;
  opacity: 0;
  animation: cw-dot-pulse 2.4s ease-out infinite;
}
@keyframes cw-dot-pulse {
  0% { transform: scale(0.5); opacity: 0.7; }
  80%, 100% { transform: scale(1.7); opacity: 0; }
}
.cw__pause {
  width: 32px;
  height: 32px;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.22);
  background: rgba(255, 255, 255, 0.08);
  color: #F5F2EA;
  display: grid;
  place-items: center;
  cursor: pointer;
  transition: background-color 150ms ease, border-color 150ms ease;
}
.cw__pause:hover {
  background: rgba(255, 255, 255, 0.18);
  border-color: rgba(255, 255, 255, 0.45);
}
.cw__pause :deep(.ps-icon) { width: 13px; height: 13px; }
.cw__pause--card {
  border-color: var(--line-strong);
  background: var(--surface);
  color: var(--ink);
}
.cw__pause--card:hover {
  background: var(--surface-sunken);
  border-color: var(--ink);
}

.cw__stage-body {
  display: grid;
  grid-template-columns: auto 1fr;
  gap: 18px;
  align-items: center;
  padding: clamp(18px, 2.5vw, 28px);
}
.cw__sun-wrap {
  display: grid;
  place-items: center;
}
.cw__launcher {
  display: grid;
  gap: 12px;
  min-width: 0;
}
.cw__mini-tabs {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.cw__mini-tab {
  min-height: 32px;
  padding: 0 11px;
  border-radius: 999px;
  border: 1px solid rgba(255, 255, 255, 0.14);
  background: rgba(255, 255, 255, 0.04);
  color: #CECCC4;
  font: 500 12px/1 var(--font-ui);
  cursor: pointer;
  transition: background-color 150ms ease, color 150ms ease, border-color 150ms ease;
}
.cw__mini-tab.is-on {
  background: #FFD43B;
  color: #111114;
  border-color: #FFD43B;
  font-weight: 600;
}
.cw__mini-card {
  background: #141418;
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 12px;
  padding: 18px;
  display: grid;
  gap: 8px;
  justify-items: start;
}
.cw__mini-k {
  font: 500 12px/1.2 var(--font-ui);
  color: #FFD43B;
}
.cw__mini-card strong {
  font: 600 19px/1.2 var(--font-display);
  color: #FFFFFF;
}
.cw__mini-card p {
  margin: 0;
  font: 400 14.5px/1.5 var(--font-ui);
  color: #CECCC4;
}
.cw__mini-go {
  margin-top: 4px;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 36px;
  padding: 0;
  border: 0;
  background: transparent;
  color: #FFFFFF;
  font: 600 14px/1 var(--font-ui);
  cursor: pointer;
}
.cw__mini-go:hover { color: #FFD43B; }
.cw__mini-go :deep(.ps-icon) { width: 14px; height: 14px; }

/* ── 2. Sections & Unified Workspace ────────────────────────────────────── */
.cw__sec {
  padding: clamp(56px, 7vw, 96px) 0;
  scroll-margin-top: calc(var(--ts-nav-h) + 12px);
}
.cw__sec--surface {
  background: var(--surface);
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
}
.cw__sec-in {
  display: grid;
  gap: clamp(24px, 3vw, 36px);
}
.cw__sec-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: flex-end;
  gap: 12px 24px;
}
.cw__h2 {
  margin: 0;
  font: 500 clamp(28px, 3.2vw, 42px)/1.06 var(--font-display);
  letter-spacing: -0.028em;
  color: var(--ink);
}
.cw__sec-sub {
  margin: 8px 0 0;
  max-width: 60ch;
  font: 400 16px/1.55 var(--font-ui);
  color: var(--ink-soft);
}
.cw__status-pill {
  padding: 8px 14px;
  border-radius: 999px;
  border: 1px solid var(--line-strong);
  background: var(--surface-elevated);
  font: 500 13px/1 var(--font-ui);
  color: var(--ink-soft);
}

.ws {
  border: 1px solid var(--line-strong);
  border-radius: 18px;
  background: var(--surface-elevated);
  box-shadow: var(--shadow-card);
  overflow: hidden;
}
.ws__bar {
  padding: 12px 16px;
  border-bottom: 1px solid var(--line-strong);
  background: var(--surface);
  overflow-x: auto;
}
.ws__tabs {
  position: relative;
  display: flex;
  gap: 6px;
  min-width: max-content;
}
.ws__pill {
  position: absolute;
  top: 0;
  bottom: 0;
  left: 0;
  border-radius: 10px;
  background: var(--ink);
  transition: transform 260ms var(--ts-ease), width 260ms var(--ts-ease), opacity 180ms ease;
  pointer-events: none;
  z-index: 0;
}
.ws__tab {
  position: relative;
  z-index: 1;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  min-height: 44px;
  padding: 0 16px;
  border-radius: 10px;
  border: 1px solid transparent;
  background: transparent;
  color: var(--ink-soft);
  font: 600 14px/1 var(--font-ui);
  cursor: pointer;
  transition: color 180ms var(--ts-ease), background-color 180ms var(--ts-ease);
}
.ws__tab:hover:not(.is-active) {
  color: var(--ink);
  background: color-mix(in srgb, var(--ink) 5%, transparent);
}
.ws__tab.is-active {
  background: transparent;
  color: var(--paper);
}
.ws__tab-cnt {
  font: 500 12px/1 var(--font-mono);
  opacity: 0.72;
}

.ws__pane {
  padding: clamp(16px, 2.4vw, 28px);
  animation: ws-pane-in 240ms var(--ts-ease-enter) both;
}
@keyframes ws-pane-in {
  from { opacity: 0; transform: translateY(6px); }
  to { opacity: 1; transform: none; }
}
.mini-swap-enter-active, .mini-swap-leave-active {
  transition: opacity 160ms var(--ts-ease), transform 180ms var(--ts-ease);
}
.mini-swap-enter-from { opacity: 0; transform: translateY(5px); }
.mini-swap-leave-to { opacity: 0; transform: translateY(-4px); }
.ws__pane--flush {
  padding: clamp(12px, 1.8vw, 20px);
}
.ws__pane--flush :deep(.rbs) {
  border: 0;
  border-radius: 0;
  padding: 4px;
  box-shadow: none;
  background: transparent;
}

.ws__split {
  display: grid;
  grid-template-columns: 300px minmax(0, 1fr);
  gap: 24px;
  align-items: start;
}
.ws__list {
  display: grid;
  gap: 6px;
}
.ws__row {
  display: grid;
  grid-template-columns: 28px 1fr;
  gap: 10px;
  align-items: start;
  text-align: left;
  width: 100%;
  padding: 12px;
  border-radius: 12px;
  border: 1px solid var(--line);
  background: var(--surface);
  color: var(--ink);
  cursor: pointer;
  transition: border-color 150ms var(--ts-ease), background-color 150ms var(--ts-ease);
}
.ws__row:hover { border-color: var(--ink); }
.ws__row.is-on {
  background: var(--ink);
  color: var(--paper);
  border-color: var(--ink);
}
.ws__row-num {
  font: 600 12px/1.4 var(--font-mono);
  color: var(--cobalt);
}
.ws__row.is-on .ws__row-num { color: #FFD43B; }
.ws__row-body { display: grid; gap: 3px; min-width: 0; }
.ws__row-body strong { font-size: 14.5px; line-height: 1.3; }
.ws__row-body small { font-size: 13px; line-height: 1.35; opacity: 0.78; }
.ws__mono { font-family: var(--font-mono); }

.ws__detail {
  display: grid;
  gap: 18px;
  min-width: 0;
}
.ws__film-title-row {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}
.ws__h3 {
  margin: 0;
  font: 500 22px/1.2 var(--font-display);
  color: var(--ink);
}
.ws__text-link {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 36px;
  font: 600 14px/1 var(--font-ui);
  color: var(--cobalt);
  text-decoration: none;
}
.ws__text-link:hover { text-decoration: underline; text-underline-offset: 4px; }
.ws__text-link :deep(.ps-icon) { width: 14px; height: 14px; }

.ws__p {
  margin: 6px 0 0;
  font: 400 16px/1.55 var(--font-ui);
  color: var(--ink-soft);
}
.ws__notes {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 12px;
  margin-top: 14px;
}
.ws__note-box {
  padding: 14px 16px;
  border-radius: 12px;
  background: var(--surface);
  border: 1px solid var(--line);
  display: grid;
  gap: 6px;
}
.ws__note-box--cobalt {
  border-left: 3px solid var(--cobalt);
}
.ws__note-k {
  font: 500 13px/1.2 var(--font-ui);
  color: var(--cobalt);
}
.ws__note-box p {
  margin: 0;
  font: 400 15px/1.5 var(--font-ui);
  color: var(--ink);
}

.ws__games {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 16px;
}
.ws__game {
  border: 1px solid var(--line-strong);
  border-radius: 14px;
  padding: 20px;
  background: var(--surface);
  display: grid;
  gap: 12px;
  align-content: start;
  justify-items: start;
  transition: transform 180ms var(--ts-ease), border-color 180ms var(--ts-ease);
}
.ws__game:hover {
  transform: translateY(-2px);
  border-color: var(--ink);
}
.ws__game-top {
  width: 100%;
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}
.ws__game-mark {
  width: 56px;
  height: 56px;
  border-radius: 12px;
  background: var(--surface-elevated);
  border: 1px solid var(--line);
  display: grid;
  place-items: center;
}
.ws__wotd-mini {
  display: flex;
  gap: 3px;
}
.ws__wotd-mini span {
  width: 15px;
  height: 18px;
  border-radius: 3px;
  background: var(--accent);
  color: var(--accent-ink);
  font: 700 11px/18px var(--font-mono);
  text-align: center;
}
.ws__game-tag {
  font: 500 13px/1 var(--font-ui);
  color: var(--cobalt);
}
.ws__game-rule {
  padding: 10px 12px;
  border-radius: 10px;
  background: var(--surface-elevated);
  border: 1px solid var(--line);
  font: 400 14.5px/1.48 var(--font-ui);
  color: var(--ink-soft);
}
.ws__game-rule span {
  font-weight: 600;
  color: var(--ink);
}
.ws__game-btn {
  margin-top: 4px;
}

/* ── 3. Workflow Bento ──────────────────────────────────────────────────── */
.cw__bento {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 24px;
}
.cw__card {
  border: 1px solid var(--line-strong);
  border-radius: 16px;
  background: var(--surface-elevated);
  padding: 24px;
  display: grid;
  gap: 12px;
  align-content: start;
  transition: transform 200ms var(--ts-ease), border-color 180ms var(--ts-ease), box-shadow 200ms var(--ts-ease);
}
@media (hover: hover) and (pointer: fine) {
  .cw__card:hover {
    transform: translateY(-2px);
    border-color: var(--ink);
    box-shadow: var(--shadow-card);
  }
}
.cw__card-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}
.cw__h3 {
  margin: 0;
  font: 600 21px/1.2 var(--font-display);
  font-variation-settings: "opsz" 32, "SOFT" 20, "WONK" 0;
  color: var(--ink);
}
.cw__p {
  margin: 0;
  font: 400 16px/1.55 var(--font-ui);
  color: var(--ink-soft);
}
.cw__diagram {
  margin-top: 8px;
  border-radius: 12px;
  background: var(--surface);
  border: 1px solid var(--line);
  padding: 14px 10px;
}
.cw__dg-svg {
  width: 100%;
  height: auto;
  display: block;
}
.cw__dg-track {
  stroke: var(--line-strong);
  stroke-width: 2;
  stroke-dasharray: 4 4;
}
.cw__dg-pulse {
  fill: var(--cobalt);
}
.cw__dg-node {
  fill: var(--surface-elevated);
  stroke: var(--line-strong);
  stroke-width: 1.5;
}
.cw__dg-node--core {
  fill: var(--ink);
  stroke: var(--ink);
}
.cw__dg-t {
  fill: var(--ink);
  font: 600 12px/1 var(--font-ui);
}
.cw__dg-t--inv { fill: var(--paper); }

.cw__specs {
  margin: 8px 0 0;
  display: grid;
}
.cw__spec-row {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
  gap: 12px;
  padding: 12px 0;
  border-bottom: 1px solid var(--line);
  font: 400 15px/1.4 var(--font-ui);
}
.cw__spec-row:last-child { border-bottom: 0; padding-bottom: 0; }
.cw__spec-row dt { color: var(--ink-soft); }
.cw__spec-row dd { margin: 0; font-weight: 600; color: var(--ink); text-align: right; }

/* ── 4. Open FAQ ────────────────────────────────────────────────────────── */
.cw__faq-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 24px 36px;
}
.cw__faq-item {
  padding-top: 18px;
  border-top: 1px solid var(--line-strong);
  display: grid;
  gap: 8px;
  align-content: start;
}
.cw__faq-q {
  margin: 0;
  font: 600 18px/1.35 var(--font-ui);
  color: var(--ink);
}
.cw__faq-a {
  margin: 0;
  font: 400 16px/1.6 var(--font-ui);
  color: var(--ink-soft);
}

@keyframes ts-enter {
  from {
    opacity: 0;
    transform: translateY(12px);
  }
  to {
    opacity: 1;
    transform: none;
  }
}

@media (max-width: 1020px) {
  .cw__hero-grid { grid-template-columns: 1fr; }
  .cw__bento { grid-template-columns: 1fr; }
  .ws__split { grid-template-columns: 1fr; }
}
@media (max-width: 760px) {
  .cw__hero { min-height: auto; padding: 18px 0 28px; }
  .cw__hero-copy { gap: 12px; }
  .cw__stage-body { grid-template-columns: 1fr; justify-items: center; padding: 14px; gap: 12px; }
  .cw__mini-card { padding: 14px; gap: 6px; }
  .cw__launcher { width: 100%; }
  .ws__notes, .ws__games, .cw__faq-grid { grid-template-columns: 1fr; }
  .cw__hero-actions { width: 100%; gap: 8px; }
  .cw__hero-actions .cw__btn { width: 100%; height: 44px; }
}
@media (prefers-reduced-motion: reduce) {
  .cw__hero-fact, .cw__h1, .cw__lead, .cw__hero-actions, .cw__stage, .ws__pane, .cw__stage-dot::after { animation: none; }
  .ws__pill, .mini-swap-enter-active, .mini-swap-leave-active { transition: none; }
}
html[data-reduce-motion="on"] .cw__hero-fact,
html[data-reduce-motion="on"] .cw__h1,
html[data-reduce-motion="on"] .cw__lead,
html[data-reduce-motion="on"] .cw__hero-actions,
html[data-reduce-motion="on"] .cw__stage,
html[data-reduce-motion="on"] .ws__pane,
html[data-reduce-motion="on"] .cw__stage-dot::after {
  animation: none;
}
html[data-reduce-motion="on"] .ws__pill,
html[data-reduce-motion="on"] .mini-swap-enter-active,
html[data-reduce-motion="on"] .mini-swap-leave-active {
  transition: none;
}
</style>
