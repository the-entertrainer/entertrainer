<script setup lang="ts">
import { ELEVATE_VIDEOS, getElevateVideo } from '~/content/elevate-videos'

const props = defineProps<{ slug: string }>()
const episode = computed(() => getElevateVideo(props.slug) ?? ELEVATE_VIDEOS[0]!)
const upNext = computed(() => ELEVATE_VIDEOS.filter((v) => v.slug !== episode.value.slug))

const myList = ref<string[]>([])
const copied = ref(false)
const LIST_KEY = 'et-elevate-mylist'
const PROG_KEY = 'et-elevate-progress'

function loadList() {
  if (!import.meta.client) return
  try { myList.value = JSON.parse(localStorage.getItem(LIST_KEY) || '[]') } catch { myList.value = [] }
}
const inList = computed(() => myList.value.includes(episode.value.slug))
function toggleList() {
  if (!import.meta.client) return
  const s = new Set(myList.value)
  if (s.has(episode.value.slug)) s.delete(episode.value.slug)
  else s.add(episode.value.slug)
  myList.value = [...s]
  try { localStorage.setItem(LIST_KEY, JSON.stringify(myList.value)) } catch { /* ignore */ }
}
function onTimeUpdate(e: Event) {
  if (!import.meta.client) return
  const v = e.target as HTMLVideoElement
  if (!v.duration) return
  try {
    const map = JSON.parse(localStorage.getItem(PROG_KEY) || '{}')
    map[episode.value.slug] = Math.min(1, v.currentTime / v.duration)
    localStorage.setItem(PROG_KEY, JSON.stringify(map))
  } catch { /* ignore */ }
}
async function shareEpisode() {
  if (!import.meta.client) return
  const url = `${window.location.origin}/elevate/${episode.value.slug}`
  try {
    if (navigator.share) {
      await navigator.share({ title: episode.value.title, text: episode.value.dek, url })
      return
    }
    await navigator.clipboard.writeText(url)
    copied.value = true
    setTimeout(() => { copied.value = false }, 2000)
  } catch { /* ignore */ }
}

onMounted(loadList)

useSeoMeta({
  title: () => `${episode.value.title} · Elevate · Entertrainer`,
  description: () => episode.value.dek,
  ogTitle: () => episode.value.title,
  ogDescription: () => episode.value.dek,
  ogImage: () => `https://entertrainer.in${episode.value.poster}`,
  twitterCard: 'summary_large_image'
})
</script>

<template>
  <div class="evp">
    <div class="evp__wrap">
      <div class="evp__top">
        <NuxtLink to="/elevate" class="evp__back br-meta">
          <svg class="evp__ico" viewBox="0 0 24 24" aria-hidden="true">
            <path d="M15 18l-6-6 6-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
          <span>Back to Elevate</span>
        </NuxtLink>
        <span class="evp__badge br-meta">{{ episode.category }} · {{ episode.duration }}</span>
      </div>

      <div class="evp__stage">
        <video
          :key="episode.slug"
          class="evp__video"
          :src="episode.video"
          :poster="episode.poster"
          controls
          playsinline
          preload="metadata"
          @timeupdate="onTimeUpdate"
        />
      </div>

      <header class="evp__meta">
        <h1 class="evp__title br-display">{{ episode.title }}</h1>
        <p class="evp__dek">{{ episode.dek }}</p>
        <div class="evp__actions">
          <button type="button" class="evp__act" :aria-pressed="inList" @click="toggleList">
            <svg v-if="inList" class="evp__ico" viewBox="0 0 24 24" aria-hidden="true">
              <path d="M20 6L9 17l-5-5" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" />
            </svg>
            <svg v-else class="evp__ico" viewBox="0 0 24 24" aria-hidden="true">
              <path d="M12 5v14M5 12h14" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" />
            </svg>
            <span class="br-meta">{{ inList ? 'In My List' : 'My List' }}</span>
          </button>
          <button type="button" class="evp__act" @click="shareEpisode">
            <svg class="evp__ico" viewBox="0 0 24 24" aria-hidden="true">
              <path d="M4 12v7a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-7M16 6l-4-4-4 4M12 2v13" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
            </svg>
            <span class="br-meta">{{ copied ? 'Link Copied' : 'Share' }}</span>
          </button>
        </div>
      </header>

      <section class="evp__rail" aria-label="More Like This">
        <h2 class="evp__rail-head br-meta">More Like This</h2>
        <div class="evp__grid">
          <NuxtLink
            v-for="item in upNext"
            :key="item.slug"
            :to="`/elevate/${item.slug}`"
            class="evp__card"
          >
            <div class="evp__thumb">
              <EdEditorialImage :src="item.poster" :alt="item.title" />
              <span class="evp__dur br-meta">{{ item.duration }}</span>
              <span class="evp__play" aria-hidden="true">
                <svg viewBox="0 0 24 24" width="22" height="22">
                  <polygon points="7,4 20,12 7,20" fill="currentColor" />
                </svg>
              </span>
            </div>
            <div class="evp__card-body">
              <span class="evp__cat br-meta">{{ item.category }}</span>
              <h3 class="evp__card-title">{{ item.title }}</h3>
            </div>
          </NuxtLink>
        </div>
      </section>
    </div>
  </div>
</template>

<style scoped>
.evp {
  background: var(--paper);
  color: var(--ink);
  min-height: calc(100dvh - var(--nav-h, 55px));
  padding: 24px var(--hub-gutter, 21px) 96px;
}
.evp__wrap { max-width: 1120px; margin: 0 auto; }
.evp__top { display: flex; justify-content: space-between; align-items: center; gap: 16px; margin-bottom: 18px; }
.evp__back {
  display: inline-flex; align-items: center; gap: 6px;
  color: var(--ink); text-decoration: none;
}
.evp__back:hover { color: var(--accent-text); }
.evp__ico { width: 18px; height: 18px; flex: none; display: block; }
.evp__badge { color: var(--muted); }
.evp__stage {
  width: 100%;
  aspect-ratio: 16 / 9;
  background: var(--br-ink);
  border-radius: 14px;
  overflow: hidden;
  border: 1px solid var(--line-strong);
}
.evp__video { width: 100%; height: 100%; display: block; object-fit: cover; }
.evp__meta { margin-top: 24px; padding-bottom: 28px; border-bottom: 1px solid var(--line); }
.evp__title { font-size: clamp(30px, 4.2vw, 52px); margin: 0; color: var(--ink); line-height: 1.02; }
.evp__dek { font: 400 17px/1.6 var(--font-ui); color: var(--muted); max-width: 60ch; margin: 12px 0 0; }
.evp__actions { display: flex; gap: 12px; margin-top: 20px; }
.evp__act {
  display: inline-flex; align-items: center; gap: 8px;
  min-height: 40px; padding: 0 16px;
  border: 1px solid var(--line-strong); border-radius: 999px;
  background: var(--paper-2); color: var(--ink); cursor: pointer;
}
.evp__act[aria-pressed="true"] { background: var(--br-sun); color: var(--br-ink); border-color: var(--br-ink); }
.evp__rail { margin-top: 32px; }
.evp__rail-head { color: var(--muted); margin: 0 0 18px; }
.evp__grid { display: grid; grid-template-columns: repeat(auto-fill, minmax(240px, 1fr)); gap: 16px; }
.evp__card {
  display: block; text-decoration: none; color: inherit;
  background: var(--paper-2); border: 1px solid var(--line);
  border-radius: 12px; overflow: hidden;
  transition: transform 0.18s var(--br-ease), border-color 0.18s ease;
}
.evp__card:hover { transform: translateY(-2px); border-color: var(--ink); }
.evp__thumb { position: relative; aspect-ratio: 16 / 9; overflow: hidden; background: var(--br-ink); }
.evp__thumb :deep(.ed-editorial-image) { object-fit: cover; width: 100%; height: 100%; object-fit: cover; display: block; }
.evp__dur {
  position: absolute; right: 8px; bottom: 8px;
  background: rgba(18, 17, 15, 0.86); color: #F7F1E4;
  padding: 3px 7px; border-radius: 4px;
}
.evp__play {
  position: absolute; inset: 0; display: grid; place-items: center;
  background: rgba(18, 17, 15, 0.35); color: #FFD43B;
  opacity: 0; transition: opacity 0.16s ease;
}
.evp__card:hover .evp__play { opacity: 1; }
.evp__card-body { padding: 12px 14px; }
.evp__cat { color: var(--accent-text); display: block; margin-bottom: 5px; }
.evp__card-title { font: 500 16px/1.25 var(--font-display); margin: 0; color: var(--ink); }
</style>
