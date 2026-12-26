<script setup lang="ts">
import { useThemeStore } from '~/stores/theme'

const route = useRoute()
const router = useRouter()
const theme = useThemeStore()
const { panelOpen, togglePanel } = useSiteSettings()
const indexOpen = useState<boolean>('dp-index-open', () => false)

const menuOpen = ref(false)
const mobileOpen = ref(false)
const isMac = ref(false)
const navEl = ref<HTMLElement | null>(null)
let hoverTimer: ReturnType<typeof setTimeout> | undefined
let closeTimer: ReturnType<typeof setTimeout> | undefined

const MODULES = [
  {
    id: 'rise',
    title: 'Rise Studio',
    meta: '8 templates',
    desc: 'Zero-code HTML blocks',
    to: '/?tab=rise#workspace',
    accent: 'cobalt'
  },
  {
    id: 'cogsci',
    title: 'CogSci Lab',
    meta: '3 labs',
    desc: 'Memory & decay curves',
    to: '/?tab=cogsci#workspace',
    accent: 'sun'
  },
  {
    id: 'films',
    title: 'Mind Glitch',
    meta: '5 films',
    desc: 'EN / हिन्दी psychology shorts',
    to: '/elevate',
    accent: 'dark'
  },
  {
    id: 'skills',
    title: 'AI Skills',
    meta: '4 skills',
    desc: 'Portable SKILL.md files',
    to: '/empower#skills',
    accent: 'cobalt'
  },
  {
    id: 'games',
    title: '1-Min Games',
    meta: '4 exercises',
    desc: 'Playable cognitive tricks',
    to: '/engage',
    accent: 'sun'
  }
] as const

onMounted(() => {
  isMac.value = /Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent)
  document.addEventListener('keydown', onKeydown)
  document.addEventListener('click', onDocClick)
})

onBeforeUnmount(() => {
  clearTimeout(hoverTimer)
  clearTimeout(closeTimer)
  document.removeEventListener('keydown', onKeydown)
  document.removeEventListener('click', onDocClick)
})

function onKeydown(e: KeyboardEvent) {
  if (e.key === 'Escape') {
    menuOpen.value = false
    mobileOpen.value = false
  }
}

function onDocClick(e: MouseEvent) {
  if (!navEl.value) return
  if (!navEl.value.contains(e.target as Node)) {
    menuOpen.value = false
  }
}

function onEnterTrigger() {
  clearTimeout(closeTimer)
  hoverTimer = setTimeout(() => { menuOpen.value = true }, 110)
}

function onLeaveMenu() {
  clearTimeout(hoverTimer)
  closeTimer = setTimeout(() => { menuOpen.value = false }, 160)
}

function toggleDesktopMenu() {
  clearTimeout(hoverTimer)
  clearTimeout(closeTimer)
  menuOpen.value = !menuOpen.value
}

function goModule(to: string) {
  menuOpen.value = false
  mobileOpen.value = false
  void router.push(to)
}

function openStudio() {
  menuOpen.value = false
  mobileOpen.value = false
  if (route.path === '/' || route.path === '/empower' || route.path === '/elevate' || route.path === '/engage') {
    const el = document.getElementById('workspace')
    if (el) {
      el.scrollIntoView({ behavior: 'smooth', block: 'start' })
      return
    }
  }
  void router.push('/#workspace')
}

watch(() => route.fullPath, () => {
  menuOpen.value = false
  mobileOpen.value = false
})
</script>

<template>
  <header ref="navEl" class="ts-nav" @mouseleave="onLeaveMenu">
    <div class="ts-nav__wrap ts-wrap">
      <a class="ts-nav__skip" href="#main">Skip to content</a>

      <NuxtLink to="/" class="ts-nav__brand" aria-label="Entertrainer, home">
        <EdWordmark variant="full" :size="27" />
      </NuxtLink>

      <nav class="ts-nav__links" aria-label="Primary">
        <button
          type="button"
          class="ts-nav__link ts-nav__trigger"
          :class="{ 'is-open': menuOpen }"
          :aria-expanded="menuOpen"
          aria-controls="ts-visual-menu"
          @mouseenter="onEnterTrigger"
          @click="toggleDesktopMenu"
        >
          <span>Modules</span>
          <svg class="ts-nav__chev" viewBox="0 0 16 16" width="13" height="13" aria-hidden="true">
            <path d="M4 6l4 4 4-4" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
        </button>

        <NuxtLink to="/elevate" class="ts-nav__link" :class="{ 'is-active': route.path.startsWith('/elevate') }" :aria-current="route.path.startsWith('/elevate') ? 'page' : undefined">Films</NuxtLink>
        <NuxtLink to="/empower#skills" class="ts-nav__link" :class="{ 'is-active': route.path.startsWith('/empower') }" :aria-current="route.path.startsWith('/empower') ? 'page' : undefined">Skills</NuxtLink>
        <NuxtLink to="/engage" class="ts-nav__link" :class="{ 'is-active': route.path.startsWith('/engage') }" :aria-current="route.path.startsWith('/engage') ? 'page' : undefined">Labs</NuxtLink>
        <NuxtLink to="/#faq" class="ts-nav__link">Questions</NuxtLink>
      </nav>

      <div class="ts-nav__actions">
        <button
          type="button"
          class="ts-nav__icon"
          aria-haspopup="dialog"
          :aria-expanded="indexOpen"
          aria-label="Search site"
          aria-keyshortcuts="Control+K Meta+K /"
          @click="indexOpen = true"
        >
          <EdSignalIcon name="search" />
          <kbd class="ts-nav__kbd" aria-hidden="true">{{ isMac ? '⌘' : 'Ctrl' }} K</kbd>
        </button>

        <button
          type="button"
          class="ts-nav__icon ts-nav__icon--sq"
          :aria-expanded="panelOpen"
          aria-controls="site-settings-panel"
          aria-haspopup="dialog"
          :aria-label="panelOpen ? 'Close settings' : 'Open settings'"
          @click="togglePanel()"
        >
          <EdSignalIcon name="settings" />
        </button>

        <button
          type="button"
          class="ts-nav__icon ts-nav__icon--sq"
          :aria-label="`Switch to ${theme.theme === 'dark' ? 'light' : 'dark'} mode`"
          @click="theme.toggle()"
        >
          <EdSignalIcon :name="theme.theme === 'dark' ? 'sun' : 'moon'" />
        </button>

        <button type="button" class="ts-nav__cta" @click="openStudio">
          <span>Open studio</span>
          <EdSignalIcon name="arrow" class="ts-nav__cta-arr" />
        </button>

        <button
          type="button"
          class="ts-nav__menu-btn"
          :aria-expanded="mobileOpen"
          aria-label="Toggle navigation menu"
          @click="mobileOpen = !mobileOpen"
        >
          <span class="ts-nav__burger" :class="{ 'is-open': mobileOpen }" aria-hidden="true" />
        </button>
      </div>
    </div>

    <!-- Desktop Visual Mega-Menu Cards -->
    <Transition name="ts-tray">
      <div
        v-if="menuOpen"
        id="ts-visual-menu"
        class="ts-tray"
        role="region"
        aria-label="Entertrainer modules"
        @mouseenter="clearTimeout(closeTimer)"
      >
        <div class="ts-wrap ts-tray__grid">
          <button
            v-for="m in MODULES"
            :key="m.id"
            type="button"
            class="ts-mcard"
            @click="goModule(m.to)"
          >
            <div class="ts-mcard__vis" :class="`ts-mcard__vis--${m.accent}`" aria-hidden="true">
              <!-- Rise miniature canvas -->
              <div v-if="m.id === 'rise'" class="vm vm--rise">
                <span class="vm__pill" />
                <span class="vm__bar vm__bar--lg" />
                <span class="vm__bar vm__bar--sm" />
                <div class="vm__dots"><i /><i /><i /></div>
              </div>

              <!-- CogSci retention curve -->
              <svg v-else-if="m.id === 'cogsci'" viewBox="0 0 120 56" class="vm vm--svg">
                <path d="M 8 10 Q 28 38 42 18 Q 62 34 80 15 Q 98 24 112 16" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" />
                <circle cx="42" cy="18" r="3.5" fill="var(--accent)" />
                <circle cx="80" cy="15" r="3.5" fill="var(--accent)" />
                <line x1="8" y1="48" x2="112" y2="48" stroke="currentColor" stroke-opacity="0.24" stroke-width="1.4" />
              </svg>

              <!-- Mind Glitch film frame -->
              <div v-else-if="m.id === 'films'" class="vm vm--film">
                <span class="vm__play">
                  <svg viewBox="0 0 16 16" width="12" height="12"><path d="M5 3.5l8 4.5-8 4.5z" fill="currentColor" /></svg>
                </span>
                <span class="vm__lang">EN / HI</span>
              </div>

              <!-- AI Skills diff rows -->
              <div v-else-if="m.id === 'skills'" class="vm vm--diff">
                <span class="vm__diff-r vm__diff-r--del" />
                <span class="vm__diff-r vm__diff-r--add" />
                <span class="vm__diff-r vm__diff-r--short" />
              </div>

              <!-- 1-Min Games mini icon cluster -->
              <div v-else class="vm vm--games">
                <span class="vm__tile vm__tile--y">W</span>
                <span class="vm__tile">O</span>
                <span class="vm__tile vm__tile--y">D</span>
              </div>
            </div>

            <div class="ts-mcard__body">
              <div class="ts-mcard__top">
                <strong>{{ m.title }}</strong>
                <span class="ts-mcard__cnt">{{ m.meta }}</span>
              </div>
              <div class="ts-mcard__foot">
                <span>{{ m.desc }}</span>
                <EdSignalIcon name="arrow" class="ts-mcard__arr" />
              </div>
            </div>
          </button>
        </div>
      </div>
    </Transition>

    <!-- Mobile Visual 2-Column Launcher Sheet -->
    <Transition name="ts-sheet">
      <div v-if="mobileOpen" class="ts-nav__sheet" role="dialog" aria-label="Navigation">
        <div class="ts-wrap ts-nav__sheet-in">
          <div class="ts-nav__sheet-grid">
            <button
              v-for="m in MODULES"
              :key="m.id"
              type="button"
              class="ts-mcard ts-mcard--mobile"
              @click="goModule(m.to)"
            >
              <div class="ts-mcard__vis ts-mcard__vis--sm" :class="`ts-mcard__vis--${m.accent}`" aria-hidden="true">
                <div v-if="m.id === 'rise'" class="vm vm--rise">
                  <span class="vm__pill" />
                  <span class="vm__bar vm__bar--lg" />
                </div>
                <svg v-else-if="m.id === 'cogsci'" viewBox="0 0 120 56" class="vm vm--svg">
                  <path d="M 8 10 Q 28 38 42 18 Q 62 34 80 15 Q 98 24 112 16" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" />
                  <circle cx="80" cy="15" r="4" fill="var(--accent)" />
                </svg>
                <div v-else-if="m.id === 'films'" class="vm vm--film">
                  <span class="vm__play"><svg viewBox="0 0 16 16" width="11" height="11"><path d="M5 3.5l8 4.5-8 4.5z" fill="currentColor" /></svg></span>
                </div>
                <div v-else-if="m.id === 'skills'" class="vm vm--diff">
                  <span class="vm__diff-r vm__diff-r--del" />
                  <span class="vm__diff-r vm__diff-r--add" />
                </div>
                <div v-else class="vm vm--games">
                  <span class="vm__tile vm__tile--y">W</span>
                  <span class="vm__tile">O</span>
                  <span class="vm__tile vm__tile--y">D</span>
                </div>
              </div>
              <div class="ts-mcard__body">
                <strong>{{ m.title }}</strong>
                <span class="ts-mcard__cnt">{{ m.meta }}</span>
                <span class="ts-mcard__desc-sm">{{ m.desc }}</span>
              </div>
              <EdSignalIcon name="arrow" class="ts-mcard__arr ts-mcard__arr-sm" />
            </button>
          </div>

          <NuxtLink to="/#faq" class="ts-nav__sheet-faq" @click="mobileOpen = false">
            <span>Questions and answers</span>
            <EdSignalIcon name="arrow" />
          </NuxtLink>

          <button type="button" class="ts-nav__cta ts-nav__sheet-cta" @click="openStudio">
            <span>Open studio</span>
            <EdSignalIcon name="arrow" class="ts-nav__cta-arr" />
          </button>
        </div>
      </div>
    </Transition>
  </header>
</template>

<style scoped>
.ts-nav {
  position: sticky;
  top: 0;
  z-index: 50;
  background: var(--paper);
  border-bottom: 1px solid var(--line-strong);
  padding-top: var(--safe-top);
}
.ts-nav__wrap {
  position: relative;
  height: var(--ts-nav-h);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
}

.ts-nav__skip {
  position: absolute;
  left: 0;
  top: 12px;
  z-index: 60;
  transform: translateY(-220%);
  min-height: 44px;
  padding: 0 16px;
  display: inline-flex;
  align-items: center;
  border-radius: 8px;
  background: var(--ink);
  color: var(--paper);
  font: 600 14px/1 var(--font-ui);
  text-decoration: none;
}
.ts-nav__skip:focus-visible { transform: none; }

.ts-nav__brand {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  flex: none;
  transition: transform 180ms var(--ts-ease);
}
.ts-nav__brand:hover { transform: translateY(-1px); }

.ts-nav__links {
  display: inline-flex;
  align-items: center;
  gap: 20px;
}
.ts-nav__link {
  position: relative;
  display: inline-flex;
  align-items: center;
  gap: 4px;
  min-height: 44px;
  padding: 0 2px;
  border: 0;
  background: transparent;
  font: 500 14.5px/1 var(--font-ui);
  color: var(--ink-soft);
  text-decoration: none;
  cursor: pointer;
  transition: color 150ms var(--ts-ease);
}
.ts-nav__link::after {
  content: "";
  position: absolute;
  left: 0;
  right: 0;
  bottom: 10px;
  height: 1.5px;
  background: var(--ink);
  transform: scaleX(0);
  transform-origin: left center;
  transition: transform 180ms var(--ts-ease);
}
.ts-nav__link:hover,
.ts-nav__link.is-active,
.ts-nav__link.is-open {
  color: var(--ink);
}
.ts-nav__link:hover::after,
.ts-nav__link.is-active::after,
.ts-nav__link.is-open::after {
  transform: scaleX(1);
}
.ts-nav__link.is-active::after {
  height: 2px;
  background: var(--cobalt);
}
.ts-nav__chev {
  transition: transform 200ms var(--ts-ease);
}
.ts-nav__trigger.is-open .ts-nav__chev {
  transform: rotate(180deg);
}

.ts-nav__actions {
  display: flex;
  align-items: center;
  gap: 8px;
}

.ts-nav__icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  height: 40px;
  min-width: 40px;
  padding: 0 11px;
  border: 1px solid var(--line-strong);
  border-radius: 10px;
  background: var(--surface-elevated);
  color: var(--ink);
  cursor: pointer;
  transition: border-color 150ms var(--ts-ease), background-color 150ms var(--ts-ease), transform 120ms var(--ts-ease);
}
.ts-nav__icon--sq { padding: 0; width: 40px; }
@media (hover: hover) and (pointer: fine) {
  .ts-nav__icon:hover { border-color: var(--ink); background: var(--surface); transform: translateY(-1px); }
}
.ts-nav__icon:active { transform: scale(0.95); }
.ts-nav__icon :deep(.ps-icon) { width: 15px; height: 15px; }

.ts-nav__kbd {
  font: 500 10.5px/1 var(--font-mono);
  color: var(--muted);
  white-space: nowrap;
}

.ts-nav__cta {
  height: 40px;
  padding: 0 16px;
  border-radius: 10px;
  border: 1px solid var(--accent);
  background: var(--accent);
  color: var(--accent-ink);
  font: 600 13.5px/1 var(--font-ui);
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  white-space: nowrap;
  transition: background-color 150ms var(--ts-ease), transform 150ms var(--ts-ease);
}
.ts-nav__cta-arr :deep(.ps-icon),
.ts-nav__cta-arr {
  width: 14px;
  height: 14px;
  transition: transform 180ms var(--ts-ease);
}
@media (hover: hover) and (pointer: fine) {
  .ts-nav__cta:hover {
    background: var(--accent-strong);
    transform: translateY(-1px);
  }
  .ts-nav__cta:hover .ts-nav__cta-arr { transform: translateX(3px); }
}
.ts-nav__cta:active { transform: translateY(1px) scale(0.98); }

/* ── Desktop Visual Mega-Menu Tray ──────────────────────────────────────── */
.ts-tray {
  position: absolute;
  left: 0;
  right: 0;
  top: 100%;
  background: var(--paper);
  border-bottom: 1px solid var(--line-strong);
  padding: 16px 0 20px;
  box-shadow: var(--shadow-overlay);
}
.ts-tray__grid {
  display: grid;
  grid-template-columns: repeat(5, minmax(0, 1fr));
  gap: 12px;
}

.ts-mcard {
  display: grid;
  gap: 10px;
  padding: 8px;
  border-radius: 14px;
  border: 1px solid var(--line-strong);
  background: var(--surface-elevated);
  color: var(--ink);
  text-align: left;
  cursor: pointer;
  transition: transform 180ms var(--ts-ease), border-color 180ms var(--ts-ease), box-shadow 180ms var(--ts-ease);
}
@media (hover: hover) and (pointer: fine) {
  .ts-mcard:hover {
    transform: translateY(-2px);
    border-color: var(--ink);
    box-shadow: var(--shadow-card);
  }
  .ts-mcard:hover .vm { transform: scale(1.04); }
  .ts-mcard:hover .ts-mcard__arr { transform: translateX(3px); color: var(--cobalt); }
}
.ts-mcard:active { transform: scale(0.985); }

.ts-mcard__vis {
  height: 76px;
  border-radius: 10px;
  border: 1px solid var(--line);
  background: var(--surface);
  display: grid;
  place-items: center;
  overflow: hidden;
  padding: 10px;
}
.ts-mcard__vis--sm { height: 60px; padding: 8px; }
.ts-mcard__vis--cobalt { background: color-mix(in srgb, var(--cobalt) 8%, var(--surface)); }
.ts-mcard__vis--sun { background: color-mix(in srgb, var(--accent) 16%, var(--surface)); }
.ts-mcard__vis--dark { background: #111114; color: #F5F2EA; border-color: rgba(255,255,255,0.12); }

.vm { transition: transform 280ms var(--ts-ease); width: 100%; }
.vm--rise {
  display: grid;
  gap: 5px;
  max-width: 112px;
}
.vm__pill { width: 38px; height: 8px; border-radius: 99px; background: var(--cobalt); }
.vm__bar { height: 6px; border-radius: 3px; background: var(--ink); opacity: 0.78; }
.vm__bar--lg { width: 92%; }
.vm__bar--sm { width: 62%; opacity: 0.35; }
.vm__dots { display: flex; gap: 4px; margin-top: 2px; }
.vm__dots i { width: 10px; height: 10px; border-radius: 50%; background: var(--accent); display: block; }

.vm--svg { width: 100%; height: 48px; color: var(--ink); }

.vm--film {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 6px;
}
.vm__play {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  background: #FFD43B;
  color: #111114;
  display: grid;
  place-items: center;
}
.vm__lang {
  font: 600 9.5px/1 var(--font-mono);
  letter-spacing: 0.08em;
  color: #CECCC4;
}

.vm--diff { display: grid; gap: 5px; max-width: 112px; }
.vm__diff-r { height: 7px; border-radius: 3px; }
.vm__diff-r--del { width: 88%; background: color-mix(in srgb, var(--danger) 55%, transparent); }
.vm__diff-r--add { width: 76%; background: color-mix(in srgb, var(--green) 70%, transparent); }
.vm__diff-r--short { width: 52%; background: var(--line-strong); }

.vm--games { display: flex; justify-content: center; gap: 4px; }
.vm__tile {
  width: 24px;
  height: 28px;
  border-radius: 6px;
  background: var(--surface-elevated);
  border: 1px solid var(--line-strong);
  font: 700 12px/26px var(--font-mono);
  text-align: center;
  color: var(--ink);
}
.vm__tile--y { background: var(--accent); color: var(--accent-ink); border-color: var(--accent-strong); }

.ts-mcard__body {
  display: grid;
  gap: 3px;
  padding: 0 4px 4px;
}
.ts-mcard__top {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: 6px;
}
.ts-mcard__top strong,
.ts-mcard__body strong {
  font: 600 14px/1.2 var(--font-ui);
  color: var(--ink);
}
.ts-mcard__cnt {
  font: 500 11px/1 var(--font-mono);
  color: var(--muted);
  white-space: nowrap;
}
.ts-mcard__foot {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 6px;
  font: 400 12.5px/1.3 var(--font-ui);
  color: var(--ink-soft);
}
.ts-mcard__arr {
  width: 13px;
  height: 13px;
  flex: none;
  color: var(--muted);
  transition: transform 180ms var(--ts-ease), color 180ms var(--ts-ease);
}

/* ── Mobile Menu Button & Visual Sheet ──────────────────────────────────── */
.ts-nav__menu-btn {
  display: none;
  width: 44px;
  height: 44px;
  border: 1px solid var(--line-strong);
  border-radius: 10px;
  background: var(--surface-elevated);
  color: var(--ink);
  align-items: center;
  justify-content: center;
  cursor: pointer;
}
.ts-nav__burger {
  position: relative;
  width: 18px;
  height: 2px;
  background: currentColor;
  transition: background-color 150ms ease;
}
.ts-nav__burger::before,
.ts-nav__burger::after {
  content: "";
  position: absolute;
  left: 0;
  width: 18px;
  height: 2px;
  background: currentColor;
  transition: transform 200ms var(--ts-ease);
}
.ts-nav__burger::before { top: -5px; }
.ts-nav__burger::after { top: 5px; }
.ts-nav__burger.is-open { background: transparent; }
.ts-nav__burger.is-open::before { transform: translateY(5px) rotate(45deg); }
.ts-nav__burger.is-open::after { transform: translateY(-5px) rotate(-45deg); }

.ts-nav__sheet {
  position: fixed;
  inset: var(--ts-nav-h) 0 0 0;
  background: var(--paper);
  border-top: 1px solid var(--line-strong);
  padding: 16px 0 28px;
  z-index: 49;
  overflow-y: auto;
}
.ts-nav__sheet-in {
  display: grid;
  gap: 14px;
}
.ts-nav__sheet-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
}
.ts-mcard--mobile { padding: 8px; gap: 8px; }
.ts-mcard--mobile .ts-mcard__body { padding: 0 2px 2px; gap: 2px; }
.ts-mcard__desc-sm,
.ts-mcard__arr-sm { display: none; }
.ts-mcard--mobile:last-child:nth-child(odd) {
  grid-column: 1 / -1;
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 8px 14px 8px 8px;
}
.ts-mcard--mobile:last-child:nth-child(odd) .ts-mcard__vis--sm {
  width: 116px;
  height: 60px;
  flex: none;
}
.ts-mcard--mobile:last-child:nth-child(odd) .ts-mcard__body {
  flex: 1;
  min-width: 0;
  padding: 0;
  gap: 3px;
}
.ts-mcard--mobile:last-child:nth-child(odd) .ts-mcard__desc-sm {
  display: block;
  font: 400 12px/1.3 var(--font-ui);
  color: var(--ink-soft);
  margin-top: 2px;
}
.ts-mcard--mobile:last-child:nth-child(odd) .ts-mcard__arr-sm {
  display: block;
  width: 15px;
  height: 15px;
  flex: none;
  color: var(--muted);
}
.ts-nav__sheet-faq {
  display: flex;
  align-items: center;
  justify-content: space-between;
  min-height: 48px;
  padding: 0 14px;
  border-radius: 12px;
  border: 1px solid var(--line-strong);
  background: var(--surface-elevated);
  color: var(--ink);
  font: 500 15px/1 var(--font-ui);
  text-decoration: none;
}
.ts-nav__sheet-faq :deep(.ps-icon) { width: 15px; height: 15px; }
.ts-nav__sheet-cta { width: 100%; height: 48px; }

/* Transitions */
.ts-tray-enter-active, .ts-tray-leave-active {
  transition: opacity 180ms var(--ts-ease), transform 200ms var(--ts-ease);
}
.ts-tray-enter-from, .ts-tray-leave-to {
  opacity: 0;
  transform: translateY(-8px);
}
.ts-sheet-enter-active, .ts-sheet-leave-active {
  transition: opacity 200ms var(--ts-ease), transform 240ms var(--ts-ease);
}
.ts-sheet-enter-from, .ts-sheet-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}

@media (max-width: 1060px) {
  .ts-tray__grid { grid-template-columns: repeat(3, minmax(0, 1fr)); }
}
@media (max-width: 960px) {
  .ts-nav__links { display: none; }
  .ts-nav__kbd { display: none; }
  .ts-nav__icon { padding: 0; width: 44px; height: 44px; }
  .ts-nav__menu-btn { display: inline-flex; }
}
@media (max-width: 560px) {
  .ts-nav__cta:not(.ts-nav__sheet-cta) { display: none; }
  .ts-nav__brand :deep(.wm__word) { font-size: 20px; }
  .ts-nav__brand :deep(.wm__mark) { width: 22px; height: 22px; }
}
@media (max-width: 380px) {
  .ts-nav__wrap { gap: 6px; padding-inline: 12px; }
  .ts-nav__brand :deep(.wm__word) { font-size: 16.5px; }
  .ts-nav__brand :deep(.wm__mark) { width: 20px; height: 20px; }
  .ts-nav__actions { gap: 4px; }
  .ts-nav__icon,
  .ts-nav__menu-btn {
    width: 36px;
    height: 36px;
    min-width: 36px;
    border-radius: 9px;
  }
  .ts-mcard--mobile:last-child:nth-child(odd) .ts-mcard__vis--sm { width: 96px; }
}
@media (prefers-reduced-motion: reduce) {
  .ts-tray-enter-active, .ts-tray-leave-active, .ts-sheet-enter-active, .ts-sheet-leave-active { transition: none; }
}
html[data-reduce-motion="on"] .ts-tray-enter-active,
html[data-reduce-motion="on"] .ts-tray-leave-active,
html[data-reduce-motion="on"] .ts-sheet-enter-active,
html[data-reduce-motion="on"] .ts-sheet-leave-active {
  transition: none;
}
</style>
