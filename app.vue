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

/** The world behind every page. Film pages pull it to their own stop. */
const slug = computed(() => (r.path.startsWith('/elevate/') ? String(r.params.slug ?? '') : undefined))
const worldReady = ref(false)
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
    <EdPreloader v-if="showPreloader" :world-ready="worldReady" @complete="onPreloaderComplete" />
    <EdSnakeWorld :slug="slug" :veiled="r.path !== '/' || showPreloader" @ready="worldReady = true" />
    <main id="main" tabindex="-1">
      <NuxtPage />
    </main>
  </div>
</template>

<style>
:root {
  --ts-ease: cubic-bezier(0.2, 0.8, 0.2, 1);
  --ts-ease-enter: cubic-bezier(0.22, 1, 0.36, 1);
}

html.pl-skip .preloader { display: none !important; }
html, body { overflow: hidden; background: #a3b2bb; }

#app-root {
  position: fixed;
  inset: 0;
  color: #17181b;
  background: linear-gradient(#8496a2, #b4c1c9 62%, #aab8c0);
}
/* Pages float above the scene; the empty home page lets touches through. */
#main { position: relative; z-index: 1; }

/* A film opens as mist closing in, never as a cut. */
.veil-enter-active { transition: opacity 700ms ease; }
.veil-leave-active { transition: opacity 420ms ease; }
.veil-enter-from, .veil-leave-to { opacity: 0; }
</style>
