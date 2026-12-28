<script setup lang="ts">
import { useContentStore } from '~/stores/content'

const props = defineProps<{ open: boolean }>()
const emit = defineEmits<{ close: [] }>()
const store = useContentStore()
const linkedin = computed(() => store.socialLinks.find((s) => s.platform === 'linkedin')?.url ?? 'https://linkedin.com/in/entertrainer')

const dialogEl = ref<HTMLElement | null>(null)
const closeBtn = ref<HTMLButtonElement | null>(null)
let prevFocus: HTMLElement | null = null

function onKey(e: KeyboardEvent) {
  if (!props.open) return
  if (e.key === 'Escape') {
    e.preventDefault()
    emit('close')
    return
  }
  if (e.key !== 'Tab' || !dialogEl.value) return
  const focusable = Array.from(dialogEl.value.querySelectorAll<HTMLElement>('button, a[href], [tabindex]:not([tabindex="-1"])'))
    .filter((el) => !el.hasAttribute('disabled'))
  if (focusable.length < 2) return
  const first = focusable[0]!
  const last = focusable[focusable.length - 1]!
  if (e.shiftKey && document.activeElement === first) {
    e.preventDefault()
    last.focus()
  } else if (!e.shiftKey && document.activeElement === last) {
    e.preventDefault()
    first.focus()
  }
}

watch(() => props.open, async (isOpen) => {
  if (!import.meta.client) return
  if (isOpen) {
    prevFocus = document.activeElement as HTMLElement | null
    document.documentElement.setAttribute('data-overlay-open', 'true')
    document.body.style.overflow = 'hidden'
    await nextTick()
    closeBtn.value?.focus()
  } else {
    document.documentElement.removeAttribute('data-overlay-open')
    document.body.style.overflow = ''
    prevFocus?.focus?.()
    prevFocus = null
  }
})

onMounted(() => window.addEventListener('keydown', onKey))
onBeforeUnmount(() => {
  window.removeEventListener('keydown', onKey)
  document.documentElement.removeAttribute('data-overlay-open')
  document.body.style.overflow = ''
})
</script>

<template>
  <Teleport to="body">
    <div v-if="open" class="ab" role="presentation" @click.self="emit('close')">
      <div ref="dialogEl" class="ab__panel" role="dialog" aria-modal="true" aria-labelledby="ab-title">
        <img
          class="ab__portrait"
          src="/brand/naveen-jose.webp"
          alt="Illustration of Naveen Jose in a dark jacket, lifting their sunglasses and looking up"
          width="768"
          height="768"
        />
        <div class="ab__text">
          <p class="ab__name">{{ store.name }}</p>
          <h2 id="ab-title" class="ab__title">I make ideas stick.</h2>
          <p class="ab__bio">
            I design learning and make short films about how your mind works.
            If it can't hold your attention, it can't teach you a thing.
          </p>
          <a :href="linkedin" target="_blank" rel="noopener noreferrer" class="ab__link">
            <span>Find me on LinkedIn</span>
            <EdSignalIcon name="arrow" class="ab__arr" />
          </a>
        </div>
        <button ref="closeBtn" type="button" class="ab__close" aria-label="Close about panel" @click="emit('close')">
          <EdSignalIcon name="close" />
        </button>
      </div>
    </div>
  </Teleport>
</template>

<style scoped>
.ab {
  position: fixed;
  inset: 0;
  z-index: 9240;
  background: color-mix(in srgb, var(--paper) 52%, transparent);
  display: grid;
  place-items: center;
  padding: 16px;
  overflow-y: auto;
}
/* The panel is the portrait's own cream in both themes, so the art has no edge. */
.ab__panel {
  position: relative;
  width: min(100%, 880px);
  display: grid;
  grid-template-columns: 1.1fr 1fr;
  align-items: center;
  background: #e6ddc8;
  color: #17181b;
  border-radius: 20px;
  overflow: hidden;
  box-shadow: var(--shadow-overlay);
  animation: ab-panel-in 320ms cubic-bezier(0.22, 1, 0.36, 1) both;
}
.ab__portrait { display: block; width: 100%; height: auto; aspect-ratio: 1; }
.ab__text { display: grid; gap: 14px; justify-items: start; padding: 32px 36px 32px 24px; }
.ab__name {
  margin: 0;
  font: 600 12px/1 var(--font-mono);
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: #704c36;
}
.ab__title {
  margin: 0;
  font: 700 clamp(34px, 4.6vw, 54px)/1 var(--font-display);
  font-variation-settings: "opsz" 144, "SOFT" 30, "WONK" 1;
  letter-spacing: -0.035em;
}
.ab__bio { margin: 0; font: 400 16px/1.55 var(--font-ui); color: #37383d; }
.ab__link {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  min-height: 48px;
  padding: 0 22px;
  border-radius: 999px;
  background: #1e1f23;
  color: #f2ecdd;
  font: 600 14.5px/1 var(--font-ui);
  text-decoration: none;
  transition: background-color 150ms ease;
}
.ab__link:hover { background: #3f627b; }
.ab__arr { width: 14px; height: 14px; }
.ab__close {
  position: absolute;
  top: 12px;
  right: 12px;
  width: 44px;
  height: 44px;
  border-radius: 999px;
  border: 1px solid rgba(23, 24, 27, 0.3);
  background: #f2ecdd;
  color: #17181b;
  display: grid;
  place-items: center;
  cursor: pointer;
}
.ab__close:hover { border-color: #17181b; }
.ab__close :deep(.ps-icon) { width: 15px; height: 15px; }
@media (max-width: 760px) {
  .ab__panel { width: min(100%, 420px, 92dvh); grid-template-columns: 1fr; margin: auto; }
  .ab__text { padding: 4px 22px 22px; gap: 11px; }
}
@keyframes ab-panel-in {
  from { transform: translateY(14px); opacity: 0; }
  to { transform: none; opacity: 1; }
}
@media (prefers-reduced-motion: reduce) {
  .ab__panel { animation: none; }
}
html[data-reduce-motion="on"] .ab__panel { animation: none; }
</style>
