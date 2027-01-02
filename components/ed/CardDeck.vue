<script setup lang="ts">
/**
 * The whole site is this deck. Cards recede up the page; the front one drops
 * toward you to show the next, round and round. The card of a series opens onto
 * its films, film cards grow into their page, and the others turn over. Scroll, drag, arrow keys, or tap a card behind.
 *
 * The deck stays mounted under every page, so a film always folds back into the
 * card it came from.
 */
import { SNAKE_MARK_PATH } from '~/utils/brandMark'
import { FILTERS, cardsFor, handOf, measure, type Card, type Group } from '~/utils/deck'
import { FILMS } from '~/content/films'
import { haptic } from '~/utils/haptic'
import { playPress } from '~/utils/pressSound'
import { useContentStore } from '~/stores/content'
import { load } from '~/utils/astro/saved'

const Link = resolveComponent('NuxtLink')
const props = defineProps<{ slug?: string; waiting?: boolean; markless?: boolean }>()

const store = useContentStore()
const linkedin = computed(() => store.socialLinks.find((s) => s.platform === 'linkedin')?.url ?? 'https://linkedin.com/in/entertrainer')
const playNow = useState<boolean>('et-play-now', () => false)

const groupOf = (slug?: string) => { const v = FILMS.find((x) => x.slug === slug); return v && handOf(v) }
const filter = ref<'all' | Group>(groupOf(props.slug) ?? 'all')
const hand = computed(() => cardsFor(filter.value))
/** Where an opened series folds back to. */
let cameFrom: 'all' | Group = 'all'
/** The menu keeps the kind lit while one of its series is open. */
const lit = computed(() => (filter.value === 'pigeons' ? 'originals' : filter.value))
const startAt = Math.max(0, hand.value.findIndex((c) => c.id === props.slug))
const front = ref(startAt)
const current = computed(() => hand.value[front.value % hand.value.length]!)
const turned = ref<string | null>(null)
/** Once your birth details are saved, the AstroClock card turns over to your day. */
const hasChart = ref(false)
const dragging = ref(false)
const swapping = ref(false)
/** A series card turning into its films, or back: first half, then second. */
const flip = ref<'' | 'out' | 'in'>('')
const away = computed(() => !!props.slug)
const reduced = ref(false)
/** The first deal: the words below wait for the cards. */
const arriving = ref(!!props.waiting)
const paused = ref(false)

const stage = ref<HTMLElement | null>(null)
const els = new Map<string, HTMLElement>()
const keep = (id: string) => (el: unknown) => { if (el) els.set(id, el as HTMLElement); else els.delete(id) }
/** A card that is leaving is already waiting at the back: this is it there. */
const twins = new Map<string, HTMLElement>()
const keepTwin = (id: string) => (el: unknown) => { if (el) twins.set(id, el as HTMLElement); else twins.delete(id) }

const mod = (a: number, n: number) => ((a % n) + n) % n
let pos = startAt
let vel = 0
let goal = startAt
let size = { w: 0, h: 0, x: 0, y: 0 }
let vh = 0
/** 0 out of sight below, 1 dealt. The deck comes up as one pack, then fans out. */
let dealt = 0
/** How far a hand has fanned out from its front card. */
let fan = 1
let lookX = 0
let lookY = 0
let wantX = 0
let wantY = 0
let raf = 0
let before = 0

const ease = (t: number) => 1 - (1 - Math.min(1, Math.max(0, t))) ** 4

/** Lands a touch past its place and settles back. */
const settle = (t: number) => { const u = Math.min(1, Math.max(0, t)) - 1; return 1 + 1.9 * u ** 3 + 0.9 * u ** 2 }

/** Where a card stands at depth `d`: 0 front, 1.. behind, below 0 leaving. */
function place(d: number) {
  if (d >= 0) {
    const s = 1 - 0.095 * Math.min(d, 6)
    const top = -size.h * (0.47 * d - 0.047 * d * d)
    return { y: top - (size.h * (1 - s)) / 2, s, tilt: 0, a: 1 - Math.min(1, Math.max(0, (d - 5) / 0.6)) }
  }
  // It falls forward, past the bottom of the window.
  const f = -d
  const fall = vh - size.y + size.h * 0.35
  return { y: fall * (0.55 * f + 0.45 * f * f), s: 1 + 0.36 * f, tilt: -26 * f, a: 1 }
}

function draw(now = performance.now()) {
  raf = 0
  const dt = Math.min(0.04, (now - before) / 1000 || 0.016)
  before = now
  const n = hand.value.length
  if (reduced.value) { pos = goal; vel = 0; dealt = props.waiting ? 0 : 1 } else {
    for (let i = 0; i < 4; i++) {
      const h = dt / 4
      // Under your hand the card stays with it. Let go, and it lands with a trace of weight.
      vel += (dragging.value ? 1400 * (goal - pos) - 72 * vel : 150 * (goal - pos) - 21 * vel) * h
      pos += vel * h
    }
    fan = Math.min(1, fan + dt / 0.75)
    if (!props.waiting) dealt = Math.min(1, dealt + dt / 1.5)
  }
  lookX += (wantX - lookX) * Math.min(1, dt * 7)
  lookY += (wantY - lookY) * Math.min(1, dt * 7)
  const f = mod(Math.round(pos), n)
  if (f !== front.value) { front.value = f; haptic(4) }
  const rise = ease((dealt - 0.1) / 0.6)
  const open = settle((dealt - 0.36) / 0.64) * ease(fan)
  hand.value.forEach((c, i) => {
    const el = els.get(c.id)
    if (!el) return
    let d = mod(i - pos + 1, n) - 1
    if (d < -0.9995) d = n - 1
    // The last card slides forward off the one that is leaving, which is waiting
    // there already. By the time it has gone from the front, it is in its place,
    // so the stack never changes height and nothing pops in or out.
    const twin = twins.get(c.id)
    if (twin) {
      const on = d < 0 && n > 1 && n < 7
      twin.style.visibility = on ? 'visible' : 'hidden'
      if (on) {
        const b = place((n - 1) * ease(fan))
        const lean = Math.max(-5, Math.min(5, vel * 0.55))
        twin.style.transform = `translate3d(0, ${b.y.toFixed(2)}px, 0) scale(${b.s.toFixed(4)}) rotateX(${(-lean).toFixed(2)}deg)`
        twin.style.opacity = b.a.toFixed(3)
        twin.style.zIndex = String(199 - Math.round((n - 1) * 10))
      }
    }
    const p = place(d > 0 ? d * open : d)
    const y = p.y + (1 - rise) * (vh - size.y + size.h)
    const show = d < 5.7
    el.style.visibility = show ? 'visible' : 'hidden'
    if (!show) return
    const near = Math.max(0, 1 - Math.abs(d) * 1.6)
    // Fast scrolling leans the whole stack a little.
    const lean = Math.max(-5, Math.min(5, vel * 0.55)) * (d >= 0 ? 1 : 0.4)
    el.style.transform = `translate3d(0, ${y.toFixed(2)}px, 0) scale(${p.s.toFixed(4)}) rotateX(${(p.tilt - lean - lookY * 5 * near).toFixed(2)}deg) rotateY(${(lookX * 6 * near).toFixed(2)}deg)`
    el.style.opacity = p.a.toFixed(3)
    el.style.zIndex = String(200 - Math.round(d * 10))
    el.style.setProperty('--gx', `${(50 + lookX * 46).toFixed(1)}%`)
    el.style.setProperty('--gy', `${(50 - lookY * 46).toFixed(1)}%`)
    el.style.setProperty('--near', near.toFixed(3))
    // Packed together, only the front card casts a shadow.
    el.style.setProperty('--lift', d > 0.5 ? Math.min(1, Math.max(0, open)).toFixed(2) : '1')
  })
  const busy = Math.abs(goal - pos) > 0.0004 || Math.abs(vel) > 0.002 || dealt < 1 || fan < 1 || Math.abs(wantX - lookX) + Math.abs(wantY - lookY) > 0.002
  if (busy) wake()
}
/** Frames only run while something is moving. */
function wake() {
  if (raf || typeof window === 'undefined') return
  raf = requestAnimationFrame(draw)
}
watch(() => props.waiting, () => { before = performance.now(); wake(); setTimeout(() => { arriving.value = false }, 1600) })

function move(by: number) {
  turned.value = null
  if (hand.value.length < 2) return
  goal = Math.round(goal) + by
  wake()
}
function open(card: Card, e?: Event) {
  if (dragged) { e?.preventDefault(); return }
  const i = hand.value.indexOf(card)
  const d = hand.value.length < 2 ? 0 : Math.round(mod(i - goal + 1, hand.value.length) - 1)
  if (d !== 0) { e?.preventDefault(); playPress('page'); move(d); return }
  if (card.film) { playNow.value = true; playPress('page'); return }
  if (card.page) {
    // Turning the card is a tap; a new tab or window still follows the link.
    const me = e as MouseEvent | undefined
    if (!hasChart.value || me?.metaKey || me?.ctrlKey || me?.shiftKey) { playPress('page'); return }
    e?.preventDefault()
    playPress('toggle')
    const turning = turned.value !== card.id
    turned.value = turning ? card.id : null
    if (turning) setTimeout(() => els.get(card.id)?.querySelector<HTMLElement>('.card__back a')?.focus({ preventScroll: true }), 500)
    return
  }
  if (card.opens) { playPress('page'); turn(card.opens); return }
  playPress('toggle')
  turned.value = turned.value === card.id ? null : card.id
}
function home() {
  if (filter.value === 'pigeons' && cameFrom === 'originals') pick('originals')
  else if (filter.value !== 'all') pick('all')
  else move(Math.round(mod(-goal + hand.value.length / 2, hand.value.length) - hand.value.length / 2))
}
let swap: ReturnType<typeof setTimeout> | undefined
/** Turn a series card into its films, which fan out behind it, or turn back. */
function turn(to: 'all' | Group) {
  if (flip.value) return
  const from = filter.value
  if (current.value.opens === to) cameFrom = from
  turned.value = null
  flip.value = 'out'
  clearTimeout(swap)
  const back = !!document.activeElement?.closest('.card')
  swap = setTimeout(async () => {
    filter.value = to
    pos = goal = Math.max(0, hand.value.findIndex((c) => c.opens === from))
    front.value = pos
    vel = 0
    dealt = 1
    fan = reduced.value ? 1 : 0
    flip.value = 'in'
    await nextTick()
    before = performance.now()
    draw()
    if (back) els.get(current.value.id)?.querySelector<HTMLElement>('.card__face')?.focus({ preventScroll: true })
    swap = setTimeout(() => { flip.value = '' }, reduced.value ? 0 : 420)
  }, reduced.value ? 0 : 210)
}
function pick(id: typeof filter.value) {
  if (id === filter.value || flip.value) return
  cameFrom = 'all'
  playPress('toggle')
  turned.value = null
  swapping.value = true
  clearTimeout(swap)
  swap = setTimeout(async () => {
    filter.value = id
    pos = goal = vel = 0
    front.value = 0
    dealt = 0.32
    await nextTick()
    before = performance.now()
    draw()
    swapping.value = false
  }, reduced.value ? 0 : 230)
}

/* Keyboard focus moves on with the deck instead of leaving with the old card. */
watch(current, async (card) => {
  if (!document.activeElement?.closest('.card')) return
  await nextTick()
  els.get(card.id)?.querySelector<HTMLElement>('.card__face')?.focus({ preventScroll: true })
})

/* A film opened from its own link: have its card ready at the front. */
watch(() => props.slug, (slug) => {
  hasChart.value = !!load()
  if (!slug) return
  turned.value = null
  let i = hand.value.findIndex((c) => c.id === slug)
  if (i < 0) { filter.value = groupOf(slug) ?? 'all'; i = hand.value.findIndex((c) => c.id === slug) }
  if (i >= 0 && mod(Math.round(goal), hand.value.length) !== i) { pos = goal = i; vel = 0; nextTick(() => draw()) }
})

/* ── Input ─────────────────────────────────────────────────── */
let hush: ReturnType<typeof setTimeout> | undefined
let down: { id: number; y: number; from: number; last: number; t: number; v: number } | null = null
let dragged = false
function onWheel(e: WheelEvent) {
  if (props.slug || props.waiting || e.ctrlKey) return
  e.preventDefault()
  if (hand.value.length < 2) return
  const by = (Math.abs(e.deltaY) > Math.abs(e.deltaX) ? e.deltaY : e.deltaX) * (e.deltaMode === 1 ? 30 : 1)
  turned.value = null
  goal += Math.max(-0.5, Math.min(0.5, by / 260))
  clearTimeout(hush)
  // Settle on the card you were heading for, even after one small notch.
  hush = setTimeout(() => { const to = goal - Math.round(pos); goal = Math.abs(to) > 0.12 && Math.abs(to) < 0.5 ? Math.round(pos) + Math.sign(to) : Math.round(goal); wake() }, 130)
  wake()
}
function onDown(e: PointerEvent) {
  if (props.slug || props.waiting || e.button) return
  dragged = false
  if (hand.value.length < 2) return
  down = { id: e.pointerId, y: e.clientY, from: goal, last: e.clientY, t: performance.now(), v: 0 }
}
function onMove(e: PointerEvent) {
  if (e.pointerType === 'mouse' && !reduced.value && !paused.value) {
    wantX = Math.max(-1, Math.min(1, (e.clientX - innerWidth / 2) / (size.w || 1)))
    wantY = Math.max(-1, Math.min(1, -(e.clientY - size.y - size.h / 2) / (size.h || 1)))
    wake()
  }
  if (!down || e.pointerId !== down.id) return
  const by = e.clientY - down.y
  if (!dragged && Math.abs(by) > 7) { dragged = true; dragging.value = true; turned.value = null }
  if (!dragged) return
  const now = performance.now()
  down.v = down.v * 0.6 + ((e.clientY - down.last) / Math.max(1, now - down.t)) * 0.4
  down.last = e.clientY
  down.t = now
  // The front card follows your hand down; push up and the last one returns.
  goal = down.from + by / ((vh - size.y + size.h * 0.35) * 0.72)
  wake()
}
function onUp(e: PointerEvent) {
  if (!down || e.pointerId !== down.id) return
  const flick = performance.now() - down.t < 90 ? down.v : 0
  if (dragged) {
    const off = goal - down.from
    // A flick or a clear pull is enough for the next card. Changing your mind puts it back.
    const pull = Math.abs(flick) > 0.35 ? flick : Math.abs(off) > 0.14 ? off : 0
    goal = Math.abs(off) < 0.5 ? down.from + (pull ? Math.sign(pull) : 0) : Math.round(goal + flick * 0.5)
    goal = Math.round(goal)
  }
  down = null
  dragging.value = false
  wake()
  setTimeout(() => { dragged = false })
}
function onKey(e: KeyboardEvent) {
  if (props.slug || props.waiting || e.altKey || e.ctrlKey || e.metaKey) return
  if (['ArrowDown', 'ArrowRight', 'PageDown'].includes(e.key)) { e.preventDefault(); move(1) }
  if (['ArrowUp', 'ArrowLeft', 'PageUp'].includes(e.key)) { e.preventDefault(); move(-1) }
  if (e.key === 'Home') home()
  if (e.key === 'Escape') { if (turned.value || filter.value === 'all') turned.value = null; else if (filter.value === 'pigeons' || filter.value === 'mind') turn(cameFrom); else pick('all') }
}
function fit() {
  if (!stage.value) return
  vh = innerHeight
  size = measure(innerWidth, vh)
  stage.value.style.setProperty('--w', `${size.w}px`)
  stage.value.style.setProperty('--h', `${size.h}px`)
  stage.value.style.setProperty('--y', `${size.y}px`)
  wake()
}
onMounted(() => {
  hasChart.value = !!load()
  const quiet = window.matchMedia('(prefers-reduced-motion: reduce)')
  const heed = () => { reduced.value = quiet.matches || document.documentElement.getAttribute('data-reduce-motion') === 'on' }
  heed()
  quiet.addEventListener('change', heed)
  if (props.slug) dealt = 1
  fit()
  const el = stage.value!
  const leave = () => { wantX = wantY = 0; wake() }
  window.addEventListener('resize', fit)
  el.addEventListener('wheel', onWheel, { passive: false })
  window.addEventListener('pointermove', onMove)
  window.addEventListener('pointerup', onUp)
  window.addEventListener('pointercancel', onUp)
  window.addEventListener('keydown', onKey)
  document.documentElement.addEventListener('mouseleave', leave)
  onBeforeUnmount(() => {
    cancelAnimationFrame(raf)
    clearTimeout(hush)
    clearTimeout(swap)
    quiet.removeEventListener('change', heed)
    window.removeEventListener('resize', fit)
    window.removeEventListener('pointermove', onMove)
    window.removeEventListener('pointerup', onUp)
    window.removeEventListener('pointercancel', onUp)
    window.removeEventListener('keydown', onKey)
    document.documentElement.removeEventListener('mouseleave', leave)
  })
})
</script>

<template>
  <div ref="stage" class="deck" :class="{ 'is-away': away, 'is-dragging': dragging, 'is-swapping': swapping, 'is-waiting': waiting, 'is-arriving': arriving, 'is-turning-out': flip === 'out', 'is-turning-in': flip === 'in' }" :inert="away || undefined" @pointerdown="onDown" @dragstart.prevent>
    <h1 v-if="!away" class="dp-sr">Entertrainer. I make ideas stick.</h1>
    <button type="button" class="deck__mark" :class="{ 'is-hidden': markless }" aria-label="Entertrainer, back to the first card" @click="home">
      <svg viewBox="0 0 240 240" aria-hidden="true"><path :d="SNAKE_MARK_PATH" fill="currentColor" fill-rule="evenodd" /></svg>
    </button>

    <div class="deck__stack">
      <article v-for="card in hand" :key="card.id" :ref="keep(card.id)" class="card" :class="{ 'is-front': card === current, 'is-turned': turned === card.id }" :aria-hidden="card !== current || undefined">
        <div class="card__body">
          <component
            :is="card.film || card.page ? Link : 'button'" class="card__face"
            v-bind="card.film || card.page ? { to: `/${card.id}` } : { type: 'button', 'aria-expanded': card.opens ? undefined : turned === card.id }"
            :tabindex="card === current && turned !== card.id ? 0 : -1" :aria-label="card.film ? `Watch ${card.title}, ${card.note}` : card.page ? `Open ${card.title}, ${card.note}` : card.opens ? `${card.title}, ${card.note}. Open the series` : `${card.title}. Turn the card over`"
            draggable="false" @click.capture="open(card, $event)"
          >
            <EdCardArt :id="card.id" :live="card === current && !away && !waiting && !paused" />
            <i class="card__shine" />
          </component>
          <div v-if="card.page && hasChart" class="card__back is-astroclock" :inert="turned !== card.id || undefined" @click="open(card)">
            <LazyEdAstroWidget v-if="turned === card.id" />
          </div>
          <div v-if="!card.film && !card.opens && !card.page" class="card__back" :class="`is-${card.id}`" :inert="turned !== card.id || undefined" @click="open(card)">
            <template v-if="card.id === 'poub'">
              <p class="card__big">The curtain is still down.</p>
              <p>A new animated series is being made. You'll find it in this deck when it's ready.</p>
            </template>
            <template v-else-if="card.id === 'mind'">
              <p class="card__big">{{ card.title }} is being remade.</p>
              <p>The short films about the tricks your mind plays on you are being made again from scratch.</p>
            </template>
            <template v-else>
              <p class="card__big">Got something people should remember?</p>
              <a :href="linkedin" target="_blank" rel="noopener noreferrer" @click.stop>Message me on LinkedIn <EdSignalIcon name="external" /></a>
            </template>
          </div>
        </div>
      </article>
      <div v-for="card in hand" :key="`twin-${card.id}`" :ref="keepTwin(card.id)" class="card is-twin" aria-hidden="true"><div class="card__body"><div class="card__face"><EdCardArt :id="card.id" /></div></div></div>
    </div>

    <div class="deck__foot">
      <p class="deck__title" aria-live="polite">
        <Transition name="cap" mode="out-in">
          <span :key="current.id"><b>{{ current.title }}</b> <span>{{ current.note }}</span></span>
        </Transition>
      </p>
      <nav v-if="FILTERS.length" class="deck__menu" aria-label="Choose cards">
        <button v-for="f in FILTERS" :key="f.id" type="button" :aria-pressed="lit === f.id" @click="pick(f.id)">
          {{ f.label }}<sup v-if="f.id !== 'all'">{{ cardsFor(f.id).length }}</sup>
        </button>
      </nav>
    </div>
    <button v-if="!reduced && !away" type="button" class="deck__pause" :aria-pressed="paused" :aria-label="paused ? 'Resume motion' : 'Pause motion'" @click="paused = !paused">
      <EdSignalIcon :name="paused ? 'play' : 'pause'" />
    </button>
  </div>
</template>

<style scoped>
.deck {
  --soft: cubic-bezier(0.22, 1, 0.36, 1);
  position: absolute;
  inset: 0;
  overflow: hidden;
  touch-action: none;
  user-select: none;
  -webkit-user-select: none;
}
.deck__mark {
  position: absolute; z-index: 3; top: max(18px, env(safe-area-inset-top, 0px)); left: 50%; width: 52px; height: 52px; margin-left: -26px; padding: 3px;
  border: 0; background: none; color: #17181b; cursor: pointer; transition: transform 900ms var(--soft), opacity 400ms ease;
}
.deck__mark svg { width: 100%; height: 100%; display: block; }
@media (hover: hover) { .deck__mark:hover { transform: rotate(-24deg) scale(1.08); } }

.deck__stack {
  position: absolute; left: 50%; top: var(--y, 50%); width: var(--w, 420px); height: var(--h, 262px); margin-left: calc(var(--w, 420px) / -2);
  perspective: 1500px; perspective-origin: 50% 40%;
  transition: opacity 260ms ease, filter 260ms ease, transform 700ms var(--soft);
}
.is-swapping .deck__stack { opacity: 0; filter: blur(9px); transform: translateY(18px); }
.card { position: absolute; inset: 0; visibility: hidden; will-change: transform; }
.is-twin { pointer-events: none; }
.card__body { position: absolute; inset: 0; transform-style: preserve-3d; transition: transform 950ms cubic-bezier(0.3, 1.25, 0.4, 1); }
.is-turned .card__body { transform: rotateY(180deg); }
/* A series card turns edge on, and its first film comes round in its place. */
.is-turning-out .is-front .card__body { transform: rotateY(90deg); transition: transform 210ms cubic-bezier(0.5, 0, 1, 0.6); }
.is-turning-out .card:not(.is-front) .card__body { opacity: 0; transition: opacity 210ms ease; }
.is-turning-in .is-front .card__body { animation: come-round 420ms cubic-bezier(0, 0.5, 0.2, 1) backwards; }
@keyframes come-round { from { transform: rotateY(-90deg); } }
.card__face, .card__back {
  position: absolute; inset: 0; display: block; width: 100%; padding: 0; border: 0; border-radius: 20px; overflow: hidden;
  backface-visibility: hidden; -webkit-backface-visibility: hidden; background: none; cursor: pointer;
  box-shadow: 0 -1px 0 #ffffff24 inset, 0 1px 2px rgb(23 24 27 / calc(0.15 * var(--lift, 1))), 0 18px 40px -18px rgb(23 24 27 / calc(0.35 * var(--lift, 1)));
}
.is-dragging .card__face { cursor: grabbing; }
/* Light slides over the front card as you move. */
.card__shine { position: absolute; inset: 0; opacity: calc(var(--near, 0) * 0.34); background: radial-gradient(60% 90% at var(--gx, 50%) var(--gy, 50%), #fff, transparent 70%); mix-blend-mode: soft-light; pointer-events: none; }
.card__back {
  transform: rotateY(180deg); display: flex; flex-direction: column; justify-content: center; align-items: flex-start; gap: 0.7em; padding: 7%;
  background: #f7f3e9; color: #17181b; font: 400 clamp(14px, calc(var(--w, 420px) * 0.034), 20px)/1.45 var(--font-ui);
}
.card__back.is-hello { background: #17181b; color: #f4eedf; }
.card__back.is-astroclock { background: #17181b; color: #f4eedf; padding: 5% 6%; }
.card__back p { margin: 0; max-width: 40ch; text-wrap: pretty; }
.card__back .card__big { font: 400 clamp(24px, calc(var(--w, 420px) * 0.079), 50px)/1.02 var(--font-display); font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.03em; max-width: 16ch; text-wrap: balance; }
.card__back a { display: inline-flex; align-items: center; gap: 0.5em; min-height: 44px; color: inherit; font-weight: 500; text-underline-offset: 5px; text-decoration-thickness: 1px; }
.card__back a :deep(.ps-icon) { width: 1em; height: 1em; }

.deck__foot { position: absolute; z-index: 4; inset: auto 0 max(18px, env(safe-area-inset-bottom, 0px)); display: grid; justify-items: center; gap: 12px; pointer-events: none; transition: transform 700ms var(--soft), opacity 400ms ease; }
.deck__title { margin: 0; min-height: 22px; padding: 0 20px; text-align: center; font: 400 15.5px/1.4 var(--font-ui); color: #55534d; }
.deck__title b { font-weight: 500; color: #17181b; }
.deck__title span span { margin-left: 6px; font-variant-numeric: tabular-nums; }
.cap-enter-active { transition: opacity 260ms ease, transform 420ms var(--soft); }
.cap-leave-active { transition: opacity 110ms ease; }
.cap-enter-from { opacity: 0; transform: translateY(7px); }
.cap-leave-to { opacity: 0; }
.deck__menu { pointer-events: auto; display: flex; padding: 4px; border-radius: 999px; background: #dcd7c9cc; backdrop-filter: blur(14px); -webkit-backdrop-filter: blur(14px); }
.deck__menu button { min-height: 44px; padding: 0 17px; border: 0; border-radius: 999px; background: transparent; color: #17181b; font: 500 15px/1 var(--font-ui); white-space: nowrap; cursor: pointer; transition: background-color 350ms ease; }
.deck__menu button[aria-pressed="true"] { background: #fdfbf5; }
.deck__menu sup { margin-left: 4px; font-size: 11.5px; line-height: 0; color: #55534d; font-variant-numeric: tabular-nums; }
@media (hover: hover) { .deck__menu button:not([aria-pressed="true"]):hover { background: #fdfbf580; } }

.deck__pause { position: absolute; z-index: 5; right: 14px; bottom: 14px; width: 44px; height: 44px; display: grid; place-items: center; border-radius: 50%; border: 0; background: #17181b; color: #f4eedf; }
.deck__pause:not(:focus-visible) { opacity: 0; pointer-events: none; }
.deck__pause :deep(.ps-icon) { width: 15px; height: 15px; }
.deck :is(button, a):focus-visible { outline: 2px solid #17181b; outline-offset: 4px; }
.card__back.is-hello a:focus-visible { outline-color: #f4eedf; }

/* A film is open: its card has become the page, and the rest step back. */
.is-away .card { transition: opacity 420ms ease; }
.is-away .deck__stack { transform: translateY(-3vh) scale(0.94); opacity: 0; transition: opacity 360ms ease, transform 800ms var(--soft); }
.is-away .deck__foot, .is-waiting .deck__foot { transform: translateY(40px); opacity: 0; }
.is-away .deck__mark { opacity: 0; }
/* The preloader's own mark lands here first. */
.deck__mark.is-hidden { visibility: hidden; }
.is-arriving:not(.is-waiting) .deck__foot { transition-delay: 620ms; }
@media (max-width: 420px) { .deck__menu button { padding: 0 13px; font-size: 14.5px; } }
@media (max-width: 355px) { .deck__menu button { padding: 0 8px; font-size: 13.5px; } }
@media (max-height: 560px) { .deck__foot { gap: 4px; bottom: 6px; } .deck__mark { top: 6px; } }
@media (prefers-reduced-motion: reduce) { .card__body, .deck__stack, .deck__foot, .cap-enter-active { transition-duration: 1ms !important; } .is-turning-in .is-front .card__body { animation: none; } }
</style>
