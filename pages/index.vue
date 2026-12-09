<script setup lang="ts">
import { ELEVATE_ORIGINALS_VIDEOS, MIND_GLITCH_VIDEOS, SKEETCH_EXPLAINS_VIDEOS } from '~/content/elevate-videos'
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
const { openGame: openWotd } = useDailyWord()

const elevateSeries = [
  {
    id: 'mind-glitch',
    title: 'Mind Glitch',
    meta: `${MIND_GLITCH_VIDEOS.length} Episodes · 3D Psychology Shorts`,
    poster: '/videos/elevate/mind-glitch-dunning-kruger-poster.jpg',
    to: '/elevate?series=mind-glitch'
  },
  {
    id: 'elevate-originals',
    title: 'Entertrainer Originals',
    meta: `${ELEVATE_ORIGINALS_VIDEOS.length} Episodes · EN / हिन्दी`,
    poster: ELEVATE_ORIGINALS_VIDEOS[0]?.poster ?? '/videos/elevate/google-willow-poster.jpg',
    to: '/elevate?series=elevate-originals'
  },
  {
    id: 'skeetch-explains',
    title: 'Skeetch Explains',
    meta: `${SKEETCH_EXPLAINS_VIDEOS.length} Episodes · Hand-Drawn Series`,
    poster: '/videos/elevate/skeetch-explains-intro-poster.jpg',
    to: '/elevate?series=skeetch-explains'
  }
]

type MenuKey = 'elevate' | 'empower' | 'engage'
const openKey = ref<MenuKey | null>(null)

function toggle(key: MenuKey) {
  openKey.value = openKey.value === key ? null : key
}

const px = ref(0)
const py = ref(0)
function onPointerMove(e: PointerEvent) {
  if (e.pointerType !== 'mouse') return
  px.value = (e.clientX / window.innerWidth - 0.5) * 26
  py.value = (e.clientY / window.innerHeight - 0.5) * 20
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
      tl.from('.hx__sun', { yPercent: 32 * d, scale: 0.78, duration: 1.4 * k, ease: 'sun', clearProps: 'transform' }, 0)
      tl.from('.hx__quote', { autoAlpha: 0, y: 18 * d, filter: 'blur(8px)', duration: 1.15 * k, clearProps: 'all' }, 0.16)
      tl.from('.mn__row', { autoAlpha: 0, y: 14 * d, stagger: 0.07 * k, duration: 0.65 * k, clearProps: 'all' }, 0.36)
    }
  })
}

watch(preloaderActive, (on) => { if (!on) nextTick(play) })
onMounted(() => nextTick(play))
</script>

<template>
  <div ref="root" class="home" @pointermove="onPointerMove">
    <!-- 1 · Luminous Sun & Slow-Haze Quote Hero -->
    <section class="hx" aria-labelledby="hx-title">
      <div class="hx__sun-track" :style="{ '--px': `${px}px`, '--py': `${py}px` }">
        <svg class="hx__orbit" viewBox="0 0 200 200" aria-hidden="true">
          <circle cx="100" cy="100" r="88" />
          <circle cx="100" cy="100" r="97" />
        </svg>
        <BrandSun class="hx__sun" />
      </div>
      <h1 id="hx-title" class="sr-only">Entertrainer</h1>
      <BrandSunQuote class="hx__quote" />
    </section>

    <!-- 2 · Compact Expandable Menu -->
    <section class="mn" aria-label="Menu">
      <!-- 01 · Elevate (Main Categories Only) -->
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
            <svg viewBox="0 0 24 24" width="20" height="20">
              <path d="M5 12h14" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
              <path v-if="openKey !== 'elevate'" d="M12 5v14" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
            </svg>
          </span>
        </button>

        <div class="mn__panel" :inert="openKey !== 'elevate'">
          <div class="mn__panel-in mn__cats">
            <NuxtLink v-for="cat in elevateSeries" :key="cat.id" :to="cat.to" class="mn__cat">
              <span class="mn__thumb">
                <img :src="cat.poster" :alt="cat.title" loading="lazy" decoding="async">
                <span class="mn__play" aria-hidden="true">
                  <svg viewBox="0 0 24 24" width="15" height="15"><polygon points="7,4 20,12 7,20" fill="currentColor" /></svg>
                </span>
              </span>
              <span class="mn__card-copy">
                <span class="mn__card-t">{{ cat.title }}</span>
                <span class="br-meta mn__card-m">{{ cat.meta }}</span>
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
            <svg viewBox="0 0 24 24" width="20" height="20">
              <path d="M5 12h14" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
              <path v-if="openKey !== 'empower'" d="M12 5v14" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
            </svg>
          </span>
        </button>

        <div class="mn__panel" :inert="openKey !== 'empower'">
          <div class="mn__panel-in">
            <NuxtLink to="/empower" class="mn__item">
              <span class="mn__item-t">LLM Skills Catalogue</span>
              <span class="br-meta mn__card-m">{{ LLM_SKILLS.length }} Skills</span>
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
            <svg viewBox="0 0 24 24" width="20" height="20">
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
          <svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true">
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
  padding-bottom: 32px;
}

/* 1 · Hero */
.hx {
  position: relative;
  min-height: clamp(300px, 48svh, 460px);
  display: grid;
  align-content: center;
  justify-items: center;
  padding: 28px var(--hub-gutter, 20px) 18px;
  overflow: hidden;
}
.hx__sun-track {
  position: absolute;
  left: 50%;
  top: 50%;
  width: min(54vw, 390px);
  translate: calc(-50% + var(--px, 0px)) calc(-50% + var(--py, 0px));
  transition: translate 0.65s cubic-bezier(0.19, 1, 0.22, 1);
  z-index: 0;
  pointer-events: none;
}
.hx__orbit {
  position: absolute;
  inset: -11%;
  width: 122%;
  height: 122%;
  fill: none;
  stroke: color-mix(in srgb, var(--ink) 10%, transparent);
  stroke-width: 0.55;
  stroke-dasharray: 3 7;
  animation: hx-spin 72s linear infinite;
}
@keyframes hx-spin { to { transform: rotate(360deg); } }
.hx__quote {
  position: relative;
  z-index: 1;
  width: min(600px, 88vw);
  margin: 0;
}

/* 2 · Compact Menu */
.mn {
  max-width: 740px;
  margin: 4px auto 0;
  padding: 0 var(--hub-gutter, 20px);
  display: grid;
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
  grid-template-columns: 36px 1fr auto;
  align-items: center;
  gap: 12px;
  padding: 15px 4px;
  background: none;
  border: 0;
  color: var(--ink);
  text-align: left;
  cursor: pointer;
}
.mn__num { color: var(--muted); }
.mn__name {
  font-size: clamp(24px, 3.6vw, 36px);
  line-height: 1;
  letter-spacing: -0.025em;
}
.mn__plus {
  width: 34px;
  height: 34px;
  border-radius: 999px;
  display: grid;
  place-items: center;
  border: 1px solid var(--line);
  color: var(--ink);
  transition: background-color 0.18s ease, color 0.18s ease, border-color 0.18s ease;
}
.mn__row.is-open .mn__plus,
.mn__trigger:hover .mn__plus {
  background: var(--ink);
  color: var(--paper);
  border-color: var(--ink);
}
.mn__panel {
  display: grid;
  grid-template-rows: 0fr;
  transition: grid-template-rows 0.3s cubic-bezier(0.22, 1, 0.36, 1);
}
.mn__row.is-open .mn__panel {
  grid-template-rows: 1fr;
}
.mn__panel-in {
  overflow: hidden;
  display: grid;
  gap: 10px;
}
.mn__row.is-open .mn__panel-in {
  padding: 2px 0 16px;
}
.mn__cats {
  grid-template-columns: repeat(2, minmax(0, 1fr));
}
.mn__cat {
  display: grid;
  gap: 8px;
  padding: 10px;
  border-radius: 14px;
  background: var(--paper-2);
  border: 1px solid var(--line);
  text-decoration: none;
  color: var(--ink);
  transition: border-color 0.16s ease, transform 0.16s ease;
}
.mn__cat:hover {
  border-color: var(--ink);
  transform: translateY(-2px);
}
.mn__thumb {
  position: relative;
  aspect-ratio: 16 / 9;
  border-radius: 10px;
  overflow: hidden;
  background: #161618;
  display: block;
}
.mn__thumb img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}
.mn__play {
  position: absolute;
  right: 8px;
  bottom: 8px;
  width: 30px;
  height: 30px;
  border-radius: 999px;
  background: rgba(18, 17, 16, 0.82);
  color: #ffd43b;
  display: grid;
  place-items: center;
}
.mn__card-copy { display: grid; gap: 2px; padding: 0 2px; }
.mn__card-t { font: 700 15px/1.2 var(--font-ui); }
.mn__card-m { color: var(--muted); }

.mn__item {
  display: grid;
  grid-template-columns: 1fr auto auto;
  align-items: center;
  gap: 12px;
  padding: 12px 14px;
  border-radius: 12px;
  background: var(--paper-2);
  border: 1px solid var(--line);
  color: var(--ink);
  text-decoration: none;
  cursor: pointer;
  transition: border-color 0.16s ease;
}
.mn__item--btn { width: 100%; text-align: left; }
.mn__item:hover { border-color: var(--ink); }
.mn__item-t { font: 700 15px/1.2 var(--font-ui); }
.mn__arr { opacity: 0.7; }

/* 3 · Compact Bottom Intro */
.me {
  max-width: 740px;
  margin: 28px auto 0;
  padding: 20px var(--hub-gutter, 20px) 0;
  display: grid;
  grid-template-columns: 68px 1fr;
  align-items: center;
  gap: 16px;
}
.me__photo {
  width: 68px;
  height: 68px;
  border-radius: 999px;
  object-fit: cover;
  border: 2px solid var(--line);
}
.me__copy { display: grid; gap: 4px; }
.me__name { margin: 0; font: 700 16px/1.2 var(--font-ui); }
.me__role { margin: 0; color: var(--muted); }
.me__intro { margin: 2px 0 4px; font: 400 13.5px/1.4 var(--font-ui); color: var(--muted); }
.me__btn {
  width: fit-content;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 7px 12px;
  border-radius: 999px;
  background: var(--ink);
  color: var(--paper);
  text-decoration: none;
  font: 700 12px/1 var(--font-ui);
}

@media (max-width: 600px) {
  .mn__cats { grid-template-columns: 1fr; }
  .me { grid-template-columns: 56px 1fr; gap: 12px; }
  .me__photo { width: 56px; height: 56px; }
}
</style>
