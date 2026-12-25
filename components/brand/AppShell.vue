<script setup lang="ts">
interface LiveGame {
  id: string
  name: string
  href: string
  meta: string
  dek: string
  line: string
  steps: string[]
}

const GAMES: LiveGame[] = [
  {
    id: 'stack',
    name: 'Stack',
    href: '/engage/stack',
    meta: '3D arcade',
    dek: 'Tap to drop each block. Only the part that lands on the tower stays. Stack as high as you can.',
    line: 'Tap to drop each block. Only the part that lands on the tower stays.',
    steps: ['Tap to drop', 'Match the edge', 'Stack higher']
  },
  {
    id: 'afterimage',
    name: 'Afterimage',
    href: '/engage/afterimage',
    meta: 'Eye trick · 1 min',
    dek: 'Stare at the red dot for one minute. Then you will see colours that are not really there.',
    line: 'Stare at the red dot. See colours that are not really there.',
    steps: ['Turn sound on', 'Stare at the red dot', 'Blink at the white wall']
  },
  {
    id: 'mind-reader',
    name: 'Mind Reader',
    href: '/engage/read-my-mind',
    meta: 'Number trick',
    dek: 'Think of a number from 10 to 99. We will show you the picture you are looking at.',
    line: 'Think of a number from 10 to 99. We will know your picture.',
    steps: ['Pick a two-digit number', 'Follow the math', 'Find your symbol']
  }
]

const props = defineProps<{ id: string }>()
const me = computed(() => GAMES.find((m) => m.id === props.id) ?? GAMES[1]!)
const kin = computed(() => GAMES.filter((m) => m.id !== me.value.id))
const idx = computed(() => GAMES.findIndex((m) => m.id === me.value.id))
const prev = computed(() => GAMES[(idx.value - 1 + GAMES.length) % GAMES.length]!)
const next = computed(() => GAMES[(idx.value + 1) % GAMES.length]!)

/* Swipe the header sideways to move through the live games. Touches that start
   near a screen edge are left alone for the browser's own back gesture. */
let sx = 0, sy = 0, live = false
function ts(e: TouchEvent) {
  const t = e.touches[0]
  if (!t) return
  live = t.clientX > 28 && t.clientX < window.innerWidth - 28
  sx = t.clientX; sy = t.clientY
}
function te(e: TouchEvent) {
  if (!live) return
  const t = e.changedTouches[0]
  if (!t) return
  const dx = t.clientX - sx, dy = t.clientY - sy
  if (Math.abs(dx) < 70 || Math.abs(dy) > Math.abs(dx) * 0.6) return
  haptic(8)
  document.documentElement.dataset.navDir = dx < 0 ? 'right' : 'left'
  navigateTo(dx < 0 ? next.value.href : prev.value.href)
}

useSeoMeta({
  title: () => `${me.value.name} · Engage · Entertrainer`,
  description: () => me.value.dek,
  ogTitle: () => `${me.value.name} · Entertrainer`,
  ogDescription: () => me.value.line
})

const root = ref<HTMLElement | null>(null)
const { run } = useMotion(root)
onMounted(() => {
  void run((m) => {
    if (m.late) return
    m.gsap.from('.as__rise > *', { yPercent: 105 * m.d, duration: 1 * m.k, ease: 'ink', clearProps: 'transform' })
    m.gsap.from('.as__sun', { scale: 0.2, rotate: -90 * m.d, duration: 1.2 * m.k, ease: 'sun', clearProps: 'transform' })
  })
})
</script>

<template>
  <div ref="root" class="as as--game">
    <header class="as__head" @touchstart.passive="ts" @touchend.passive="te">
      <div class="as__top br-meta">
        <NuxtLink to="/engage" class="as__back"><EdSignalIcon name="arrow-left" /> Engage</NuxtLink>
        <span>Entertrainer game · {{ me.meta }}</span>
      </div>
      <div class="as__title">
        <BrandMark :id="me.id" :size="112" class="as__sun vt-mark" :style="{ '--vt': `mark-${me.id}` }" />
        <h1 class="br-display as__name"><span class="br-mask as__rise"><span>{{ me.name }}</span></span></h1>
      </div>
      <p class="as__line">{{ me.line }}</p>
      <ol class="as__steps br-meta">
        <li v-for="(s, i) in me.steps" :key="s"><b>0{{ i + 1 }}</b> {{ s }}</li>
      </ol>
    </header>

    <section class="as__body" :aria-label="me.name">
      <slot />
    </section>

    <BrandEngage :title="`${me.name} · Entertrainer`" prompt="Played it? Say what happened." />

    <nav class="as__pager" aria-label="More games">
      <NuxtLink :to="prev.href" class="as__pg" @click="haptic(6)"><span class="br-meta">Previous</span><span class="as__pg-n"><BrandMark :id="prev.id" :size="28" />{{ prev.name }}</span></NuxtLink>
      <span class="as__dots" aria-hidden="true"><i v-for="(s, i) in GAMES" :key="s.id" :class="{ on: i === idx }" /></span>
      <NuxtLink :to="next.href" class="as__pg as__pg--next" @click="haptic(6)"><span class="br-meta">Next</span><span class="as__pg-n">{{ next.name }}<BrandMark :id="next.id" :size="28" /></span></NuxtLink>
    </nav>

    <aside class="as__kin" aria-labelledby="as-kin">
      <h2 id="as-kin" class="br-meta">More games</h2>
      <NuxtLink v-for="k in kin" :key="k.id" :to="k.href" class="as__kin-row" data-cursor="Play">
        <BrandMark :id="k.id" :size="44" />
        <span class="as__kin-name br-display">{{ k.name }}</span>
        <span class="as__kin-line">{{ k.line }}</span>
        <EdSignalIcon name="arrow" class="as__kin-arrow" />
      </NuxtLink>
    </aside>
  </div>
</template>

<style scoped>
.as { padding: calc(88px + var(--safe-top, 0px)) var(--shell-gutter) 56px; max-width: var(--shell-max); margin: 0 auto; }
.as__top { display: flex; justify-content: space-between; align-items: center; gap: 16px; flex-wrap: wrap; color: var(--muted); }
.as__back {
  color: var(--ink); text-decoration: none; display: inline-flex; align-items: center; gap: 6px;
  min-height: var(--btn-h); padding: 0 14px 0 10px;
  border-radius: var(--r-pill); border: 1px solid var(--line-strong);
  background: var(--surface-elevated); font: 600 13px/1 var(--font-ui);
  transition: border-color .16s ease, background-color .16s ease;
}
.as__back :deep(.ps-icon) { width: 15px; height: 15px; }
.as__back:hover { border-color: var(--ink); background: var(--surface); }
.as__title { display: flex; align-items: center; gap: clamp(16px, 3vw, 28px); margin-top: clamp(20px, 3vw, 36px); }
.as__sun { width: clamp(60px, 8vw, 96px); height: auto; }
.as__name { font-size: clamp(36px, 5vw, 60px); margin: 0; min-width: 0; color: var(--ink); }
.as__line { font: 400 clamp(17px, 2vw, 22px)/1.4 var(--font-ui); max-width: 44ch; margin: 12px 0 0; color: var(--ink-soft); }
.as__steps { list-style: none; padding: 0; margin: 16px 0 0; display: flex; flex-wrap: wrap; gap: 8px 22px; color: var(--ink-soft); }
.as__steps b { color: var(--accent-text); font-weight: 600; margin-right: 4px; }
.as__body { margin-top: clamp(24px, 4vw, 40px); }
.as__kin { margin-top: clamp(36px, 5vw, 64px); border-top: 1px solid var(--line); padding-top: 18px; }
.as__kin h2 { margin: 0 0 12px; color: var(--muted); }
.as__kin-row {
  display: grid; grid-template-columns: auto auto 1fr auto; align-items: center; gap: 18px;
  padding: 14px 16px; margin-bottom: 10px;
  border-radius: var(--r-card); border: 1px solid var(--line);
  background: var(--surface-elevated); box-shadow: var(--shadow-card);
  color: var(--ink); text-decoration: none;
  transition: border-color .2s ease, transform .2s var(--br-ease), box-shadow .22s ease;
}
.as__kin-row:hover { border-color: var(--accent); box-shadow: var(--shadow-card-hover); transform: translateY(-2px); }
.as__kin-name { font-size: clamp(22px, 3vw, 34px); color: var(--ink); }
.as__kin-line { color: var(--ink-soft); max-width: 40ch; font-size: 14.5px; }
.as__kin-arrow { width: 22px; height: 22px; color: var(--muted); transition: transform .3s var(--br-ease), color .2s ease; }
.as__kin-row:hover .as__kin-arrow { transform: translateX(6px); color: var(--accent-text); }
.as__pager { display: none; }
@media (max-width: 860px) {
  .as { padding-top: calc(78px + var(--safe-top, 0px)); }
  .as__top { font-size: 10.5px; }
  .as__title { margin-top: 18px; gap: 14px; }
  .as__sun { width: 56px; }
  .as__name { font-size: clamp(36px, 11vw, 52px); }
  .as__line { font-size: 16.5px; margin-top: 10px; }
  .as__steps { gap: 6px 16px; margin-top: 12px; font-size: 10.5px; }
  .as__body { margin-top: 24px; }
  .as__kin { display: none; }
  .as__pager { display: grid; grid-template-columns: 1fr auto 1fr; align-items: center; gap: 8px; margin-top: 32px; border-top: 1px solid var(--line); padding-top: 12px; }
  .as__pg { display: grid; gap: 4px; min-height: 52px; align-content: center; color: var(--ink); text-decoration: none; }
  .as__pg--next { justify-items: end; text-align: right; }
  .as__pg-n { display: inline-flex; align-items: center; gap: 8px; font: 600 18px/1 var(--font-display); }
  .as__pg .br-meta { color: var(--muted); font-size: 10px; }
  .as__dots { display: flex; gap: 6px; }
  .as__dots i { width: 6px; height: 6px; border-radius: 50%; background: var(--line-strong); transition: width .3s; }
  .as__dots i.on { width: 18px; border-radius: 3px; background: var(--accent); }
}
@media (max-width: 640px) {
  .as__kin-row { grid-template-columns: auto 1fr auto; }
  .as__kin-line { grid-column: 2 / 4; grid-row: 2; }
}
</style>
