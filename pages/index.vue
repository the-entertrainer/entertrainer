<script setup lang="ts">
import { ELEVATE_VIDEOS } from '~/content/elevate-videos'
import { LLM_SKILLS } from '~/content/skills'
import { useContentStore } from '~/stores/content'

useSeoMeta({
  title: 'Entertrainer',
  description: 'Learning people actually remember — by Naveen Jose.',
  ogTitle: 'Entertrainer',
  ogDescription: 'Learning people actually remember — by Naveen Jose.',
  ogUrl: 'https://www.entertrainer.in/'
})

const store = useContentStore()
const linkedin = computed(() => store.socialLinks.find((s) => s.platform === 'linkedin')?.url ?? 'https://linkedin.com/in/entertrainer')
const flagshipVideo = ELEVATE_VIDEOS[0]
const flagshipSkill = LLM_SKILLS[0]
const { openGame: openWotd } = useDailyWord()

type MenuKey = 'elevate' | 'empower' | 'engage'
const openKey = ref<MenuKey | null>(null)

function toggle(key: MenuKey) {
  openKey.value = openKey.value === key ? null : key
}

// Subtle pointer parallax on the hero sun (desktop fine pointer only)
const px = ref(0)
const py = ref(0)
function onPointerMove(e: PointerEvent) {
  if (e.pointerType !== 'mouse') return
  px.value = (e.clientX / window.innerWidth - 0.5) * 32
  py.value = (e.clientY / window.innerHeight - 0.5) * 24
}

const root = ref<HTMLElement | null>(null)
const { run } = useMotion(root)
const preloaderActive = useState<boolean>('dp-preloader', () => false)
let played = false

function play() {
  if (played || preloaderActive.value) return
  played = true
  void run((m) => {
    const { gsap, k, d } = m
    if (!m.late) {
      const tl = gsap.timeline({ defaults: { ease: 'ink' } })
      tl.from('.hx__sun', { yPercent: 45 * d, scale: 0.7, duration: 1.3 * k, ease: 'sun', clearProps: 'transform' }, 0)
      tl.from('.hx__quote', { autoAlpha: 0, y: 20 * d, duration: 0.9 * k, clearProps: 'all' }, 0.14)
      tl.from('.hx__lede', { autoAlpha: 0, y: 12 * d, duration: 0.7 * k, clearProps: 'all' }, 0.32)
      tl.from('.mn__row', { autoAlpha: 0, y: 18 * d, stagger: 0.08 * k, duration: 0.7 * k, clearProps: 'all' }, 0.42)
    }
  })
}

watch(preloaderActive, (on) => { if (!on) nextTick(play) })
onMounted(() => nextTick(play))
</script>

<template>
  <div ref="root" class="home" @pointermove="onPointerMove">
    <!-- 1 · Clean Animated Hero -->
    <section class="hx" aria-labelledby="hx-title">
      <div class="hx__sun-track" :style="{ '--px': `${px}px`, '--py': `${py}px` }">
        <svg class="hx__orbit" viewBox="0 0 200 200" aria-hidden="true">
          <circle cx="100" cy="100" r="88" />
          <circle cx="100" cy="100" r="98" />
        </svg>
        <BrandSun class="hx__sun" />
      </div>
      <h1 id="hx-title" class="sr-only">Entertrainer</h1>
      <BrandSunQuote class="hx__quote" />
      <p class="hx__lede">Learning people actually remember.</p>
    </section>

    <!-- 2 · Simple Expandable Menu (click any section to expand its items) -->
    <section class="mn" aria-label="Menu">
      <!-- 01 · Elevate -->
      <div class="mn__row" :class="{ 'is-open': openKey === 'elevate' }">
        <button
          type="button"
          class="mn__trigger"
          :aria-expanded="openKey === 'elevate'"
          @click="toggle('elevate')"
        >
          <span class="mn__num br-meta">01</span>
          <span class="mn__name br-display">Elevate</span>
          <span class="mn__plus" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="22" height="22">
              <path d="M5 12h14" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
              <path v-if="openKey !== 'elevate'" d="M12 5v14" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
            </svg>
          </span>
        </button>

        <div class="mn__panel" :inert="openKey !== 'elevate'">
          <div class="mn__panel-in">
            <NuxtLink v-if="flagshipVideo" :to="`/elevate/${flagshipVideo.slug}`" class="mn__card">
              <span class="mn__thumb">
                <img :src="flagshipVideo.poster" :alt="flagshipVideo.title" loading="lazy" decoding="async">
                <span class="mn__play" aria-hidden="true">
                  <svg viewBox="0 0 24 24" width="16" height="16"><polygon points="7,4 20,12 7,20" fill="currentColor" /></svg>
                </span>
              </span>
              <span class="mn__card-copy">
                <span class="mn__card-t">{{ flagshipVideo.title }}</span>
                <span class="br-meta mn__card-m">{{ flagshipVideo.tracks.en.duration }} · EN / हिन्दी</span>
              </span>
            </NuxtLink>
          </div>
        </div>
      </div>

      <!-- 02 · Empower -->
      <div class="mn__row" :class="{ 'is-open': openKey === 'empower' }">
        <button
          type="button"
          class="mn__trigger"
          :aria-expanded="openKey === 'empower'"
          @click="toggle('empower')"
        >
          <span class="mn__num br-meta">02</span>
          <span class="mn__name br-display">Empower</span>
          <span class="mn__plus" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="22" height="22">
              <path d="M5 12h14" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
              <path v-if="openKey !== 'empower'" d="M12 5v14" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
            </svg>
          </span>
        </button>

        <div class="mn__panel" :inert="openKey !== 'empower'">
          <div class="mn__panel-in">
            <NuxtLink v-if="flagshipSkill" :to="`/empower/${flagshipSkill.slug}`" class="mn__item">
              <span class="mn__item-t">{{ flagshipSkill.name }}</span>
              <span class="br-meta mn__card-m">{{ flagshipSkill.category }}</span>
              <svg class="mn__arr" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">
                <path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
              </svg>
            </NuxtLink>
          </div>
        </div>
      </div>

      <!-- 03 · Engage -->
      <div class="mn__row" :class="{ 'is-open': openKey === 'engage' }">
        <button
          type="button"
          class="mn__trigger"
          :aria-expanded="openKey === 'engage'"
          @click="toggle('engage')"
        >
          <span class="mn__num br-meta">03</span>
          <span class="mn__name br-display">Engage</span>
          <span class="mn__plus" aria-hidden="true">
            <svg viewBox="0 0 24 24" width="22" height="22">
              <path d="M5 12h14" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
              <path v-if="openKey !== 'engage'" d="M12 5v14" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
            </svg>
          </span>
        </button>

        <div class="mn__panel" :inert="openKey !== 'engage'">
          <div class="mn__panel-in">
            <NuxtLink to="/engage/stack" class="mn__item">
              <span class="mn__item-t">Stack</span>
              <span class="br-meta mn__card-m">3D Arcade</span>
              <svg class="mn__arr" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">
                <path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
              </svg>
            </NuxtLink>
            <button type="button" class="mn__item mn__item--btn" @click="openWotd()">
              <span class="mn__item-t">Word of the Day</span>
              <span class="br-meta mn__card-m">Daily Puzzle</span>
              <svg class="mn__arr" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">
                <path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
              </svg>
            </button>
          </div>
        </div>
      </div>
    </section>

    <!-- 3 · Compact Bottom Intro + LinkedIn -->
    <section class="me" aria-label="Naveen Jose">
      <img class="me__photo" src="/about/naveen-portrait.jpg" alt="Naveen Jose" loading="lazy" decoding="async">
      <div class="me__copy">
        <p class="me__name">{{ store.name }}</p>
        <p class="me__role br-meta">Instructional Designer · {{ store.email }}</p>
        <p class="me__intro">Designing story-first learning experiences people actually remember.</p>
        <a :href="linkedin" target="_blank" rel="noopener noreferrer" class="me__btn">
          <span>LinkedIn</span>
          <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">
            <path d="M7 17L17 7M9 7h8v8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
        </a>
      </div>
    </section>
  </div>
</template>

<style scoped>
.home {
  overflow-x: clip;
  padding-bottom: 48px;
}

/* 1 · Hero */
.hx {
  position: relative;
  min-height: clamp(360px, 60svh, 580px);
  display: grid;
  align-content: center;
  justify-items: center;
  gap: 20px;
  padding: 40px var(--hub-gutter, 20px) 28px;
  overflow: hidden;
}
.hx__sun-track {
  position: absolute;
  left: 50%;
  top: 50%;
  width: min(56vw, 440px);
  translate: calc(-50% + var(--px, 0px)) calc(-50% + var(--py, 0px));
  transition: translate 0.45s cubic-bezier(0.19, 1, 0.22, 1);
  z-index: 0;
  pointer-events: none;
}
.hx__orbit {
  position: absolute;
  inset: -12%;
  width: 124%;
  height: 124%;
  fill: none;
  stroke: color-mix(in srgb, var(--ink) 12%, transparent);
  stroke-width: 0.6;
  stroke-dasharray: 4 6;
  animation: hx-spin 55s linear infinite;
}
@keyframes hx-spin { to { transform: rotate(360deg); } }
.hx__quote {
  position: relative;
  z-index: 1;
  width: min(580px, 88vw);
  margin: 0;
}
.hx__lede {
  position: relative;
  z-index: 1;
  margin: 0;
  font: 700 clamp(17px, 1.8vw, 22px)/1.25 var(--font-ui);
  letter-spacing: -0.025em;
  color: var(--ink);
  text-align: center;
}

/* 2 · Expandable Menu */
.mn {
  max-width: 860px;
  margin: 0 auto;
  padding: 8px var(--hub-gutter, 20px) 32px;
}
.mn__row {
  border-top: 1px solid var(--line);
}
.mn__row:last-child {
  border-bottom: 1px solid var(--line);
}
.mn__trigger {
  width: 100%;
  display: grid;
  grid-template-columns: 44px 1fr auto;
  align-items: center;
  gap: 12px;
  padding: 20px 4px;
  background: transparent;
  border: 0;
  color: var(--ink);
  text-align: left;
  cursor: pointer;
  transition: padding-left 0.28s cubic-bezier(0.22, 1, 0.36, 1), color 0.2s ease;
}
.mn__trigger:hover {
  padding-left: 10px;
}
.mn__num {
  color: var(--muted);
}
.mn__name {
  font-size: clamp(32px, 5vw, 56px);
  line-height: 1;
}
.mn__plus {
  width: 40px;
  height: 40px;
  border-radius: 50%;
  border: 1px solid var(--line);
  display: grid;
  place-items: center;
  transition: background-color 0.2s ease, border-color 0.2s ease, transform 0.28s cubic-bezier(0.22, 1, 0.36, 1);
}
.mn__row.is-open .mn__plus {
  background: #FFD43B;
  border-color: #161618;
  color: #161618;
  transform: rotate(180deg);
}

.mn__panel {
  display: grid;
  grid-template-rows: 0fr;
  transition: grid-template-rows 0.36s cubic-bezier(0.22, 1, 0.36, 1);
}
.mn__row.is-open .mn__panel {
  grid-template-rows: 1fr;
}
.mn__panel-in {
  overflow: hidden;
}

.mn__card {
  display: grid;
  grid-template-columns: 148px 1fr;
  gap: 16px;
  align-items: center;
  padding: 6px 8px 22px 56px;
  text-decoration: none;
  color: var(--ink);
}
.mn__thumb {
  position: relative;
  aspect-ratio: 16 / 9;
  border-radius: 8px;
  overflow: hidden;
  background: #161618;
  border: 1px solid var(--line);
}
.mn__thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  transition: transform 0.35s ease;
}
.mn__card:hover .mn__thumb img { transform: scale(1.05); }
.mn__play {
  position: absolute;
  left: 50%;
  top: 50%;
  translate: -50% -50%;
  width: 34px;
  height: 34px;
  border-radius: 50%;
  background: rgba(22, 22, 24, 0.84);
  border: 1.5px solid #FFD43B;
  color: #FFD43B;
  display: grid;
  place-items: center;
}
.mn__card-copy { display: grid; gap: 6px; }
.mn__card-t { font: 700 clamp(16px, 1.8vw, 20px)/1.25 var(--font-ui); letter-spacing: -0.02em; }
.mn__card-m { color: var(--muted); }

.mn__item {
  display: grid;
  grid-template-columns: auto 1fr auto;
  align-items: center;
  gap: 14px;
  padding: 6px 8px 22px 56px;
  text-decoration: none;
  color: var(--ink);
}
.mn__item--btn { width: 100%; background: transparent; border: 0; text-align: left; cursor: pointer; }
.mn__item-t { font: 700 clamp(18px, 2vw, 24px)/1.2 var(--font-ui); letter-spacing: -0.02em; }
.mn__arr { transition: transform 0.22s ease; }
.mn__item:hover .mn__arr { transform: translateX(4px); }

/* 3 · Compact Bottom Naveen Card */
.me {
  max-width: 860px;
  margin: 24px auto 0;
  padding: 28px var(--hub-gutter, 20px) 16px;
  display: grid;
  grid-template-columns: 88px 1fr;
  gap: 20px;
  align-items: center;
}
.me__photo {
  width: 88px;
  height: 88px;
  border-radius: 50%;
  object-fit: cover;
  border: 2px solid var(--ink);
}
.me__copy { display: grid; gap: 5px; justify-items: start; }
.me__name { margin: 0; font: 800 20px/1.15 var(--font-ui); letter-spacing: -0.03em; color: var(--ink); }
.me__role { margin: 0; color: var(--muted); }
.me__intro { margin: 4px 0 8px; font: 400 15px/1.45 var(--font-ui); color: var(--muted); max-width: 44ch; }
.me__btn {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 9px 16px;
  border-radius: 999px;
  background: var(--ink);
  color: var(--paper);
  font: 700 13px/1 var(--font-ui);
  text-decoration: none;
  transition: background-color 0.16s ease, color 0.16s ease, transform 0.16s ease;
}
.me__btn:hover {
  background: #FFD43B;
  color: #161618;
  transform: translateY(-1px);
}

@media (max-width: 640px) {
  .mn__card { grid-template-columns: 112px 1fr; padding-left: 8px; }
  .mn__item { padding-left: 8px; }
  .me { grid-template-columns: 72px 1fr; gap: 16px; }
  .me__photo { width: 72px; height: 72px; }
}
@media (prefers-reduced-motion: reduce) {
  .hx__orbit, .hx__sun-track, .mn__panel, .mn__plus { animation: none !important; transition: none !important; }
}
</style>
