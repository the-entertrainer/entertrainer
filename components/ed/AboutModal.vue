<script setup lang="ts">
import { useContentStore } from '~/stores/content'

const props = defineProps<{ open: boolean }>()
const emit = defineEmits<{ close: [] }>()
const store = useContentStore()
const linkedin = computed(() => store.socialLinks.find((s) => s.platform === 'linkedin')?.url ?? 'https://linkedin.com/in/entertrainer')

function onKey(e: KeyboardEvent) {
  if (props.open && e.key === 'Escape') emit('close')
}

onMounted(() => window.addEventListener('keydown', onKey))
onBeforeUnmount(() => window.removeEventListener('keydown', onKey))
</script>

<template>
  <Teleport to="body">
    <Transition name="ab-fade">
      <div v-if="open" class="ab" role="presentation" @click.self="emit('close')">
        <div class="ab__panel" role="dialog" aria-modal="true" aria-labelledby="ab-title">
          <div class="ab__head">
            <div>
              <p class="ab__k">About</p>
              <h2 id="ab-title" class="ab__title">{{ store.name }}</h2>
            </div>
            <button type="button" class="ab__close" aria-label="Close about panel" @click="emit('close')">
              <EdSignalIcon name="close" />
            </button>
          </div>

          <p class="ab__bio">
            Short psychology films, explainers, and animated shorts from Entertrainer.
            Reach out directly for collaborations, feedback, or screenings.
          </p>

          <div class="ab__links">
            <a :href="`mailto:${store.email}`" class="ab__link">
              <span>{{ store.email }}</span>
              <EdSignalIcon name="arrow" class="ab__arr" />
            </a>
            <a :href="linkedin" target="_blank" rel="noopener noreferrer" class="ab__link">
              <span>LinkedIn</span>
              <EdSignalIcon name="arrow" class="ab__arr" />
            </a>
          </div>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<style scoped>
.ab {
  position: fixed;
  inset: 0;
  z-index: 80;
  background: var(--backdrop);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  display: grid;
  place-items: center;
  padding: 20px;
}
.ab__panel {
  width: min(100%, 440px);
  background: var(--surface-elevated);
  color: var(--ink);
  border: 1px solid var(--line-strong);
  border-radius: 18px;
  padding: 24px;
  display: grid;
  gap: 18px;
  box-shadow: var(--shadow-overlay);
}
.ab__head {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 12px;
}
.ab__k {
  margin: 0 0 4px;
  font: 500 10.5px/1 var(--font-mono);
  letter-spacing: 0.14em;
  text-transform: uppercase;
  color: var(--muted);
}
.ab__title {
  margin: 0;
  font: 700 28px/1.08 var(--font-display);
  letter-spacing: -0.03em;
}
.ab__close {
  width: 38px;
  height: 38px;
  border-radius: 999px;
  border: 1px solid var(--line-strong);
  background: transparent;
  color: var(--ink);
  display: grid;
  place-items: center;
  cursor: pointer;
}
.ab__close:hover { border-color: var(--ink); }
.ab__close :deep(.ps-icon) { width: 15px; height: 15px; }
.ab__bio {
  margin: 0;
  font: 400 15px/1.55 var(--font-ui);
  color: var(--ink-soft);
}
.ab__links {
  display: grid;
  gap: 8px;
}
.ab__link {
  display: flex;
  align-items: center;
  justify-content: space-between;
  min-height: 46px;
  padding: 0 16px;
  border-radius: 12px;
  border: 1px solid var(--line-strong);
  background: var(--paper);
  color: var(--ink);
  font: 500 14.5px/1 var(--font-ui);
  text-decoration: none;
  transition: border-color 150ms ease, background-color 150ms ease;
}
.ab__link:hover {
  border-color: var(--ink);
  background: color-mix(in srgb, var(--ink) 6%, var(--paper));
}
.ab__arr { width: 14px; height: 14px; }
.ab-fade-enter-active, .ab-fade-leave-active { transition: opacity 180ms ease; }
.ab-fade-enter-from, .ab-fade-leave-to { opacity: 0; }
</style>
