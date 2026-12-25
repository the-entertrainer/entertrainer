<script setup lang="ts">
/**
 * Sumatrancat-inspired playful pastel multi-layer curtain page transition.
 */
const active = useState<boolean>('sc-curtain', () => false)
</script>

<template>
  <div class="sc-curtain" :class="{ 'is-active': active }" aria-hidden="true">
    <div class="sc-curtain__layer sc-curtain__layer--rose" />
    <div class="sc-curtain__layer sc-curtain__layer--sky" />
    <div class="sc-curtain__layer sc-curtain__layer--gold" />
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
  transform: translateY(104%);
  transition: transform 0.52s cubic-bezier(0.76, 0, 0.24, 1);
  border-top: 3px solid #1F1D2B;
}

.sc-curtain__layer--rose { background: #F67499; transition-delay: 0ms; }
.sc-curtain__layer--sky { background: #8FCAF0; transition-delay: 55ms; }
.sc-curtain__layer--gold { background: #FFD43B; transition-delay: 110ms; }

.sc-curtain.is-active .sc-curtain__layer {
  transform: translateY(-104%);
}

@media (prefers-reduced-motion: reduce) {
  .sc-curtain { display: none; }
}
html[data-reduce-motion="on"] .sc-curtain { display: none; }
</style>
