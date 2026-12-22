<script setup lang="ts">
// Design reminder — The Learning Atlas course is a self-contained, evidence-led player.
import { useThemeStore } from '~/stores/theme'
import { getSocialImage, getSocialPreview, SITE_URL } from '~/content/social-previews'

/**
 * The publication shell.
 *
 * Masthead at the top, the page in the middle, the footer at the bottom, and
 * an ordinary document scroll through all three. The previous shell was built
 * around a WebGL front page: a preloader gate, a floating hamburger, a section
 * ladder, and every interior route rendered `position: fixed` with its own
 * scroll container. That is the right architecture for a stage and the wrong
 * one for a publication — it meant no page could be longer than the viewport
 * without inventing its own scrolling, and the browser's own scroll
 * restoration, find-in-page and anchor links all had to be worked around.
 *
 * Two kinds of route render without the chrome: the self-contained artifacts
 * (the fifteen lab sketches, the glass lab) and the Strong module, which is a
 * course with its own player bar and its own exit. Wrapping either in a
 * masthead would be putting a magazine spine on a thing that is not a page.
 * The two immersive e-learning routes use the same rule: their compact course
 * bar is the entire learning chrome, so public navigation and footer content
 * must never surround an active course screen.
 */
const r = useRoute()
const theme = useThemeStore()
const siteSettings = useSiteSettings()
/** Preloader: home `/` only, once per tab session after dismiss. */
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
// SSR-stable first value: the server cannot read sessionStorage, so both
// sides start from the path alone and the client corrects it on mount. An
// inline head script adds html.pl-skip before paint for returning visitors,
// so the gate never flashes (see nuxt.config.ts and the style block below).
const showPreloader = useState<boolean>('dp-preloader', () => r.path === '/')
function onPreloaderComplete() {
  markFreshStage()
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
const isElevateArticle = computed(() => r.path.startsWith('/elevate/') && r.path !== '/elevate/')

useSeoMeta({
  title: () => socialPreview.value.title,
  description: () => socialPreview.value.description,
  ogType: () => socialPreview.value.type ?? 'website',
  ogTitle: () => socialPreview.value.title,
  ogDescription: () => socialPreview.value.description,
  ogUrl: () => `${SITE_URL}${r.path}`,
  ogImage: () => socialImage.value,
  ogImageAlt: () => socialPreview.value.imageAlt ?? `Entertrainer preview: ${socialPreview.value.title}`,
  twitterCard: 'summary_large_image',
  twitterTitle: () => socialPreview.value.title,
  twitterDescription: () => socialPreview.value.description,
  twitterImage: () => socialImage.value,
  twitterImageAlt: () => socialPreview.value.imageAlt ?? `Entertrainer preview: ${socialPreview.value.title}`
})

useHead({
  link: () => [{ key: 'canonical', rel: 'canonical', href: `${SITE_URL}${r.path}` }]
})

// `/lab` itself is an index page and keeps the chrome; `/lab/g07` is an
// artifact and does not.
const bare = computed(() =>
  r.path.startsWith('/lab/') ||
  r.path.startsWith('/glass-lab') ||
  r.path.startsWith('/my-work/strong') ||
  r.path.startsWith('/my-work/sewa-chronicles') ||
  r.path.startsWith('/courses/ai-atlas') ||
  r.path.startsWith('/instructional-design') ||
  r.path.startsWith('/engage/read-my-mind') ||
  r.path.startsWith('/engage/astroclock') ||
  r.path.startsWith('/engage/whatto') ||
  r.path.startsWith('/engage/stack') ||
  r.path.startsWith('/engage/squash')
)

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
    <EdDailyWordSplash v-if="!bare" />
    <EdSettingsPanel />
    <div class="dp-site">
      <template v-if="bare">
        <NuxtLink v-if="!r.path.startsWith('/my-work/sewa-chronicles')" to="/" class="bare-logo" aria-label="Entertrainer home">
          <EdWordmark variant="mark" :size="30" />
        </NuxtLink>
        <NuxtPage />
      </template>

      <template v-else>
        <EdMasthead />
        <main id="main" tabindex="-1">
          <NuxtPage :transition="{ name: 'page', mode: 'out-in' }" />
        </main>
                <EdFooter />
      </template>

      <div class="u-grain" aria-hidden="true" />
    </div>
    <div class="br-progress" aria-hidden="true" />
    <div class="dp-wipe" aria-hidden="true" />
    <EdIndexPalette />
    <BrandSunCursor />
  </div>
</template>

<style>
html.pl-skip .preloader { display: none !important; }
#app-root { min-height: 100dvh; background: var(--paper); display: flex; flex-direction: column; }
#main { flex: 1; }
/* Bare routes (games, courses, artifacts) carry no masthead, so the spiral-e
   mark alone signs the page and links home. It sits on its own paper chip:
   bare routes paint their own grounds (dark games, light tools), and the
   mark must stay legible on either, in either theme. 44px touch target. */
.bare-logo {
  position: absolute;
  z-index: 40;
  top: max(12px, env(safe-area-inset-top, 0px));
  left: max(12px, env(safe-area-inset-left, 0px));
  width: 44px;
  height: 44px;
  display: grid;
  place-items: center;
  border-radius: 999px;
  background: var(--paper);
  border: 1px solid var(--line);
  box-shadow: 0 2px 10px rgba(0, 0, 0, 0.14);
  color: var(--ink);
  text-decoration: none;
}
.bare-logo:focus-visible { outline: 2px solid var(--accent-text); outline-offset: 2px; }

/* One page transition, and it is nearly nothing: a short fade with a few
   pixels of travel. A publication should feel like turning to a page, not like
   operating a machine — and every millisecond spent animating a route change
   is a millisecond the reader is looking at neither page. */
.page-enter-active { transition: opacity var(--dur-mid) var(--ease-out), transform var(--dur-mid) var(--ease-out); }
.page-leave-active { transition: opacity var(--dur-fast) var(--ease-in); }
.page-enter-from { opacity: 0; transform: translateY(var(--space-8)); }
.page-leave-to { opacity: 0; }

@media (prefers-reduced-motion: reduce) {
  .page-enter-active, .page-leave-active { transition: opacity 120ms linear; }
  .page-enter-from { transform: none; }
}
html[data-reduce-motion="on"] .page-enter-active,
html[data-reduce-motion="on"] .page-leave-active { transition: opacity 120ms linear; }
html[data-reduce-motion="on"] .page-enter-from { transform: none; }
</style>
