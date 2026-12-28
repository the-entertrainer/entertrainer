<script setup lang="ts">
import { BRAND_NAME, SNAKE_BODY_PATH, SNAKE_HEAD_PATH } from '~/utils/brandMark'

withDefaults(defineProps<{
  variant?: 'full' | 'mark'
  size?: number
}>(), { variant: 'full', size: 30 })
</script>

<template>
  <span class="wm" :class="`wm--${variant}`" :style="{ '--wm-size': size + 'px' }">
    <svg class="wm__mark" viewBox="0 0 240 240" aria-hidden="true">
      <path :d="SNAKE_BODY_PATH" fill="currentColor" />
      <g transform="translate(106,122) rotate(180)">
        <path :d="SNAKE_HEAD_PATH" fill="currentColor" />
        <path d="M 2 -5 q 5 3 9 0" fill="none" stroke="var(--paper)" stroke-width="2" stroke-linecap="round" />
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
  gap: calc(var(--wm-size) * 0.28);
  line-height: 1;
  color: var(--ink);
  text-transform: none;
}
.wm__mark {
  display: block;
  width: calc(var(--wm-size) * 1.18);
  height: calc(var(--wm-size) * 1.18);
  flex: none;
}
.wm__word {
  font-family: var(--font-ui);
  font-size: var(--wm-size);
  font-weight: 800;
  letter-spacing: -0.055em;
  text-transform: lowercase;
}
.wm--mark { gap: 0; }
</style>
