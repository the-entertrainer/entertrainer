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
const showPreloader = useState<boolean>('dp-preloader', () => false)
/** Where the ident's rings and wordmark sat when it ended: the home hero
 *  Flips its own rings and the masthead wordmark from these rects. */
const handoff = useState<{ rings: DOMRectLike | null; word: DOMRectLike | null } | null>('dp-handoff', () => null)
type DOMRectLike = { x: number; y: number; width: number; height: number }

function rectOf(sel: string): DOMRectLike | null {
  const el = document.querySelector(sel)
  if (!el) return null
  const b = el.getBoundingClientRect()
  if (!b.width || !b.height) return null
  return { x: b.x, y: b.y, width: b.width, height: b.height }
}

function onPreloaderComplete() {
  markFreshStage()
  if (import.meta.client) {
    handoff.value = { rings: rectOf('.preloader__rings'), word: rectOf('.preloader__brand-shell') }
  }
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
const usesFoldSheet = computed(() => r.path === '/' || r.path.startsWith('/elevate') || r.path.startsWith('/empower') || r.path === '/engage' || r.path === '/engage/')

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
    <!-- Printer marks drawn once and referenced by FoldPressSheet -->
    <svg width="0" height="0" style="position:absolute" aria-hidden="true">
      <symbol id="reg" viewBox="0 0 20 20">
        <circle cx="10" cy="10" r="5.5" fill="none" stroke="currentColor" stroke-width="1" />
        <path d="M10 0v20M0 10h20" stroke="currentColor" stroke-width="1" />
      </symbol>
      <symbol id="crop" viewBox="0 0 20 20">
        <path d="M0 15.5h12M15.5 0v12" stroke="currentColor" stroke-width="1" fill="none" />
      </symbol>
    </svg>
    <EdPreloader v-if="showPreloader" @complete="onPreloaderComplete" />
    <EdDailyWordSplash v-if="!bare && !usesFoldSheet" />
    <EdSettingsPanel v-if="!usesFoldSheet" />
    <div v-show="!showPreloader" class="dp-site" :inert="showPreloader ? '' : undefined">
      <template v-if="bare">
        <EdSeedMark class="bare-seed" :size="28" />
        <NuxtPage />
      </template>

      <template v-else>
        <EdMasthead v-if="!usesFoldSheet" />
        <main id="main" tabindex="-1">
          <NuxtPage :transition="{ name: 'fold-page', mode: 'out-in' }" />
        </main>
                <EdFooter v-if="!usesFoldSheet" />
        <BrandTabBar v-if="!usesFoldSheet" />
        <FoldBottomPressBar v-else />
      </template>

      <div class="u-grain" aria-hidden="true" />
    </div>
    <div class="br-progress" aria-hidden="true" />
    <ClientOnly><FoldRotaryPress3D /><FoldWebGLPageTurn /></ClientOnly>
    <div class="dp-wipe" aria-hidden="true" />
    <EdIndexPalette />
    <BrandSunCursor v-if="!usesFoldSheet" />
  </div>
</template>

<style>
html.pl-skip .preloader { display: none !important; }
html.pl-skip .dp-site { display: block !important; }
#app-root { min-height: 100dvh; background: var(--paper); display: flex; flex-direction: column; }
#main { flex: 1; }
.bare-seed {
  position: fixed;
  z-index: 40;
  top: max(12rem, env(safe-area-inset-top, 0px));
  left: max(12rem, env(safe-area-inset-left, 0px));
  opacity: 0.7;
  pointer-events: none;
}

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
