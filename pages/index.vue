<script setup lang="ts">
import { ELEVATE_VIDEOS, MIND_GLITCH_VIDEOS, SHORT_EXPLAINER_VIDEOS } from '~/content/elevate-videos'
import type { SpaceFilter } from '~/components/ed/SnakeSpaceScene.vue'

useSeoMeta({
  title: 'Entertrainer · Videos',
  description: 'Short psychology films, explainers, and animated shorts by Naveen Jose.'
})

const { togglePanel } = useSiteSettings()
const indexOpen = useState<boolean>('dp-index-open', () => false)
const aboutOpen = ref(false)
const filter = ref<SpaceFilter>('all')

const filters: Array<{ id: SpaceFilter; label: string; count: number }> = [
  { id: 'all', label: 'All', count: ELEVATE_VIDEOS.length + 3 },
  { id: 'mind-glitch', label: 'Mind Glitch', count: MIND_GLITCH_VIDEOS.length },
  { id: 'shorts', label: 'Shorts', count: SHORT_EXPLAINER_VIDEOS.length },
  { id: 'pages', label: 'Pages', count: 3 }
]
</script>

<template>
  <div class="space-home" data-fx="off">
    <h1 class="dp-sr">Entertrainer</h1>

    <section class="space-home__stage" aria-label="3D spatial menu around Entertrainer snake">
      <EdSnakeSpaceScene
        :filter="filter"
        @open-about="aboutOpen = true"
        @open-search="indexOpen = true"
        @open-settings="togglePanel()"
      />
    </section>

    <footer class="space-home__bar" aria-label="Filter spatial panels">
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
            @click="filter = f.id"
          >
            <span>{{ f.label }}</span>
            <span class="sh-pill__cnt">{{ f.count }}</span>
          </button>
        </div>

        <span class="space-home__hint">Drag or scroll to orbit</span>
      </div>
    </footer>

    <EdAboutModal :open="aboutOpen" @close="aboutOpen = false" />
  </div>
</template>

<style scoped>
/* Strict single-viewport 3D spatial room — zero vertical scroll */
.space-home {
  height: calc(100dvh - var(--ts-nav-h));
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
  background: color-mix(in srgb, var(--paper) 92%, transparent);
  backdrop-filter: blur(10px);
  -webkit-backdrop-filter: blur(10px);
  padding: 10px 0 max(10px, env(safe-area-inset-bottom, 0px));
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
  min-height: 32px;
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

.space-home__hint {
  font: 500 10.5px/1 var(--font-mono);
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--muted);
  white-space: nowrap;
}

@media (max-width: 640px) {
  .space-home__hint { display: none; }
  .space-home__bar-in { justify-content: center; }
  .sh-pill { min-height: 30px; padding: 0 11px; font-size: 12px; }
}
@media (max-width: 380px) {
  .space-home__pills { gap: 4px; }
  .sh-pill { min-height: 28px; padding: 0 8.5px; font-size: 11px; gap: 4px; }
  .sh-pill__cnt { font-size: 9px; }
}
</style>
