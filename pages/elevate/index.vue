<script setup lang="ts">
import { ELEVATE_VIDEOS } from '~/content/elevate-videos'

const flagship = ELEVATE_VIDEOS[0]
const playerRef = ref<{ seekTo: (sec: number) => void } | null>(null)

useSeoMeta({
  title: flagship ? `${flagship.title} — Elevate · Entertrainer` : 'Elevate — Entertrainer',
  description: flagship?.summary ?? 'Animated explainers on how AI works with real-time English and Hindi captions.',
  ogTitle: flagship?.title ?? 'Elevate — Entertrainer',
  ogDescription: flagship?.summary ?? 'Animated explainers on how AI works with real-time English and Hindi captions.',
  ogImage: flagship ? `https://www.entertrainer.in${flagship.poster}` : undefined,
  ogUrl: 'https://www.entertrainer.in/elevate'
})

function jumpTo(sec: number) {
  playerRef.value?.seekTo(sec)
}
</script>

<template>
  <FoldPressSheet
    folio="A2 Elevate"
    ear-left-label="Section · A2"
    ear-left-val="Elevate"
    ear-left-sub="Animated Explainers"
    ear-right-label="Audio & CC"
    ear-right-val="EN · हिन्दी"
    ear-right-sub="Real-time WebVTT"
  >
    <div v-if="flagship" class="half--top">
      <section class="band el-head">
        <div class="el-head__copy">
          <p class="band__kicker"><i aria-hidden="true" /> Episode 01 · Flagship Film</p>
          <h2 class="band__hed">{{ flagship.title }}</h2>
          <p class="band__deck">{{ flagship.summary }}</p>
        </div>
        <div class="el-head__stage">
          <EdElevateVideoPlayer ref="playerRef" :video="flagship" />
        </div>
      </section>
    </div>

    <div class="fold" aria-hidden="true" />

    <div v-if="flagship" class="half--low">
      <section class="band el-chapters" data-fold-sheet aria-label="Episode chapters">
        <div class="el-chapters__meta">
          <p class="band__kicker"><i aria-hidden="true" /> Scene Index</p>
          <h3 class="band__hed band__hed--sm">Jump to any step</h3>
          <p class="band__deck">Every stage traces one real prompt from raw text to final token.</p>
        </div>
        <div class="el-chapters__grid band__col-rule" role="group" aria-label="Jump to chapter">
          <button
            v-for="(ch, i) in flagship.chapters"
            :key="ch.label"
            type="button"
            class="el-ch-btn"
            data-tilt-3d
            @click="jumpTo(ch.time)"
          >
            <span class="el-ch-btn__n">0{{ i + 1 }}</span>
            <span class="el-ch-btn__t">{{ ch.label }}</span>
            <span class="el-ch-btn__s">{{ ch.time }}s</span>
          </button>
        </div>
      </section>
    </div>
  </FoldPressSheet>
</template>

<style scoped>
.el-head__copy { grid-column: span 6; }
.el-head__stage { grid-column: span 6; }
.el-chapters__meta { grid-column: span 2; }
.el-chapters__grid {
  grid-column: span 4;
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(190px, 1fr));
  gap: 12px;
  align-content: start;
}
.el-ch-btn {
  display: grid;
  grid-template-columns: auto 1fr auto;
  align-items: center;
  gap: 10px;
  padding: 12px 14px;
  border: 1px solid var(--fold-rule);
  border-radius: 3px;
  background: var(--fold-paper);
  color: var(--ink);
  text-align: left;
  cursor: pointer;
}
.el-ch-btn:hover { border-color: var(--ink); background: #FFD43B; color: #161618; }
.el-ch-btn__n { font: 700 11px/1 var(--font-mono); opacity: 0.7; }
.el-ch-btn__t { font: 700 13.5px/1.2 var(--font-ui); }
.el-ch-btn__s { font: 600 11px/1 var(--font-mono); opacity: 0.7; }

@media (max-width: 1020px) {
  .el-head__copy, .el-head__stage, .el-chapters__meta, .el-chapters__grid { grid-column: span 4; }
}
@media (max-width: 680px) {
  .el-head__copy, .el-head__stage, .el-chapters__meta, .el-chapters__grid { grid-column: span 2; }
}
</style>
