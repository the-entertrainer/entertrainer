<script setup lang="ts">
/** One drawing for each of the five checks. */
defineProps<{ name: 'star' | 'moon' | 'day' | 'blend' | 'half' }>()
</script>

<template>
  <svg viewBox="0 0 48 48" aria-hidden="true" fill="currentColor">
    <path v-if="name === 'star'" d="M24 4l5 15 15 5-15 5-5 15-5-15-15-5 15-5Z" />
    <path v-else-if="name === 'moon'" d="M30 5a20 20 0 1 0 13 28 16 16 0 0 1-13-28Z" />
    <g v-else-if="name === 'day'"><path d="M10 32a14 14 0 0 1 28 0Z" /><path d="M5 38h38M24 6v6M7 17l5 4M41 17l-5 4" stroke="currentColor" stroke-width="4" stroke-linecap="round" fill="none" /></g>
    <g v-else-if="name === 'blend'" fill="none" stroke="currentColor" stroke-width="5"><circle cx="18" cy="24" r="12" /><circle cx="30" cy="24" r="12" /></g>
    <g v-else><circle cx="24" cy="24" r="17" fill="none" stroke="currentColor" stroke-width="4" /><path d="M24 7a17 17 0 0 1 0 34Z" /></g>
  </svg>
</template>
