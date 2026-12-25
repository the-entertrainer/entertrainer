<script setup lang="ts">
import { STORYLINE_RECIPES } from '~/content/cogsci-storyline'

const activeId = ref(STORYLINE_RECIPES[0]!.id)
const active = computed(() => STORYLINE_RECIPES.find((r) => r.id === activeId.value) ?? STORYLINE_RECIPES[0]!)

// Live preview state matching Storyline variables
const simLoad = ref(45)
const simActual = ref(45)
const simPredict = ref(85)
const simCard = ref(0)
const simNote = ref('Chunk slide 4 into two layers')
const simClosed = ref(false)
const copied = ref(false)
let copyTimer: ReturnType<typeof setTimeout> | undefined

async function copySnippet() {
  if (!import.meta.client) return
  try {
    await navigator.clipboard.writeText(active.value.jsCode)
    copied.value = true
    clearTimeout(copyTimer)
    copyTimer = setTimeout(() => { copied.value = false }, 2200)
  } catch {
    copied.value = false
  }
}

onBeforeUnmount(() => clearTimeout(copyTimer))
</script>

<template>
  <section id="storyline-studio" class="sls" aria-label="Articulate Storyline 360 Interactivity Studio">
    <div class="sls__head">
      <div class="sls__head-copy">
        <span class="br-meta sls__kicker">Articulate Storyline 360 · Live Interactivity Lab</span>
        <h2 class="br-display sls__title">Upgrade Next-button slides with GSAP and variables</h2>
        <p class="sls__sub">Test the interaction live, inspect the Storyline variable setup, and copy the trigger script straight into your project.</p>
      </div>
    </div>

    <div class="sls__pills" role="tablist" aria-label="Storyline 360 recipes">
      <button
        v-for="(rec, idx) in STORYLINE_RECIPES"
        :key="rec.id"
        type="button"
        role="tab"
        class="sls__pill"
        :class="{ 'is-active': rec.id === activeId }"
        :aria-selected="rec.id === activeId"
        @click="activeId = rec.id"
      >
        <span>0{{ idx + 1 }} · {{ rec.title }}</span>
      </button>
    </div>

    <div class="sls__grid">
      <!-- Interactive Sandbox -->
      <div class="sls__sandbox">
        <div class="sls__box-top br-meta">
          <span>Live Storyline Preview</span>
          <span class="sls__cog">{{ active.cogPrinciple }}</span>
        </div>

        <!-- Preview 1: CogLoad Meter -->
        <div v-if="active.id === 'cog-load-meter'" class="sls__demo">
          <div class="sls__row-split">
            <label for="sl-load" class="sls__lbl">Variable: CogLoad = {{ simLoad }}</label>
            <span class="br-meta sls__badge">{{ simLoad <= 50 ? 'Clean' : simLoad <= 75 ? 'Dense' : 'Overload' }}</span>
          </div>
          <input id="sl-load" v-model.number="simLoad" type="range" min="10" max="100" class="sls__range" />
          <div class="sls__bar-track">
            <div class="sls__bar-fill" :style="{ transform: `scaleX(${simLoad / 100})` }" />
          </div>
          <p class="sls__demo-note">In Storyline, naming your bar <code>loadFill</code> in Accessibility lets GSAP scale it cleanly from 0 to 100.</p>
        </div>

        <!-- Preview 2: Confidence Calibration -->
        <div v-else-if="active.id === 'confidence-calibration'" class="sls__demo">
          <div class="sls__row-split">
            <label for="sl-pred" class="sls__lbl">ConfidencePre = {{ simPredict }}%</label>
            <span class="br-meta sls__badge">ActualScore = {{ simActual }}%</span>
          </div>
          <input id="sl-pred" v-model.number="simPredict" type="range" min="10" max="100" class="sls__range" />
          <div class="sls__cal-bars">
            <div class="sls__cal-row">
              <span class="br-meta">Predicted</span>
              <div class="sls__bar-track"><div class="sls__bar-fill is-cobalt" :style="{ transform: `scaleX(${simPredict / 100})` }" /></div>
            </div>
            <div class="sls__cal-row">
              <span class="br-meta">Actual</span>
              <div class="sls__bar-track"><div class="sls__bar-fill" :style="{ transform: `scaleX(${simActual / 100})` }" /></div>
            </div>
          </div>
          <button type="button" class="sls__mini-btn" @click="simActual = simActual === 45 ? 85 : 45">
            Toggle Scenario Score ({{ simActual }}%)
          </button>
        </div>

        <!-- Preview 3: Choice Cards -->
        <div v-else-if="active.id === 'kinetic-choice-cards'" class="sls__demo">
          <span class="sls__lbl">SelectedOption = {{ simCard || 'none' }}</span>
          <div class="sls__cards">
            <button
              v-for="n in [1, 2, 3]"
              :key="n"
              type="button"
              class="sls__card"
              :class="{ 'is-picked': simCard === n, 'is-dim': simCard > 0 && simCard !== n }"
              @click="simCard = simCard === n ? 0 : n"
            >
              <strong>Option 0{{ n }}</strong>
              <span>{{ n === 1 ? 'Chunk across layers' : n === 2 ? 'Dump 8 bullets' : 'Test after 3 days' }}</span>
            </button>
          </div>
        </div>

        <!-- Preview 4: Zeigarnik Loop Closure -->
        <div v-else class="sls__demo">
          <label for="sl-note" class="sls__lbl">TextEntry: NextStepNote</label>
          <input id="sl-note" v-model="simNote" type="text" class="sls__input" @input="simClosed = false" />
          <div class="sls__row-split">
            <button type="button" class="sls__mini-btn" @click="simClosed = simNote.trim().length > 2">
              Commit &amp; Close Loop
            </button>
            <span v-if="simClosed" class="sls__stamp br-meta">LoopClosed = true</span>
          </div>
        </div>

        <!-- Variables + Trigger Setup -->
        <div class="sls__spec">
          <div class="sls__vars">
            <span class="br-meta sls__spec-h">Storyline Variables</span>
            <div v-for="v in active.variables" :key="v.name" class="sls__var-row">
              <code>{{ v.name }}</code>
              <span>{{ v.type }} · default {{ v.initial || '""' }}</span>
            </div>
          </div>
          <div class="sls__trigger">
            <span class="br-meta sls__spec-h">Trigger Setup</span>
            <p>{{ active.triggerSetup }}</p>
            <p class="sls__a11y"><strong>Accessibility:</strong> {{ active.accessibilityNote }}</p>
          </div>
        </div>
      </div>

      <!-- Copy-Paste JS Panel -->
      <div class="sls__code-panel">
        <div class="sls__code-top">
          <span class="br-meta">Execute JavaScript Trigger</span>
          <button type="button" class="sls__copy" @click="copySnippet">
            <EdSignalIcon :name="copied ? 'check' : 'word'" />
            <span>{{ copied ? 'Copied trigger JS' : 'Copy JS' }}</span>
          </button>
        </div>
        <pre class="sls__pre"><code>{{ active.jsCode }}</code></pre>
        <p class="sls__summary">{{ active.summary }}</p>
      </div>
    </div>
  </section>
</template>

<style scoped>
.sls {
  border-radius: 20px;
  background: var(--surface-elevated);
  border: 1px solid var(--line-strong);
  padding: clamp(18px, 3vw, 28px);
  display: grid;
  gap: 18px;
}

.sls__head-copy { display: grid; gap: 6px; }
.sls__kicker { color: var(--cobalt); font-size: 11px; }
.sls__title { margin: 0; font-size: clamp(24px, 4vw, 36px); line-height: 1.02; color: var(--ink); }
.sls__sub { margin: 0; font: 400 15px/1.5 var(--font-ui); color: var(--ink-soft); max-width: 60ch; }

.sls__pills { display: flex; flex-wrap: wrap; gap: 8px; }
.sls__pill {
  min-height: 44px;
  padding: 0 14px;
  border-radius: var(--r-pill);
  border: 1px solid var(--line-strong);
  background: var(--surface);
  color: var(--ink);
  font: 600 12.5px/1 var(--font-ui);
  cursor: pointer;
  transition: background-color 0.16s ease, color 0.16s ease, border-color 0.16s ease;
}
.sls__pill:hover { border-color: var(--ink); }
.sls__pill.is-active { background: var(--accent); color: var(--accent-ink); border-color: var(--accent); }

.sls__grid {
  display: grid;
  grid-template-columns: 1.05fr 1fr;
  gap: 16px;
}
@media (max-width: 820px) { .sls__grid { grid-template-columns: 1fr; } }

.sls__sandbox {
  border-radius: 14px;
  background: var(--surface);
  border: 1px solid var(--line);
  padding: 16px;
  display: grid;
  gap: 16px;
  align-content: start;
}

.sls__box-top {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 8px;
  font-size: 10.5px;
  color: var(--muted);
}
.sls__cog { color: var(--cobalt); }

.sls__demo {
  background: var(--paper);
  border: 1px solid var(--line-strong);
  border-radius: 12px;
  padding: 14px;
  display: grid;
  gap: 12px;
}
.sls__row-split { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 8px; }
.sls__lbl { font: 600 12px/1.2 var(--font-mono); color: var(--ink); }
.sls__badge { padding: 3px 8px; border-radius: 6px; background: var(--accent); color: var(--accent-ink); font-size: 10px; }
.sls__range { width: 100%; min-height: 36px; accent-color: var(--cobalt); cursor: pointer; }

.sls__bar-track { height: 10px; border-radius: 999px; background: var(--surface-sunken); overflow: hidden; }
.sls__bar-fill {
  height: 100%;
  width: 100%;
  transform-origin: 0% 50%;
  background: var(--accent);
  border-radius: 999px;
  transition: transform 0.36s cubic-bezier(0.19, 1, 0.22, 1);
}
.sls__bar-fill.is-cobalt { background: var(--cobalt); }
.sls__cal-bars { display: grid; gap: 8px; }
.sls__cal-row { display: grid; grid-template-columns: 78px 1fr; align-items: center; gap: 10px; font-size: 10.5px; color: var(--muted); }

.sls__mini-btn {
  min-height: 44px;
  padding: 0 16px;
  border-radius: var(--r-pill);
  border: 1px solid var(--ink);
  background: var(--ink);
  color: var(--paper);
  font: 700 13px/1 var(--font-ui);
  cursor: pointer;
  justify-self: start;
}

.sls__cards { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 8px; }
@media (max-width: 520px) { .sls__cards { grid-template-columns: 1fr; } }
.sls__card {
  border: 1px solid var(--line-strong);
  border-radius: 10px;
  padding: 12px;
  background: var(--surface-elevated);
  color: var(--ink);
  text-align: left;
  display: grid;
  gap: 4px;
  cursor: pointer;
  transition: transform 0.28s cubic-bezier(0.19, 1, 0.22, 1), opacity 0.2s ease, border-color 0.2s ease;
}
.sls__card strong { font: 700 12px/1.2 var(--font-mono); color: var(--cobalt); }
.sls__card span { font: 500 12.5px/1.3 var(--font-ui); }
.sls__card.is-picked { transform: translateY(-4px) scale(1.02); border-color: var(--accent); background: var(--accent-soft); }
.sls__card.is-dim { opacity: 0.52; transform: scale(0.97); }

.sls__input {
  width: 100%;
  min-height: 44px;
  padding: 8px 12px;
  border-radius: 8px;
  border: 1px solid var(--line-strong);
  background: var(--surface);
  color: var(--ink);
  font: 500 14px/1.3 var(--font-ui);
}

.sls__stamp {
  padding: 4px 10px;
  border: 1.5px solid var(--ink);
  background: var(--accent);
  color: var(--accent-ink);
  border-radius: 6px;
  font-size: 10.5px;
  transform: rotate(-2deg);
}

.sls__demo-note { margin: 0; font-size: 12.5px; color: var(--ink-soft); }
.sls__demo-note code, .sls__var-row code { font-family: var(--font-mono); background: var(--surface); padding: 2px 6px; border-radius: 5px; font-size: 12px; }

.sls__spec { display: grid; gap: 12px; }
.sls__spec-h { display: block; color: var(--muted); font-size: 10.5px; margin-bottom: 4px; }
.sls__var-row { display: flex; justify-content: space-between; align-items: center; gap: 8px; font-size: 12.5px; padding: 5px 0; border-bottom: 1px solid var(--line); }
.sls__trigger p { margin: 4px 0 0; font: 400 13.5px/1.48 var(--font-ui); color: var(--ink-soft); }
.sls__a11y { color: var(--ink) !important; }

.sls__code-panel {
  border-radius: 14px;
  background: #09090B;
  color: #F5F2EA;
  border: 1px solid rgba(245, 242, 234, 0.14);
  padding: 16px;
  display: grid;
  gap: 12px;
  align-content: start;
}
.sls__code-top { display: flex; justify-content: space-between; align-items: center; gap: 10px; color: #9E9EA8; font-size: 10.5px; }
.sls__copy {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 44px;
  padding: 0 14px;
  border-radius: 999px;
  background: #FFD43B;
  color: #111114;
  border: 0;
  font: 700 12.5px/1 var(--font-ui);
  cursor: pointer;
}
.sls__copy :deep(.ps-icon) { width: 15px; height: 15px; }

.sls__pre {
  margin: 0;
  padding: 14px;
  border-radius: 10px;
  background: #121216;
  border: 1px solid rgba(245, 242, 234, 0.12);
  font: 400 12.5px/1.55 var(--font-mono);
  color: #F5F2EA;
  overflow-x: auto;
  white-space: pre-wrap;
  word-break: break-word;
}
.sls__summary { margin: 0; font: 400 14px/1.5 var(--font-ui); color: #CECCC4; }

@media (prefers-reduced-motion: reduce) {
  .sls__bar-fill, .sls__card, .sls__pill { transition: none !important; }
  .sls__card.is-picked { transform: none; }
}
html[data-reduce-motion="on"] .sls__bar-fill,
html[data-reduce-motion="on"] .sls__card,
html[data-reduce-motion="on"] .sls__pill { transition: none !important; }
html[data-reduce-motion="on"] .sls__card.is-picked { transform: none; }
</style>
