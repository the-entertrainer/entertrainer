<script setup lang="ts">
/**
 * Engagement layer: share prompt + comments/reactions via Giscus
 * (GitHub Discussions). Chosen 2026-12-21 after comparing Discourse,
 * Flarum, NodeBB, Remark42, Talkyard and Coral (all need a hosted
 * server + database) and Cusdis (cloud caps, no spam filter).
 * Giscus is the only zero-server option: comments and reactions live
 * in the repo's Discussions, moderation happens in GitHub, no ads,
 * no tracking. Tradeoff: commenters sign in with GitHub.
 *
 * Activation (one-time, owner): enable Discussions on the repo,
 * install the giscus GitHub App, then set on Vercel:
 *   NUXT_PUBLIC_GISCUS_REPO_ID, NUXT_PUBLIC_GISCUS_CATEGORY_ID
 * (values from giscus.app). Until then this renders an honest empty
 * state — never fake comments or counts.
 */
import { useThemeStore } from '~/stores/theme'

const props = withDefaults(defineProps<{
  title: string
  prompt?: string
}>(), { prompt: 'Tried it? Say what happened.' })

const theme = useThemeStore()
const config = useRuntimeConfig()
const repoId = computed(() => String((config.public as any).giscusRepoId || ''))
const categoryId = computed(() => String((config.public as any).giscusCategoryId || ''))
const configured = computed(() => Boolean(repoId.value && categoryId.value))

const host = ref<HTMLElement | null>(null)
const loaded = ref(false)
const copied = ref(false)

function loadGiscus() {
  if (loaded.value || !configured.value || !host.value) return
  loaded.value = true
  const dark = theme.isDark || document.documentElement.dataset.theme === 'dark'
  const s = document.createElement('script')
  s.src = 'https://giscus.app/client.js'
  s.async = true
  s.crossOrigin = 'anonymous'
  Object.assign(s.dataset, {
    repo: 'the-entertrainer/entertrainer',
    repoId: repoId.value,
    category: 'General',
    categoryId: categoryId.value,
    mapping: 'pathname',
    strict: '1',
    reactionsEnabled: '1',
    emitMetadata: '0',
    inputPosition: 'top',
    theme: dark ? 'dark' : 'light',
    lang: 'en',
    loading: 'lazy',
  })
  host.value.appendChild(s)
}

watch(() => theme.theme, (next) => {
  if (!loaded.value) return
  const iframe = host.value?.querySelector<HTMLIFrameElement>('iframe.giscus-frame')
  iframe?.contentWindow?.postMessage({ giscus: { setConfig: { theme: next === 'dark' ? 'dark' : 'light' } } }, 'https://giscus.app')
})

onMounted(() => {
  if (!configured.value || !host.value) return
  const io = new IntersectionObserver((entries) => {
    if (entries.some((e) => e.isIntersecting)) { loadGiscus(); io.disconnect() }
  }, { rootMargin: '400px' })
  io.observe(host.value)
  onBeforeUnmount(() => io.disconnect())
})

async function share() {
  const url = window.location.href
  try {
    if (navigator.share) { await navigator.share({ title: props.title, url }); return }
    throw new Error('no-share')
  } catch {
    try {
      await navigator.clipboard.writeText(url)
      copied.value = true
      setTimeout(() => { copied.value = false }, 2200)
    } catch { /* clipboard unavailable */ }
  }
}
</script>

<template>
  <section class="en" aria-labelledby="en-h">
    <div class="en__head">
      <span class="en__disc" aria-hidden="true" />
      <h2 id="en-h" class="br-display en__title">Talk back</h2>
      <button type="button" class="en__share" @click="share">
        <EdSignalIcon name="share" />
        {{ copied ? 'Link copied' : 'Share this' }}
      </button>
    </div>
    <p class="en__prompt">{{ prompt }}</p>
    <div v-if="configured" ref="host" class="en__giscus">
      <div v-if="!loaded" class="dp-skeleton en__skel" aria-hidden="true" />
    </div>
    <div v-else class="en__empty">
      <p>Comments open soon. Until then, the conversation lives on GitHub Discussions — reactions included, no account here needed beyond GitHub.</p>
      <a class="en__gh" href="https://github.com/the-entertrainer/entertrainer/discussions" target="_blank" rel="noopener">
        Open the discussion <EdSignalIcon name="arrow" />
      </a>
    </div>
  </section>
</template>

<style scoped>
.en { margin-top: clamp(36px, 5vw, 64px); border-top: 1px solid var(--line); padding-top: 22px; color: var(--ink); }
.en__head { display: flex; align-items: center; gap: 12px; }
.en__disc { width: 16px; height: 16px; border-radius: 50%; background: var(--accent); flex: none; }
.en__title { font-size: clamp(26px, 3.2vw, 38px); margin: 0; flex: 1; color: var(--ink); }
.en__share {
  display: inline-flex; align-items: center; gap: 8px; min-height: var(--btn-h);
  padding: 0 18px; border-radius: var(--r-pill); border: 1px solid var(--accent);
  background: var(--accent); color: var(--accent-ink);
  font: 700 13.5px/1 var(--font-ui); cursor: pointer;
  transition: transform .16s ease, background-color .16s ease;
}
.en__share:hover { background: var(--accent-strong); border-color: var(--accent-strong); transform: translateY(-1px); }
.en__share:active { transform: scale(.98); }
.en__share :deep(.ps-icon) { width: 16px; height: 16px; }
.en__prompt { margin: 10px 0 0; color: var(--ink-soft); font-size: 15px; }
.en__giscus { margin-top: 20px; min-height: 160px; }
.en__skel { height: 160px; border-radius: var(--r-card); }
.en__empty {
  margin-top: 18px; border: 1px solid var(--line); border-radius: var(--r-card);
  background: var(--surface-elevated); box-shadow: var(--shadow-card);
  padding: 20px 22px; display: grid; gap: 12px; justify-items: start;
}
.en__empty p { margin: 0; color: var(--ink-soft); font-size: 15px; line-height: 1.55; max-width: 56ch; }
.en__gh {
  display: inline-flex; align-items: center; gap: 8px; min-height: var(--btn-h);
  color: var(--ink); font: 600 14px/1 var(--font-ui); text-decoration: none;
  border-bottom: 2px solid var(--accent); padding-bottom: 2px;
}
.en__gh :deep(.ps-icon) { width: 15px; height: 15px; }
@media (max-width: 860px) {
  .en { margin-top: 32px; }
  .en__share { padding: 0 14px; }
}
</style>
