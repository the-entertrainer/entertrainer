<script setup lang="ts">
import { BRAND_NAME, SNAKE_MARK_PATH } from '~/utils/brandMark'

withDefaults(defineProps<{
  variant?: 'full' | 'mark'
  size?: number
}>(), { variant: 'full', size: 30 })
</script>

<template>
  <span class="wm" :class="`wm--${variant}`" :style="{ '--wm-size': size + 'px' }">
    <svg class="wm__mark" viewBox="0 0 240 240" aria-hidden="true">
      <path :d="SNAKE_MARK_PATH" fill="currentColor" fill-rule="evenodd" stroke="currentColor" stroke-width="3" stroke-linejoin="round" />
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
