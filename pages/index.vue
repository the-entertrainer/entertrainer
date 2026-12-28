<script setup lang="ts">
import { ELEVATE_VIDEOS, MIND_GLITCH_VIDEOS, SHORT_EXPLAINER_VIDEOS } from '~/content/elevate-videos'
import type { SpaceFilter, SpaceFrontInfo } from '~/components/ed/SnakeSpaceScene.vue'
import { playPress } from '~/utils/pressSound'
import { haptic } from '~/utils/haptic'

useSeoMeta({
  title: 'Entertrainer · Videos',
  description: 'Short psychology films, explainers, and animated shorts by Naveen Jose.'
})

const router = useRouter()
const { togglePanel } = useSiteSettings()
const indexOpen = useState<boolean>('dp-index-open', () => false)
const aboutOpen = ref(false)
const filter = ref<SpaceFilter>('all')
const front = ref<SpaceFrontInfo | null>(null)

const filters: Array<{ id: SpaceFilter; label: string; count: number }> = [
  { id: 'all', label: 'All', count: ELEVATE_VIDEOS.length + 3 },
  { id: 'mind-glitch', label: 'Mind Glitch', count: MIND_GLITCH_VIDEOS.length },
  { id: 'shorts', label: 'Shorts', count: SHORT_EXPLAINER_VIDEOS.length },
  { id: 'pages', label: 'Pages', count: 3 }
]

function setFilter(id: SpaceFilter) {
  if (filter.value === id) return
  filter.value = id
  playPress('tap')
  haptic(6)
}

function openFront() {
  const f = front.value
  if (!f) return
  playPress(f.kind === 'video' ? 'page' : 'tap')
  haptic(8)
  if (f.kind === 'video' && f.to) {
    void router.push(f.to)
  } else if (f.action === 'about') {
    aboutOpen.value = true
  } else if (f.action === 'search') {
    indexOpen.value = true
  } else if (f.action === 'settings') {
    togglePanel()
  }
}

const frontIndexLabel = computed(() => {
  if (!front.value) return ''
  return `${String(front.value.index + 1).padStart(2, '0')} / ${String(front.value.total).padStart(2, '0')}`
})
</script>

<template>
  <div class="space-home" data-fx="off">
    <h1 class="dp-sr">Entertrainer</h1>

    <section class="space-home__stage" aria-label="Studio: films flying around the sleeping Entertrainer snake">
      <EdSnakeSpaceScene
        :filter="filter"
        @open-about="aboutOpen = true"
        @open-search="indexOpen = true"
        @open-settings="togglePanel()"
        @front-change="front = $event"
      />
    </section>

    <footer class="space-home__bar" aria-label="Filter spatial gallery and active film">
      <div class="ts-wrap space-home__bar-in">
        <div class="space-home__pills" role="tablist" aria-label="Filter 3D panels">
          <button
            v-for="f in filters"
            :key="f.id"
            type="button"
            role="tab"
            :aria-selected="filter === f.id"
            class="sh-pill"
            :class="{ 'is-active': filter === f.id }"
            @click="setFilter(f.id)"
          >
            <span>{{ f.label }}</span>
            <span class="sh-pill__cnt">{{ f.count }}</span>
          </button>
        </div>

        <button
          v-if="front"
          type="button"
          class="sh-now"
          :aria-label="front.kind === 'video' ? `Watch ${front.title}` : `Open ${front.title}`"
          @click="openFront"
        >
          <span class="sh-now__idx">{{ frontIndexLabel }}</span>
          <span class="sh-now__sep" aria-hidden="true">·</span>
          <span class="sh-now__title">{{ front.title }}</span>
          <span class="sh-now__cta" aria-hidden="true">{{ front.kind === 'video' ? 'Watch' : 'Open' }}</span>
        </button>
      </div>
    </footer>

    <EdAboutModal :open="aboutOpen" @close="aboutOpen = false" />
  </div>
</template>

<style scoped>
/* Strict single-viewport 3D spatial room, zero vertical scroll */
.space-home {
  height: calc(100dvh - var(--ts-nav-h) - 1px);
  overflow: hidden;
  display: flex;
  flex-direction: column;
  background: var(--paper);
  color: var(--ink);
}

.space-home__stage {
  flex: 1 1 auto;
  min-height: 0;
  position: relative;
  overflow: hidden;
}

.space-home__bar {
  flex: 0 0 auto;
  border-top: 1px solid var(--line);
  background: color-mix(in srgb, var(--paper) 94%, transparent);
  padding: 9px 0 max(9px, env(safe-area-inset-bottom, 0px));
}

.space-home__bar-in {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.space-home__pills {
  display: flex;
  align-items: center;
  gap: 6px;
  overflow-x: auto;
  scrollbar-width: none;
}
.space-home__pills::-webkit-scrollbar { display: none; }

.sh-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  min-height: 36px;
  padding: 0 13px;
  border-radius: 999px;
  border: 1px solid var(--line-strong);
  background: transparent;
  color: var(--ink-soft);
  font: 500 12.5px/1 var(--font-ui);
  cursor: pointer;
  white-space: nowrap;
  flex: none;
  transition: background-color 150ms ease, color 150ms ease, border-color 150ms ease;
}
.sh-pill:hover {
  border-color: var(--ink);
  color: var(--ink);
}
.sh-pill.is-active {
  background: var(--accent);
  border-color: var(--accent);
  color: var(--accent-ink);
}
.sh-pill__cnt {
  font: 500 10px/1 var(--font-mono);
  opacity: 0.72;
}

.sh-now {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  min-height: 36px;
  max-width: 360px;
  padding: 0 13px;
  border-radius: 999px;
  border: 1px solid var(--line-strong);
  background: color-mix(in srgb, var(--surface-elevated) 82%, transparent);
  color: var(--ink);
  font: 500 12px/1 var(--font-ui);
  cursor: pointer;
  min-width: 0;
  transition: border-color 150ms ease, background-color 150ms ease;
}
.sh-now:hover {
  border-color: var(--ink);
}
.sh-now__idx {
  font: 600 10.5px/1 var(--font-mono);
  color: var(--muted);
  flex: none;
}
.sh-now__sep { color: var(--muted); flex: none; }
.sh-now__title {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.sh-now__cta {
  font: 600 10px/1 var(--font-mono);
  letter-spacing: 0.1em;
  text-transform: uppercase;
  padding: 4px 7px;
  border-radius: 999px;
  background: var(--ink);
  color: var(--paper);
  flex: none;
}

@media (max-width: 760px) {
  .sh-now { display: none; }
  .space-home__bar-in { justify-content: center; }
  .sh-pill { min-height: 40px; padding: 0 12px; font-size: 12px; }
}
@media (max-width: 380px) {
  .space-home__pills { gap: 4px; }
  .sh-pill { min-height: 38px; padding: 0 8.5px; font-size: 11px; gap: 4px; }
  .sh-pill__cnt { font-size: 9px; }
}
</style>
