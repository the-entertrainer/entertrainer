<script setup lang="ts">
import type { LlmSkill } from '~/content/skills'

const props = defineProps<{ skill: LlmSkill }>()

const mode = ref<'output' | 'running'>('output')
const activeStep = ref(0)
const isPlaying = ref(false)
const isMuted = ref(true)
const videoEl = ref<HTMLVideoElement | null>(null)

let stepTimer: ReturnType<typeof setInterval> | undefined

function startStepCycle() {
  stopStepCycle()
  stepTimer = setInterval(() => {
    const len = props.skill.preview.runSteps.length
    if (len > 0) activeStep.value = (activeStep.value + 1) % len
  }, 2400)
}

function stopStepCycle() {
  if (stepTimer) {
    clearInterval(stepTimer)
    stepTimer = undefined
  }
}

watch(mode, (val) => {
  if (val === 'running') {
    activeStep.value = 0
    startStepCycle()
    if (videoEl.value && !videoEl.value.paused) {
      videoEl.value.pause()
      isPlaying.value = false
    }
  } else {
    stopStepCycle()
  }
})

function togglePlay() {
  const v = videoEl.value
  if (!v) return
  if (v.paused) {
    v.play().then(() => { isPlaying.value = true }).catch(() => {})
  } else {
    v.pause()
    isPlaying.value = false
  }
}

function toggleMute() {
  const v = videoEl.value
  if (!v) return
  v.muted = !v.muted
  isMuted.value = v.muted
}

onBeforeUnmount(() => stopStepCycle())
</script>

<template>
  <div class="sp">
    <div class="sp__bar">
      <span class="br-meta sp__badge">{{ skill.preview.badge }}</span>
      <div class="sp__tabs" role="tablist" :aria-label="`${skill.name} preview mode`">
        <button
          type="button"
          role="tab"
          class="sp__tab br-meta"
          :class="{ 'is-on': mode === 'output' }"
          :aria-selected="mode === 'output'"
          @click="mode = 'output'"
        >
          Output
        </button>
        <button
          type="button"
          role="tab"
          class="sp__tab br-meta"
          :class="{ 'is-on': mode === 'running' }"
          :aria-selected="mode === 'running'"
          @click="mode = 'running'"
        >
          <i class="sp__dot" aria-hidden="true" />
          Running
        </button>
      </div>
    </div>

    <!-- TAB 1: REAL OUTPUT SHOWCASE -->
    <div v-if="mode === 'output'" class="sp__stage">
      <div
        v-if="skill.preview.kind === 'video'"
        class="sp__media"
        :class="skill.preview.aspect === '21/9' ? 'sp__media--imax' : 'sp__media--hd'"
      >
        <video
          ref="videoEl"
          :src="skill.preview.videoSrc"
          :poster="skill.preview.posterSrc"
          playsinline
          loop
          :muted="isMuted"
          preload="metadata"
          class="sp__video"
          @click="togglePlay"
          @ended="isPlaying = false"
        />
        <button
          v-if="!isPlaying"
          type="button"
          class="sp__play"
          :aria-label="`Play ${skill.name} preview`"
          @click="togglePlay"
        >
          <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true">
            <path d="M8 5.5v13l11-6.5z" fill="currentColor" />
          </svg>
          <span class="br-meta">Watch output</span>
        </button>
        <div v-if="isPlaying" class="sp__ctrls">
          <button type="button" class="sp__ctrl br-meta" @click="togglePlay">Pause</button>
          <button type="button" class="sp__ctrl br-meta" @click="toggleMute">
            {{ isMuted ? 'Unmute' : 'Mute' }}
          </button>
        </div>
      </div>

      <div v-else class="sp__diff">
        <div class="sp__diff-pane sp__diff-pane--before">
          <span class="br-meta sp__diff-lbl">{{ skill.preview.beforeLabel }}</span>
          <p class="sp__diff-txt">{{ skill.preview.beforeText }}</p>
        </div>
        <div class="sp__diff-pane sp__diff-pane--after">
          <span class="br-meta sp__diff-lbl sp__diff-lbl--gold">{{ skill.preview.afterLabel }}</span>
          <p class="sp__diff-txt sp__diff-txt--clean">{{ skill.preview.afterText }}</p>
        </div>
        <div v-if="skill.preview.metrics?.length" class="sp__metrics">
          <span v-for="m in skill.preview.metrics" :key="m" class="sp__metric br-meta">{{ m }}</span>
        </div>
      </div>

      <p class="sp__cap">{{ skill.preview.caption }}</p>
    </div>

    <!-- TAB 2: LIVE PIPELINE RUNNING PREVIEW -->
    <div v-else class="sp__run">
      <div class="sp__prompt">
        <span class="br-meta sp__prompt-k">Prompt</span>
        <p class="sp__prompt-v">“{{ skill.preview.promptSample }}”</p>
      </div>
      <ol class="sp__steps">
        <li
          v-for="(st, idx) in skill.preview.runSteps"
          :key="st.phase"
          class="sp__step"
          :class="{ 'is-active': idx === activeStep, 'is-done': idx < activeStep }"
          @click="activeStep = idx; startStepCycle()"
        >
          <div class="sp__step-top">
            <span class="sp__step-p">{{ st.phase }}</span>
            <span class="br-meta sp__step-s">{{ idx < activeStep ? '✓ ' + st.status : idx === activeStep ? '● ' + st.status : 'Queued' }}</span>
          </div>
          <p class="sp__step-d">{{ st.detail }}</p>
        </li>
      </ol>
    </div>
  </div>
</template>

<style scoped>
.sp {
  background: #101012;
  border: 1px solid rgba(255, 255, 255, 0.14);
  border-radius: 14px;
  padding: 12px;
  display: grid;
  gap: 10px;
  color: #F7F1E4;
}
.sp__bar {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
}
.sp__badge {
  color: #FFD43B;
  font-size: 10.5px;
  letter-spacing: 0.08em;
}
.sp__tabs {
  display: inline-flex;
  background: rgba(255, 255, 255, 0.07);
  border-radius: 8px;
  padding: 3px;
  gap: 3px;
}
.sp__tab {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 5px 10px;
  border-radius: 6px;
  border: 0;
  background: transparent;
  color: rgba(247, 241, 228, 0.72);
  cursor: pointer;
  transition: background-color 0.15s ease, color 0.15s ease;
}
.sp__tab.is-on {
  background: #FFD43B;
  color: #141416;
}
.sp__dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: currentColor;
  display: inline-block;
}
.sp__stage { display: grid; gap: 8px; }
.sp__media {
  position: relative;
  width: 100%;
  border-radius: 10px;
  overflow: hidden;
  background: #070708;
  border: 1px solid rgba(255, 255, 255, 0.1);
}
.sp__media--imax { aspect-ratio: 21 / 9; }
.sp__media--hd { aspect-ratio: 16 / 9; }
.sp__video {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
  cursor: pointer;
}
.sp__play {
  position: absolute;
  inset: 0;
  margin: auto;
  width: fit-content;
  height: 42px;
  padding: 0 16px;
  border-radius: 999px;
  border: 1px solid rgba(255, 212, 59, 0.65);
  background: rgba(12, 12, 14, 0.78);
  color: #FFD43B;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
  backdrop-filter: blur(6px);
  transition: transform 0.15s ease, background-color 0.15s ease;
}
.sp__play:hover {
  background: #FFD43B;
  color: #141416;
  transform: scale(1.04);
}
.sp__ctrls {
  position: absolute;
  right: 10px;
  bottom: 10px;
  display: inline-flex;
  gap: 6px;
}
.sp__ctrl {
  padding: 5px 10px;
  border-radius: 6px;
  border: 1px solid rgba(255, 255, 255, 0.25);
  background: rgba(12, 12, 14, 0.78);
  color: #FFFFFF;
  cursor: pointer;
}
.sp__ctrl:hover { border-color: #FFD43B; color: #FFD43B; }
.sp__cap {
  margin: 0;
  font: 400 12.5px/1.45 var(--font-ui);
  color: rgba(247, 241, 228, 0.72);
}

/* Editorial Before -> After Showcase */
.sp__diff {
  display: grid;
  gap: 8px;
}
.sp__diff-pane {
  padding: 10px 12px;
  border-radius: 9px;
  border: 1px solid rgba(255, 255, 255, 0.1);
}
.sp__diff-pane--before {
  background: rgba(255, 110, 90, 0.08);
  border-color: rgba(255, 110, 90, 0.24);
}
.sp__diff-pane--after {
  background: rgba(255, 212, 59, 0.09);
  border-color: rgba(255, 212, 59, 0.35);
}
.sp__diff-lbl {
  display: block;
  margin-bottom: 4px;
  font-size: 10px;
  color: rgba(255, 155, 140, 0.9);
}
.sp__diff-lbl--gold { color: #FFD43B; }
.sp__diff-txt {
  margin: 0;
  font: 400 13px/1.45 var(--font-ui);
  color: rgba(247, 241, 228, 0.74);
  text-decoration: line-through;
  text-decoration-color: rgba(255, 130, 110, 0.45);
}
.sp__diff-txt--clean {
  color: #FFFFFF;
  text-decoration: none;
  font-weight: 500;
}
.sp__metrics {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.sp__metric {
  padding: 4px 8px;
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.08);
  color: #FFD43B;
  font-size: 10.5px;
}

/* Live Pipeline Running View */
.sp__run { display: grid; gap: 8px; }
.sp__prompt {
  padding: 9px 11px;
  border-radius: 9px;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.1);
}
.sp__prompt-k { color: #FFD43B; font-size: 10px; display: block; margin-bottom: 3px; }
.sp__prompt-v { margin: 0; font: 400 12.5px/1.4 var(--font-ui); color: rgba(247, 241, 228, 0.88); }
.sp__steps {
  list-style: none;
  margin: 0;
  padding: 0;
  display: grid;
  gap: 6px;
}
.sp__step {
  padding: 8px 10px;
  border-radius: 8px;
  border: 1px solid rgba(255, 255, 255, 0.08);
  background: rgba(255, 255, 255, 0.03);
  cursor: pointer;
  transition: border-color 0.2s ease, background-color 0.2s ease;
}
.sp__step.is-active {
  border-color: rgba(255, 212, 59, 0.65);
  background: rgba(255, 212, 59, 0.1);
}
.sp__step.is-done {
  border-color: rgba(110, 231, 160, 0.35);
}
.sp__step-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
}
.sp__step-p { font: 700 12.5px/1.25 var(--font-ui); color: #FFFFFF; }
.sp__step-s { font-size: 10px; color: rgba(247, 241, 228, 0.55); white-space: nowrap; }
.sp__step.is-active .sp__step-s { color: #FFD43B; }
.sp__step.is-done .sp__step-s { color: #6EE7A0; }
.sp__step-d {
  margin: 4px 0 0;
  font: 400 12px/1.35 var(--font-ui);
  color: rgba(247, 241, 228, 0.7);
}
</style>
