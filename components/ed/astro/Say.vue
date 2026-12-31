<script setup lang="ts">
/** What is being said: a flat colour panel that takes the colour of whoever, or whatever, is speaking. */
defineProps<{ title: string; fill: string; light?: boolean; /** Where its tail points, 0 to 1 across. */ at?: number }>()
</script>

<template>
  <section class="sy" :class="{ 'is-light': light }" :style="{ '--fill': fill, '--at': at }" aria-live="polite">
    <i v-if="at !== undefined" class="sy__tail" />
    <h3 :key="title">{{ title }}</h3>
    <slot />
  </section>
</template>

<style scoped>
.sy { position: relative; z-index: 1; display: flex; flex: none; flex-direction: column; justify-content: center; gap: 8px; padding: 16px 20px; border: 2.5px solid #17181b; border-radius: 26px; background: var(--fill); color: #17181b; text-align: left; line-height: 1.42; transition: background-color 350ms ease; }
.is-light { color: #fdfbf5; }
h3 { margin: 0; font: 400 clamp(26px, 4.4dvh, 34px)/1 var(--font-display); font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.03em; }
.sy__tail { position: absolute; top: -11px; left: calc(var(--at) * 100% - 9px); width: 18px; height: 18px; border: solid #17181b; border-width: 2.5px 0 0 2.5px; border-radius: 4px 0 0 0; background: var(--fill); rotate: 45deg; transition: left 500ms cubic-bezier(0.3, 1.4, 0.4, 1), background-color 350ms ease; }
.sy :deep(p) { margin: 0; text-wrap: pretty; }
@media (max-height: 660px) { .sy { gap: 5px; padding: 10px 14px; border-radius: 20px; font-size: 14px; line-height: 1.34; } h3 { font-size: 23px; } }
@media (prefers-reduced-motion: reduce) { .sy, .sy__tail { transition: none; } }
</style>
