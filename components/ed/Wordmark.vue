<script setup lang="ts">
import {
  BRAND_NAME,
  BRAND_PALETTE,
  SNAKE_BODY_PATH,
  SNAKE_HEAD_PATH,
  SNAKE_SCALES,
  SNAKE_TONGUE_PATH
} from '~/utils/brandMark'

withDefaults(defineProps<{
  variant?: 'full' | 'mark'
  size?: number
}>(), { variant: 'full', size: 30 })
</script>

<template>
  <span class="wm" :class="`wm--${variant}`" :style="{ '--wm-size': size + 'px' }">
    <svg class="wm__mark" viewBox="0 0 240 240" aria-hidden="true">
      <path :d="SNAKE_BODY_PATH" class="sn-body" />
      <polygon
        v-for="(s, idx) in SNAKE_SCALES"
        :key="idx"
        :points="s.points"
        :transform="s.transform"
        class="sn-scale"
      />
      <g transform="translate(106.0,122.0) rotate(180)">
        <path
          :d="SNAKE_TONGUE_PATH"
          fill="none"
          :stroke="BRAND_PALETTE.ember"
          stroke-width="2.4"
          stroke-linecap="round"
          stroke-linejoin="round"
        />
        <path :d="SNAKE_HEAD_PATH" class="sn-body" />
        <circle cx="7.4" cy="-3.4" r="2.3" class="sn-eye" />
      </g>
    </svg>
    <span v-if="variant === 'full'" class="wm__word">{{ BRAND_NAME }}</span>
    <span v-else class="sr-only">Entertrainer</span>
  </span>
</template>

<style scoped>
.wm {
  display: inline-flex;
  align-items: center;
  gap: calc(var(--wm-size) * 0.24);
  line-height: 1;
  color: var(--ink);
  text-transform: none;
}
.wm__mark {
  display: block;
  width: calc(var(--wm-size) * 1.12);
  height: calc(var(--wm-size) * 1.12);
  flex: none;
  overflow: visible;
}
.wm__mark .sn-body { fill: currentColor; }
.wm__mark .sn-scale { fill: var(--accent, #FFD43B); opacity: 0.95; }
.wm__mark .sn-eye { fill: var(--accent, #FFD43B); }
.wm__word {
  font-family: var(--font-ui);
  font-size: var(--wm-size);
  font-weight: 800;
  letter-spacing: -0.055em;
  text-transform: lowercase;
}
.wm--mark { gap: 0; }
:global(html[data-theme="dark"] .wm__mark .sn-body) { fill: #FFD43B; }
:global(html[data-theme="dark"] .wm__mark .sn-scale) { fill: #111114; opacity: 0.84; }
:global(html[data-theme="dark"] .wm__mark .sn-eye) { fill: #111114; }
</style>
