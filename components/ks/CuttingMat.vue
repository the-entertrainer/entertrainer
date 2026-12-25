<script setup lang="ts">
import { STORYLINE_RECIPES } from '~/content/cogsci-storyline'

const soundOn = ref(false)
const activeTab = ref<'load' | 'spacing' | 'dual' | 'storyline'>('load')
const loadVal = ref(5)
const copied = ref(false)
let audioCtx: AudioContext | null = null
let gainNode: GainNode | null = null

const recipe = computed(() => STORYLINE_RECIPES[0]!)

function toggleSound() {
  soundOn.value = !soundOn.value
  if (!import.meta.client) return
  try {
    if (soundOn.value) {
      if (!audioCtx) {
        audioCtx = new AudioContext()
        const osc = audioCtx.createOscillator()
        const filter = audioCtx.createBiquadFilter()
        gainNode = audioCtx.createGain()
        osc.type = 'sine'
        osc.frequency.value = 136.1
        filter.type = 'lowpass'
        filter.frequency.value = 280
        gainNode.gain.value = 0.028
        osc.connect(filter)
        filter.connect(gainNode)
        gainNode.connect(audioCtx.destination)
        osc.start()
      }
      void audioCtx.resume()
      if (gainNode) gainNode.gain.setTargetAtTime(0.028, audioCtx.currentTime, 0.15)
    } else if (gainNode && audioCtx) {
      gainNode.gain.setTargetAtTime(0, audioCtx.currentTime, 0.12)
    }
  } catch {
    // Web Audio unavailable
  }
}

async function copyCode() {
  try {
    await navigator.clipboard.writeText(recipe.value.jsCode)
    copied.value = true
    setTimeout(() => { copied.value = false }, 1800)
  } catch {
    copied.value = false
  }
}

onBeforeUnmount(() => {
  try { void audioCtx?.close() } catch { /* ignore */ }
})
</script>

<template>
  <section class="kmat" aria-label="Drafting cutting mat desk">
    <!-- Top-right tactile audio toggle (Kyoosang Choi AirPods pill homage) -->
    <div class="kmat__audio">
      <div class="kmat__pod" aria-hidden="true">
        <i class="kmat__pod-led" :class="{ on: soundOn }" />
      </div>
      <button type="button" class="kmat__pill" :class="{ on: soundOn }" @click="toggleSound">
        {{ soundOn ? 'ON' : 'OFF' }}
      </button>
    </div>

    <div class="kmat__pad-wrap">
      <div class="kmat__pad">
        <div class="kmat__spine" aria-hidden="true">entertrainer</div>

        <div class="kmat__sheet">
          <div class="kmat__sheet-head">
            <span class="kmat__kicker">DRAFTING SHEET 001 / LIVE COGSCI &amp; STORYLINE</span>
            <div class="kmat__tabs" role="tablist">
              <button type="button" role="tab" :class="{ on: activeTab === 'load' }" @click="activeTab = 'load'">01 LOAD</button>
              <button type="button" role="tab" :class="{ on: activeTab === 'spacing' }" @click="activeTab = 'spacing'">02 SPACING</button>
              <button type="button" role="tab" :class="{ on: activeTab === 'dual' }" @click="activeTab = 'dual'">03 DUAL</button>
              <button type="button" role="tab" :class="{ on: activeTab === 'storyline' }" @click="activeTab = 'storyline'">04 JS</button>
            </div>
          </div>

          <div v-if="activeTab === 'load'" class="kmat__body">
            <h2 class="kmat__sketch-title">
              <span class="c-gold">D</span><span class="c-green">E</span><span class="c-blk">S</span><span class="c-red">I</span><span class="c-blu">G</span><span class="c-gold">N</span>
            </h2>
            <p class="kmat__note">Cognitive load rises sharply once a slide asks learners to juggle more than 4 novel concepts at once.</p>
            <label class="kmat__range-lbl">
              <span>Slide Elements: {{ loadVal }}</span>
              <span :class="loadVal > 6 ? 't-red' : loadVal > 4 ? 't-amber' : 't-green'">
                {{ loadVal > 6 ? 'OVERLOADED' : loadVal > 4 ? 'STRETCHED' : 'OPTIMAL' }}
              </span>
            </label>
            <input v-model.number="loadVal" type="range" min="1" max="9" class="kmat__range" />
            <div class="kmat__bars">
              <i v-for="n in 9" :key="n" :class="{ active: n <= loadVal, hot: n <= loadVal && loadVal > 6 }" />
            </div>
          </div>

          <div v-else-if="activeTab === 'spacing'" class="kmat__body">
            <h3 class="kmat__sub">Spaced retrieval beats one-off cramming</h3>
            <p class="kmat__note">Trigger a 1-question check at Day 1, Day 3, and Day 7 instead of stacking all 10 quiz questions at the end of a module.</p>
            <div class="kmat__rule-row">
              <span>DAY 0</span><span>DAY 1</span><span>DAY 3</span><span>DAY 7</span><span>DAY 21</span>
            </div>
            <div class="kmat__track"><i style="width: 100%" /><i style="width: 78%" /><i style="width: 60%" /><i style="width: 88%" /></div>
          </div>

          <div v-else-if="activeTab === 'dual'" class="kmat__body">
            <h3 class="kmat__sub">Pair simple ink diagrams with short audio</h3>
            <div class="kmat__compare">
              <div class="kmat__cmp kmat__cmp--bad">
                <small>AVOID</small>
                <p>Six dense paragraphs on screen while a narrator reads the exact same six paragraphs aloud.</p>
              </div>
              <div class="kmat__cmp kmat__cmp--good">
                <small>BUILD</small>
                <p>One clean visual anchor plus short spoken narration and a single learner decision.</p>
              </div>
            </div>
          </div>

          <div v-else class="kmat__body">
            <div class="kmat__code-top">
              <span class="kmat__sub kmat__sub--sm">{{ recipe.title }}</span>
              <button type="button" class="kmat__copy" @click="copyCode">{{ copied ? 'COPIED' : 'COPY JS' }}</button>
            </div>
            <pre class="kmat__pre"><code>{{ recipe.jsCode }}</code></pre>
            <NuxtLink to="/empower" class="kmat__more">Open full Storyline 360 Studio &rarr;</NuxtLink>
          </div>
        </div>
      </div>

      <!-- Subtle drafted pen line -->
      <div class="kmat__pen" aria-hidden="true" />
    </div>

    <div class="kmat__into" aria-hidden="true">into</div>
  </section>
</template>

<style scoped>
.kmat {
  position: relative;
  width: 100%;
  min-height: clamp(580px, 84svh, 760px);
  background-color: #0b0d0e;
  background-image:
    linear-gradient(rgba(29, 34, 37, 0.92) 1px, transparent 1px),
    linear-gradient(90deg, rgba(29, 34, 37, 0.92) 1px, transparent 1px),
    linear-gradient(45deg, transparent 49.8%, rgba(255, 255, 255, 0.05) 50%, transparent 50.2%),
    linear-gradient(-45deg, transparent 49.8%, rgba(255, 255, 255, 0.05) 50%, transparent 50.2%),
    radial-gradient(rgba(255, 255, 255, 0.14) 1px, transparent 1px);
  background-size: 64px 64px, 64px 64px, 280px 280px, 280px 280px, 16px 16px;
  display: grid;
  place-items: center;
  padding: clamp(64px, 8vw, 108px) clamp(16px, 4vw, 48px) 92px;
  overflow: hidden;
  border-top: 1px solid rgba(255, 255, 255, 0.08);
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}

.kmat__audio {
  position: absolute;
  top: 28px;
  right: clamp(20px, 5vw, 64px);
  display: grid;
  justify-items: center;
  gap: 8px;
  z-index: 4;
}
.kmat__pod {
  width: 48px;
  height: 38px;
  border-radius: 12px;
  background: linear-gradient(145deg, #f2f2f2, #b8b8b8 65%, #7a7a7a);
  box-shadow: 0 12px 28px rgba(0, 0, 0, 0.65);
  display: grid;
  place-items: center;
  transform: rotate(-10deg);
}
.kmat__pod-led {
  width: 5px; height: 5px; border-radius: 50%;
  background: #444;
}
.kmat__pod-led.on { background: #1fd626; box-shadow: 0 0 8px #1fd626; }
.kmat__pill {
  border: 0; border-radius: 999px;
  background: #e8352e; color: #ffffff;
  font-family: var(--font-ks-meta); font-size: 9px; letter-spacing: 0.14em;
  padding: 5px 12px; cursor: pointer;
}
.kmat__pill.on { background: #1fd626; color: #000000; font-weight: 700; }

.kmat__pad-wrap {
  position: relative;
  width: 100%;
  max-width: 780px;
  z-index: 2;
}
.kmat__pad {
  display: grid;
  grid-template-columns: 32px minmax(0, 1fr);
  background: #e6e5e1;
  color: #161616;
  box-shadow: 0 36px 90px rgba(0, 0, 0, 0.78);
  border-radius: 2px;
  overflow: hidden;
}
.kmat__spine {
  background: #0d0d0e;
  color: rgba(255, 255, 255, 0.72);
  writing-mode: vertical-rl;
  transform: rotate(180deg);
  display: grid;
  place-items: center;
  font-family: var(--font-ks-script);
  font-size: 11px;
  padding: 12px 0;
}

.kmat__sheet {
  padding: clamp(20px, 3.5vw, 36px);
  background-image: linear-gradient(90deg, rgba(0, 0, 0, 0.08) 1px, transparent 1px);
  background-size: 38px 100%;
  display: grid;
  gap: 20px;
}

.kmat__sheet-head {
  display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center; gap: 10px;
  border-bottom: 1px solid rgba(0, 0, 0, 0.22);
  padding-bottom: 12px;
}
.kmat__kicker { font-family: var(--font-ks-meta); font-size: 9.5px; letter-spacing: 0.14em; color: #444; }
.kmat__tabs { display: flex; flex-wrap: wrap; gap: 4px; }
.kmat__tabs button {
  border: 1px solid rgba(0, 0, 0, 0.24);
  background: transparent;
  color: #161616;
  font-family: var(--font-ks-meta);
  font-size: 9.5px;
  padding: 6px 10px;
  cursor: pointer;
}
.kmat__tabs button.on { background: #111111; color: #e6e5e1; border-color: #111111; }

.kmat__body { display: grid; gap: 14px; }
.kmat__sketch-title {
  margin: 0;
  font-family: var(--font-ks-serif);
  font-size: clamp(44px, 7.5vw, 76px);
  line-height: 0.96;
  letter-spacing: -0.02em;
  text-align: center;
}
.c-gold { color: #d19b00; }
.c-green { color: #198754; }
.c-blk { color: #111111; }
.c-red { color: #d12a24; }
.c-blu { color: #1d4ed8; }

.kmat__sub { margin: 0; font-family: var(--font-ks-serif); font-size: clamp(22px, 3vw, 28px); font-weight: 400; }
.kmat__sub--sm { font-size: 18px; }
.kmat__note { margin: 0; font-family: var(--font-ks-display); font-size: 14.5px; line-height: 1.5; color: #2b2b2b; max-width: 56ch; }
.kmat__range-lbl {
  display: flex; justify-content: space-between;
  font-family: var(--font-ks-meta); font-size: 10.5px; letter-spacing: 0.1em;
}
.t-red { color: #b52e28; font-weight: 700; }
.t-amber { color: #855e00; font-weight: 700; }
.t-green { color: #15803d; font-weight: 700; }
.kmat__range { width: 100%; accent-color: #111111; cursor: pointer; }
.kmat__bars { display: grid; grid-template-columns: repeat(9, 1fr); gap: 6px; }
.kmat__bars i { height: 14px; border: 1px solid rgba(0, 0, 0, 0.25); background: transparent; }
.kmat__bars i.active { background: #111111; border-color: #111111; }
.kmat__bars i.hot { background: #e8352e; border-color: #e8352e; }

.kmat__rule-row {
  display: flex; justify-content: space-between;
  font-family: var(--font-ks-meta); font-size: 9.5px; color: #444;
}
.kmat__track { display: grid; gap: 6px; }
.kmat__track i { height: 10px; background: #111111; display: block; }
.kmat__track i:nth-child(4) { background: #15803d; }

.kmat__compare { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 12px; }
.kmat__cmp { padding: 14px; border: 1px solid rgba(0, 0, 0, 0.22); background: rgba(255, 255, 255, 0.55); display: grid; gap: 5px; }
.kmat__cmp--bad { border-left: 4px solid #e8352e; }
.kmat__cmp--good { border-left: 4px solid #15803d; }
.kmat__cmp small { font-family: var(--font-ks-meta); font-size: 9.5px; letter-spacing: 0.14em; }
.kmat__cmp p { margin: 0; font-size: 13px; line-height: 1.45; }

.kmat__code-top { display: flex; justify-content: space-between; align-items: center; gap: 10px; }
.kmat__copy {
  border: 1px solid #111111; background: #111111; color: #e6e5e1;
  font-family: var(--font-ks-meta); font-size: 10px; padding: 6px 12px; cursor: pointer;
}
.kmat__pre {
  margin: 0; padding: 14px;
  background: #0b0d0e; color: #e6e5e1;
  font-family: var(--font-ks-meta); font-size: 11px; line-height: 1.5;
  white-space: pre-wrap; word-break: break-word;
  max-height: 190px; overflow-y: auto;
}
.kmat__more {
  justify-self: start;
  font-family: var(--font-ks-meta); font-size: 10px; letter-spacing: 0.14em;
  color: #111111; text-decoration: underline; text-underline-offset: 4px;
}

.kmat__pen {
  position: absolute;
  right: -28px; bottom: -22px;
  width: 14px; height: 190px;
  background: linear-gradient(90deg, #1b1b1d, #444 45%, #111);
  border-radius: 7px 7px 2px 2px;
  transform: rotate(-28deg);
  box-shadow: -12px 14px 24px rgba(0, 0, 0, 0.55);
  pointer-events: none;
}

.kmat__into {
  position: absolute;
  bottom: 24px; left: 50%; transform: translateX(-50%);
  font-family: var(--font-ks-script);
  font-size: 18px;
  color: rgba(255, 255, 255, 0.88);
  pointer-events: none;
}

@media (max-width: 680px) {
  .kmat__compare { grid-template-columns: 1fr; }
  .kmat__pen { display: none; }
  .kmat__audio { top: 14px; right: 14px; }
  .kmat__pod { width: 38px; height: 30px; }
}
</style>
