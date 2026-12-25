<script setup lang="ts">
import { useThemeStore } from '~/stores/theme'

const route = useRoute()
const theme = useThemeStore()
const { panelOpen, togglePanel } = useSiteSettings()
const indexOpen = useState<boolean>('dp-index-open', () => false)
const scrolled = ref(false)
const mobileNavOpen = ref(false)
const isMac = ref(false)

const NAV_ITEMS = [
  { label: 'Elevate', to: '/elevate' },
  { label: 'Empower', to: '/empower' },
  { label: 'Engage', to: '/engage' }
]

const isDark = computed(() => theme.theme === 'dark')
const isActive = (path: string) => route.path === path || route.path.startsWith(`${path}/`)
const onScroll = () => { scrolled.value = window.scrollY > 36 }

watch(() => route.path, () => { mobileNavOpen.value = false })

onMounted(() => {
  isMac.value = /Mac|iPhone|iPad/.test(navigator.platform || navigator.userAgent)
  onScroll()
  window.addEventListener('scroll', onScroll, { passive: true })
})
onBeforeUnmount(() => {
  window.removeEventListener('scroll', onScroll)
})
</script>

<template>
  <header class="mh" :class="{ 'is-scrolled': scrolled, 'is-dark': isDark }">
    <a class="mh__skip" href="#main">Skip to content</a>

    <div class="mh__bar">
      <NuxtLink to="/" class="mh__brand" aria-label="Entertrainer, home">
        <EdWordmark variant="full" :size="28" />
      </NuxtLink>

      <nav class="mh__nav" aria-label="Primary studio sections">
        <NuxtLink
          v-for="item in NAV_ITEMS"
          :key="item.to"
          :to="item.to"
          class="mh__link"
          :class="{ 'is-active': isActive(item.to) }"
        >
          {{ item.label }}
        </NuxtLink>
      </nav>

      <div class="mh__end">
        <button
          type="button"
          class="mh__menu-btn"
          :aria-expanded="mobileNavOpen"
          aria-controls="mobile-nav-drawer"
          aria-label="Toggle navigation menu"
          @click="mobileNavOpen = !mobileNavOpen"
        >
          <span>Menu</span>
        </button>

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
          class="mh__icon u-icon-btn"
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
          class="mh__icon u-icon-btn"
          :aria-label="`Switch to ${isDark ? 'light' : 'dark'} mode`"
          @click="theme.toggle()"
        >
          <EdSignalIcon :name="isDark ? 'sun' : 'moon'" />
        </button>
      </div>
    </div>

    <nav v-show="mobileNavOpen" id="mobile-nav-drawer" class="mh__drawer" aria-label="Mobile studio sections">
      <NuxtLink
        v-for="item in NAV_ITEMS"
        :key="item.to"
        :to="item.to"
        class="mh__drawer-link"
        :class="{ 'is-active': isActive(item.to) }"
      >
        {{ item.label }}
      </NuxtLink>
    </nav>
  </header>
</template>

<style scoped>
.mh {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: var(--z-chrome);
  padding: calc(10px + var(--safe-top, 0px)) clamp(10px, 2.5vw, 24px) 0;
  pointer-events: none;
}

.mh__skip {
  position: fixed;
  left: 12px;
  top: 12px;
  z-index: 9999;
  transform: translateY(-220%);
  background: var(--ink);
  color: var(--paper);
  padding: 12px 16px;
  border-radius: 999px;
  font: 700 13px/1 var(--font-ui);
  pointer-events: auto;
}
.mh__skip:focus-visible { transform: none; }

.mh__bar {
  pointer-events: auto;
  max-width: 1280px;
  margin: 0 auto;
  min-height: 52px;
  padding: 4px 6px 4px 12px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  border-radius: 999px;
  border: 1px solid rgba(17, 17, 20, 0.14);
  background: rgba(250, 249, 245, 0.72);
  color: #111114;
  backdrop-filter: blur(18px) saturate(1.45);
  -webkit-backdrop-filter: blur(18px) saturate(1.45);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.08);
  transition: background-color 0.25s ease, border-color 0.25s ease, box-shadow 0.25s ease;
}

.mh.is-scrolled .mh__bar {
  background: rgba(250, 249, 245, 0.9);
  border-color: rgba(17, 17, 20, 0.2);
}

.mh.is-dark .mh__bar {
  border-color: rgba(255, 255, 255, 0.16);
  background: rgba(9, 9, 12, 0.66);
  color: #f5f2ea;
  box-shadow: 0 12px 36px rgba(0, 0, 0, 0.45);
}

.mh.is-dark.is-scrolled .mh__bar {
  background: rgba(9, 9, 12, 0.88);
  border-color: rgba(255, 255, 255, 0.22);
}

.mh__brand {
  display: inline-flex;
  align-items: center;
  flex: none;
  min-height: 44px;
  padding-inline: 2px 4px;
}

.mh__nav {
  display: flex;
  align-items: center;
  gap: 4px;
  padding: 3px;
  border-radius: 999px;
  background: rgba(17, 17, 20, 0.06);
}
.mh.is-dark .mh__nav { background: rgba(255, 255, 255, 0.08); }

.mh__link {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 36px;
  padding: 0 14px;
  border-radius: 999px;
  color: inherit;
  opacity: 0.78;
  font: 600 12.5px/1 var(--font-ui);
  letter-spacing: -0.01em;
  text-decoration: none;
  transition: opacity 0.18s ease, background-color 0.18s ease;
}
.mh__link:hover { opacity: 1; }
.mh__link.is-active {
  opacity: 1;
  background: #111114;
  color: #ffd43b;
}
.mh.is-dark .mh__link.is-active {
  background: #ffd43b;
  color: #111114;
}

.mh__end {
  display: flex;
  align-items: center;
  gap: 2px;
}

.mh__menu-btn {
  display: none;
  align-items: center;
  justify-content: center;
  min-height: 36px;
  padding: 0 11px;
  border-radius: 999px;
  border: 1px solid color-mix(in srgb, currentColor 20%, transparent);
  background: transparent;
  color: inherit;
  font: 600 11.5px/1 var(--font-ui);
  cursor: pointer;
}

.mh__search,
.mh__icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  height: 40px;
  min-width: 40px;
  padding: 0 9px;
  border-radius: 999px;
  border: 1px solid transparent;
  background: transparent;
  color: inherit;
  cursor: pointer;
  transition: background-color 0.18s ease;
}
.mh__search:hover,
.mh__icon:hover { background: color-mix(in srgb, currentColor 10%, transparent); }
.mh__search :deep(.ps-icon),
.mh__icon :deep(.ps-icon) { width: 17px; height: 17px; }

.mh__kbd {
  font: 600 10px/1 var(--font-mono);
  padding: 3px 6px;
  border-radius: 6px;
  border: 1px solid color-mix(in srgb, currentColor 20%, transparent);
  opacity: 0.78;
}

.mh__drawer {
  pointer-events: auto;
  margin: 8px auto 0;
  max-width: 440px;
  padding: 8px;
  border-radius: 18px;
  border: 1px solid rgba(17, 17, 20, 0.16);
  background: rgba(250, 249, 245, 0.94);
  backdrop-filter: blur(18px);
  -webkit-backdrop-filter: blur(18px);
  box-shadow: 0 16px 40px rgba(0, 0, 0, 0.16);
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 6px;
}
.mh.is-dark .mh__drawer {
  border-color: rgba(255, 255, 255, 0.16);
  background: rgba(12, 12, 16, 0.94);
  color: #f5f2ea;
}
.mh__drawer-link {
  display: grid;
  place-items: center;
  min-height: 44px;
  border-radius: 12px;
  font: 700 13px/1 var(--font-ui);
  color: inherit;
  text-decoration: none;
  background: color-mix(in srgb, currentColor 6%, transparent);
}
.mh__drawer-link.is-active {
  background: #ffd43b;
  color: #111114;
}

@media (max-width: 720px) {
  .mh__nav { display: none; }
  .mh__kbd { display: none; }
  .mh__menu-btn { display: inline-flex; padding: 0 9px; min-height: 34px; font-size: 11px; }
  .mh__bar { padding: 3px 6px 3px 10px; min-height: 46px; gap: 4px; overflow: hidden; }
  .mh__brand { min-height: 38px; padding-inline: 0; flex-shrink: 1; min-width: 0; overflow: hidden; }
  .mh__brand :deep(.wm) { transform: scale(0.84); transform-origin: left center; }
  .mh__end { gap: 2px; flex: none; }
  .mh__search, .mh__icon { height: 36px; width: 34px; min-width: 34px; padding: 0; }
}
</style>
