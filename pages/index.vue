<script setup lang="ts">
import { ELEVATE_VIDEOS } from '~/content/elevate-videos'
import { APPS, GAMES } from '~/content/family'

useSeoMeta({
  title: 'Entertrainer',
  description: 'Naveen Jose designs learning people actually remember. Short animated explainers, free apps for trainers, and small games about how we learn.',
  ogTitle: 'Entertrainer',
  ogDescription: 'If it does not hold attention, it cannot teach. Animated explainers, apps and games by Naveen Jose.',
  ogUrl: 'https://entertrainer.in/'
})

const featuredVideos = ELEVATE_VIDEOS.slice(0, 3)
const MANIFESTO = 'Entertrainer is not a typo. It’s a manifesto. If it doesn’t hold attention, it can’t transfer knowledge.'
const words = MANIFESTO.split(' ')

const root = ref<HTMLElement | null>(null)
const { run } = useMotion(root)
const preloaderActive = useState<boolean>('dp-preloader', () => false)
const handoff = useState<{ rings: { x: number; y: number; width: number; height: number } | null; word: { x: number; y: number; width: number; height: number } | null } | null>('dp-handoff', () => null)
let played = false

// Subtle pointer parallax on the hero sun (desktop fine pointer only)
const px = ref(0)
const py = ref(0)
function onPointerMove(e: PointerEvent) {
  if (e.pointerType !== 'mouse') return
  const nx = (e.clientX / window.innerWidth - 0.5) * 2
  const ny = (e.clientY / window.innerHeight - 0.5) * 2
  px.value = nx * 18
  py.value = ny * 14
}

function play() {
  if (played || preloaderActive.value) return
  played = true
  const h = handoff.value
  handoff.value = null
  void run((m) => {
    const { gsap, ScrollTrigger, k, d } = m
    const desk = window.matchMedia('(min-width: 1024px)').matches

    if (!m.late) {
      const tl = gsap.timeline({ defaults: { ease: 'ink' } })
      tl.from('.hx__quote', { autoAlpha: 0, y: 26 * d, duration: 1.05 * k, clearProps: 'all' }, 0.12)
      tl.from('.hx__meta > *, .hx__foot > *', { autoAlpha: 0, y: 14 * d, duration: 0.68 * k, stagger: 0.05 * k, clearProps: 'all' }, 0.36 * k)
      const sun = root.value?.querySelector('.hx__sun')
      if (h?.rings && sun) {
        const to = sun.getBoundingClientRect()
        gsap.from(sun, { x: h.rings.x + h.rings.width / 2 - (to.x + to.width / 2), y: h.rings.y + h.rings.height / 2 - (to.y + to.height / 2), scale: h.rings.width / to.width, duration: 1.25 * k, ease: 'ink', clearProps: 'transform' })
      } else {
        tl.from('.hx__sun', { yPercent: 55 * d, scale: 0.65, duration: 1.45 * k, ease: 'sun', clearProps: 'transform' }, 0)
      }
    }

    if (m.level !== 'full') return

    // 1. Hero scroll climb
    if (desk) {
      gsap.timeline({ scrollTrigger: { trigger: '.hx', start: 'top top', end: 'bottom top', scrub: 0.55 } })
        .to('.hx__sun-track', { yPercent: -26, scale: 1.26, ease: 'none' }, 0)
        .to('.hx__meta, .hx__foot', { autoAlpha: 0, y: -18, ease: 'none', duration: 0.35 }, 0)
    }

    // 2. Manifesto kinetic word illumination + sun bar
    gsap.fromTo('.mf__w', { opacity: 0.14, y: 10 * d }, {
      opacity: 1, y: 0, ease: 'none', stagger: 0.09,
      scrollTrigger: { trigger: '.mf__text', start: 'top 82%', end: 'bottom 46%', scrub: 0.35 }
    })
    gsap.from('.mf__bar', {
      scaleX: 0, transformOrigin: '0% 50%', ease: 'none',
      scrollTrigger: { trigger: '.mf__text', start: 'top 60%', end: 'bottom 44%', scrub: 0.4 }
    })
    gsap.from('.mf__sun', { scale: 0.32, scrollTrigger: { trigger: '.mf', start: 'top bottom', end: 'bottom top', scrub: true } })

    // 3. Three Es: crisp horizontal cinema track on desktop, spring stagger on mobile
    if (desk) {
      const track = root.value?.querySelector('.es__track') as HTMLElement | null
      if (track) {
        const dist = () => track.scrollWidth - window.innerWidth
        const horz = gsap.to(track, {
          x: () => -dist(), ease: 'none',
          scrollTrigger: { trigger: '.es', start: 'top top', end: () => `+=${dist()}`, pin: true, scrub: 0.75, invalidateOnRefresh: true, anticipatePin: 1 }
        })
        gsap.utils.toArray<HTMLElement>('.es__panel').forEach((p) => {
          gsap.from(p.querySelectorAll('.es__big > span'), { yPercent: 105, ease: 'ink', duration: 0.9 * k, scrollTrigger: { trigger: p, containerAnimation: horz, start: 'left 78%' } })
          gsap.from(p.querySelectorAll('.es__item'), { autoAlpha: 0, y: 32, scale: 0.97, ease: 'ink', duration: 0.8 * k, stagger: 0.08, clearProps: 'all', scrollTrigger: { trigger: p, containerAnimation: horz, start: 'left 58%' } })
        })
      }
    } else {
      ScrollTrigger.batch('.es__item', {
        start: 'top 90%', once: true,
        onEnter: (els) => { gsap.from(els, { autoAlpha: 0, y: 26, scale: 0.98, stagger: 0.08, duration: 0.72 * k, ease: 'ink', clearProps: 'all' }) }
      })
    }

    // 4. The Person: portrait wipe + zoom settle
    gsap.from('.me__photo', { clipPath: 'inset(100% 0 0 0)', ease: 'none', scrollTrigger: { trigger: '.me', start: 'top 85%', end: 'top 25%', scrub: true } })
    gsap.from('.me__photo-in', { scale: 1.24, ease: 'none', scrollTrigger: { trigger: '.me', start: 'top bottom', end: 'bottom top', scrub: true } })
    gsap.from('.me__name > span', { yPercent: 105, duration: 1 * k, ease: 'ink', scrollTrigger: { trigger: '.me__name', start: 'top 85%' } })
  })
}

watch(preloaderActive, (on) => { if (!on) nextTick(play) })
onMounted(() => nextTick(play))
</script>

<template>
  <div ref="root" class="home" @pointermove="onPointerMove">
    <!-- 1 · Hero: Vedic verse over kinetic rising sun -->
    <section class="hx br-stage" aria-labelledby="hx-title">
      <div class="hx__stick">
        <div class="hx__meta br-meta">
          <span>Naveen Jose</span>
          <span>Instructional designer</span>
          <span class="hx__meta-r">Videos · Apps · Games</span>
        </div>
        <div class="hx__sun-track" :style="{ '--px': `${px}px`, '--py': `${py}px` }">
          <svg class="hx__orbit" viewBox="0 0 200 200" aria-hidden="true"><circle cx="100" cy="100" r="88" /><circle cx="100" cy="100" r="98" /></svg><BrandSun class="hx__sun" />
        </div>
        <h1 id="hx-title" class="sr-only">Entertrainer</h1>
        <BrandSunQuote class="hx__quote" />
        <div class="hx__foot">
          <p class="hx__lede">Learning people actually remember.</p>
          <div class="hx__actions">
            <NuxtLink to="/elevate" class="fx-btn fx-btn--sun" data-cursor="Watch">Watch Elevate</NuxtLink>
            <span class="br-meta hx__scroll" aria-hidden="true">Scroll <i /></span>
          </div>
        </div>
      </div>
    </section>

    <!-- 2 · Manifesto: Kinetic word-by-word illumination -->
    <section class="mf" aria-label="Manifesto">
      <BrandSun class="mf__sun" :intensity="1.6" />
      <p class="mf__kicker br-meta">Entertrainer · Manifesto</p>
      <p class="mf__text br-display"><span v-for="(w, i) in words" :key="i" class="mf__w">{{ w }}</span></p>
      <span class="mf__bar" aria-hidden="true" />
      <p class="mf__sig br-meta">Naveen Jose</p>
    </section>

    <!-- 3 · The Three Es: Videos, Apps, Games -->
    <section class="es" aria-label="The three Es">
      <div class="es__track">
        <!-- 01 · Elevate (Video Hub) -->
        <article class="es__panel es__panel--elevate">
          <header class="es__head">
            <span class="br-meta">01 / 03 · Watch</span>
            <h2 class="es__big br-display br-mask"><span>Elevate</span></h2>
            <p class="es__deck">Short animated explainers on how we think.</p>
          </header>
          <ol class="es__list es__list--videos">
            <li v-for="v in featuredVideos" :key="v.slug" class="es__item">
              <NuxtLink :to="`/elevate/${v.slug}`" class="es__vid" data-cursor="Watch">
                <span class="es__vthumb">
                  <img :src="v.poster" :alt="v.title" loading="lazy" decoding="async">
                  <span class="es__vplay" aria-hidden="true">
                    <svg viewBox="0 0 24 24" width="16" height="16"><polygon points="7,4 20,12 7,20" fill="currentColor" /></svg>
                  </span>
                </span>
                <span class="es__essay-t">{{ v.title }}</span>
                <span class="br-meta">{{ v.tracks.en.duration }} · EN / हिन्दी</span>
              </NuxtLink>
            </li>
          </ol>
          <NuxtLink to="/elevate" class="es__all">Watch episode <svg class="es__arr" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /></svg></NuxtLink>
        </article>

        <!-- 02 · Empower (Apps) -->
        <article class="es__panel es__panel--empower">
          <header class="es__head">
            <span class="br-meta">02 / 03 · Make</span>
            <h2 class="es__big br-display br-mask"><span>Empower</span></h2>
            <p class="es__deck">Universal skills for Claude, ChatGPT, and Gemini.</p>
          </header>
          <ul class="es__list">
            <li v-for="a in APPS" :key="a.id" class="es__item">
              <NuxtLink :to="a.href" class="es__member" data-cursor="Open">
                <BrandMark :id="a.id" :size="52" />
                <span class="es__member-name br-display">{{ a.name }}</span>
                <span class="es__member-line">{{ a.line }}</span>
              </NuxtLink>
            </li>
          </ul>
          <NuxtLink to="/empower" class="es__all">Explore skills <svg class="es__arr" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /></svg></NuxtLink>
        </article>

        <!-- 03 · Engage (Games) -->
        <article class="es__panel es__panel--engage">
          <header class="es__head">
            <span class="br-meta">03 / 03 · Play</span>
            <h2 class="es__big br-display br-mask"><span>Engage</span></h2>
            <p class="es__deck">A 3D stacking arcade built for timing and focus.</p>
          </header>
          <ul class="es__list">
            <li v-for="g in GAMES" :key="g.id" class="es__item">
              <NuxtLink :to="g.href" class="es__member" data-cursor="Play">
                <BrandMark :id="g.id" :size="52" tone="ink" />
                <span class="es__member-name br-display">{{ g.name }}</span>
                <span class="es__member-line">{{ g.line }}</span>
              </NuxtLink>
            </li>
          </ul>
          <NuxtLink to="/engage" class="es__all">Play Stack <svg class="es__arr" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /></svg></NuxtLink>
        </article>
      </div>
    </section>

    <!-- 4 · The person (concise, scannable) -->
    <section class="me" aria-labelledby="me-name">
      <div class="me__photo"><div class="me__photo-in"><img src="/about/naveen-portrait.jpg" alt="Naveen Jose" loading="lazy" decoding="async"></div></div>
      <div class="me__copy">
        <p class="br-meta">The person behind it</p>
        <h2 id="me-name" class="me__name br-display br-mask"><span>Hi, I’m Naveen.</span></h2>
        <p class="me__lede">Hospitality roots. Storytelling craft. Instructional design.</p>
        <p class="me__body">At Club Mahindra I turned service training into comic strips. Engagement jumped, and I have been building story-first learning ever since.</p>
        <NuxtLink to="/about" class="fx-btn" data-cursor="Read">The longer route</NuxtLink>
      </div>
    </section>
  </div>
</template>

<style scoped>
.home { overflow-x: clip; }

/* 1 · Hero */
.hx { position: relative; }
@media (min-width: 1024px) { .hx { height: 170vh; } .hx__stick { position: sticky; top: 0; } }
.hx__stick { height: 100svh; min-height: 560px; display: grid; grid-template-rows: auto 1fr auto; padding: 92px var(--hub-gutter) 28px; position: relative; overflow: hidden; }
.hx__meta { display: flex; gap: 24px; justify-content: space-between; position: relative; z-index: 2; border-top: 3px solid var(--ink); padding-top: 10px; }
.hx__meta-r { margin-left: auto; }
@media (max-width: 640px) { .hx__meta span:nth-child(2) { display: none; } }
.hx__orbit { position: absolute; inset: -12%; width: 124%; height: 124%; fill: none; stroke: color-mix(in srgb, var(--ink) 14%, transparent); stroke-width: 0.6; stroke-dasharray: 4 6; animation: hx-spin 55s linear infinite; pointer-events: none; }
@keyframes hx-spin { to { transform: rotate(360deg); } }
.hx__sun-track {
  position: absolute; left: 50%; top: 52%; width: min(64vw, 68vh);
  translate: calc(-50% + var(--px, 0px)) calc(-50% + var(--py, 0px));
  transition: translate 0.45s cubic-bezier(0.19, 1, 0.22, 1);
  z-index: 0; will-change: transform;
}
.hx__quote { position: relative; z-index: 1; align-self: center; justify-self: center; width: min(640px, 86vw); margin: 0; }
.hx__foot { position: relative; z-index: 2; display: flex; justify-content: space-between; align-items: flex-end; gap: 24px; }
.hx__lede { max-width: 28ch; margin: 0; font: 400 clamp(18px, 1.55vw, 23px)/1.3 var(--font-display); letter-spacing: -.015em; }
.hx__actions { display: flex; align-items: flex-end; gap: 22px; }
.hx__scroll { display: inline-flex; align-items: center; gap: 10px; flex-shrink: 0; }
.hx__scroll i { width: 1px; height: 42px; background: var(--ink); transform-origin: top; animation: hx-drip 2.2s var(--br-ease-io) infinite; }
@keyframes hx-drip { 0% { transform: scaleY(0); } 50% { transform: scaleY(1); transform-origin: top; } 51% { transform-origin: bottom; } 100% { transform: scaleY(0); transform-origin: bottom; } }
@media (max-width: 760px) {
  .hx__stick { height: auto; min-height: calc(100svh - 52px - 84px); padding-top: 20px; padding-bottom: 20px; gap: 18px; }
  .hx__orbit { position: absolute; inset: -12%; width: 124%; height: 124%; fill: none; stroke: color-mix(in srgb, var(--ink) 14%, transparent); stroke-width: 0.6; stroke-dasharray: 4 6; animation: hx-spin 55s linear infinite; pointer-events: none; }
@keyframes hx-spin { to { transform: rotate(360deg); } }
.hx__sun-track { width: min(92vw, 70vh); top: 46%; }
  .hx__quote { width: min(100%, 86vw); }
  .hx__foot { flex-direction: column; align-items: flex-start; gap: 14px; }
  .hx__scroll { display: none; }
}

/* 2 · Manifesto */
.mf { position: relative; background: var(--br-dusk); color: var(--br-paper); padding: clamp(56px, 10vw, 136px) var(--hub-gutter); overflow: hidden; isolation: isolate; }
.mf__sun { position: absolute; width: min(60vw, 820px); right: -14vw; bottom: -30%; z-index: -1; opacity: .95; }
.mf__kicker { color: var(--br-sun); margin: 0 0 28px; }
.mf__text { font-size: clamp(38px, 6.2vw, 112px); line-height: .98; letter-spacing: -.035em; max-width: 15em; margin: 0; }
.mf__w { display: inline-block; margin-right: .22em; }
.mf__bar { display: block; width: min(260px, 42vw); height: 3px; background: var(--br-sun); margin-top: 32px; }
.mf__sig { margin: 24px 0 0; opacity: .65; }

/* 3 · Three Es */
.es { position: relative; }
.es__track { display: grid; }
.es__panel { position: relative; padding: clamp(34px, 5vw, 76px) var(--hub-gutter); display: grid; gap: 28px; align-content: start; }
.es__panel--elevate { background: var(--br-paper); color: var(--br-ink); }
.es__panel--empower { background: var(--br-ink); color: var(--br-paper); }
.es__panel--engage { background: var(--br-sun); color: var(--br-ink); }
.es__big { font-size: var(--br-giant); margin: 10px 0 0; }
.es__deck { font: 400 clamp(20px, 2vw, 28px)/1.25 var(--font-display); max-width: 24ch; margin: 16px 0 0; }
.es__list { list-style: none; padding: 0; margin: 0; display: grid; gap: 0; }
.es__item { border-top: 1px solid color-mix(in srgb, currentColor 22%, transparent); }
.es__vid {
  display: grid; grid-template-columns: 120px 1fr auto; gap: 18px; align-items: center;
  padding: 14px 0; color: inherit; text-decoration: none;
  transition: transform 0.25s var(--br-ease);
}
.es__vid:hover { transform: translateX(6px); }
.es__vthumb {
  position: relative; width: 120px; aspect-ratio: 16 / 9; overflow: hidden;
  border-radius: 8px; background: var(--br-ink); border: 1px solid color-mix(in srgb, var(--br-ink) 20%, transparent);
}
.es__vthumb img { width: 100%; height: 100%; object-fit: cover; display: block; transition: transform .5s var(--br-ease); }
.es__vid:hover .es__vthumb img { transform: scale(1.06); }
.es__vplay {
  position: absolute; left: 50%; top: 50%; translate: -50% -50%;
  width: 30px; height: 30px; border-radius: 50%;
  background: rgba(18, 17, 15, 0.78); border: 1.5px solid #FFD43B; color: #FFD43B;
  display: grid; place-items: center;
}
.es__essay-t { font: 400 clamp(19px, 1.8vw, 26px)/1.12 var(--font-display); letter-spacing: -.015em; }
.es__member { display: grid; grid-template-columns: 52px auto 1fr; gap: 18px; align-items: center; padding: 16px 0; color: inherit; text-decoration: none; }
.es__member-name { font-size: clamp(36px, 4vw, 64px); transition: transform .4s var(--br-ease); }
.es__member:hover .es__member-name { transform: translateX(8px); }
.es__member-line { opacity: .78; max-width: 28ch; justify-self: end; text-align: right; font-size: 15px; }
.es__all {
  justify-self: start; display: inline-flex; align-items: center; gap: 8px;
  color: inherit; font: 600 15px/1 var(--font-ui); text-decoration: none;
  border-bottom: 2px solid currentColor; padding-bottom: 5px;
}
.es__arr { display: block; transition: transform .35s var(--br-ease); }
.es__all:hover .es__arr { transform: translateX(5px); }
@media (max-width: 640px) {
  .es__member { grid-template-columns: 48px 1fr; gap: 6px 14px; }
  .es__member-line { grid-column: 2; justify-self: start; text-align: left; }
  .es__vid { grid-template-columns: 96px 1fr; }
  .es__vid .br-meta { display: none; }
  .es__vthumb { width: 96px; }
}
@media (min-width: 1024px) {
  .es { height: 100vh; overflow: hidden; }
  .es__track { display: flex; height: 100%; width: max-content; }
  .es__panel { width: 84vw; height: 100%; grid-template-columns: 1fr 1fr; align-content: center; column-gap: 6vw; padding-top: 104px; }
  .es__panel--engage { width: 100vw; }
  .es__head { grid-row: 1 / 3; align-self: center; }
  .es__list { align-self: end; }
  .es__all { grid-column: 2; }
}

/* 4 · Person */
.me { display: grid; grid-template-columns: minmax(0, 5fr) minmax(0, 6fr); gap: clamp(28px, 6vw, 96px); align-items: center; padding: clamp(44px, 7vw, 96px) var(--hub-gutter); }
.me__photo { aspect-ratio: 4 / 5; overflow: hidden; border-radius: 6px; background: var(--paper-3); }
.me__photo-in, .me__photo img { width: 100%; height: 100%; }
.me__photo img { object-fit: cover; display: block; filter: grayscale(.2) contrast(1.05); }
.me__name { font-size: var(--br-big); margin: 14px 0 20px; }
.me__lede { font: 400 clamp(22px, 2vw, 30px)/1.25 var(--font-display); margin: 0 0 16px; max-width: 24ch; }
.me__body { max-width: 46ch; margin: 0 0 28px; font-size: 17px; line-height: 1.55; color: var(--gray-500); }
@media (max-width: 760px) { .me { grid-template-columns: 1fr; } .me__photo { max-width: 400px; } }

@media (prefers-reduced-motion: reduce) { .hx__scroll i { animation: none; } .hx__orbit { position: absolute; inset: -12%; width: 124%; height: 124%; fill: none; stroke: color-mix(in srgb, var(--ink) 14%, transparent); stroke-width: 0.6; stroke-dasharray: 4 6; animation: hx-spin 55s linear infinite; pointer-events: none; }
@keyframes hx-spin { to { transform: rotate(360deg); } }
.hx__sun-track { transition: none; } }
html[data-reduce-motion="on"] .hx__scroll i { animation: none; }
</style>
