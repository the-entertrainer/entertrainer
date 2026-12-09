<script setup lang="ts">
import type { LlmSkill } from '~/content/skills'

defineProps<{ skill: LlmSkill }>()
</script>

<template>
  <div class="sp">
    <div
      v-if="skill.preview.kind === 'video'"
      class="sp__media"
      :class="skill.preview.aspect === '21/9' ? 'sp__media--imax' : 'sp__media--hd'"
    >
      <video
        :src="skill.preview.videoSrc"
        :poster="skill.preview.posterSrc"
        controls
        playsinline
        preload="metadata"
        class="sp__video"
      />
    </div>

    <div v-else class="sp__diff">
      <div class="sp__pane sp__pane--before">
        <span class="br-meta sp__lbl">Before</span>
        <p class="sp__txt">{{ skill.preview.beforeText }}</p>
      </div>
      <div class="sp__pane sp__pane--after">
        <span class="br-meta sp__lbl sp__lbl--gold">After</span>
        <p class="sp__txt sp__txt--clean">{{ skill.preview.afterText }}</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
.sp {
  background: #101012;
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 14px;
  padding: 10px;
  color: #F7F1E4;
}

.sp__media {
  width: 100%;
  border-radius: 10px;
  overflow: hidden;
  background: #070708;
}
.sp__media--imax { aspect-ratio: 21 / 9; }
.sp__media--hd { aspect-ratio: 16 / 9; }

.sp__video {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.sp__diff {
  display: grid;
  gap: 8px;
}
.sp__pane {
  padding: 11px 13px;
  border-radius: 9px;
  border: 1px solid rgba(255, 255, 255, 0.1);
}
.sp__pane--before {
  background: rgba(255, 110, 90, 0.08);
  border-color: rgba(255, 110, 90, 0.24);
}
.sp__pane--after {
  background: rgba(255, 212, 59, 0.09);
  border-color: rgba(255, 212, 59, 0.35);
}
.sp__lbl {
  display: block;
  margin-bottom: 4px;
  font-size: 10px;
  color: rgba(255, 155, 140, 0.9);
}
.sp__lbl--gold { color: #FFD43B; }
.sp__txt {
  margin: 0;
  font: 400 13.5px/1.45 var(--font-ui);
  color: rgba(247, 241, 228, 0.72);
  text-decoration: line-through;
  text-decoration-color: rgba(255, 130, 110, 0.45);
}
.sp__txt--clean {
  color: #FFFFFF;
  text-decoration: none;
  font-weight: 500;
}
</style>
