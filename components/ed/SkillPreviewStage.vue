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
  background: var(--surface-elevated);
  border: 1px solid var(--line);
  border-radius: var(--r-card);
  padding: 12px;
  box-shadow: var(--shadow-card);
  color: var(--ink);
}

.sp__media {
  width: 100%;
  border-radius: var(--r-media);
  overflow: hidden;
  background: var(--surface-sunken);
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
  gap: 10px;
}
.sp__pane {
  padding: 14px 16px;
  border-radius: var(--r-media);
  border: 1px solid var(--line);
}
.sp__pane--before {
  background: color-mix(in srgb, var(--danger) 8%, var(--surface));
  border-color: color-mix(in srgb, var(--danger) 28%, transparent);
}
.sp__pane--after {
  background: color-mix(in srgb, var(--accent) 12%, var(--surface));
  border-color: color-mix(in srgb, var(--accent) 45%, transparent);
}
.sp__lbl {
  display: block;
  margin-bottom: 5px;
  font-size: 10.5px;
  color: var(--danger);
}
.sp__lbl--gold { color: var(--accent-text); }
.sp__txt {
  margin: 0;
  font: 400 14.5px/1.5 var(--font-ui);
  color: var(--ink-soft);
  text-decoration: line-through;
  text-decoration-color: color-mix(in srgb, var(--danger) 55%, transparent);
}
.sp__txt--clean {
  color: var(--ink);
  text-decoration: none;
  font-weight: 600;
}
</style>
