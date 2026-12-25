<script setup lang="ts">
/**
 * Silky two-layer rose-blush curtain wipe echoing SumatranCat's Barba page transition.
 */
const active = useState<boolean>('sc-curtain', () => false)
</script>

<template>
  <div class="sc-curtain" :class="{ 'is-active': active }" aria-hidden="true">
    <div class="sc-curtain__layer sc-curtain__layer--rose" />
    <div class="sc-curtain__layer sc-curtain__layer--blush" />
  </div>
</template>

<style scoped>
.sc-curtain {
  position: fixed;
  inset: 0;
  z-index: 9500;
  pointer-events: none;
  overflow: hidden;
}

.sc-curtain__layer {
  position: absolute;
  inset: 0;
  transform: translateY(102%);
  transition: transform 0.62s cubic-bezier(0.76, 0, 0.24, 1);
}

.sc-curtain__layer--rose { background: #F67499; transition-delay: 0ms; }
.sc-curtain__layer--blush { background: #FDF4F5; transition-delay: 75ms; }

.sc-curtain.is-active .sc-curtain__layer {
  transform: translateY(-102%);
}

@media (prefers-reduced-motion: reduce) { .sc-curtain { display: none; } }
html[data-reduce-motion="on"] .sc-curtain { display: none; }
</style>
