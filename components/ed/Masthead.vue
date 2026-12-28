<script setup lang="ts">
import { useThemeStore } from '~/stores/theme'
import { playPress } from '~/utils/pressSound'
import { haptic } from '~/utils/haptic'

const theme = useThemeStore()
const { panelOpen, togglePanel } = useSiteSettings()
const indexOpen = useState<boolean>('dp-index-open', () => false)

const aboutOpen = useState<boolean>('dp-about-open', () => false)
function onOpenAbout() {
  aboutOpen.value = true
  playPress('tap')
  haptic(6)
}

const isMac = ref(false)
onMounted(() => {
  try {
    isMac.value = /Mac|iPhone|iPad|iPod/i.test(navigator.platform || navigator.userAgent)
  } catch {
    /* ignore */
  }
})

function onToggleTheme() {
  theme.toggle()
  playPress('toggle')
  haptic(8)
}
function onToggleSettings() {
  togglePanel()
  playPress('tap')
  haptic(6)
}
function onOpenSearch() {
  indexOpen.value = true
  playPress('tap')
  haptic(6)
}
</script>

<template>
  <header class="bw-nav">
    <div class="ts-wrap bw-nav__in">
      <a href="#main" class="bw-nav__skip">Skip to videos</a>

      <NuxtLink to="/" class="bw-nav__brand" aria-label="Entertrainer home">
        <EdWordmark variant="full" :size="24" />
      </NuxtLink>

      <div class="bw-nav__actions">
        <button type="button" class="bw-nav__btn bw-nav__about" aria-haspopup="dialog" @click="onOpenAbout">About</button>

        <button
          type="button"
          class="bw-nav__btn"
          aria-label="Search videos"
          @click="onOpenSearch"
        >
          <EdSignalIcon name="search" />
          <kbd class="bw-nav__kbd" aria-hidden="true">{{ isMac ? '⌘' : 'Ctrl' }} K</kbd>
        </button>

        <button
          type="button"
          class="bw-nav__btn bw-nav__btn--sq"
          :aria-expanded="panelOpen"
          aria-controls="site-settings-panel"
          aria-haspopup="dialog"
          :aria-label="panelOpen ? 'Close settings' : 'Open settings'"
          @click="onToggleSettings"
        >
          <EdSignalIcon name="settings" />
        </button>

        <button
          type="button"
          class="bw-nav__btn bw-nav__btn--sq"
          :aria-label="`Switch to ${theme.theme === 'dark' ? 'light' : 'dark'} mode`"
          @click="onToggleTheme"
        >
          <EdSignalIcon :name="theme.theme === 'dark' ? 'sun' : 'moon'" />
        </button>
      </div>
    </div>
  </header>
</template>

<style scoped>
.bw-nav {
  position: sticky;
  top: 0;
  z-index: 50;
  background: color-mix(in srgb, var(--paper) 90%, transparent);
  backdrop-filter: blur(14px);
  -webkit-backdrop-filter: blur(14px);
  border-bottom: 1px solid var(--line);
  padding-top: var(--safe-top);
}
.bw-nav__in {
  position: relative;
  height: var(--ts-nav-h);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}
.bw-nav__skip {
  position: absolute;
  left: 0;
  top: 10px;
  z-index: 60;
  transform: translateY(-220%);
  min-height: 40px;
  padding: 0 14px;
  display: inline-flex;
  align-items: center;
  border-radius: 8px;
  background: var(--ink);
  color: var(--paper);
  font: 600 13px/1 var(--font-ui);
  text-decoration: none;
}
.bw-nav__skip:focus-visible { transform: none; }
.bw-nav__brand {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  text-decoration: none;
  flex: none;
  transition: opacity 160ms ease;
}
.bw-nav__brand:hover { opacity: 0.78; }
.bw-nav__actions {
  display: flex;
  align-items: center;
  gap: 8px;
}
.bw-nav__btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  height: 40px;
  min-width: 40px;
  padding: 0 12px;
  border: 1px solid var(--line-strong);
  border-radius: 999px;
  background: transparent;
  color: var(--ink);
  cursor: pointer;
  transition: border-color 150ms ease, background-color 150ms ease, transform 120ms ease;
}
.bw-nav__btn--sq { padding: 0; width: 40px; }
.bw-nav__about { font: 600 13px/1 var(--font-ui); }
@media (hover: hover) and (pointer: fine) {
  .bw-nav__btn:hover {
    border-color: var(--ink);
    background: color-mix(in srgb, var(--ink) 6%, transparent);
  }
}
.bw-nav__btn:active { transform: scale(0.95); }
.bw-nav__btn :deep(.ps-icon) { width: 15px; height: 15px; }
.bw-nav__kbd {
  font: 500 10.5px/1 var(--font-mono);
  color: var(--muted);
  white-space: nowrap;
}
@media (max-width: 640px) {
  .bw-nav__kbd { display: none; }
  .bw-nav__btn { padding: 0; width: 44px; height: 44px; min-width: 44px; }
  .bw-nav__about { width: auto; padding: 0 11px; }
}
@media (max-width: 430px) {
  .bw-nav__in { gap: 6px; }
  .bw-nav__actions { gap: 4px; }
  .bw-nav__brand :deep(.wm__word) { font-size: 19px; }
  .bw-nav__btn { width: 36px; height: 40px; min-width: 36px; }
  .bw-nav__about { width: auto; padding: 0 8px; }
  .bw-nav__brand :deep(.wm__mark) { display: none; }
}
</style>
