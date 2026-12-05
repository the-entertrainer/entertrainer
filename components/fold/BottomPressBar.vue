<script setup lang="ts">
import { useThemeStore } from '~/stores/theme'

/**
 * Fixed Bottom Press Bar + Vertical Tick-Mark Progress Ruler + Multi-Column
 * "IN THIS EDITION" Drawer calibrated to live thefold.news observation.
 */
const route = useRoute()
const theme = useThemeStore()
const drawerOpen = ref(false)
const activeFolio = useState<string>('fold-active-folio', () => 'Page 1 · Front')
const scrollPct = ref(0)
const belowFold = ref(false)
const motionReduced = ref(false)

const editionPages = [
  { to: '/', folio: 'Page 1', name: 'Front', patch: 'patch--k', color: 'var(--ink)', hed: 'Learning people actually remember.' },
  { to: '/elevate', folio: 'Page 2', name: 'Elevate', patch: 'patch--y', color: 'var(--yellow)', hed: 'You know what Claude or ChatGPT is, but how do they work?' },
  { to: '/empower', folio: 'Page 3', name: 'Empower', patch: 'patch--c', color: 'var(--cyan)', hed: 'master-chief & universal skills for any LLM.' },
  { to: '/engage', folio: 'Page 4', name: 'Engage', patch: 'patch--e', color: 'var(--forest)', hed: 'Stack — 3D WebGL timing & focus arcade.' },
  { to: '/about', folio: 'Last Page', name: 'Colophon', patch: 'patch--ky', color: 'var(--rust)', hed: 'Naveen Jose — story-first instructional design.' }
]

const currentFolioLabel = computed(() => {
  if (route.path === '/') return activeFolio.value || 'Page 1 · Front'
  const match = editionPages.find((p) => p.to !== '/' && route.path.startsWith(p.to))
  return match ? `${match.folio} · ${match.name}` : 'Page 1 · Front'
})

const rulerStatus = computed(() => {
  if (route.path === '/') {
    return belowFold.value ? `Below the fold · ${scrollPct.value}%` : 'Above the fold'
  }
  return `${scrollPct.value}% read`
})

function updateScrollRuler() {
  const max = Math.max(1, document.documentElement.scrollHeight - window.innerHeight)
  const y = window.scrollY
  scrollPct.value = Math.min(100, Math.max(0, Math.round((y / max) * 100)))
  belowFold.value = y > window.innerHeight * 0.55
}

function toggleMotion() {
  motionReduced.value = !motionReduced.value
  document.documentElement.setAttribute('data-reduce-motion', motionReduced.value ? 'on' : 'off')
}

onMounted(() => {
  motionReduced.value = document.documentElement.getAttribute('data-reduce-motion') === 'on'
  updateScrollRuler()
  window.addEventListener('scroll', updateScrollRuler, { passive: true })
})
onBeforeUnmount(() => {
  window.removeEventListener('scroll', updateScrollRuler)
})

watch(() => route.path, () => {
  drawerOpen.value = false
  requestAnimationFrame(updateScrollRuler)
})
</script>

<template>
  <div class="pbar-wrap">
    <div v-if="drawerOpen" class="pbar-backdrop" @click="drawerOpen = false" />

    <!-- Multi-Column "IN THIS EDITION" Drawer -->
    <aside
      id="edition-drawer"
      class="ed-drawer"
      :class="{ 'is-open': drawerOpen }"
      aria-label="In this edition"
    >
      <div class="ed-drawer__head">
        <span class="ed-drawer__kicker">In this edition · Edition 1</span>
        <button type="button" class="ed-drawer__close" @click="drawerOpen = false">Close</button>
      </div>
      <div class="ed-drawer__cols">
        <NuxtLink
          v-for="p in editionPages"
          :key="p.to"
          :to="p.to"
          class="ed-card"
          @click="drawerOpen = false"
        >
          <span class="ed-card__bar" :style="{ background: p.color }" aria-hidden="true" />
          <span class="ed-card__folio">{{ p.folio }}</span>
          <span class="ed-card__name">{{ p.name }}</span>
          <span class="ed-card__hed">{{ p.hed }}</span>
        </NuxtLink>
      </div>
    </aside>

    <!-- Fixed Bottom Press Toolbar -->
    <nav class="pbar" aria-label="Press toolbar">
      <div class="pbar__in">
        <div class="pbar__left">
          <NuxtLink to="/" class="pbar__brand" aria-label="Entertrainer front page">
            <EdWordmark variant="mark" :size="20" />
            <span class="pbar__word">ENTERTRAINER</span>
          </NuxtLink>

          <button
            type="button"
            class="pbar__folio"
            :aria-expanded="drawerOpen"
            aria-controls="edition-drawer"
            @click="drawerOpen = !drawerOpen"
          >
            <span class="pbar__folio-k">CONTENTS</span>
            <span>{{ currentFolioLabel }}</span>
            <span aria-hidden="true">{{ drawerOpen ? '−' : '+' }}</span>
          </button>

          <!-- Vertical Tick-Mark Progress Ruler -->
          <div class="pbar__ruler" aria-hidden="true">
            <span class="pbar__ticks">
              <i class="pbar__needle" :style="{ left: `${scrollPct}%` }" />
            </span>
            <span class="pbar__status">{{ rulerStatus }}</span>
          </div>
        </div>

        <div class="pbar__right">
          <button type="button" class="pbar__btn" @click="toggleMotion">
            Motion {{ motionReduced ? 'OFF' : 'ON' }}
          </button>
          <button type="button" class="pbar__btn" @click="theme.toggle()">
            {{ theme.current === 'dark' ? 'NIGHT' : 'DAY' }} edition
          </button>
        </div>
      </div>
    </nav>
  </div>
</template>

<style scoped>
.pbar-backdrop {
  position: fixed;
  inset: 0;
  z-index: 4800;
  background: rgba(22, 21, 19, 0.36);
}

.ed-drawer {
  position: fixed;
  left: 0;
  right: 0;
  bottom: var(--bar-h, 50px);
  z-index: 4900;
  max-width: 1280px;
  margin-inline: auto;
  background: var(--fold-paper);
  color: var(--ink);
  border: 1.5px solid var(--fold-rule-strong);
  border-bottom: 0;
  padding: 18px clamp(16px, 3vw, 28px) 22px;
  transform: translateY(108%);
  transition: transform 0.32s cubic-bezier(0.22, 1, 0.36, 1);
  pointer-events: none;
}
.ed-drawer.is-open {
  transform: translateY(0);
  pointer-events: auto;
}
.ed-drawer__head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-bottom: 12px;
  margin-bottom: 14px;
  border-bottom: 1px solid var(--fold-rule);
}
.ed-drawer__kicker {
  font: 700 11px/1 var(--font-mono);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--muted);
}
.ed-drawer__close {
  border: 1px solid var(--fold-rule);
  background: transparent;
  color: var(--ink);
  padding: 4px 10px;
  font: 700 10px/1 var(--font-mono);
  text-transform: uppercase;
  cursor: pointer;
}
.ed-drawer__cols {
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  gap: 14px;
}
.ed-card {
  display: grid;
  align-content: start;
  gap: 6px;
  padding: 10px;
  border: 1px solid var(--fold-rule);
  background: var(--fold-paper);
  text-decoration: none;
  color: var(--ink);
  transition: background-color 0.14s ease;
}
.ed-card:hover { background: var(--fold-paper-shade); }
.ed-card__bar { height: 5px; width: 100%; display: block; margin-bottom: 2px; }
.ed-card__folio { font: 700 10px/1 var(--font-mono); text-transform: uppercase; color: var(--muted); }
.ed-card__name { font: 700 17px/1.1 "Fraunces", Georgia, serif; }
.ed-card__hed { font: 400 12.5px/1.35 "Source Serif 4", Georgia, serif; color: var(--muted); }

.pbar {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  height: var(--bar-h, 50px);
  z-index: 5000;
  background: var(--fold-paper);
  border-top: 1.5px solid var(--fold-rule-strong);
  padding-bottom: env(safe-area-inset-bottom, 0px);
}
.pbar__in {
  max-width: 1440px;
  height: 100%;
  margin-inline: auto;
  padding-inline: var(--fold-margin);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}
.pbar__left { display: flex; align-items: center; gap: 12px; min-width: 0; }
.pbar__brand {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  text-decoration: none;
  color: var(--ink);
  flex: none;
}
.pbar__word {
  font: 800 11.5px/1 var(--font-ui);
  letter-spacing: 0.08em;
}
.pbar__folio {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 6px 10px;
  border: 1px solid var(--fold-rule-strong);
  background: var(--fold-paper-shade);
  color: var(--ink);
  font: 700 10.5px/1 var(--font-mono);
  letter-spacing: 0.06em;
  text-transform: uppercase;
  cursor: pointer;
  white-space: nowrap;
}
.pbar__folio-k { opacity: 0.6; }

.pbar__ruler {
  display: inline-flex;
  align-items: center;
  gap: 10px;
}
.pbar__ticks {
  position: relative;
  display: block;
  width: 96px;
  height: 12px;
  background: repeating-linear-gradient(
    to right,
    var(--ink) 0 1px,
    transparent 1px 6px
  );
  opacity: 0.45;
}
.pbar__needle {
  position: absolute;
  top: -2px;
  bottom: -2px;
  width: 2px;
  background: var(--ink);
}
.pbar__status {
  font: 600 10.5px/1 var(--font-mono);
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--muted);
  white-space: nowrap;
}

.pbar__right { display: inline-flex; align-items: center; gap: 8px; flex: none; }
.pbar__btn {
  padding: 6px 9px;
  border: 1px solid var(--fold-rule);
  background: transparent;
  color: var(--ink);
  font: 700 10px/1 var(--font-mono);
  letter-spacing: 0.06em;
  text-transform: uppercase;
  cursor: pointer;
  white-space: nowrap;
}
.pbar__btn:hover { border-color: var(--ink); background: var(--fold-paper-shade); }

@media (max-width: 960px) {
  .ed-drawer__cols { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .pbar__ruler { display: none; }
}
@media (max-width: 640px) {
  .pbar__word, .pbar__folio-k { display: none; }
  .ed-drawer__cols { grid-template-columns: 1fr; max-height: 60vh; overflow-y: auto; }
}
</style>
