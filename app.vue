<script setup lang="ts">
import { useThemeStore } from '~/stores/theme'
import { getSocialImage, getSocialPreview, SITE_URL } from '~/content/social-previews'

const r = useRoute()
const theme = useThemeStore()
const siteSettings = useSiteSettings()

const PRELOADER_DONE_KEY = 'entertrainer.preloader-done'
function shouldRunPreloader(path: string) {
  if (path !== '/') return false
  if (import.meta.client) {
    try {
      if (sessionStorage.getItem(PRELOADER_DONE_KEY) === '1') return false
    } catch {
      /* private mode / blocked storage */
    }
  }
  return true
}

const aboutOpen = useState<boolean>('dp-about-open', () => false)
const showPreloader = useState<boolean>('dp-preloader', () => r.path === '/')
function onPreloaderComplete() {
  showPreloader.value = false
  if (!import.meta.client) return
  try {
    sessionStorage.setItem(PRELOADER_DONE_KEY, '1')
  } catch {
    /* ignore */
  }
}

const socialPreview = computed(() => getSocialPreview(r.path))
const socialImage = computed(() => getSocialImage(socialPreview.value))

useSeoMeta({
  title: () => socialPreview.value.title,
  description: () => socialPreview.value.description,
  ogType: () => socialPreview.value.type ?? 'website',
  ogTitle: () => socialPreview.value.title,
  ogDescription: () => socialPreview.value.description,
  ogUrl: () => `${SITE_URL}${r.path}`,
  ogImage: () => socialImage.value,
  ogImageAlt: () => socialPreview.value.imageAlt ?? `Entertrainer: ${socialPreview.value.title}`,
  twitterCard: 'summary_large_image',
  twitterTitle: () => socialPreview.value.title,
  twitterDescription: () => socialPreview.value.description,
  twitterImage: () => socialImage.value,
  twitterImageAlt: () => socialPreview.value.imageAlt ?? `Entertrainer: ${socialPreview.value.title}`
})

useHead({
  link: () => [{ key: 'canonical', rel: 'canonical', href: `${SITE_URL}${r.path}` }]
})

onMounted(() => {
  theme.init()
  siteSettings.hydrate()
  if (showPreloader.value && !shouldRunPreloader(r.path)) showPreloader.value = false
})
onBeforeUnmount(() => theme.dispose())
</script>

<template>
  <div id="app-root">
    <EdPreloader v-if="showPreloader" @complete="onPreloaderComplete" />
    <EdSettingsPanel />
    <div class="dp-site">
      <EdMasthead />
      <main id="main" tabindex="-1">
        <NuxtPage />
      </main>
      <EdFooter v-if="r.path !== '/'" />
    </div>
    <EdIndexPalette />
    <EdAboutModal :open="aboutOpen" @close="aboutOpen = false" />
  </div>
</template>

<style>
:root {
  --ts-gut: clamp(20px, 5.55vw, 80px);
  --ts-wrap: min(calc(100% - 2 * var(--ts-gut)), 1280px);
  --ts-nav-h: 64px;
  --ts-ease: cubic-bezier(0.2, 0.8, 0.2, 1);
  --ts-ease-enter: cubic-bezier(0.22, 1, 0.36, 1);
}
@media (max-width: 760px) {
  :root {
    --ts-gut: 18px;
    --ts-nav-h: 58px;
  }
}

html.pl-skip .preloader { display: none !important; }

#app-root {
  min-height: 100svh;
  background: var(--paper);
  color: var(--ink);
  display: flex;
  flex-direction: column;
}
#main {
  flex: 1;
}
.ts-wrap {
  width: var(--ts-wrap);
  margin-inline: auto;
}
</style>
