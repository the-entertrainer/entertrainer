<script setup lang="ts">
import { useThemeStore } from '~/stores/theme'

/**
 * Fixed Bottom Press Bar + Slide-Up "In This Edition" Contents Drawer
 * modeled directly on thefold.news.
 */
const route = useRoute()
const theme = useThemeStore()
const drawerOpen = ref(false)
const activeFolio = useState<string>('fold-active-folio', () => 'A1 Front page')

const editionPages = [
  { to: '/', folio: 'A1', name: 'Front page', patch: 'patch--k', hed: 'Learning people actually remember.' },
  { to: '/elevate', folio: 'A2', name: 'Elevate', patch: 'patch--y', hed: 'You know what Claude or ChatGPT is, but how do they work?' },
  { to: '/empower', folio: 'A3', name: 'Empower', patch: 'patch--c', hed: 'master-chief & universal skills for any LLM.' },
  { to: '/engage', folio: 'A4', name: 'Engage', patch: 'patch--e', hed: 'Stack — 3D timing & focus arcade.' },
  { to: '/about', folio: 'A5', name: 'Colophon', patch: 'patch--ky', hed: 'Naveen Jose — story-first instructional design.' }
]

const currentFolioLabel = computed(() => {
  if (route.path === '/') return activeFolio.value || 'A1 Front page'
  const match = editionPages.find((p) => p.to !== '/' && route.path.startsWith(p.to))
  return match ? `${match.folio} ${match.name}` : 'A1 Front page'
})

function toggleDrawer() {
  drawerOpen.value = !drawerOpen.value
}
function closeDrawer() {
  drawerOpen.value = false
}

watch(() => route.path, closeDrawer)
</script>

<template>
  <div class="pbar-wrap">
    <!-- Backdrop -->
    <div v-if="drawerOpen" class="pbar-backdrop" @click="closeDrawer" />

    <!-- Slide-Up "In This Edition" Contents Drawer -->
    <aside
      id="edition-drawer"
      class="ed-drawer"
      :class="{ 'is-open': drawerOpen }"
      aria-label="In this edition"
    >
      <div class="ed-drawer__head">
        <span class="ed-drawer__kicker">In this edition · Vol. I</span>
        <button type="button" class="ed-drawer__close" @click="closeDrawer">Close</button>
      </div>
      <ol class="ed-drawer__list">
        <li v-for="p in editionPages" :key="p.to">
          <NuxtLink :to="p.to" class="ed-drawer__item" @click="closeDrawer">
            <span class="patch" :class="p.patch" aria-hidden="true" />
            <span class="ed-drawer__folio">{{ p.folio }}</span>
            <span class="ed-drawer__name">{{ p.name }}</span>
            <span class="ed-drawer__hed">{{ p.hed }}</span>
          </NuxtLink>
        </li>
      </ol>
      <div class="ed-drawer__switches">
        <button type="button" class="press-link" @click="theme.toggle()">
          {{ theme.current === 'dark' ? 'Switch to Day edition' : 'Switch to Night edition' }}
        </button>
      </div>
    </aside>

    <!-- Fixed Bottom Press Bar -->
    <nav class="pbar" aria-label="Press bar">
      <div class="pbar__in">
        <NuxtLink to="/" class="pbar__brand" aria-label="Entertrainer front page">
          <EdWordmark variant="mark" :size="22" />
          <span class="pbar__word">entertrainer</span>
        </NuxtLink>

        <button
          type="button"
          class="pbar__folio"
          :aria-expanded="drawerOpen"
          aria-controls="edition-drawer"
          @click="toggleDrawer"
        >
          <span>{{ currentFolioLabel }}</span>
          <svg class="pbar__chev" :class="{ 'is-open': drawerOpen }" viewBox="0 0 16 16" width="12" height="12" aria-hidden="true">
            <path d="M4 10l4-4 4 4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
        </button>

        <div class="pbar__right">
          <button type="button" class="pbar__btn" @click="theme.toggle()">
            {{ theme.current === 'dark' ? 'Day' : 'Night' }}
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
  bottom: var(--bar-h, 54px);
  z-index: 4900;
  max-width: 960px;
  margin-inline: auto;
  background: var(--fold-paper);
  color: var(--ink);
  border: 1px solid var(--fold-rule-strong);
  border-bottom: 0;
  padding: 20px clamp(16px, 3vw, 32px);
  transform: translateY(108%);
  transition: transform 0.34s cubic-bezier(0.22, 1, 0.36, 1);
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
  border-bottom: 1px solid var(--fold-rule);
}
.ed-drawer__kicker {
  font: 700 11px/1 var(--font-mono);
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--muted);
}
.ed-drawer__close {
  border: 1px solid var(--fold-rule);
  background: transparent;
  color: var(--ink);
  padding: 5px 10px;
  font: 700 10.5px/1 var(--font-mono);
  text-transform: uppercase;
  cursor: pointer;
}
.ed-drawer__list {
  list-style: none;
  margin: 0;
  padding: 8px 0;
  display: grid;
}
.ed-drawer__item {
  display: grid;
  grid-template-columns: 20px 30px 96px 1fr;
  align-items: baseline;
  gap: 12px;
  padding: 11px 4px;
  border-bottom: 1px solid var(--fold-rule);
  text-decoration: none;
  color: var(--ink);
}
.ed-drawer__item:hover {
  background: var(--fold-paper-shade);
}
.ed-drawer__folio { font: 700 11px/1 var(--font-mono); color: var(--muted); }
.ed-drawer__name { font: 800 14px/1.2 var(--font-ui); letter-spacing: -0.02em; }
.ed-drawer__hed { font: 400 13.5px/1.3 var(--font-ui); color: var(--muted); }
.ed-drawer__switches {
  padding-top: 14px;
  display: flex;
  gap: 10px;
}

.pbar {
  position: fixed;
  left: 0;
  right: 0;
  bottom: 0;
  height: var(--bar-h, 54px);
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
.pbar__brand {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  text-decoration: none;
  color: var(--ink);
}
.pbar__word {
  font: 800 16px/1 var(--font-ui);
  letter-spacing: -0.05em;
  text-transform: lowercase;
}
.pbar__folio {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 7px 14px;
  border: 1px solid var(--fold-rule-strong);
  background: var(--fold-paper-shade);
  color: var(--ink);
  font: 700 11px/1 var(--font-mono);
  letter-spacing: 0.08em;
  text-transform: uppercase;
  cursor: pointer;
}
.pbar__chev { transition: transform 0.22s ease; }
.pbar__chev.is-open { transform: rotate(180deg); }
.pbar__right { display: inline-flex; align-items: center; gap: 8px; }
.pbar__btn {
  padding: 6px 10px;
  border: 1px solid var(--fold-rule);
  background: transparent;
  color: var(--ink);
  font: 700 10.5px/1 var(--font-mono);
  text-transform: uppercase;
  cursor: pointer;
}
.pbar__btn:hover { border-color: var(--ink); }

@media (max-width: 680px) {
  .pbar__word { display: none; }
  .ed-drawer__item { grid-template-columns: 20px 28px 1fr; }
  .ed-drawer__hed { grid-column: 1 / -1; padding-left: 32px; }
}
</style>
