<script setup lang="ts">
import { getElevateVideo, type ElevateVideo, type VideoLang } from '~/content/elevate-videos'

const props = withDefaults(defineProps<{ video?: ElevateVideo; slug?: string; autoplay?: boolean }>(), { autoplay: false })
const route = useRoute()
const episode = computed(() => props.video ?? getElevateVideo(props.slug))

const preferredLang = useState<VideoLang>('et-video-lang', () => 'en')
/** Your own choice, once you have made one. */
const captionsWish = useState<boolean | null>('et-video-cc', () => null)
const grownUp = useState<boolean>('et-grown-up', () => false)
const closed = computed(() => Boolean(episode.value?.adult) && !grownUp.value)

const hasBoth = computed(() => Boolean(episode.value?.tracks.hi && episode.value.tracks.en))
const lang = computed<VideoLang>({
  get: () => (hasBoth.value ? preferredLang.value : episode.value?.tracks.en ? 'en' : 'hi'),
  set: (v) => { preferredLang.value = v }
})
const track = computed(() => episode.value!.tracks[lang.value]!)
const captionLang = computed<VideoLang>(() => track.value.subtitles ?? lang.value)
const captionsOn = computed(() => captionsWish.value ?? Boolean(track.value.subtitles))
const hasCaptions = computed(() => Boolean(track.value.vtt))

const videoEl = ref<HTMLVideoElement | null>(null)
const currentTime = ref(0)

function syncTextTracks() {
  const v = videoEl.value
  if (!v || !v.textTracks) return
  for (let i = 0; i < v.textTracks.length; i++) {
    const tt = v.textTracks[i]!
    tt.mode = captionsOn.value && tt.language === captionLang.value ? 'showing' : 'disabled'
  }
}

function toggleCaptions() {
  if (!hasCaptions.value) return
  captionsWish.value = !captionsOn.value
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
  if (!hasBoth.value) return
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

async function comeIn() {
  grownUp.value = true
  playPress('page')
  await nextTick()
  videoEl.value?.focus()
  void videoEl.value?.play().catch(() => {})
}

function onTimeUpdate() {
  if (videoEl.value) currentTime.value = videoEl.value.currentTime
}

onMounted(() => {
  if (route.query.lang === 'hi' && hasBoth.value) {
    preferredLang.value = 'hi'
  }
  const v = videoEl.value
  if (!v) return
  syncTextTracks()
  v.addEventListener('loadedmetadata', syncTextTracks)
  v.addEventListener('timeupdate', onTimeUpdate)
  if (props.autoplay && !closed.value) void v.play().catch(() => {})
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
  if (props.autoplay && !closed.value) void v.play().catch(() => {})
})

defineExpose({ seekTo, currentTime })
</script>

<template>
  <div v-if="episode" class="evp">
    <div class="evp__stage" :style="episode.shape ? { aspectRatio: episode.shape } : undefined">
      <video
        ref="videoEl"
        class="evp__video"
        :src="track.video"
        :inert="closed || undefined"
        :poster="episode.poster"
        :controls="!closed"
        playsinline
        :preload="closed ? 'none' : 'metadata'"
        crossorigin="anonymous"
      >
        <track
          v-if="track.vtt"
          :key="`${episode.slug}-${lang}`"
          kind="subtitles"
          :srclang="captionLang"
          :label="track.label"
          :src="track.vtt"
          default
        />
      </video>
      <div v-if="closed" class="evp__gate">
        <p class="evp__gate-big">For adults only</p>
        <p>{{ episode.adult }}</p>
        <button type="button" @click="comeIn">I'm 18 or older</button>
      </div>
    </div>

    <div v-if="hasBoth || hasCaptions" class="evp__bar">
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
        <span>{{ track.subtitles === 'en' ? 'English subtitles' : 'Subtitles' }}</span>
      </button>

      <div v-if="hasBoth" class="evp__lang-bar" role="group" aria-label="Audio language">
        <span class="evp__lang-label">Audio</span>
        <div class="evp__lang-pills">
          <button
            type="button"
            class="evp__lang-btn"
            :class="{ 'is-active': lang === 'en' }"
            @click="switchLang('en')"
          >
            English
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
.evp__gate {
  position: absolute;
  inset: 0;
  display: grid;
  place-content: center;
  justify-items: center;
  gap: 12px;
  padding: 24px;
  text-align: center;
  background: #17181be8;
  color: #f4eedf;
  font: 400 16px/1.45 var(--font-ui);
}
.evp__gate p { margin: 0; max-width: 34ch; }
.evp__gate .evp__gate-big { font: 400 clamp(32px, 6vw, 60px)/1 var(--font-display); font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.032em; }
.evp__gate button { min-height: 48px; margin-top: 8px; padding: 0 24px; border: 0; border-radius: 999px; background: #ff4a1c; color: #17181b; font: 600 16px/1 var(--font-ui); cursor: pointer; }
.evp__gate button:focus-visible { outline: 2px solid #f4eedf; outline-offset: 4px; }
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
  font: 500 13px/1 var(--font-ui);
  cursor: pointer;
  transition: background-color 400ms ease, color 400ms ease, border-color 400ms ease;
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
  font: 400 13px/1 var(--font-ui);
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
  transition: background-color 400ms ease, color 400ms ease;
}
.evp__lang-btn:hover { color: var(--ink); }
.evp__lang-btn.is-active { background: var(--accent); color: var(--accent-ink); }
</style>
