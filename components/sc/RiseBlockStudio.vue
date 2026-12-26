<script setup lang="ts">
import {
  RISE_TEMPLATES,
  RISE_PALETTES,
  createInitialRiseState,
  buildRiseExportCode,
  buildRisePreviewSrcDoc,
  type RiseTemplateId,
  type RiseBlockState,
  type RisePresetPalette
} from '~/content/rise-templates'

const activePanel = ref<'templates' | 'content' | 'style'>('templates')
const viewport = ref<'desktop' | 'tablet' | 'mobile'>('desktop')
const showCode = ref(false)
const showHelp = ref(false)
const copied = ref(false)
let copyTimer: ReturnType<typeof setTimeout> | undefined

const state = ref<RiseBlockState>(createInitialRiseState('callout'))

const exportCode = computed(() => buildRiseExportCode(state.value))
const previewSrcDoc = computed(() => buildRisePreviewSrcDoc(state.value))
const activeTemplateMeta = computed(
  () => RISE_TEMPLATES.find((t) => t.id === state.value.template) ?? RISE_TEMPLATES[0]!
)

function selectTemplate(id: RiseTemplateId) {
  haptic(6)
  const prevStyle = { ...state.value.style }
  const next = createInitialRiseState(id)
  next.style = { ...prevStyle, accent: next.style.accent }
  state.value = next
  activePanel.value = 'content'
}

function applyPalette(p: RisePresetPalette) {
  haptic(6)
  state.value.style = { ...state.value.style, ...p.style }
}

function addItem() {
  haptic(6)
  state.value.items.push({
    id: Math.random().toString(36).slice(2, 8),
    title: state.value.template === 'accordion' ? 'New question' : state.value.template === 'flipcards' ? 'Front prompt' : 'New item',
    body: 'Write a short, clear explanation here.'
  })
}

function removeItem(idx: number) {
  if (state.value.items.length <= 1) return
  state.value.items.splice(idx, 1)
  if (state.value.correctIndex >= state.value.items.length) {
    state.value.correctIndex = Math.max(0, state.value.items.length - 1)
  }
}

function resetTemplate() {
  haptic(6)
  state.value = createInitialRiseState(state.value.template)
}

async function copyRiseCode() {
  try {
    await navigator.clipboard.writeText(exportCode.value)
    haptic(10)
    copied.value = true
    clearTimeout(copyTimer)
    copyTimer = setTimeout(() => { copied.value = false }, 2600)
  } catch {
    showCode.value = true
  }
}

function downloadHtml() {
  haptic(6)
  const blob = new Blob([exportCode.value], { type: 'text/html;charset=utf-8' })
  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = `rise-${state.value.template}-block.html`
  a.click()
  URL.revokeObjectURL(url)
}

const canAddRemove = computed(() =>
  ['callout', 'accordion', 'steps', 'flipcards', 'quiz'].includes(state.value.template)
)

const itemLabel = computed(() => {
  switch (state.value.template) {
    case 'accordion': return 'Question'
    case 'steps': return 'Step'
    case 'flipcards': return 'Card'
    case 'quiz': return 'Option'
    case 'confidence': return 'Rating'
    case 'compare': return 'Side'
    default: return 'Bullet'
  }
})

onBeforeUnmount(() => clearTimeout(copyTimer))
</script>

<template>
  <div class="rbs">
    <!-- Top Canva-like action bar -->
    <div class="rbs__bar">
      <div class="rbs__bar-left">
        <span class="rbs__chip">WYSIWYG &middot; ZERO HTML NEEDED</span>
        <span class="rbs__tpl-name">{{ activeTemplateMeta.name }}</span>
      </div>

      <div class="rbs__bar-right">
        <div class="rbs__vp" role="group" aria-label="Preview screen size">
          <button type="button" :class="{ on: viewport === 'desktop' }" @click="viewport = 'desktop'">Desktop</button>
          <button type="button" :class="{ on: viewport === 'tablet' }" @click="viewport = 'tablet'">Tablet</button>
          <button type="button" :class="{ on: viewport === 'mobile' }" @click="viewport = 'mobile'">Mobile</button>
        </div>

        <button type="button" class="rbs__btn rbs__btn--ghost" @click="showHelp = !showHelp">
          How to paste
        </button>
        <button type="button" class="rbs__btn rbs__btn--ghost" @click="downloadHtml">
          .html
        </button>
        <button type="button" class="rbs__btn rbs__btn--copy" @click="copyRiseCode">
          {{ copied ? 'Copied! Paste in Rise' : 'Copy Rise Code' }}
        </button>
      </div>
    </div>

    <div v-if="showHelp" class="rbs__help">
      <strong>3 steps inside Articulate Rise 360:</strong>
      <ol>
        <li>Click <b>Copy Rise Code</b> above.</li>
        <li>In your Rise lesson, add a <b>Code Block</b> (or Embed / Custom HTML block).</li>
        <li>Paste the code. It includes all styles and interactivity automatically, with zero setup.</li>
      </ol>
    </div>

    <!-- Main 2-column Canva workspace -->
    <div class="rbs__workspace">
      <!-- LEFT EDITOR PANEL -->
      <aside class="rbs__sidebar" aria-label="Block editor">
        <div class="rbs__tabs" role="tablist">
          <button type="button" role="tab" :class="{ on: activePanel === 'templates' }" @click="activePanel = 'templates'">
            Templates
          </button>
          <button type="button" role="tab" :class="{ on: activePanel === 'content' }" @click="activePanel = 'content'">
            Content
          </button>
          <button type="button" role="tab" :class="{ on: activePanel === 'style' }" @click="activePanel = 'style'">
            Style
          </button>
        </div>

        <!-- TAB 1: TEMPLATES -->
        <div v-if="activePanel === 'templates'" class="rbs__pane">
          <p class="rbs__hint">Pick a starting block. You can customize every word, color, and corner.</p>
          <div class="rbs__tpl-grid">
            <button
              v-for="tpl in RISE_TEMPLATES"
              :key="tpl.id"
              type="button"
              class="rbs__tpl-card"
              :class="{ on: state.template === tpl.id }"
              @click="selectTemplate(tpl.id)"
            >
              <span class="rbs__tpl-dot" :style="{ background: tpl.accent }" />
              <span class="rbs__tpl-cat">{{ tpl.category }}</span>
              <strong>{{ tpl.name }}</strong>
              <small>{{ tpl.desc }}</small>
            </button>
          </div>
        </div>

        <!-- TAB 2: CONTENT -->
        <div v-else-if="activePanel === 'content'" class="rbs__pane">
          <label class="rbs__field">
            <span>Badge label</span>
            <input v-model="state.badge" type="text" placeholder="KEY TAKEAWAY" />
          </label>
          <label class="rbs__field">
            <span>{{ state.template === 'quiz' ? 'Question' : 'Headline' }}</span>
            <textarea v-model="state.heading" rows="2" />
          </label>
          <label class="rbs__field">
            <span>Short description</span>
            <textarea v-model="state.body" rows="2" />
          </label>

          <div v-if="state.template === 'stat'" class="rbs__row2">
            <label class="rbs__field">
              <span>Main number</span>
              <input v-model="state.statValue" type="text" />
            </label>
            <label class="rbs__field">
              <span>Label</span>
              <input v-model="state.statLabel" type="text" />
            </label>
            <label class="rbs__field">
              <span>Second number</span>
              <input v-model="state.stat2Value" type="text" />
            </label>
            <label class="rbs__field">
              <span>Label</span>
              <input v-model="state.stat2Label" type="text" />
            </label>
          </div>

          <div v-if="state.template === 'compare'" class="rbs__row2">
            <label class="rbs__field">
              <span>Left tag</span>
              <input v-model="state.primaryLabel" type="text" />
            </label>
            <label class="rbs__field">
              <span>Right tag</span>
              <input v-model="state.secondaryLabel" type="text" />
            </label>
          </div>

          <div v-if="state.items.length" class="rbs__items">
            <div class="rbs__items-head">
              <span>{{ itemLabel }}s ({{ state.items.length }})</span>
              <button v-if="canAddRemove" type="button" class="rbs__add" @click="addItem">+ Add {{ itemLabel }}</button>
            </div>

            <div v-for="(it, idx) in state.items" :key="it.id" class="rbs__item-box">
              <div class="rbs__item-top">
                <b>{{ itemLabel }} {{ idx + 1 }}</b>
                <label v-if="state.template === 'quiz'" class="rbs__ok-pick">
                  <input v-model.number="state.correctIndex" type="radio" :value="idx" />
                  <span>Correct</span>
                </label>
                <button
                  v-if="canAddRemove && state.items.length > 1"
                  type="button"
                  class="rbs__del"
                  :aria-label="`Remove ${itemLabel} ${idx + 1}`"
                  @click="removeItem(idx)"
                >
                  Remove
                </button>
              </div>
              <input
                v-model="it.title"
                type="text"
                :placeholder="state.template === 'confidence' ? 'Score' : 'Title'"
              />
              <textarea
                v-model="it.body"
                rows="2"
                :placeholder="state.template === 'quiz' ? 'Feedback shown when chosen' : 'Details'"
              />
            </div>
          </div>

          <button type="button" class="rbs__reset" @click="resetTemplate">Reset template text</button>
        </div>

        <!-- TAB 3: STYLE -->
        <div v-else class="rbs__pane">
          <div class="rbs__block">
            <span class="rbs__lbl">One-click color themes</span>
            <div class="rbs__pal-grid">
              <button
                v-for="p in RISE_PALETTES"
                :key="p.id"
                type="button"
                class="rbs__pal"
                @click="applyPalette(p)"
              >
                <span class="rbs__swatches">
                  <i v-for="c in p.swatches" :key="c" :style="{ background: c }" />
                </span>
                <small>{{ p.name }}</small>
              </button>
            </div>
          </div>

          <div class="rbs__colors">
            <label><span>Accent</span><input v-model="state.style.accent" type="color" /></label>
            <label><span>Card</span><input v-model="state.style.cardBg" type="color" /></label>
            <label><span>Backdrop</span><input v-model="state.style.bg" type="color" /></label>
            <label><span>Text</span><input v-model="state.style.ink" type="color" /></label>
          </div>

          <label class="rbs__slider">
            <span>Corner roundness: <b>{{ state.style.radius }}px</b></span>
            <input v-model.number="state.style.radius" type="range" min="0" max="32" />
          </label>
          <label class="rbs__slider">
            <span>Inner spacing: <b>{{ state.style.padding }}px</b></span>
            <input v-model.number="state.style.padding" type="range" min="14" max="48" />
          </label>
          <label class="rbs__slider">
            <span>Text size: <b>{{ state.style.fontSize }}px</b></span>
            <input v-model.number="state.style.fontSize" type="range" min="13" max="20" />
          </label>
          <label class="rbs__slider">
            <span>Max width: <b>{{ state.style.maxWidth }}px</b></span>
            <input v-model.number="state.style.maxWidth" type="range" min="480" max="1000" step="20" />
          </label>

          <div class="rbs__toggles">
            <label><input v-model="state.style.border" type="checkbox" /> Crisp outline</label>
            <label><input v-model="state.style.shadow" type="checkbox" /> Pop shadow</label>
            <label><input v-model="state.style.topStripe" type="checkbox" /> Top accent stripe</label>
          </div>
        </div>
      </aside>

      <!-- RIGHT LIVE SANDBOXED ARTICULATE RISE PREVIEW -->
      <div class="rbs__canvas-wrap">
        <div class="rbs__canvas-head">
          <span>Live Preview &middot; What learners see in Rise 360</span>
          <button type="button" class="rbs__code-toggle" @click="showCode = !showCode">
            {{ showCode ? 'Hide raw code' : 'View raw code' }}
          </button>
        </div>

        <div class="rbs__stage">
          <div class="rbs__frame" :class="`rbs__frame--${viewport}`">
            <iframe
              title="Live Articulate Rise 360 code block preview"
              sandbox="allow-scripts"
              :srcdoc="previewSrcDoc"
            />
          </div>
        </div>

        <pre v-if="showCode" class="rbs__code"><code>{{ exportCode }}</code></pre>
      </div>
    </div>
  </div>
</template>

<style scoped>
.rbs {
  display: grid;
  gap: 18px;
  padding: clamp(16px, 2.5vw, 24px);
  border-radius: var(--r-panel);
  border: 1px solid var(--line-strong);
  background: var(--surface-elevated);
  color: var(--ink);
  font-family: var(--font-ui);
}

.rbs__bar {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
  padding-bottom: 14px;
  border-bottom: 1px solid var(--line-strong);
}
.rbs__bar-left { display: flex; flex-wrap: wrap; align-items: baseline; gap: 12px; }
.rbs__chip {
  font-family: var(--font-mono);
  font-size: 10.5px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--cobalt);
  font-weight: 700;
}
.rbs__tpl-name {
  font-family: var(--font-display);
  font-size: 22px;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: var(--ink);
}

.rbs__bar-right { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
.rbs__vp {
  display: inline-flex;
  padding: 2px;
  border-radius: var(--r-pill);
  border: 1px solid var(--line-strong);
  background: var(--surface);
}
.rbs__vp button {
  border: 0;
  background: transparent;
  padding: 6px 12px;
  border-radius: var(--r-pill);
  font-family: var(--font-mono);
  font-size: 10.5px;
  font-weight: 600;
  cursor: pointer;
  color: var(--ink-soft);
  transition: background-color 0.16s ease, color 0.16s ease;
}
.rbs__vp button.on { background: var(--ink); color: var(--paper); }

.rbs__btn {
  min-height: 40px;
  padding: 0 16px;
  border-radius: var(--r-pill);
  border: 1px solid var(--line-strong);
  font-family: var(--font-ui);
  font-weight: 700;
  font-size: 13px;
  cursor: pointer;
  color: var(--ink);
  transition: background-color 0.16s ease, border-color 0.16s ease, transform 0.14s ease;
}
.rbs__btn:hover { transform: translateY(-1px); border-color: var(--ink); }
.rbs__btn--ghost { background: var(--paper); }
.rbs__btn--copy {
  background: var(--accent);
  border-color: var(--accent);
  color: var(--accent-ink);
}
.rbs__btn--copy:hover { background: var(--accent-strong); border-color: var(--accent-strong); }

.rbs__help {
  background: var(--surface);
  border: 1px solid var(--line-strong);
  border-radius: 12px;
  padding: 14px 18px;
  font-size: 13.5px;
  line-height: 1.55;
  color: var(--ink-soft);
}
.rbs__help ol { margin: 6px 0 0; padding-left: 20px; display: grid; gap: 4px; }

.rbs__workspace {
  display: grid;
  grid-template-columns: 340px minmax(0, 1fr);
  gap: 20px;
  align-items: start;
}

.rbs__sidebar {
  background: var(--paper);
  border: 1px solid var(--line-strong);
  border-radius: 14px;
  overflow: hidden;
  display: grid;
}
.rbs__tabs {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  border-bottom: 1px solid var(--line-strong);
  background: var(--surface);
}
.rbs__tabs button {
  border: 0;
  border-right: 1px solid var(--line);
  background: transparent;
  padding: 12px 6px;
  font-family: var(--font-ui);
  font-weight: 600;
  font-size: 13px;
  color: var(--muted);
  cursor: pointer;
  transition: color 0.16s ease, background-color 0.16s ease;
}
.rbs__tabs button:last-child { border-right: 0; }
.rbs__tabs button.on {
  background: var(--paper);
  color: var(--ink);
  font-weight: 700;
  box-shadow: inset 0 -2px 0 var(--cobalt);
}

.rbs__pane {
  padding: 16px;
  display: grid;
  gap: 13px;
  max-height: 600px;
  overflow-y: auto;
}
.rbs__hint { margin: 0; font-size: 12.5px; line-height: 1.5; color: var(--muted); }

.rbs__tpl-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 9px; }
.rbs__tpl-card {
  position: relative;
  border: 1px solid var(--line-strong);
  border-radius: 10px;
  background: var(--surface-elevated);
  padding: 11px;
  text-align: left;
  cursor: pointer;
  display: grid;
  gap: 4px;
  color: var(--ink);
  transition: border-color 0.16s ease, background-color 0.16s ease;
}
.rbs__tpl-card:hover { border-color: var(--ink); }
.rbs__tpl-card.on { border-color: var(--cobalt); background: var(--cobalt-soft); }
.rbs__tpl-dot { width: 10px; height: 10px; border-radius: 50%; }
.rbs__tpl-cat { font-family: var(--font-mono); font-size: 9px; letter-spacing: 0.05em; text-transform: uppercase; color: var(--muted); }
.rbs__tpl-card strong { font-family: var(--font-display); font-weight: 700; font-size: 14px; line-height: 1.15; }
.rbs__tpl-card small { font-size: 11px; color: var(--ink-soft); line-height: 1.3; }

.rbs__field { display: grid; gap: 5px; }
.rbs__field span, .rbs__lbl {
  font-family: var(--font-mono);
  font-size: 10px;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: var(--muted);
}
.rbs__field input,
.rbs__field textarea,
.rbs__item-box input,
.rbs__item-box textarea {
  width: 100%;
  border: 1px solid var(--line-strong);
  border-radius: 8px;
  padding: 8px 10px;
  background: var(--surface-elevated);
  color: var(--ink);
  font-family: var(--font-ui);
  font-size: 13px;
  resize: vertical;
  transition: border-color 0.16s ease;
}
.rbs__field input:focus, .rbs__field textarea:focus, .rbs__item-box input:focus, .rbs__item-box textarea:focus {
  outline: none;
  border-color: var(--cobalt);
}

.rbs__row2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
.rbs__items { display: grid; gap: 9px; border-top: 1px solid var(--line); padding-top: 12px; }
.rbs__items-head { display: flex; justify-content: space-between; align-items: center; font-family: var(--font-mono); font-size: 10.5px; color: var(--muted); }
.rbs__add {
  border: 1px solid var(--accent);
  background: var(--accent);
  color: var(--accent-ink);
  border-radius: var(--r-pill);
  padding: 4px 11px;
  font-family: var(--font-mono);
  font-size: 10px;
  font-weight: 700;
  cursor: pointer;
}
.rbs__add:hover { background: var(--accent-strong); border-color: var(--accent-strong); }
.rbs__item-box { background: var(--surface); border: 1px solid var(--line); border-radius: 10px; padding: 10px; display: grid; gap: 6px; }
.rbs__item-top { display: flex; justify-content: space-between; align-items: center; gap: 8px; font-size: 11.5px; color: var(--ink-soft); }
.rbs__ok-pick { display: inline-flex; align-items: center; gap: 4px; font-size: 11px; cursor: pointer; }
.rbs__del { border: 0; background: transparent; color: var(--cobalt); font-size: 11px; font-weight: 700; cursor: pointer; }
.rbs__reset {
  border: 1px solid var(--line-strong);
  background: transparent;
  color: var(--muted);
  border-radius: 8px;
  padding: 8px;
  font-size: 12px;
  cursor: pointer;
}
.rbs__reset:hover { color: var(--ink); border-color: var(--ink); }

.rbs__block { display: grid; gap: 8px; }
.rbs__pal-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
.rbs__pal {
  border: 1px solid var(--line-strong);
  background: var(--surface);
  border-radius: 10px;
  padding: 9px;
  display: grid;
  gap: 6px;
  cursor: pointer;
  text-align: left;
  color: var(--ink);
  transition: border-color 0.16s ease, background-color 0.16s ease;
}
.rbs__pal:hover { border-color: var(--ink); background: var(--surface-elevated); }
.rbs__swatches { display: flex; gap: 4px; }
.rbs__swatches i { width: 16px; height: 16px; border-radius: 50%; border: 1px solid var(--line-strong); display: block; }
.rbs__pal small { font-family: var(--font-mono); font-size: 10px; color: var(--ink); }

.rbs__colors { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
.rbs__colors label {
  display: flex; justify-content: space-between; align-items: center;
  border: 1px solid var(--line-strong); background: var(--surface-elevated); border-radius: 8px; padding: 6px 10px;
  font-family: var(--font-mono); font-size: 10.5px; color: var(--ink-soft);
}
.rbs__colors input { width: 26px; height: 22px; border: 0; padding: 0; background: transparent; cursor: pointer; }

.rbs__slider { display: grid; gap: 5px; font-family: var(--font-mono); font-size: 10.5px; color: var(--ink-soft); }
.rbs__slider input { width: 100%; accent-color: var(--cobalt); cursor: pointer; }
.rbs__toggles { display: grid; gap: 7px; padding-top: 8px; border-top: 1px solid var(--line); }
.rbs__toggles label { display: flex; align-items: center; gap: 8px; font-size: 13px; color: var(--ink-soft); cursor: pointer; }
.rbs__toggles input { accent-color: var(--cobalt); }

.rbs__canvas-wrap { display: grid; gap: 10px; min-width: 0; }
.rbs__canvas-head {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  font-family: var(--font-mono);
  font-size: 10.5px;
  color: var(--muted);
}
.rbs__code-toggle {
  border: 1px solid var(--line-strong);
  background: var(--paper);
  color: var(--ink);
  border-radius: var(--r-pill);
  padding: 5px 12px;
  font-family: var(--font-mono);
  font-size: 10px;
  cursor: pointer;
}
.rbs__code-toggle:hover { border-color: var(--ink); }

.rbs__stage {
  background: radial-gradient(circle, var(--line-strong) 1px, transparent 1px) 0 0 / 18px 18px var(--surface-sunken);
  border: 1px solid var(--line-strong);
  border-radius: 14px;
  padding: 18px;
  display: grid;
  place-items: center;
  min-height: 460px;
}
.rbs__frame {
  width: 100%;
  height: 480px;
  border-radius: 12px;
  overflow: hidden;
  border: 1px solid var(--line-strong);
  background: #FFFFFF;
  transition: width 0.25s var(--br-ease);
  box-shadow: var(--shadow-card);
}
.rbs__frame--desktop { width: 100%; }
.rbs__frame--tablet { width: min(100%, 640px); }
.rbs__frame--mobile { width: min(100%, 375px); }
.rbs__frame iframe { width: 100%; height: 100%; border: 0; display: block; }

.rbs__code {
  margin: 0;
  padding: 16px;
  border-radius: 12px;
  background: #111114;
  color: #FAF9F5;
  font-family: var(--font-mono);
  font-size: 11px;
  line-height: 1.55;
  max-height: 280px;
  overflow: auto;
  white-space: pre-wrap;
  word-break: break-word;
}

@media (max-width: 960px) {
  .rbs__workspace { grid-template-columns: 1fr; }
  .rbs__pane { max-height: none; }
  .rbs__frame { height: 420px; }
}
@media (max-width: 760px) {
  .rbs__tpl-grid {
    grid-template-columns: none;
    grid-auto-flow: column;
    grid-auto-columns: minmax(170px, 64%);
    overflow-x: auto;
    padding-bottom: 6px;
    scroll-snap-type: x mandatory;
  }
  .rbs__tpl-card { scroll-snap-align: start; }
  .rbs__stage { min-height: 360px; padding: 12px; }
  .rbs__frame { height: 370px; }
}
</style>
