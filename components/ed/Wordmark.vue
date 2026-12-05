<script setup lang="ts">
withDefaults(defineProps<{
  variant?: 'full' | 'mark'
  size?: number
}>(), { variant: 'full', size: 28 })
</script>

<template>
  <span class="wm" :class="`wm--${variant}`" :style="{ '--wm-size': size + 'px' }">
    <svg class="wm__mark" viewBox="0 0 48 48" aria-hidden="true">
      <circle class="wm__disc" cx="24" cy="24" r="23" />
      <text class="wm__e" x="24" y="33.5" text-anchor="middle">e</text>
    </svg>
    <span v-if="variant === 'full'" class="wm__word">entertrainer</span>
    <span v-else class="sr-only">Entertrainer</span>
  </span>
</template>

<style scoped>
.wm {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  line-height: 1;
  color: var(--ink);
  text-transform: none;
}
.wm__mark {
  display: block;
  width: var(--wm-size);
  height: var(--wm-size);
  flex: none;
}
.wm__disc { fill: var(--ink); }
.wm__e {
  fill: var(--br-sun, #FFD43B);
  font-family: var(--font-display, "Fraunces", Georgia, serif);
  font-size: 31px;
  font-weight: 500;
}
.wm__word {
  font-family: var(--font-display, "Fraunces", Georgia, serif);
  font-size: calc(var(--wm-size) * 0.92);
  font-weight: 500;
  font-variation-settings: "opsz" 144, "SOFT" 24, "WONK" 1;
  letter-spacing: -0.035em;
  text-transform: lowercase;
}
.wm--mark { gap: 0; }
html[data-theme="dark"] .wm__disc { fill: #FFD43B; }
html[data-theme="dark"] .wm__e { fill: #12110F; }
</style>
