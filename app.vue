<script setup lang="ts">
import { getSocialImage, getSocialPreview, SITE_URL } from '~/content/social-previews'

const r = useRoute()
const siteSettings = useSiteSettings()
const curtain = useState<boolean>('sc-curtain', () => false)
const { whoosh } = usePlayfulSfx()

const socialPreview = computed(() => getSocialPreview(r.path))
const socialImage = computed(() => getSocialImage(socialPreview.value))
const isPureCanvas = computed(() => ['/', '/about', '/work'].includes(r.path))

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

// Playful pastel curtain wipe transition on route navigation
const router = useRouter()
let curtainTimer: ReturnType<typeof setTimeout> | undefined
router.beforeEach((to, from) => {
  if (to.path === from.path) return true
  if (import.meta.client) {
    whoosh()
    curtain.value = true
    clearTimeout(curtainTimer)
    curtainTimer = setTimeout(() => { curtain.value = false }, 700)
  }
  return true
})

onMounted(() => {
  document.documentElement.dataset.theme = 'light'
  siteSettings.hydrate()
})
onBeforeUnmount(() => clearTimeout(curtainTimer))
</script>

<template>
  <div id="app-root" class="sc-shell">
    <EdMasthead v-if="!isPureCanvas" />
    <main id="main" tabindex="-1" class="sc-main">
      <NuxtPage />
    </main>
    <EdFooter v-if="!isPureCanvas" />
    <ScMorphMenu />
    <ScCurtainTransition />
    <EdIndexPalette />
    <EdSettingsPanel />
  </div>
</template>

<style scoped>
.sc-shell {
  min-height: 100dvh;
  display: flex;
  flex-direction: column;
  background: #FDF4F5;
  color: #231C22;
}
.sc-main {
  flex: 1;
  width: 100%;
}
</style>
