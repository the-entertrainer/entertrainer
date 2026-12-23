<script setup lang="ts">
/**
 * Visitor preferences: slide-over panel. Yellow/cream Elevate DNA, Escape to close,
 * focus returns to the opener. Changes apply immediately via useSiteSettings.
 */
const {
  settings,
  panelOpen,
  closePanel,
  setOpeningSound,
  setWordOfTheDay,
  setMotion,
  setUiSound,
  reset
} = useSiteSettings()

const MOTION_OPTIONS = [
  { id: 'full', label: 'Full', note: 'Every animation, as designed.' },
  { id: 'calm', label: 'Calm', note: 'Half the distance and half the time.' },
  { id: 'off', label: 'Off', note: 'Nothing moves. Everything is still there.' }
] as const
const osReduce = ref(false)
onMounted(() => {
  try { osReduce.value = window.matchMedia('(prefers-reduced-motion: reduce)').matches } catch { /* ignore */ }
})
function pickMotion(id: 'full' | 'calm' | 'off') {
  setMotion(id)
  playPress('toggle')
}
function onMotionKey(e: KeyboardEvent) {
  const ids = MOTION_OPTIONS.map(o => o.id)
  const i = ids.indexOf(settings.value.motion)
  let next = -1
  if (e.key === 'ArrowRight' || e.key === 'ArrowDown') next = (i + 1) % ids.length
  else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') next = (i - 1 + ids.length) % ids.length
  if (next < 0) return
  e.preventDefault()
  pickMotion(ids[next]!)
  nextTick(() => (e.currentTarget as HTMLElement | null)?.querySelector<HTMLElement>('[aria-checked="true"]')?.focus())
}
const motionNote = computed(() => MOTION_OPTIONS.find(o => o.id === settings.value.motion)?.note ?? '')

const dialog = ref<HTMLElement | null>(null)
const closeBtn = ref<HTMLButtonElement | null>(null)
const previouslyFocused = ref<HTMLElement | null>(null)

watch(panelOpen, async (open) => {
  if (!import.meta.client) return
  if (open) {
    previouslyFocused.value = document.activeElement as HTMLElement | null
    document.documentElement.classList.add('settings-panel-open')
    await nextTick()
    closeBtn.value?.focus()
  } else {
    document.documentElement.classList.remove('settings-panel-open')
    previouslyFocused.value?.focus?.()
    previouslyFocused.value = null
  }
})

function onKey(e: KeyboardEvent) {
  if (!panelOpen.value) return
  if (e.key === 'Escape') {
    e.preventDefault()
    closePanel()
    return
  }
  if (e.key !== 'Tab' || !dialog.value) return
  const focusable = dialog.value.querySelectorAll<HTMLElement>(
    'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'
  )
  const list = [...focusable].filter((el) => !el.hasAttribute('disabled') && el.offsetParent !== null)
  if (list.length < 2) return
  const first = list[0]
  const last = list[list.length - 1]
  if (e.shiftKey && document.activeElement === first) {
    e.preventDefault()
    last.focus()
  } else if (!e.shiftKey && document.activeElement === last) {
    e.preventDefault()
    first.focus()
  }
}

onMounted(() => window.addEventListener('keydown', onKey))
onBeforeUnmount(() => {
  window.removeEventListener('keydown', onKey)
  document.documentElement.classList.remove('settings-panel-open')
})

const openingOn = computed(() => settings.value.openingSound === 'on')
function toggleOpeningSound() {
  setOpeningSound(openingOn.value ? 'off' : 'on')
}
</script>

<template>
  <Teleport to="body">
    <div
      v-if="panelOpen"
      class="sp"
      role="presentation"
      @click.self="closePanel()"
    >
      <div
        id="site-settings-panel"
        ref="dialog"
        class="sp__panel"
        role="dialog"
        aria-modal="true"
        aria-labelledby="sp-title"
      >
        <header class="sp__head">
          <div class="sp__head-copy">
            <h2 id="sp-title" class="sp__title">Settings</h2>
          </div>
          <button
            ref="closeBtn"
            type="button"
            class="sp__close u-icon-btn u-icon-btn--idle"
            aria-label="Close settings"
            @click="closePanel()"
          >
            <EdSignalIcon name="close" />
          </button>
        </header>

        <div class="sp__body">
          <div class="sp__row sp__row--stack">
            <span class="sp__row-copy">
              <span id="sp-motion-label" class="sp__row-label">Motion</span>
              <span class="sp__row-note">{{ osReduce ? 'Your device asks for reduced motion, so the site stays still.' : motionNote }}</span>
            </span>
            <div class="sp__seg" role="radiogroup" aria-labelledby="sp-motion-label" @keydown="onMotionKey">
              <button
                v-for="o in MOTION_OPTIONS"
                :key="o.id"
                type="button"
                role="radio"
                class="sp__seg-btn"
                :aria-checked="settings.motion === o.id"
                :tabindex="settings.motion === o.id ? 0 : -1"
                @click="pickMotion(o.id)"
              >{{ o.label }}</button>
            </div>
          </div>

          <label class="sp__row">
            <span class="sp__row-copy">
              <span class="sp__row-label">Sound</span>
              <span class="sp__row-note">Soft paper and press sounds on taps.</span>
            </span>
            <button
              type="button"
              class="sp__switch"
              role="switch"
              :aria-checked="settings.uiSound"
              :aria-label="`Sound ${settings.uiSound ? 'on' : 'off'}`"
              @click="setUiSound(!settings.uiSound); playPress('toggle')"
            >
              <span class="sp__switch-knob" aria-hidden="true" />
              <span class="sp__switch-state" aria-hidden="true">{{ settings.uiSound ? 'On' : 'Off' }}</span>
            </button>
          </label>

          <label class="sp__row">
            <span class="sp__row-copy">
              <span class="sp__row-label">Opening sound</span>
            </span>
            <button
              type="button"
              class="sp__switch"
              role="switch"
              :aria-checked="openingOn"
              :aria-label="`Opening sound ${openingOn ? 'on' : 'off'}`"
              @click="toggleOpeningSound()"
            >
              <span class="sp__switch-knob" aria-hidden="true" />
              <span class="sp__switch-state" aria-hidden="true">{{ openingOn ? 'On' : 'Off' }}</span>
            </button>
          </label>


          <label class="sp__row">
            <span class="sp__row-copy">
              <span class="sp__row-label">Word of the Day</span>
            </span>
            <button
              type="button"
              class="sp__switch"
              role="switch"
              :aria-checked="settings.wordOfTheDay"
              :aria-label="`Word of the Day ${settings.wordOfTheDay ? 'on' : 'off'}`"
              @click="setWordOfTheDay(!settings.wordOfTheDay)"
            >
              <span class="sp__switch-knob" aria-hidden="true" />
              <span class="sp__switch-state" aria-hidden="true">{{ settings.wordOfTheDay ? 'On' : 'Off' }}</span>
            </button>
          </label>
        </div>

        <footer class="sp__foot">
          <button type="button" class="sp__reset" aria-label="Reset to defaults" @click="reset()">Reset to defaults</button>
        </footer>
      </div>
    </div>
  </Teleport>
</template>

<style scoped>
.sp__row--stack { flex-direction: column; align-items: stretch !important; gap: 10rem; }
.sp__row-note { display: block; margin-top: 3rem; font-size: 13px; line-height: 1.35; color: var(--muted); }
.sp__seg {
  display: grid; grid-template-columns: repeat(3, 1fr);
  border: var(--stroke) solid var(--ink); border-radius: var(--radius-s); overflow: hidden;
}
.sp__seg-btn {
  min-height: 44rem;
  font: 600 var(--type-meta)/1 var(--font-mono); letter-spacing: .1em; text-transform: uppercase;
  color: var(--ink); background: var(--paper);
  transition: background var(--dur-fast) var(--ease-out);
}
.sp__seg-btn + .sp__seg-btn { border-left: var(--stroke) solid var(--ink); }
.sp__seg-btn[aria-checked="true"] { background: var(--accent); color: var(--accent-ink); }
.sp__seg-btn:focus-visible { outline-offset: -4px; }
@media (hover: hover) { .sp__seg-btn:not([aria-checked="true"]):hover { background: var(--signal-field); } }
.sp {
  position: fixed;
  inset: 0;
  z-index: calc(var(--z-overlay) + 20);
  display: flex;
  justify-content: flex-end;
  background: var(--backdrop);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
  padding: 0;
  overscroll-behavior: contain;
}

.sp__panel {
  display: flex;
  flex-direction: column;
  width: min(400px, 100%);
  height: 100%;
  max-height: 100dvh;
  background: var(--surface-elevated);
  color: var(--ink);
  border-left: 1px solid var(--line);
  box-shadow: var(--shadow-overlay);
  padding: calc(18px + var(--safe-top)) 22px calc(22px + var(--safe-bottom));
  animation: sp-slide 280ms var(--ease-out) both;
}

@keyframes sp-slide {
  from { transform: translateX(18px); opacity: 0; }
  to { transform: none; opacity: 1; }
}

.sp__head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  margin-bottom: 18px;
  padding-bottom: 14px;
  border-bottom: 1px solid var(--line);
}

.sp__title {
  margin: 0;
  font: 700 clamp(26px, 4vw, 32px)/1.05 var(--font-display);
  letter-spacing: -.03em;
  color: var(--ink);
}

.sp__close {
  width: 44px;
  height: 44px;
  flex: none;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  border: 1px solid var(--line-strong);
  border-radius: var(--r-pill);
  background: var(--surface);
  color: var(--ink);
  cursor: pointer;
}
.sp__close:hover { background: var(--paper-3); border-color: var(--ink); }
.sp__close:focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; }

.sp__body {
  display: flex;
  flex-direction: column;
  gap: 2px;
  flex: 1;
  overflow: auto;
  min-height: 0;
}

.sp__row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  padding: 14px 0;
  border-bottom: 1px solid var(--line);
}

.sp__row--stack {
  flex-direction: column;
  align-items: stretch;
  gap: 12px;
}

.sp__row-copy { min-width: 0; display: grid; gap: 4px; }
.sp__row-label { font: 600 15px/1.25 var(--font-ui); color: var(--ink); }

.sp__switch {
  position: relative;
  flex: none;
  width: 72px;
  height: 36px;
  padding: 0 9px 0 0;
  border: 1px solid var(--line-strong);
  border-radius: var(--r-pill);
  background: var(--surface);
  color: var(--ink);
  display: inline-flex;
  align-items: center;
  justify-content: flex-end;
  cursor: pointer;
  transition: background 180ms var(--ease-out), border-color 180ms ease;
}
.sp__switch[aria-checked="true"] {
  background: var(--accent);
  border-color: var(--accent);
  color: var(--accent-ink);
  justify-content: flex-start;
  padding: 0 0 0 9px;
}
.sp__switch-knob {
  position: absolute;
  top: 4px;
  left: 4px;
  width: 26px;
  height: 26px;
  border-radius: 50%;
  background: var(--ink);
  transition: transform 180ms var(--ease-spring), background-color 180ms ease;
}
.sp__switch[aria-checked="true"] .sp__switch-knob {
  transform: translateX(36px);
  background: var(--accent-ink);
}
.sp__switch-state {
  font: 700 10.5px/1 var(--font-mono);
  letter-spacing: .04em;
  text-transform: uppercase;
  pointer-events: none;
}
.sp__switch:focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; }

.sp__segment {
  display: inline-flex;
  flex-wrap: wrap;
  gap: 6px;
}
.sp__segment-btn {
  min-height: 40px;
  padding: 0 14px;
  border: 1px solid var(--line-strong);
  border-radius: var(--r-pill);
  background: var(--surface);
  color: var(--ink-soft);
  font: 600 13px/1 var(--font-ui);
  cursor: pointer;
}
.sp__segment-btn[aria-checked="true"] {
  border-color: var(--accent);
  background: var(--accent);
  color: var(--accent-ink);
}
.sp__segment-btn:hover { border-color: var(--ink); color: var(--ink); }
.sp__segment-btn[aria-checked="true"]:hover { background: var(--accent-strong); border-color: var(--accent-strong); color: var(--accent-ink); }
.sp__segment-btn:focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; }

.sp__foot {
  margin-top: 18px;
  padding-top: 16px;
  border-top: 1px solid var(--line);
}
.sp__reset {
  width: 100%;
  min-height: var(--btn-h);
  border: 1px solid var(--line-strong);
  border-radius: var(--r-pill);
  background: var(--surface);
  color: var(--ink);
  font: 600 14px/1 var(--font-ui);
  cursor: pointer;
  transition: background-color 160ms ease, border-color 160ms ease;
}
.sp__reset:hover { background: var(--paper-3); border-color: var(--ink); }
.sp__reset:focus-visible { outline: 3px solid var(--focus); outline-offset: 2px; }

@media (max-width: 480px) {
  .sp__panel {
    width: 100%;
    border-left: 0;
    border-top: 1px solid var(--line);
    height: auto;
    max-height: min(92dvh, 100%);
    align-self: flex-end;
    border-radius: var(--r-card) var(--r-card) 0 0;
    animation-name: sp-rise;
  }
  @keyframes sp-rise {
    from { transform: translateY(24rem); opacity: 0; }
    to { transform: none; opacity: 1; }
  }
}

@media (prefers-reduced-motion: reduce) {
  .sp__panel { animation: none; }
  .sp__switch, .sp__switch-knob, .sp__reset { transition: none; }
}
html[data-reduce-motion="on"] .sp__panel { animation: none; }
html[data-reduce-motion="on"] .sp__switch,
html[data-reduce-motion="on"] .sp__switch-knob,
html[data-reduce-motion="on"] .sp__reset { transition: none; }
</style>
