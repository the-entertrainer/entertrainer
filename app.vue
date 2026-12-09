<script setup lang="ts">
import { useThemeStore } from '~/stores/theme'
import { usePreferencesStore } from '~/stores/preferences'
import { useKeyboardShortcuts } from '~/composables/useKeyboardShortcuts'
import { useMotionEngine } from '~/composables/useMotionEngine'

const route = useRoute()
const theme = useThemeStore()
const prefs = usePreferencesStore()

const isApp = computed(() =>
  route.path === '/'
  || route.path.startsWith('/elevate')
  || route.path.startsWith('/empower')
  || route.path.startsWith('/engage')
)

const isElevate = computed(() => route.path.startsWith('/elevate'))
const pageTitle = computed(() => {
  if (route.path.startsWith('/elevate')) return 'Elevate · Entertrainer'
  if (route.path.startsWith('/empower')) return 'Empower · Entertrainer'
  if (route.path.startsWith('/engage')) return 'Engage · Entertrainer'
  return 'Entertrainer'
})

useHead(() => ({
  title: pageTitle.value,
  htmlAttrs: {
    'data-theme': theme.theme,
    'data-reduce-motion': prefs.reduceMotion ? 'on' : 'off'
  },
  bodyAttrs: {
    class: isApp.value ? 'is-app' : undefined
  }
}))

useKeyboardShortcuts()
useMotionEngine()

const preloaderDone = ref(false)
const showPreloader = ref(true)

onMounted(() => {
  theme.init()
  prefs.init()
  if (typeof sessionStorage !== 'undefined' && sessionStorage.getItem('ent-preloaded') === '1') {
    showPreloader.value = false
    preloaderDone.value = true
  }
})

function onPreloaderDone() {
  preloaderDone.value = true
  showPreloader.value = false
  try {
    sessionStorage.setItem('ent-preloaded', '1')
  } catch {
    // ignore storage limits
  }
}
</script>

<template>
  <div class="site" :class="{ 'site--elevate': isElevate }">
    <BrandPreloader v-if="showPreloader" @done="onPreloaderDone" />
    <EdMasthead />
    <main id="main" class="site__main" tabindex="-1">
      <NuxtPage />
    </main>
    <EdSiteSettingsPanel />
    <EdIndexOverlay />
  </div>
</template>

<style>
.site {
  min-height: 100svh;
  display: flex;
  flex-direction: column;
  background: var(--paper);
  color: var(--ink);
}
.site--elevate {
  background: #0D0D10;
  color: #F7F1E4;
}
.site__main {
  flex: 1 1 auto;
  min-width: 0;
}
</style>
