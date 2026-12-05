<script setup lang="ts">
import { getElevateVideo, type VideoLang } from '~/content/elevate-videos'

const props = withDefaults(defineProps<{ slug?: string; autoplay?: boolean }>(), { autoplay: false })
const episode = computed(() => getElevateVideo(props.slug))

const lang = ref<VideoLang>('en')
const ccOn = ref(true)
const playing = ref(false)
const loadingTrack = ref(false)
const muted = ref(false)
const currentTime = ref(0)
const duration = ref(90)
const activeCue = ref('')
const showControls = ref(true)
const scrubbing = ref(false)
let hideTimer: ReturnType<typeof setTimeout> | undefined

const videoEl = ref<HTMLVideoElement | null>(null)
const stageEl = ref<HTMLElement | null>(null)
const scrubEl = ref<HTMLElement | null>(null)

interface VttCue { start: number; end: number; text: string }
const cues = ref<VttCue[]>([])

const track = computed(() => episode.value.tracks[lang.value])
const progressPct = computed(() => (duration.value > 0 ? Math.min(100, (currentTime.value / duration.value) * 100) : 0))

function parseVttTime(s: string): number {
  const parts = s.trim().split(':').map(Number)
  if (parts.length === 3) return parts[0]! * 3600 + parts[1]! * 60 + parts[2]!
  if (parts.length === 2) return parts[0]! * 60 + parts[1]!
  return 0
}

async function loadVtt(url: string) {
  if (!import.meta.client) return
  try {
    const raw = await fetch(url).then((r) => r.text())
    const parsed: VttCue[] = []
    const blocks = raw.replace(/\r/g, '').split(/\n\n+/)
    for (const block of blocks) {
      const lines = block.trim().split('\n')
      const timeLineIdx = lines.findIndex((l) => l.includes('-->'))
      if (timeLineIdx === -1) continue
      const [a, b] = lines[timeLineIdx]!.split('-->')
      const text = lines.slice(timeLineIdx + 1).join(' ').trim()
      if (a && b && text) parsed.push({ start: parseVttTime(a), end: parseVttTime(b), text })
    }
    cues.value = parsed
    syncCue()
  } catch {
    cues.value = []
  }
}

function syncCue() {
  const t = currentTime.value
  const hit = cues.value.find((c) => t >= c.start && t <= c.end)
  activeCue.value = hit ? hit.text : ''
}

function fmtTime(s: number): string {
  const m = Math.floor(s / 60)
  const sec = Math.floor(s % 60)
  return `${m}:${String(sec).padStart(2, '0')}`
}

function togglePlay() {
  const v = videoEl.value
  if (!v) return
  if (v.paused) void v.play().catch(() => {})
  else v.pause()
}

function skip(delta: number) {
  const v = videoEl.value
  if (!v) return
  v.currentTime = Math.max(0, Math.min(v.duration || duration.value, v.currentTime + delta))
  currentTime.value = v.currentTime
  syncCue()
  bumpControls()
}

function seekTo(sec: number) {
  const v = videoEl.value
  if (!v) return
  const clamped = Math.max(0, Math.min(v.duration || duration.value, sec))
  v.currentTime = clamped
  currentTime.value = clamped
  syncCue()
}

function seekFromClientX(clientX: number) {
  const bar = scrubEl.value
  if (!bar) return
  const rect = bar.getBoundingClientRect()
  const ratio = Math.max(0, Math.min(1, (clientX - rect.left) / Math.max(1, rect.width)))
  seekTo(ratio * (videoEl.value?.duration || duration.value))
}

function onScrubDown(e: PointerEvent) {
  scrubbing.value = true
  scrubEl.value?.setPointerCapture?.(e.pointerId)
  seekFromClientX(e.clientX)
  bumpControls()
}
function onScrubMove(e: PointerEvent) {
  if (!scrubbing.value) return
  seekFromClientX(e.clientX)
}
function onScrubUp(e: PointerEvent) {
  if (!scrubbing.value) return
  scrubbing.value = false
  if (scrubEl.value?.hasPointerCapture?.(e.pointerId)) scrubEl.value.releasePointerCapture(e.pointerId)
}

function toggleMute() {
  const v = videoEl.value
  if (!v) return
  v.muted = !v.muted
  muted.value = v.muted
  bumpControls()
}

function toggleFullscreen() {
  const el = stageEl.value
  if (!el) return
  if (document.fullscreenElement) void document.exitFullscreen()
  else void el.requestFullscreen?.().catch(() => {})
}

async function switchLang(nextLang: VideoLang) {
  if (lang.value === nextLang) return
  const v = videoEl.value
  const wasPlaying = v ? !v.paused : false
  const prevRatio = v && v.duration ? v.currentTime / v.duration : 0
  loadingTrack.value = true
  lang.value = nextLang
  await loadVtt(episode.value.tracks[nextLang].vtt)
  await nextTick()
  if (v) {
    const applyPos = () => {
      if (v.duration && Number.isFinite(v.duration)) {
        v.currentTime = prevRatio * v.duration
        currentTime.value = v.currentTime
        duration.value = v.duration
      }
      loadingTrack.value = false
      syncCue()
      if (wasPlaying) void v.play().catch(() => {})
    }
    v.load()
    if (v.readyState >= 1) applyPos()
    else v.addEventListener('loadedmetadata', applyPos, { once: true })
  } else {
    loadingTrack.value = false
  }
}

function bumpControls() {
  showControls.value = true
  clearTimeout(hideTimer)
  if (playing.value && !scrubbing.value) {
    hideTimer = setTimeout(() => { showControls.value = false }, 2400)
  }
}

function onTimeUpdate() {
  const v = videoEl.value
  if (!v) return
  if (!scrubbing.value) currentTime.value = v.currentTime
  if (v.duration && Number.isFinite(v.duration)) duration.value = v.duration
  syncCue()
}

function onKey(e: KeyboardEvent) {
  const tag = (e.target as HTMLElement | null)?.tagName
  if (tag === 'INPUT' || tag === 'TEXTAREA') return
  if (e.code === 'Space' || e.key === 'k' || e.key === 'K') { e.preventDefault(); togglePlay() }
  else if (e.key === 'ArrowLeft') { e.preventDefault(); skip(-5) }
  else if (e.key === 'ArrowRight') { e.preventDefault(); skip(5) }
  else if (e.key === 'm' || e.key === 'M') toggleMute()
  else if (e.key === 'c' || e.key === 'C') ccOn.value = !ccOn.value
  else if (e.key === 'f' || e.key === 'F') toggleFullscreen()
}

defineExpose({ seekTo })

onMounted(() => {
  void loadVtt(track.value.vtt)
  window.addEventListener('keydown', onKey)
  if (props.autoplay && videoEl.value) void videoEl.value.play().catch(() => {})
})
onBeforeUnmount(() => {
  clearTimeout(hideTimer)
  window.removeEventListener('keydown', onKey)
})
</script>

<template>
  <div ref="stageEl" class="cp" :class="{ 'hud-up': showControls || !playing }" @pointermove="bumpControls">
    <video
      ref="videoEl"
      class="cp__video"
      :src="track.video"
      :poster="episode.poster"
      playsinline
      preload="metadata"
      @click="togglePlay"
      @play="playing = true; bumpControls()"
      @pause="playing = false; showControls = true"
      @ended="playing = false; showControls = true"
      @waiting="loadingTrack = true"
      @canplay="loadingTrack = false"
      @timeupdate="onTimeUpdate"
      @loadedmetadata="onTimeUpdate"
    />

    <button v-if="!playing && !loadingTrack" type="button" class="cp__center-play" aria-label="Play video" @click="togglePlay">
      <svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true">
        <polygon points="7,4 20,12 7,20" fill="currentColor" />
      </svg>
    </button>

    <div v-if="loadingTrack" class="cp__spin" aria-label="Loading" />

    <!-- Real-Time WebVTT Closed Captions (lifts smoothly above controls when HUD is visible) -->
    <div v-if="ccOn && activeCue" class="cp__cc" aria-live="polite">
      <span class="cp__cc-pill">{{ activeCue }}</span>
    </div>

    <div class="cp__hud" :class="{ 'is-visible': showControls || !playing }">
      <div
        ref="scrubEl"
        class="cp__scrub"
        role="slider"
        :aria-valuenow="Math.round(currentTime)"
        :aria-valuemax="Math.round(duration)"
        aria-label="Seek video"
        @pointerdown="onScrubDown"
        @pointermove="onScrubMove"
        @pointerup="onScrubUp"
        @pointercancel="onScrubUp"
      >
        <div class="cp__scrub-bg">
          <div class="cp__scrub-fill" :style="{ width: `${progressPct}%` }" />
          <span class="cp__thumb" :style="{ left: `${progressPct}%` }" />
        </div>
      </div>

      <div class="cp__bar">
        <div class="cp__left">
          <button type="button" class="cp__btn" :aria-label="playing ? 'Pause' : 'Play'" @click="togglePlay">
            <svg v-if="playing" viewBox="0 0 24 24" width="19" height="19" aria-hidden="true">
              <rect x="6" y="4" width="4" height="16" rx="1" fill="currentColor" />
              <rect x="14" y="4" width="4" height="16" rx="1" fill="currentColor" />
            </svg>
            <svg v-else viewBox="0 0 24 24" width="19" height="19" aria-hidden="true">
              <polygon points="7,4 20,12 7,20" fill="currentColor" />
            </svg>
          </button>

          <button type="button" class="cp__btn" :aria-label="muted ? 'Unmute' : 'Mute'" @click="toggleMute">
            <svg v-if="muted" viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">
              <path d="M11 5L6 9H2v6h4l5 4V5zM23 9l-6 6M17 9l6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
            </svg>
            <svg v-else viewBox="0 0 24 24" width="18" height="18" aria-hidden="true">
              <path d="M11 5L6 9H2v6h4l5 4V5zM15.5 8.5a5 5 0 0 1 0 7M19 5a9.5 9.5 0 0 1 0 14" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
            </svg>
          </button>

          <span class="cp__time br-meta">{{ fmtTime(currentTime) }} / {{ fmtTime(duration) }}</span>
        </div>

        <div class="cp__right">
          <div class="cp__langs" role="group" aria-label="Language">
            <button type="button" class="cp__lang br-meta" :class="{ 'is-on': lang === 'en' }" :aria-pressed="lang === 'en'" @click="switchLang('en')">EN</button>
            <button type="button" class="cp__lang br-meta" :class="{ 'is-on': lang === 'hi' }" :aria-pressed="lang === 'hi'" @click="switchLang('hi')">हिन्दी</button>
          </div>
          <button type="button" class="cp__cc-btn br-meta" :class="{ 'is-on': ccOn }" :aria-pressed="ccOn" aria-label="Toggle captions" @click="ccOn = !ccOn">CC</button>
          <button type="button" class="cp__btn" aria-label="Fullscreen" @click="toggleFullscreen">
            <svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true">
              <path d="M8 3H5a2 2 0 0 0-2 2v3m18 0V5a2 2 0 0 0-2-2h-3m0 18h3a2 2 0 0 0 2-2v-3M3 16v3a2 2 0 0 0 2 2h3" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
            </svg>
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.cp {
  position: relative; width: 100%; aspect-ratio: 16 / 9;
  background: #12110F; border-radius: 14px; overflow: hidden;
  border: 1px solid var(--line-strong); user-select: none;
}
.cp__video { width: 100%; height: 100%; display: block; object-fit: cover; cursor: pointer; }
.cp__center-play {
  position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%);
  width: 64px; height: 64px; border-radius: 50%;
  background: rgba(18, 17, 15, 0.82); border: 2px solid #FFD43B; color: #FFD43B;
  display: grid; place-items: center; cursor: pointer; backdrop-filter: blur(8px);
}
.cp__center-play:hover { background: #FFD43B; color: #12110F; }
.cp__spin {
  position: absolute; left: 50%; top: 50%; width: 32px; height: 32px; margin: -16px 0 0 -16px;
  border: 3px solid rgba(255, 212, 59, 0.28); border-top-color: #FFD43B; border-radius: 50%;
  animation: cp-rot 0.7s linear infinite;
}
@keyframes cp-rot { to { transform: rotate(360deg); } }

.cp__cc {
  position: absolute; left: 4%; right: 4%; bottom: 16px;
  display: flex; justify-content: center; pointer-events: none; z-index: 4;
  transition: bottom 0.2s ease;
}
.cp.hud-up .cp__cc { bottom: 68px; }
.cp__cc-pill {
  background: rgba(18, 17, 15, 0.86); color: #F7F1E4;
  font: 500 clamp(12.5px, 1.5vw, 17px)/1.38 var(--font-ui);
  padding: 6px 12px; border-radius: 7px; text-align: center; max-width: 56ch;
}

.cp__hud {
  position: absolute; left: 0; right: 0; bottom: 0; z-index: 5;
  padding: 22px 12px 10px;
  background: linear-gradient(0deg, rgba(18, 17, 15, 0.92) 0%, rgba(18, 17, 15, 0.42) 65%, transparent 100%);
  opacity: 0; pointer-events: none; transition: opacity 0.2s ease;
}
.cp__hud.is-visible { opacity: 1; pointer-events: auto; }
.cp__scrub { padding: 10px 0 6px; cursor: pointer; touch-action: none; }
.cp__scrub-bg { position: relative; height: 4px; border-radius: 99px; background: rgba(247, 241, 228, 0.28); }
.cp__scrub-fill { height: 100%; border-radius: 99px; background: #FFD43B; }
.cp__thumb {
  position: absolute; top: 50%; width: 12px; height: 12px; border-radius: 50%;
  background: #FFD43B; transform: translate(-50%, -50%); pointer-events: none;
}

.cp__bar { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
.cp__left, .cp__right { display: flex; align-items: center; gap: 5px; }
.cp__btn {
  width: 34px; height: 34px; border: 0; border-radius: 8px;
  background: transparent; color: #F7F1E4; display: grid; place-items: center; cursor: pointer;
}
.cp__btn:hover { background: rgba(247, 241, 228, 0.14); }
.cp__time { color: rgba(247, 241, 228, 0.85); margin-left: 2px; white-space: nowrap; }
.cp__langs { display: inline-flex; padding: 2px; border-radius: 7px; background: rgba(247, 241, 228, 0.14); }
.cp__lang { border: 0; border-radius: 5px; padding: 5px 8px; background: transparent; color: #F7F1E4; cursor: pointer; text-transform: none; }
.cp__lang.is-on { background: #FFD43B; color: #12110F; }
.cp__cc-btn { border: 1px solid rgba(247, 241, 228, 0.32); border-radius: 6px; padding: 5px 8px; background: transparent; color: #F7F1E4; cursor: pointer; }
.cp__cc-btn.is-on { background: #FFD43B; color: #12110F; border-color: #FFD43B; }
@media (max-width: 520px) { .cp__time { display: none; } }
</style>
