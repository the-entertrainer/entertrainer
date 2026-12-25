<script setup lang="ts">
type LabTab = 'load' | 'spacing' | 'dual'

const activeTab = ref<LabTab>('load')
const itemCount = ref(4)
const chunked = ref(false)
const spacingMode = ref<'cram' | 'spaced'>('spaced')
const activeDay = ref<number>(3)
const dualMode = ref<'wall' | 'paired'>('paired')

const effectiveSlots = computed(() => {
  if (!chunked.value) return itemCount.value
  return Math.ceil(itemCount.value / 3)
})

const loadState = computed(() => {
  const s = effectiveSlots.value
  if (s <= 4) return { tone: 'ok', label: 'Optimal fit', note: 'Fits inside the 4-slot working memory window. Learners process and transfer without fatigue.' }
  if (s <= 6) return { tone: 'warn', label: 'Rising strain', note: 'Working memory is crowded. Chunk related concepts or tuck details behind a click layer.' }
  return { tone: 'over', label: 'Cognitive overload', note: 'Items drop out of working memory. Split this slide across progressive layers or use Dual Coding.' }
})

const nodes = computed(() => {
  const n = itemCount.value
  return Array.from({ length: n }, (_, i) => {
    const group = Math.floor(i / 3)
    const inGroup = i % 3
    if (chunked.value) {
      const gx = (group - (Math.ceil(n / 3) - 1) / 2) * 86
      const gy = (inGroup - 1) * 26
      return { id: i, x: 180 + gx, y: 88 + gy, group }
    }
    const angle = (i / n) * Math.PI * 2 - Math.PI / 2
    const rx = n > 5 ? 114 : 88
    const ry = n > 5 ? 54 : 44
    return { id: i, x: 180 + Math.cos(angle) * rx, y: 88 + Math.sin(angle) * ry, group }
  })
})

const SPACING_POINTS = {
  cram: [
    { day: 0, label: 'Day 0', ret: 100, note: 'Feels fluent right after reading.' },
    { day: 1, label: 'Day 1', ret: 48, note: 'Half fades within 24 hours without retrieval.' },
    { day: 3, label: 'Day 3', ret: 27, note: 'No active recall cue weakens trace.' },
    { day: 7, label: 'Day 7', ret: 18, note: 'Most learners need to relearn from scratch.' }
  ],
  spaced: [
    { day: 0, label: 'Day 0', ret: 100, note: 'Initial interactive scenario.' },
    { day: 1, label: 'Day 1', ret: 86, note: '60-second recall check resets decay slope.' },
    { day: 3, label: 'Day 3', ret: 88, note: 'Second spaced check strengthens schema.' },
    { day: 7, label: 'Day 7', ret: 84, note: 'Durable long-term transfer for on-the-job recall.' }
  ]
} as const

const activePoint = computed(() => {
  const pts = SPACING_POINTS[spacingMode.value]
  return pts.find((p) => p.day === activeDay.value) ?? pts[2]
})

const curvePath = computed(() => {
  if (spacingMode.value === 'cram') {
    return 'M 28 24 C 90 105, 175 134, 332 146'
  }
  return 'M 28 24 Q 68 78 108 42 Q 158 70 212 36 Q 272 58 332 42'
})

const curveArea = computed(() => `${curvePath.value} L 332 162 L 28 162 Z`)
</script>

<template>
  <section class="csp" aria-label="Interactive Cognitive Science Playground">
    <div class="csp__head">
      <div class="csp__head-copy">
        <span class="br-meta csp__kicker">Interactive Lab · Tap to Try</span>
        <h2 class="br-display csp__title">Feel the science before you build the slide</h2>
      </div>

      <div class="csp__tabs" role="tablist" aria-label="Cognitive science experiments">
        <button
          type="button"
          role="tab"
          class="csp__tab"
          :class="{ 'is-active': activeTab === 'load' }"
          :aria-selected="activeTab === 'load'"
          @click="activeTab = 'load'"
        >
          01 · Cognitive Load
        </button>
        <button
          type="button"
          role="tab"
          class="csp__tab"
          :class="{ 'is-active': activeTab === 'spacing' }"
          :aria-selected="activeTab === 'spacing'"
          @click="activeTab = 'spacing'"
        >
          02 · Spacing Curve
        </button>
        <button
          type="button"
          role="tab"
          class="csp__tab"
          :class="{ 'is-active': activeTab === 'dual' }"
          :aria-selected="activeTab === 'dual'"
          @click="activeTab = 'dual'"
        >
          03 · Dual Coding
        </button>
      </div>
    </div>

    <!-- TAB 1: Cognitive Load -->
    <div v-if="activeTab === 'load'" class="csp__stage">
      <div class="csp__canvas-panel" :data-tone="loadState.tone">
        <div class="csp__stage-top br-meta">
          <span>Working Memory Field</span>
          <span class="csp__pill" :data-tone="loadState.tone">
            {{ effectiveSlots }} {{ effectiveSlots === 1 ? 'slot' : 'slots' }} used · {{ loadState.label }}
          </span>
        </div>

        <svg class="csp__svg" viewBox="0 0 360 176" aria-hidden="true">
          <circle cx="180" cy="88" r="68" class="csp__orbit" />
          <circle cx="180" cy="88" r="34" class="csp__orbit csp__orbit--inner" />
          <g v-for="n in nodes" :key="n.id" class="csp__node-g" :style="{ transform: `translate(${n.x}px, ${n.y}px)` }">
            <circle r="13" class="csp__node" :class="{ 'is-over': loadState.tone === 'over', 'is-warn': loadState.tone === 'warn' }" />
            <text y="4" text-anchor="middle" class="csp__node-t">{{ n.id + 1 }}</text>
          </g>
        </svg>

        <div class="csp__meter">
          <div class="csp__meter-track">
            <div class="csp__meter-fill" :data-tone="loadState.tone" :style="{ width: `${Math.min(100, Math.round((effectiveSlots / 7) * 100))}%` }" />
          </div>
          <span class="br-meta csp__meter-cap">Cowan’s limit ≈ 4 active chunks</span>
        </div>
      </div>

      <div class="csp__controls">
        <div class="csp__ctrl-block">
          <div class="csp__ctrl-head">
            <label for="csp-items" class="csp__label">Concepts on one slide</label>
            <span class="csp__val">{{ itemCount }}</span>
          </div>
          <input id="csp-items" v-model.number="itemCount" type="range" min="1" max="9" class="csp__range" />
        </div>

        <div class="csp__ctrl-block">
          <span class="csp__label">Organization strategy</span>
          <div class="csp__seg">
            <button type="button" class="csp__seg-btn" :class="{ 'is-on': !chunked }" @click="chunked = false">
              Raw ungrouped list
            </button>
            <button type="button" class="csp__seg-btn" :class="{ 'is-on': chunked }" @click="chunked = true">
              Chunked (groups of 3)
            </button>
          </div>
        </div>

        <p class="csp__insight">{{ loadState.note }}</p>

        <div class="csp__storyline-tip">
          <span class="br-meta csp__tip-tag">Storyline 360 rule</span>
          <p>Keep base layers to 3 or 4 chunks max. Move secondary detail onto click-to-reveal layers tracked with a Number variable.</p>
        </div>
      </div>
    </div>

    <!-- TAB 2: Spacing Curve -->
    <div v-else-if="activeTab === 'spacing'" class="csp__stage">
      <div class="csp__canvas-panel">
        <div class="csp__stage-top br-meta">
          <span>7-Day Retention Curve</span>
          <span class="csp__pill" :data-tone="spacingMode === 'spaced' ? 'ok' : 'over'">
            {{ spacingMode === 'spaced' ? '84% Day-7 Recall' : '18% Day-7 Recall' }}
          </span>
        </div>

        <svg class="csp__svg" viewBox="0 0 360 176" aria-hidden="true">
          <line x1="28" y1="24" x2="28" y2="162" class="csp__axis" />
          <line x1="28" y1="162" x2="340" y2="162" class="csp__axis" />
          <path :d="curveArea" class="csp__area" :class="spacingMode === 'spaced' ? 'is-spaced' : 'is-cram'" />
          <path :d="curvePath" class="csp__curve" :class="spacingMode === 'spaced' ? 'is-spaced' : 'is-cram'" />
          <g v-for="(pt, idx) in SPACING_POINTS[spacingMode]" :key="pt.day" class="csp__pt">
            <circle
              :cx="28 + idx * 101"
              :cy="162 - (pt.ret / 100) * 138"
              r="6"
              :class="{ 'is-hot': pt.day === activeDay }"
            />
            <text :x="28 + idx * 101" y="174" text-anchor="middle" class="csp__axis-t">{{ pt.label }}</text>
          </g>
        </svg>

        <div class="csp__day-row">
          <button
            v-for="pt in SPACING_POINTS[spacingMode]"
            :key="pt.day"
            type="button"
            class="csp__day-btn br-meta"
            :class="{ 'is-on': pt.day === activeDay }"
            @click="activeDay = pt.day"
          >
            {{ pt.label }} · {{ pt.ret }}%
          </button>
        </div>
      </div>

      <div class="csp__controls">
        <div class="csp__ctrl-block">
          <span class="csp__label">Practice schedule</span>
          <div class="csp__seg">
            <button type="button" class="csp__seg-btn" :class="{ 'is-on': spacingMode === 'cram' }" @click="spacingMode = 'cram'">
              One-sitting cram
            </button>
            <button type="button" class="csp__seg-btn" :class="{ 'is-on': spacingMode === 'spaced' }" @click="spacingMode = 'spaced'">
              Spaced retrieval
            </button>
          </div>
        </div>

        <p class="csp__insight"><strong>{{ activePoint.label }} ({{ activePoint.ret }}%):</strong> {{ activePoint.note }}</p>

        <div class="csp__storyline-tip">
          <span class="br-meta csp__tip-tag">Storyline 360 rule</span>
          <p>Replace end-of-course 20-question quizzes with 1-minute scenario recalls woven across modules and follow-up nudges.</p>
        </div>
      </div>
    </div>

    <!-- TAB 3: Dual Coding -->
    <div v-else class="csp__stage">
      <div class="csp__canvas-panel">
        <div class="csp__stage-top br-meta">
          <span>Slide Layout Compare</span>
          <span class="csp__pill" :data-tone="dualMode === 'paired' ? 'ok' : 'over'">
            {{ dualMode === 'paired' ? 'Dual Channel Balance' : 'Verbal Bottleneck' }}
          </span>
        </div>

        <div v-if="dualMode === 'wall'" class="csp__mock csp__mock--wall">
          <p class="csp__mock-h">Slide 14: Safety Protocol Overview</p>
          <p class="csp__mock-p">In order to maintain regulatory compliance across all facilities, personnel must verify protective gear, complete digital logging before entry, inspect air seals every four hours, and notify supervisors prior to maintenance.</p>
          <span class="csp__mock-badge br-meta">+ Decorative stock photo</span>
        </div>

        <div v-else class="csp__mock csp__mock--paired">
          <div class="csp__mock-vis" aria-hidden="true">
            <span class="csp__step-dot">1</span>
            <span class="csp__step-line" />
            <span class="csp__step-dot">2</span>
            <span class="csp__step-line" />
            <span class="csp__step-dot is-gold">3</span>
          </div>
          <div class="csp__mock-cues">
            <strong>Gear check → Log entry → 4h seal audit</strong>
            <span>One visual flow + 10 words leaves room to think.</span>
          </div>
        </div>
      </div>

      <div class="csp__controls">
        <div class="csp__ctrl-block">
          <span class="csp__label">Compare slide pattern</span>
          <div class="csp__seg">
            <button type="button" class="csp__seg-btn" :class="{ 'is-on': dualMode === 'wall' }" @click="dualMode = 'wall'">
              Text wall + narration
            </button>
            <button type="button" class="csp__seg-btn" :class="{ 'is-on': dualMode === 'paired' }" @click="dualMode = 'paired'">
              Visual diagram + cue
            </button>
          </div>
        </div>

        <p class="csp__insight">
          {{ dualMode === 'wall'
            ? 'Reading dense text while listening to narration jams the exact same phonological loop.'
            : 'Pairing an explanatory diagram with brief spoken or labeled cues uses visual and verbal channels together.' }}
        </p>

        <div class="csp__storyline-tip">
          <span class="br-meta csp__tip-tag">Storyline 360 rule</span>
          <p>Cut on-screen narration transcripts. Keep labels under 12 words and animate diagram states in sync with voice beats.</p>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.csp {
  width: 100%;
  border-radius: 20px;
  background: #09090B;
  color: #F5F2EA;
  border: 1px solid rgba(245, 242, 234, 0.14);
  padding: clamp(18px, 3vw, 30px);
  display: grid;
  gap: 20px;
}

.csp__head {
  display: flex;
  flex-wrap: wrap;
  align-items: flex-end;
  justify-content: space-between;
  gap: 14px;
}

.csp__head-copy { display: grid; gap: 6px; }
.csp__kicker { color: #FFD43B; font-size: 11px; }
.csp__title { margin: 0; font-size: clamp(24px, 3.8vw, 36px); line-height: 1.02; color: #F5F2EA; }

.csp__tabs { display: flex; flex-wrap: wrap; gap: 6px; }
.csp__tab {
  min-height: 44px;
  padding: 0 14px;
  border-radius: 999px;
  border: 1px solid rgba(245, 242, 234, 0.18);
  background: rgba(255, 255, 255, 0.04);
  color: #CECCC4;
  font: 600 11.5px/1 var(--font-mono);
  letter-spacing: 0.06em;
  text-transform: uppercase;
  cursor: pointer;
  transition: background-color 0.18s ease, color 0.18s ease, border-color 0.18s ease;
}
.csp__tab:hover { border-color: #FFD43B; color: #FFFFFF; }
.csp__tab.is-active { background: #FFD43B; color: #111114; border-color: #FFD43B; }

.csp__stage {
  display: grid;
  grid-template-columns: 1.15fr 1fr;
  gap: 18px;
  align-items: stretch;
}
@media (max-width: 780px) {
  .csp__stage { grid-template-columns: 1fr; }
}

.csp__canvas-panel {
  border-radius: 14px;
  background: #121216;
  border: 1px solid rgba(245, 242, 234, 0.12);
  padding: 16px;
  display: grid;
  gap: 12px;
  align-content: space-between;
}

.csp__stage-top {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  color: #9E9EA8;
  font-size: 10.5px;
}

.csp__pill {
  padding: 4px 10px;
  border-radius: 999px;
  font-size: 10.5px;
}
.csp__pill[data-tone="ok"] { background: rgba(255, 212, 59, 0.16); color: #FFD43B; }
.csp__pill[data-tone="warn"] { background: rgba(245, 158, 11, 0.18); color: #FBBF24; }
.csp__pill[data-tone="over"] { background: rgba(255, 77, 42, 0.2); color: #FF785E; }

.csp__svg { width: 100%; height: auto; display: block; overflow: visible; }
.csp__orbit { fill: none; stroke: rgba(245, 242, 234, 0.14); stroke-dasharray: 4 5; }
.csp__orbit--inner { stroke: rgba(255, 212, 59, 0.28); stroke-dasharray: none; }

.csp__node-g { transition: transform 0.42s cubic-bezier(0.19, 1, 0.22, 1); }
.csp__node { fill: #FFD43B; transition: fill 0.2s ease; }
.csp__node.is-warn { fill: #F59E0B; }
.csp__node.is-over { fill: #FF4D2A; }
.csp__node-t { font: 700 10px/1 var(--font-mono); fill: #111114; }

.csp__meter { display: grid; gap: 6px; }
.csp__meter-track { height: 7px; border-radius: 999px; background: rgba(255, 255, 255, 0.1); overflow: hidden; }
.csp__meter-fill { height: 100%; border-radius: 999px; background: #FFD43B; transition: width 0.25s ease, background-color 0.2s ease; }
.csp__meter-fill[data-tone="warn"] { background: #F59E0B; }
.csp__meter-fill[data-tone="over"] { background: #FF4D2A; }
.csp__meter-cap { color: #9E9EA8; font-size: 10px; }

.csp__axis { stroke: rgba(245, 242, 234, 0.24); stroke-width: 1.5; }
.csp__axis-t { font: 600 9.5px/1 var(--font-mono); fill: #9E9EA8; }
.csp__curve { fill: none; stroke-width: 3; stroke-linecap: round; transition: d 0.35s ease, stroke 0.25s ease; }
.csp__curve.is-spaced { stroke: #FFD43B; }
.csp__curve.is-cram { stroke: #FF4D2A; }
.csp__area.is-spaced { fill: rgba(255, 212, 59, 0.12); }
.csp__area.is-cram { fill: rgba(255, 77, 42, 0.12); }
.csp__pt circle { fill: #09090B; stroke: #FFD43B; stroke-width: 2; transition: r 0.2s ease; }
.csp__pt circle.is-hot { fill: #FFD43B; r: 7.5; }

.csp__day-row { display: flex; flex-wrap: wrap; gap: 6px; }
.csp__day-btn {
  min-height: 36px;
  padding: 0 10px;
  border-radius: 8px;
  border: 1px solid rgba(245, 242, 234, 0.14);
  background: transparent;
  color: #CECCC4;
  font-size: 10px;
  cursor: pointer;
}
.csp__day-btn.is-on { background: #F5F2EA; color: #111114; border-color: #F5F2EA; }

.csp__mock {
  border-radius: 10px;
  padding: 16px;
  border: 1px solid rgba(245, 242, 234, 0.14);
  background: #17171C;
  display: grid;
  gap: 10px;
}
.csp__mock-h { margin: 0; font: 700 14px/1.2 var(--font-ui); color: #FF785E; }
.csp__mock-p { margin: 0; font: 400 12.5px/1.5 var(--font-ui); color: #CECCC4; }
.csp__mock-badge { color: #9E9EA8; font-size: 10px; }
.csp__mock--paired { gap: 14px; padding: 22px 16px; }
.csp__mock-vis { display: flex; align-items: center; gap: 8px; }
.csp__step-dot {
  width: 34px; height: 34px; border-radius: 50%;
  border: 2px solid #F5F2EA; display: grid; place-items: center;
  font: 700 13px/1 var(--font-mono); color: #F5F2EA; flex: none;
}
.csp__step-dot.is-gold { background: #FFD43B; color: #111114; border-color: #FFD43B; }
.csp__step-line { flex: 1; height: 2px; background: rgba(245, 242, 234, 0.3); }
.csp__mock-cues { display: grid; gap: 4px; font-size: 14px; }
.csp__mock-cues span { font-size: 13px; color: #CECCC4; }

.csp__controls {
  display: grid;
  gap: 14px;
  align-content: start;
}
.csp__ctrl-block { display: grid; gap: 8px; }
.csp__ctrl-head { display: flex; justify-content: space-between; align-items: baseline; }
.csp__label { font: 600 12px/1.2 var(--font-mono); text-transform: uppercase; letter-spacing: 0.08em; color: #CECCC4; }
.csp__val { font: 700 22px/1 var(--font-mono); color: #FFD43B; }
.csp__range { width: 100%; min-height: 36px; accent-color: #FFD43B; cursor: pointer; }

.csp__seg { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; }
.csp__seg-btn {
  min-height: 44px;
  padding: 8px 10px;
  border-radius: 10px;
  border: 1px solid rgba(245, 242, 234, 0.2);
  background: rgba(255, 255, 255, 0.04);
  color: #F5F2EA;
  font: 600 13px/1.2 var(--font-ui);
  cursor: pointer;
  transition: background-color 0.16s ease, color 0.16s ease, border-color 0.16s ease;
}
.csp__seg-btn.is-on { background: #F5F2EA; color: #111114; border-color: #F5F2EA; }

.csp__insight { margin: 0; font: 400 14.5px/1.5 var(--font-ui); color: #CECCC4; }

.csp__storyline-tip {
  border-left: 3px solid #759BFF;
  background: rgba(117, 155, 255, 0.1);
  border-radius: 0 10px 10px 0;
  padding: 12px 14px;
  display: grid;
  gap: 4px;
}
.csp__tip-tag { color: #9DB8FF; font-size: 10px; }
.csp__storyline-tip p { margin: 0; font: 400 13.5px/1.45 var(--font-ui); color: #F5F2EA; }

@media (prefers-reduced-motion: reduce) {
  .csp__node-g, .csp__node, .csp__meter-fill, .csp__curve, .csp__tab, .csp__seg-btn { transition: none !important; }
}
html[data-reduce-motion="on"] .csp__node-g,
html[data-reduce-motion="on"] .csp__node,
html[data-reduce-motion="on"] .csp__meter-fill,
html[data-reduce-motion="on"] .csp__curve,
html[data-reduce-motion="on"] .csp__tab,
html[data-reduce-motion="on"] .csp__seg-btn { transition: none !important; }
</style>
