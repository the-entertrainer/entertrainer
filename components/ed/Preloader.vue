<script setup lang="ts">
/**
 * Home ident, once per tab session (app.vue owns the gate).
 *
 * Deliberately boring, because the previous one hurt on phones:
 * - It was a 773KB animated WebP plus a spinning ring (two motions fighting)
 *   on a hardcoded #161618 ground, so a light-theme phone got a black flash
 *   before a white site, and the image itself often arrived after the timer.
 * - It held for 1150ms + a 420ms scale-out while app.vue kept the whole site
 *   `v-show`-hidden and inert underneath.
 *
 * Now: the inline spiral-e mark (EdWordmark, a few KB of SVG already in the
 * bundle) pops once on the site's own paper colour, in whichever theme the
 * pre-paint script stamped, and fades out — no scale jump. Total ≤850ms.
 * The site renders normally underneath (app.vue no longer hides/inerts it),
 * so there is no layout shift when this lifts, and a pure-CSS failsafe fades
 * the overlay away even if hydration never runs.
 */
const emit = defineEmits<{ complete: [] }>()
const leaving = ref(false)
let t1: ReturnType<typeof setTimeout> | undefined
let t2: ReturnType<typeof setTimeout> | undefined
let t3: ReturnType<typeof setTimeout> | undefined

function finish() {
  if (leaving.value) return
  leaving.value = true
  t2 = setTimeout(() => emit('complete'), 240)
}

onMounted(() => {
  const reduced = window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'
  // Reduced motion: no ident at all, lift on the next frame.
  // Otherwise one short beat — long enough to read as a mark, not a wait.
  t1 = setTimeout(finish, reduced ? 0 : 600)
  // Safety: whatever else happens, never sit on the home page.
  t3 = setTimeout(finish, 1200)
})
onBeforeUnmount(() => { clearTimeout(t1); clearTimeout(t2); clearTimeout(t3) })
</script>

<template>
  <div class="preloader" :class="{ 'is-leaving': leaving }" aria-hidden="true">
    <EdWordmark variant="mark" :size="118" class="pl__mark" />
  </div>
</template>

<style scoped>
.preloader {
  position: fixed;
  inset: 0;
  z-index: 9999;
  /* The site's own ground, both themes — never a dark flash on a light phone. */
  background: var(--paper);
  display: grid;
  place-items: center;
  transition: opacity 240ms cubic-bezier(0.22, 1, 0.36, 1);
  /* No-JS / slow-hydration failsafe: starts at first paint, so the overlay
     lifts by itself even if Vue never mounts. In the normal path the
     component is removed (~840ms) before this delay elapses. */
  animation: pl-failsafe 300ms ease 1400ms forwards;
}
.preloader.is-leaving {
  opacity: 0;
  pointer-events: none;
}
@keyframes pl-failsafe {
  to { opacity: 0; pointer-events: none; visibility: hidden; }
}
.pl__mark {
  animation: pl-pop 420ms cubic-bezier(0.22, 1, 0.36, 1) both;
}
@keyframes pl-pop {
  from { opacity: 0; transform: scale(0.94); }
  to { opacity: 1; transform: scale(1); }
}
@media (prefers-reduced-motion: reduce) {
  .pl__mark { animation: none; }
  .preloader { transition-duration: 1ms; animation-delay: 0ms; }
}
html[data-reduce-motion="on"] .pl__mark { animation: none; }
html[data-reduce-motion="on"] .preloader { transition-duration: 1ms; animation-delay: 0ms; }
</style>
