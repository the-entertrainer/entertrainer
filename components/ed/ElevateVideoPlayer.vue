<script setup lang="ts">
import { getElevateVideo, type ElevateVideo, type VideoLang } from '~/content/elevate-videos'

const props = withDefaults(defineProps<{ video?: ElevateVideo; slug?: string; autoplay?: boolean }>(), { autoplay: false })
const route = useRoute()
const episode = computed(() => props.video ?? getElevateVideo(props.slug))

const preferredLang = useState<VideoLang>('et-video-lang', () => 'en')
const captionsOn = useState<boolean>('et-video-cc', () => false)

const hasHindi = computed(() => Boolean(episode.value?.tracks.hi))
const lang = computed<VideoLang>({
  get: () => (preferredLang.value === 'hi' && hasHindi.value ? 'hi' : 'en'),
  set: (v) => { preferredLang.value = v }
})
const track = computed(() => (lang.value === 'hi' && episode.value?.tracks.hi ? episode.value.tracks.hi : episode.value!.tracks.en))
const hasCaptions = computed(() => Boolean(track.value.vtt))

const videoEl = ref<HTMLVideoElement | null>(null)
const currentTime = ref(0)

function syncTextTracks() {
  const v = videoEl.value
  if (!v || !v.textTracks) return
  for (let i = 0; i < v.textTracks.length; i++) {
    const tt = v.textTracks[i]!
    tt.mode = captionsOn.value && tt.language === lang.value ? 'showing' : 'disabled'
  }
}

function toggleCaptions() {
  if (!hasCaptions.value) return
  captionsOn.value = !captionsOn.value
  playPress('toggle')
  haptic(6)
  syncTextTracks()
}

function seekTo(sec: number) {
  const v = videoEl.value
  if (!v) return
  const maxDur = v.duration && Number.isFinite(v.duration) ? v.duration : sec
  v.currentTime = Math.max(0, Math.min(maxDur, sec))
  playPress('page')
  haptic(6)
  void v.play().catch(() => {})
}

async function switchLang(nextLang: VideoLang) {
  if (lang.value === nextLang) return
  if (nextLang === 'hi' && !hasHindi.value) return
  const v = videoEl.value
  const wasPlaying = v ? !v.paused : false
  const prevRatio = v && v.duration && Number.isFinite(v.duration) ? v.currentTime / v.duration : 0

  lang.value = nextLang
  playPress('toggle')
  haptic(8)
  await nextTick()

  if (!v) return
  const applyPos = () => {
    if (v.duration && Number.isFinite(v.duration)) {
      v.currentTime = prevRatio * v.duration
    }
    syncTextTracks()
    if (wasPlaying) void v.play().catch(() => {})
  }
  v.load()
  if (v.readyState >= 1) applyPos()
  else v.addEventListener('loadedmetadata', applyPos, { once: true })
}

function onTimeUpdate() {
  if (videoEl.value) currentTime.value = videoEl.value.currentTime
}

onMounted(() => {
  if (route.query.lang === 'hi' && hasHindi.value) {
    preferredLang.value = 'hi'
  }
  const v = videoEl.value
  if (!v) return
  syncTextTracks()
  v.addEventListener('loadedmetadata', syncTextTracks)
  v.addEventListener('timeupdate', onTimeUpdate)
  if (props.autoplay) void v.play().catch(() => {})
})

onBeforeUnmount(() => {
  const v = videoEl.value
  if (!v) return
  v.removeEventListener('loadedmetadata', syncTextTracks)
  v.removeEventListener('timeupdate', onTimeUpdate)
})

watch(() => episode.value?.slug, async () => {
  currentTime.value = 0
  await nextTick()
  const v = videoEl.value
  if (!v) return
  v.load()
  syncTextTracks()
  if (props.autoplay) void v.play().catch(() => {})
})

defineExpose({ seekTo, currentTime })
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
          default
        />
      </video>
    </div>

    <div v-if="hasHindi || hasCaptions" class="evp__bar">
      <button
        v-if="hasCaptions"
        type="button"
        class="evp__cc"
        :class="{ 'is-active': captionsOn }"
        :aria-pressed="captionsOn"
        aria-label="Toggle subtitles"
        @click="toggleCaptions"
      >
        <EdSignalIcon name="captions" />
        <span>{{ captionsOn ? 'CC On' : 'CC' }}</span>
      </button>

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
.evp__video::cue {
  background: rgba(0, 0, 0, 0.82);
  color: #FFFFFF;
  font-family: var(--font-ui);
  font-size: 0.92em;
  line-height: 1.4;
}
.evp__bar {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: flex-end;
  gap: 10px 14px;
}
.evp__cc {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 40px;
  padding: 0 14px;
  border-radius: 999px;
  border: 1px solid var(--line-strong);
  background: transparent;
  color: var(--ink-soft);
  font: 600 12px/1 var(--font-mono);
  letter-spacing: 0.06em;
  cursor: pointer;
  transition: background-color 150ms ease, color 150ms ease, border-color 150ms ease;
}
.evp__cc :deep(.ps-icon) { width: 15px; height: 15px; }
.evp__cc:hover { border-color: var(--ink); color: var(--ink); }
.evp__cc.is-active {
  background: var(--accent);
  border-color: var(--accent);
  color: var(--accent-ink);
}
.evp__lang-bar { display: flex; align-items: center; gap: 10px; }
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
