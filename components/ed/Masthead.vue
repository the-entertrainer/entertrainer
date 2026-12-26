<script setup lang="ts">
import { useThemeStore } from '~/stores/theme'

const route = useRoute()
const theme = useThemeStore()
const { panelOpen, togglePanel } = useSiteSettings()
const indexOpen = useState<boolean>('dp-index-open', () => false)
const isMac = ref(false)

const isSubpage = computed(() => route.path !== '/')

onMounted(() => {
  isMac.value = /Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent)
})
</script>

<template>
  <header class="mh">
    <a class="mh__skip" href="#main">Skip to content</a>

    <div class="mh__bar">
      <NuxtLink to="/" class="mh__brand" aria-label="Entertrainer, home">
        <EdWordmark variant="full" :size="32" />
      </NuxtLink>

      <nav class="mh__nav" aria-label="Primary sections">
        <NuxtLink to="/elevate" class="mh__link" :class="{ 'is-active': route.path.startsWith('/elevate') }">Elevate</NuxtLink>
        <NuxtLink to="/empower" class="mh__link" :class="{ 'is-active': route.path.startsWith('/empower') }">Empower</NuxtLink>
        <NuxtLink to="/engage" class="mh__link" :class="{ 'is-active': route.path.startsWith('/engage') }">Engage</NuxtLink>
      </nav>

      <div class="mh__end">
        <NuxtLink v-if="isSubpage" to="/" class="mh__home" aria-label="Back to Home">
          <svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true">
            <path d="M15 18l-6-6 6-6" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
          <span>Home</span>
        </NuxtLink>

        <button
          type="button"
          class="mh__search u-icon-btn"
          aria-haspopup="dialog"
          :aria-expanded="indexOpen"
          aria-label="Search the site"
          aria-keyshortcuts="Control+K Meta+K /"
          @click="indexOpen = true"
        >
          <EdSignalIcon name="search" />
          <kbd class="mh__kbd" aria-hidden="true">{{ isMac ? '⌘' : 'Ctrl' }} K</kbd>
        </button>

        <button
          type="button"
          class="mh__icon mh__icon--settings u-icon-btn"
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
          class="mh__icon mh__icon--theme u-icon-btn"
          :aria-label="`Switch to ${theme.theme === 'dark' ? 'light' : 'dark'} mode`"
          @click="theme.toggle()"
        >
          <EdSignalIcon :name="theme.theme === 'dark' ? 'sun' : 'moon'" />
        </button>
      </div>
    </div>
  </header>
</template>

<style scoped>
.mh {
  position: sticky;
  top: 0;
  z-index: var(--z-chrome);
  background: color-mix(in srgb, var(--paper) 94%, transparent);
  backdrop-filter: saturate(1.1) blur(12px);
  -webkit-backdrop-filter: saturate(1.1) blur(12px);
  border-bottom: 1px solid color-mix(in srgb, var(--ink) 14%, transparent);
  padding-top: var(--safe-top);
}

.mh { --icon: 44px; }
.mh__skip {
  position: absolute;
  left: 12rem;
  top: 12rem;
  z-index: 2;
  transform: translateY(-200%);
  background: var(--ink);
  color: var(--paper);
  padding: 13rem 16rem; min-height: 44px; display: inline-flex; align-items: center;
  border-radius: var(--radius-s);
  font-size: 14rem;
  font-weight: 700;
}
.mh__skip:focus-visible { transform: none; }

.mh__bar {
  max-width: var(--shell-max);
  margin: 0 auto;
  min-height: 58px;
  padding: 0 var(--shell-gutter);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.mh__brand { display: inline-flex; flex: none; align-items: center; min-height: 44px; }
.mh__brand :deep(svg) { transition: transform var(--dur-mid) var(--ease-spring); }
@media (hover: hover) { .mh__brand:hover :deep(svg) { transform: translateY(-1px); } }

.mh__nav {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  margin-left: 12px;
}
.mh__link {
  display: inline-flex;
  align-items: center;
  height: 36px;
  padding: 0 13px;
  border-radius: var(--r-pill);
  border: 1px solid transparent;
  font: 600 13px/1 var(--font-ui);
  color: var(--ink-soft);
  text-decoration: none;
  transition: color 0.16s ease, background-color 0.16s ease, border-color 0.16s ease;
}
.mh__link:hover {
  color: var(--ink);
  background: var(--surface-elevated);
  border-color: var(--line-strong);
}
.mh__link.is-active {
  color: var(--accent-ink);
  background: var(--accent);
  border-color: var(--accent);
}
@media (max-width: 780px) {
  .mh__nav { display: none; }
}

.mh__end {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-left: auto;
}

.mh__home {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  height: var(--icon);
  padding: 0 13px 0 9px;
  border: 1px solid var(--line-strong);
  border-radius: var(--r-pill);
  background: var(--surface-elevated);
  color: var(--ink);
  font: 600 12.5px/1 var(--font-ui);
  text-decoration: none;
  transition: background-color 0.16s ease, border-color 0.16s ease;
}
@media (hover: hover) {
  .mh__home:hover {
    background: var(--surface);
    border-color: var(--ink);
  }
}

.mh__search {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  height: var(--icon);
  min-width: var(--icon);
  padding: 0 12px;
  border: 1px solid var(--line-strong);
  border-radius: var(--r-pill);
  background: var(--surface-elevated);
  color: var(--ink);
  font: 500 11px/1 var(--font-mono);
  transition: background var(--dur-fast) var(--ease-out), border-color 0.16s ease, transform var(--dur-tap) var(--ease-out);
}
.mh__search :deep(.ps-icon) { width: 16px; height: 16px; }
.mh__kbd {
  font: 500 10px/1 var(--font-mono);
  padding: 2px 6px;
  border: 1px solid var(--line-strong);
  border-radius: 5px;
  color: var(--muted);
  white-space: nowrap;
}
@media (hover: hover) { .mh__search:hover { background: var(--surface); border-color: var(--ink); } }
.mh__search:active { transform: scale(.96); }
@media (max-width: 860px) {
  .mh { --icon: 44px; }
  .mh__kbd { display: none; }
  .mh__search { padding: 0; width: var(--icon); }
}

.mh__icon {
  width: var(--icon);
  height: var(--icon);
  flex: none;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border: 1px solid var(--line-strong);
  border-radius: var(--r-pill);
  background: var(--surface-elevated);
  color: var(--ink);
  transition: background var(--dur-fast) var(--ease-out), border-color 0.16s ease, transform var(--dur-fast) var(--ease-spring);
}
@media (hover: hover) { .mh__icon:hover { background: var(--surface); border-color: var(--ink); } }
.mh__icon:active { transform: scale(.94); }
.mh__icon[aria-expanded="true"] { background: var(--accent); color: var(--accent-ink); border-color: var(--accent); }

@media (max-width: 520px) {
  .mh__brand :deep(.wm__word) { font-size: 22px; }
  .mh__brand :deep(.wm__mark) { width: 24px; height: 24px; }
}
</style>
