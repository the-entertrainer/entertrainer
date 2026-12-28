<script setup lang="ts">
import { getSocialImage, getSocialPreview, SITE_URL } from '~/content/social-previews'

const r = useRoute()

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
  if (showPreloader.value && !shouldRunPreloader(r.path)) showPreloader.value = false
})
</script>

<template>
  <div id="app-root">
    <EdPreloader v-if="showPreloader" @complete="onPreloaderComplete" />
    <!-- One living scene for the whole site; pages open inside it. -->
    <EdSnakeSpaceScene v-if="r.path !== '/journey'" :veiled="r.path !== '/' || aboutOpen" @open-about="aboutOpen = true" />
    <main id="main" tabindex="-1">
      <NuxtPage />
    </main>
    <EdAboutModal :open="aboutOpen" @close="aboutOpen = false" />
  </div>
</template>

<style>
:root {
  --ts-ease: cubic-bezier(0.2, 0.8, 0.2, 1);
  --ts-ease-enter: cubic-bezier(0.22, 1, 0.36, 1);
}

html.pl-skip .preloader { display: none !important; }
html, body { overflow: hidden; }

#app-root {
  position: fixed;
  inset: 0;
  color: var(--ink);
}
/* Pages float above the scene; the empty home page lets touches through. */
#main { position: relative; z-index: 1; }
</style>
