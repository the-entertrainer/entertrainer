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
  t1 = setTimeout(finish, reduced ? 240 : 1850)
})
onBeforeUnmount(() => { clearTimeout(t1); clearTimeout(t2) })
</script>

<template>
  <div class="preloader" :class="{ 'is-leaving': leaving }" aria-hidden="true">
    <div class="pl__stage">
      <img
        class="pl__snake"
        src="/brand/snake-preloader.webp"
        alt=""
        width="168"
        height="168"
        decoding="async"
      >
    </div>
  </div>
</template>

<style scoped>
.preloader {
  position: fixed;
  inset: 0;
  z-index: 9999;
  background: #161618;
  display: grid;
  place-items: center;
  transition: opacity 0.42s cubic-bezier(0.22, 1, 0.36, 1), transform 0.42s cubic-bezier(0.22, 1, 0.36, 1);
}
.preloader.is-leaving {
  opacity: 0;
  transform: scale(1.04);
  pointer-events: none;
}
.pl__stage {
  display: grid;
  place-items: center;
}
.pl__snake {
  width: clamp(132px, 28vw, 180px);
  height: clamp(132px, 28vw, 180px);
  object-fit: contain;
  display: block;
  filter: drop-shadow(0 0 28px rgba(255, 212, 59, 0.18));
  animation: pl-pop 0.48s cubic-bezier(0.22, 1, 0.36, 1) both;
}
@keyframes pl-pop {
  from { opacity: 0; transform: scale(0.92); }
  to { opacity: 1; transform: scale(1); }
}
@media (prefers-reduced-motion: reduce) {
  .pl__snake { animation: none !important; }
}
</style>
