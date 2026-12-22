<script setup lang="ts">
/**
 * The hero title: a timeless verse floating over the breathing sun. Every
 * 7.5 seconds it dissolves upward in slow golden heat haze while the next
 * random verse drifts gently into focus.
 */
import { VEDIC_QUOTES, type VedicQuote } from '~/utils/vedicQuotes'

const INTERVAL = 7500
const uid = useId().replace(/[^a-z0-9]/gi, '')
const filterId = `sqh-${uid}`
const root = ref<HTMLElement | null>(null)
const stage = ref<HTMLElement | null>(null)
const layerEls = ref<(HTMLElement | null)[]>([null, null])
const turb = ref<SVGElement | null>(null)
const disp = ref<SVGElement | null>(null)

const layers = reactive<{ q: VedicQuote | null }[]>([{ q: VEDIC_QUOTES[0]! }, { q: null }])
const cur = ref(0)
const paused = ref(false)
const shown = computed(() => layers[cur.value]!.q!)
const split = (t: string) => t.split(' ')

let bag: number[] = []
let last = 0
let timer: ReturnType<typeof setTimeout> | undefined
let lastStart = 0
let inView = false
let busy = false
let tl: gsap.core.Timeline | null = null
let io: IntersectionObserver | null = null

function nextIndex() {
  if (!bag.length) {
    bag = VEDIC_QUOTES.map((_, i) => i)
    for (let i = bag.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1))
      ;[bag[i], bag[j]] = [bag[j]!, bag[i]!]
    }
    if (bag[0] === last) bag.push(bag.shift()!)
  }
  last = bag.shift()!
  return last
}

function clearTimer() { if (timer) { clearTimeout(timer); timer = undefined } }
function schedule(ms = INTERVAL) {
  clearTimer()
  if (paused.value || document.hidden || !inView) return
  timer = setTimeout(tick, ms)
}
function tick() {
  lastStart = performance.now()
  schedule(INTERVAL)
  void swap()
}

const cheap = () => window.matchMedia('(max-width: 860px), (pointer: coarse)').matches

async function swap() {
  if (busy) return
  busy = true
  const from = cur.value
  const to = 1 - from
  layers[to]!.q = VEDIC_QUOTES[nextIndex()]!
  await nextTick()
  const kit = await getMotionKit()
  const A = layerEls.value[from]!, B = layerEls.value[to]!
  if (!kit || !A || !B || !stage.value) {
    cur.value = to
    busy = false
    return
  }
  const { gsap } = kit
  const parts = (el: HTMLElement) => Array.from(el.querySelectorAll<HTMLElement>('.sq__w, .sq__aux'))
  const outP = parts(A), inP = parts(B)
  const haze = !cheap() && !!turb.value && !!disp.value
  const blur = cheap() ? 9 : 14
  const rise = (cheap() ? 26 : 42) * kit.d
  const st = stage.value
  const p = { s: 0, f: 0 }
  st.classList.add('is-anim')
  gsap.set(inP, { opacity: 0, y: rise, scale: 0.97, filter: `blur(${blur}px)` })
  B.classList.add('is-on')
  cur.value = to
  tl = gsap.timeline({
    onComplete() {
      A.classList.remove('is-on')
      gsap.set([...outP, ...inP], { clearProps: 'opacity,transform,filter' })
      st.classList.remove('is-anim', 'is-haze')
      disp.value?.setAttribute('scale', '0')
      busy = false
    }
  })
  // Slow, dreamy hazy dissolve out, overlapping with gentle misty rise in.
  tl.to(outP, {
    y: -rise,
    scale: 1.02,
    opacity: 0,
    filter: `blur(${blur}px)`,
    duration: 1.55 * kit.k,
    ease: 'sine.inOut',
    stagger: 0.035 * kit.k
  }, 0)
  tl.to(inP, {
    y: 0,
    scale: 1,
    opacity: 1,
    filter: 'blur(0px)',
    duration: 2.05 * kit.k,
    ease: 'power2.out',
    stagger: 0.045 * kit.k
  }, 0.82 * kit.k)

  if (haze) {
    st.classList.add('is-haze')
    tl.to(p, {
      s: 58, f: 1, duration: 1.45 * kit.k, ease: 'sine.inOut',
      onUpdate() {
        disp.value?.setAttribute('scale', String(p.s))
        turb.value?.setAttribute('baseFrequency', `${0.009 + p.f * 0.009} ${0.04 + p.f * 0.05}`)
      }
    }, 0)
    tl.to(p, {
      s: 0, f: 0.25, duration: 2.1 * kit.k, ease: 'sine.out',
      onUpdate() {
        disp.value?.setAttribute('scale', String(p.s))
        turb.value?.setAttribute('baseFrequency', `${0.009 + p.f * 0.009} ${0.04 + p.f * 0.05}`)
      }
    }, 1.45 * kit.k)
  }
}

function toggle() {
  paused.value = !paused.value
  if (paused.value) clearTimer()
  else schedule(Math.max(800, INTERVAL - (performance.now() - lastStart)))
}

function onVis() { document.hidden ? clearTimer() : schedule(Math.max(800, INTERVAL - (performance.now() - lastStart))) }

onMounted(() => {
  lastStart = performance.now()
  void getMotionKit()
  // Pick a random starting quote right after mount (so SSR stays deterministic, yet every visit feels fresh)
  if (VEDIC_QUOTES.length > 1) {
    const firstRand = nextIndex()
    layers[0]!.q = VEDIC_QUOTES[firstRand]!
  }
  io = new IntersectionObserver(([e]) => {
    inView = !!e?.isIntersecting
    inView ? schedule(Math.max(800, INTERVAL - (performance.now() - lastStart))) : clearTimer()
  }, { threshold: 0.05 })
  if (root.value) io.observe(root.value)
  document.addEventListener('visibilitychange', onVis)
})
onBeforeUnmount(() => {
  clearTimer()
  io?.disconnect()
  tl?.kill()
  document.removeEventListener('visibilitychange', onVis)
})
</script>

<template>
  <figure ref="root" class="sq" aria-label="A verse from the Vedas">
    <svg class="sq__defs" width="0" height="0" aria-hidden="true" focusable="false">
      <filter :id="filterId" x="-12%" y="-60%" width="124%" height="220%" color-interpolation-filters="sRGB">
        <feTurbulence ref="turb" type="fractalNoise" baseFrequency="0.009 0.04" numOctaves="2" seed="7" result="n" />
        <feDisplacementMap ref="disp" in="SourceGraphic" in2="n" scale="0" xChannelSelector="R" yChannelSelector="G" />
      </filter>
    </svg>
    <div ref="stage" class="sq__stage" :style="{ '--sq-haze': `url(#${filterId})` }">
      <div class="sq__sizer" aria-hidden="true">
        <div class="sq__layer is-measure">
          <p class="sq__t">The face of truth is veiled by a golden disc. Unveil it, O Sun, that I may see.</p>
          <p class="sq__sa">hiraṇmayena pātreṇa satyasyāpihitaṃ mukham</p>
          <p class="sq__src br-meta">Isha Upanishad 15</p>
        </div>
      </div>
      <div
        v-for="(l, i) in layers"
        :key="i"
        :ref="(el) => { layerEls[i] = el as HTMLElement | null }"
        class="sq__layer"
        :class="{ 'is-on': cur === i }"
        aria-hidden="true"
      >
        <template v-if="l.q">
          <p class="sq__t"><span v-for="(w, n) in split(l.q.en)" :key="n" class="sq__w">{{ w }}</span></p>
          <p class="sq__sa sq__aux" lang="sa-Latn">{{ l.q.sa }}</p>
          <div class="sq__meta sq__aux">
            <span class="sq__rule" aria-hidden="true" />
            <p class="sq__src br-meta">{{ l.q.src }}</p>
            <span class="sq__rule" aria-hidden="true" />
          </div>
        </template>
      </div>
    </div>
    <blockquote class="sr-only">
      <p>{{ shown.en }}</p>
      <footer>{{ shown.src }}</footer>
    </blockquote>
    <button type="button" class="sq__pause" :aria-pressed="paused" :aria-label="paused ? 'Resume changing verses' : 'Pause changing verses'" data-cursor="" @click="toggle">
      <EdSignalIcon :name="paused ? 'play' : 'pause'" />
    </button>
  </figure>
</template>

<style scoped>
.sq {
  position: relative;
  margin: 0;
  min-width: 0;
  width: 100%;
  text-align: center;
  color: #FFFFFF;
  padding-bottom: 34px;
}
.sq__defs { position: absolute; width: 0; height: 0; overflow: hidden; }
.sq__stage { position: relative; display: grid; justify-items: stretch; align-items: center; }
.sq__sizer { grid-area: 1 / 1; display: grid; visibility: hidden; pointer-events: none; align-self: stretch; }
.sq__sizer .sq__layer { position: relative; grid-area: 1 / 1; opacity: 1; visibility: hidden; }
.sq__stage.is-haze { filter: var(--sq-haze); }
.sq__layer { grid-area: 1 / 1; opacity: 0; transition: opacity 1.4s ease, filter 1.4s ease; pointer-events: none; }
.sq__layer.is-on { opacity: 1; pointer-events: auto; }
.sq__stage.is-anim .sq__layer { transition: none; }
.sq__stage.is-anim .sq__w, .sq__stage.is-anim .sq__aux { will-change: transform, opacity, filter; }

.sq__t {
  margin: 0;
  font: 560 clamp(21px, 3.2vw + 10px, 56px)/1.12 'Fraunces', Georgia, serif;
  font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 1;
  letter-spacing: -0.028em;
  text-wrap: balance;
  color: #FFFFFF;
  text-shadow:
    0 1px 3px rgba(60, 18, 0, 0.9),
    0 2px 14px rgba(120, 40, 0, 0.85),
    0 0 34px rgba(160, 55, 0, 0.75);
}
.sq__w { display: inline-block; margin-right: 0.22em; }
.sq__w:last-child { margin-right: 0; }
.sq__sa { max-width: 34ch; margin-inline: auto;
  margin: 14px 0 0;
  font: italic 400 clamp(13px, 1.1vw, 15.5px)/1.45 var(--font-ui);
  letter-spacing: 0.01em;
  color: #FFFFFF;
  opacity: 0.92;
  text-shadow: 0 1px 3px rgba(60,18,0,.9), 0 1px 12px rgba(110,36,0,.85);
}
.sq__meta {
  margin-top: 10px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
}
.sq__rule {
  width: 22px;
  height: 1px;
  background: rgba(255,255,255,.65);
}
.sq__src {
  margin: 0;
  font-size: 11px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: #FFFFFF;
  opacity: 0.9;
  text-shadow: 0 1px 3px rgba(60,18,0,.9), 0 1px 12px rgba(110,36,0,.85);
}
.sq__pause {
  position: absolute;
  left: 50%;
  bottom: 0;
  width: 44px;
  height: 44px;
  border: 0;
  background: none;
  padding: 0;
  display: grid;
  place-items: center;
  cursor: pointer;
  color: #FFFFFF;
  opacity: 0.78; filter: drop-shadow(0 1px 4px rgba(60,18,0,.8));
  transition: opacity 0.25s ease;
  translate: -50% 0;
}
.sq__pause:hover, .sq__pause:focus-visible { opacity: 0.95; }
.sq__pause i { width: 9px; height: 11px; display: block; }
.sq__pause .is-pause { border-inline: 2.5px solid currentColor; }
.sq__pause .is-play { width: 0; height: 0; border-block: 5.5px solid transparent; border-left: 9px solid currentColor; }

@media (max-width: 760px) {
  .sq__sa { max-width: 34ch; margin-inline: auto; font-size: 12.5px; margin-top: 10px; }
  .sq__t { text-shadow: 0 1px 3px rgba(60,18,0,.95), 0 2px 16px rgba(110,36,0,.9), 0 0 38px rgba(150,50,0,.8); }
}
@media (prefers-reduced-motion: reduce) { .sq__layer { transition: opacity 0.8s ease; } }
</style>
