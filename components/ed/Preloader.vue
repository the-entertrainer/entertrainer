<script setup lang="ts">
const emit = defineEmits<{ complete: [] }>()
const leaving = ref(false)
let t1: ReturnType<typeof setTimeout> | undefined
let t2: ReturnType<typeof setTimeout> | undefined

function finish() {
  if (leaving.value) return
  leaving.value = true
  t2 = setTimeout(() => emit('complete'), 420)
}

onMounted(() => {
  const reduced = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'
  t1 = setTimeout(finish, reduced ? 220 : 1450)
})
onBeforeUnmount(() => { clearTimeout(t1); clearTimeout(t2) })
</script>

<template>
  <div class="preloader" :class="{ 'is-leaving': leaving }" aria-hidden="true">
    <div class="pl__stage">
      <svg class="pl__rings preloader__rings" viewBox="0 0 120 120">
        <circle class="pl__disc" cx="60" cy="60" r="34" />
        <circle class="pl__ring pl__ring--1" cx="60" cy="60" r="46" />
        <circle class="pl__ring pl__ring--2" cx="60" cy="60" r="56" />
      </svg>
      <div class="pl__word-mask preloader__brand-shell">
        <span class="pl__word">entertrainer</span>
      </div>
      <div class="pl__rule" />
    </div>
  </div>
</template>

<style scoped>
.preloader {
  position: fixed;
  inset: 0;
  z-index: 9999;
  background: var(--br-ink, #12110F);
  color: var(--br-paper, #F7F1E4);
  display: grid;
  place-items: center;
  transition: opacity 0.42s cubic-bezier(0.22, 1, 0.36, 1), transform 0.42s cubic-bezier(0.22, 1, 0.36, 1);
}
.preloader.is-leaving {
  opacity: 0;
  transform: scale(1.03);
  pointer-events: none;
}
.pl__stage { display: grid; justify-items: center; gap: 18px; }
.pl__rings { width: 92px; height: 92px; overflow: visible; }
.pl__disc {
  fill: #FFD43B;
  transform-origin: 60px 60px;
  animation: pl-sun 0.72s cubic-bezier(0.22, 1, 0.36, 1) both;
}
.pl__ring {
  fill: none; stroke: rgba(255, 212, 59, 0.45); stroke-width: 1.5;
  transform-origin: 60px 60px;
}
.pl__ring--1 { animation: pl-ring 0.85s cubic-bezier(0.22, 1, 0.36, 1) 0.12s both; }
.pl__ring--2 { stroke: rgba(247, 241, 228, 0.22); animation: pl-ring 0.95s cubic-bezier(0.22, 1, 0.36, 1) 0.22s both; }
.pl__word-mask { overflow: hidden; }
.pl__word {
  display: block;
  font: 400 clamp(34px, 6vw, 56px)/1.02 var(--font-display, Georgia, serif);
  letter-spacing: -0.04em;
  color: #F7F1E4;
  animation: pl-word 0.65s cubic-bezier(0.22, 1, 0.36, 1) 0.22s both;
}
.pl__rule {
  width: 120px; height: 2px; background: #FFD43B;
  transform-origin: center;
  animation: pl-rule 0.65s cubic-bezier(0.22, 1, 0.36, 1) 0.36s both;
}
@keyframes pl-sun { from { transform: scale(0.2) translateY(24px); opacity: 0; } to { transform: scale(1) translateY(0); opacity: 1; } }
@keyframes pl-ring { from { transform: scale(0.45); opacity: 0; } to { transform: scale(1); opacity: 1; } }
@keyframes pl-word { from { transform: translateY(110%); } to { transform: translateY(0); } }
@keyframes pl-rule { from { transform: scaleX(0); } to { transform: scaleX(1); } }
@media (prefers-reduced-motion: reduce) {
  .pl__disc, .pl__ring, .pl__word, .pl__rule { animation: none !important; }
}
</style>
