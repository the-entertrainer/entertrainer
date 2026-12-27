<script setup lang="ts">
import { useContentStore } from '~/stores/content'
import { ELEVATE_VIDEOS, MIND_GLITCH_VIDEOS } from '~/content/elevate-videos'
import { OPENING_SOUND_SRC } from '~/composables/useSiteSettings'

const props = defineProps<{ open: boolean }>()
const emit = defineEmits<{ close: [] }>()
const store = useContentStore()
const linkedin = computed(() => store.socialLinks.find((s) => s.platform === 'linkedin')?.url ?? 'https://linkedin.com/in/entertrainer')

const totalSec = computed(() =>
  ELEVATE_VIDEOS.reduce((sum, v) => {
    const [m, s] = v.tracks.en.duration.split(':').map(Number)
    return sum + (m || 0) * 60 + (s || 0)
  }, 0)
)
const totalLabel = computed(() => {
  const m = Math.floor(totalSec.value / 60)
  const s = totalSec.value % 60
  return `${m}:${String(s).padStart(2, '0')}`
})

const dialogEl = ref<HTMLElement | null>(null)
const closeBtn = ref<HTMLButtonElement | null>(null)
let prevFocus: HTMLElement | null = null

const overturePlaying = ref(false)
let audio: HTMLAudioElement | null = null

function toggleOverture() {
  if (!import.meta.client) return
  if (!audio) {
    audio = new Audio(OPENING_SOUND_SRC)
    audio.addEventListener('ended', () => { overturePlaying.value = false })
    audio.addEventListener('pause', () => { overturePlaying.value = false })
  }
  if (overturePlaying.value) {
    audio.pause()
    audio.currentTime = 0
    overturePlaying.value = false
  } else {
    audio.currentTime = 0
    overturePlaying.value = true
    void audio.play().catch(() => { overturePlaying.value = false })
  }
  haptic(8)
}

function stopAudio() {
  if (audio) {
    audio.pause()
    audio.currentTime = 0
  }
  overturePlaying.value = false
}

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
    stopAudio()
    document.documentElement.removeAttribute('data-overlay-open')
    document.body.style.overflow = ''
    prevFocus?.focus?.()
    prevFocus = null
  }
})

onMounted(() => window.addEventListener('keydown', onKey))
onBeforeUnmount(() => {
  stopAudio()
  window.removeEventListener('keydown', onKey)
  document.documentElement.removeAttribute('data-overlay-open')
  document.body.style.overflow = ''
})
</script>

<template>
  <Teleport to="body">
    <div v-if="open" class="ab" role="presentation" @click.self="emit('close')">
        <div ref="dialogEl" class="ab__panel" role="dialog" aria-modal="true" aria-labelledby="ab-title">
          <div class="ab__head">
            <div>
              <p class="ab__k">Director's Slate</p>
              <h2 id="ab-title" class="ab__title">{{ store.name }}</h2>
            </div>
            <button ref="closeBtn" type="button" class="ab__close" aria-label="Close about panel" @click="emit('close')">
              <EdSignalIcon name="close" />
            </button>
          </div>

          <p class="ab__bio">
            Short psychology films, hand-drawn explainers, and animated shorts from Entertrainer.
            Crafted in monochrome minimalism and bilingual voice.
          </p>

          <dl class="ab__stats">
            <div>
              <dt>Collection</dt>
              <dd>{{ ELEVATE_VIDEOS.length }} films</dd>
            </div>
            <div>
              <dt>Runtime</dt>
              <dd>{{ totalLabel }}</dd>
            </div>
            <div>
              <dt>Bilingual</dt>
              <dd>{{ MIND_GLITCH_VIDEOS.length }} EN / हिन्दी</dd>
            </div>
          </dl>

          <button type="button" class="ab__overture" :class="{ 'is-playing': overturePlaying }" @click="toggleOverture">
            <EdSignalIcon :name="overturePlaying ? 'pause' : 'play'" class="ab__ov-ic" />
            <div class="ab__ov-txt">
              <strong>{{ overturePlaying ? 'Stop brand overture' : 'Play brand overture' }}</strong>
              <span>अविद्याना-मन्त-स्तिमिर-मिहिर द्वीपनगरी</span>
            </div>
          </button>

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
  </Teleport>
</template>

<style scoped>
.ab {
  position: fixed;
  inset: 0;
  z-index: 9240;
  background: var(--backdrop);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  display: grid;
  place-items: center;
  padding: 20px;
  opacity: 1;
}
.ab__panel {
  width: min(100%, 460px);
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
  width: 44px;
  height: 44px;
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
.ab__stats {
  margin: 0;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 10px;
  padding: 12px 0;
  border-top: 1px solid var(--line);
  border-bottom: 1px solid var(--line);
}
.ab__stats dt {
  font: 500 10px/1.2 var(--font-mono);
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--muted);
}
.ab__stats dd {
  margin: 4px 0 0;
  font: 600 14px/1.2 var(--font-ui);
  color: var(--ink);
}
.ab__overture {
  display: flex;
  align-items: center;
  gap: 12px;
  min-height: 54px;
  padding: 10px 14px;
  border-radius: 12px;
  border: 1px solid var(--line-strong);
  background: var(--paper);
  color: var(--ink);
  text-align: left;
  cursor: pointer;
  transition: border-color 150ms ease, background-color 150ms ease;
}
.ab__overture:hover,
.ab__overture.is-playing {
  border-color: var(--ink);
  background: var(--accent);
  color: var(--accent-ink);
}
.ab__ov-ic { width: 18px; height: 18px; flex: none; }
.ab__ov-txt { display: grid; gap: 2px; min-width: 0; }
.ab__ov-txt strong { font: 600 13.5px/1.2 var(--font-ui); }
.ab__ov-txt span {
  font: 500 11.5px/1.3 var(--font-ui);
  opacity: 0.72;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.ab__links { display: grid; gap: 8px; }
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
@keyframes ab-panel-in {
  from { transform: translateY(10px) scale(0.985); }
  to { transform: none; }
}
.ab__panel {
  animation: ab-panel-in 180ms cubic-bezier(0.22, 1, 0.36, 1) both;
}
@media (prefers-reduced-motion: reduce) {
  .ab__panel { animation: none; }
}
</style>
