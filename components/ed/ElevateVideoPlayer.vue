<script setup lang="ts">
import { getElevateVideo, type ElevateVideo, type VideoLang } from '~/content/elevate-videos'

const props = withDefaults(defineProps<{ video?: ElevateVideo; slug?: string; autoplay?: boolean }>(), { autoplay: false })
const episode = computed(() => props.video ?? getElevateVideo(props.slug))

const lang = ref<VideoLang>('en')
const videoEl = ref<HTMLVideoElement | null>(null)
const hasHindi = computed(() => Boolean(episode.value?.tracks.hi))
const track = computed(() => (lang.value === 'hi' && episode.value?.tracks.hi ? episode.value.tracks.hi : episode.value!.tracks.en))

function disableTextTracks() {
  const v = videoEl.value
  if (!v || !v.textTracks) return
  for (let i = 0; i < v.textTracks.length; i++) {
    v.textTracks[i]!.mode = 'disabled'
  }
}

function seekTo(sec: number) {
  const v = videoEl.value
  if (!v) return
  const maxDur = v.duration && Number.isFinite(v.duration) ? v.duration : sec
  v.currentTime = Math.max(0, Math.min(maxDur, sec))
  void v.play().catch(() => {})
}

async function switchLang(nextLang: VideoLang) {
  if (lang.value === nextLang) return
  if (nextLang === 'hi' && !hasHindi.value) return
  const v = videoEl.value
  const wasPlaying = v ? !v.paused : false
  const prevRatio = v && v.duration && Number.isFinite(v.duration) ? v.currentTime / v.duration : 0

  lang.value = nextLang
  await nextTick()

  if (!v) return
  const applyPos = () => {
    if (v.duration && Number.isFinite(v.duration)) {
      v.currentTime = prevRatio * v.duration
    }
    disableTextTracks()
    if (wasPlaying) void v.play().catch(() => {})
  }
  v.load()
  if (v.readyState >= 1) applyPos()
  else v.addEventListener('loadedmetadata', applyPos, { once: true })
}

onMounted(() => {
  const v = videoEl.value
  if (!v) return
  disableTextTracks()
  v.addEventListener('loadedmetadata', disableTextTracks)
  if (props.autoplay) {
    void v.play().catch(() => {})
  }
})

watch(() => episode.value?.slug, async () => {
  if (!hasHindi.value) lang.value = 'en'
  await nextTick()
  const v = videoEl.value
  if (!v) return
  v.load()
  disableTextTracks()
  if (props.autoplay) {
    void v.play().catch(() => {})
  }
})

defineExpose({ seekTo })
</script>

<template>
  <div v-if="episode" class="evp">
    <div class="evp__stage">
      <video
        ref="videoEl"
        class="evp__video"
        :src="track.video"
        :poster="episode.poster"
        controls
        playsinline
        preload="metadata"
        crossorigin="anonymous"
      >
        <track
          v-if="track.vtt"
          :key="`${episode.slug}-${lang}`"
          kind="subtitles"
          :srclang="lang"
          :label="track.label"
          :src="track.vtt"
        />
      </video>
    </div>

    <div v-if="hasHindi" class="evp__lang-bar" role="group" aria-label="Audio language">
      <span class="evp__lang-label">Audio</span>
      <div class="evp__lang-pills">
        <button
          type="button"
          class="evp__lang-btn"
          :class="{ 'is-active': lang === 'en' }"
          @click="switchLang('en')"
        >
          EN
        </button>
        <button
          type="button"
          class="evp__lang-btn"
          :class="{ 'is-active': lang === 'hi' }"
          @click="switchLang('hi')"
        >
          हिन्दी
        </button>
      </div>
    </div>
  </div>
</template>

<style scoped>
.evp { display: grid; gap: 12px; }
.evp__stage {
  position: relative;
  width: 100%;
  aspect-ratio: 16 / 9;
  background: #000;
  border-radius: 14px;
  border: 1px solid var(--line-strong);
  overflow: hidden;
  box-shadow: var(--shadow-card);
}
.evp__video { width: 100%; height: 100%; display: block; object-fit: contain; background: #000; }
.evp__lang-bar { display: flex; align-items: center; justify-content: flex-end; gap: 10px; }
.evp__lang-label {
  font: 500 11px/1 var(--font-mono);
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--muted);
}
.evp__lang-pills {
  display: inline-flex;
  padding: 3px;
  border-radius: 999px;
  background: var(--surface);
  border: 1px solid var(--line-strong);
}
.evp__lang-btn {
  padding: 0 16px;
  min-height: 40px;
  min-width: 44px;
  border-radius: 999px;
  border: none;
  background: transparent;
  color: var(--ink-soft);
  font: 600 12.5px/1 var(--font-ui);
  cursor: pointer;
  transition: background-color 150ms ease, color 150ms ease;
}
.evp__lang-btn:hover { color: var(--ink); }
.evp__lang-btn.is-active { background: var(--accent); color: var(--accent-ink); }
</style>
