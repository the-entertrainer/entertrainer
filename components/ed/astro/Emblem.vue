<script setup lang="ts">
/** Cut-out symbols for the reading topics, drawn like the cast but without faces. */
defineProps<{ name: string }>()
</script>

<template>
  <svg viewBox="0 0 100 100" aria-hidden="true" stroke="#17181B" stroke-width="3.5" stroke-linejoin="round" stroke-linecap="round">
    <template v-if="name === 'General'">
      <circle cx="50" cy="50" r="40" fill="#FDFBF5" />
      <path d="M50 20L57 43L80 50L57 57L50 80L43 57L20 50L43 43Z" fill="#2257F5" />
    </template>
    <path v-else-if="name === 'Love'" d="M50 88C20 66 8 50 8 33C8 18 19 10 30 10C40 10 47 16 50 24C53 16 60 10 70 10C81 10 92 18 92 33C92 50 80 66 50 88Z" fill="#F7A8C4" />
    <path v-else-if="name === 'Career'" d="M8 90V54Q8 50 12 50H34V14Q34 10 38 10H62Q66 10 66 14V36H88Q92 36 92 40V90Z" fill="#FF9A3D" />
    <template v-else-if="name === 'Money'">
      <circle cx="50" cy="50" r="40" fill="#FFCF33" />
      <circle cx="50" cy="50" r="28" fill="none" stroke-width="2.5" />
      <path d="M41 41H59V59H41Z" fill="#F4F1E8" stroke-width="2.5" />
    </template>
    <template v-else-if="name === 'Health'">
      <path d="M50 10C86 26 92 62 50 90C8 62 14 26 50 10Z" fill="#8FCBA8" />
      <path d="M50 28V89M50 52L66 41M50 68L69 56M50 52L34 41M50 68L31 56" fill="none" stroke-width="2.5" />
    </template>
    <!-- A diya, for the wish. -->
    <template v-else>
      <path d="M50 10C66 28 66 42 50 52C34 42 34 28 50 10Z" fill="#FFCF33" />
      <path d="M6 54H94C92 78 74 90 50 90S8 78 6 54Z" fill="#C8B8FF" />
      <path d="M20 66Q50 78 80 66" fill="none" stroke-width="2.5" />
    </template>
  </svg>
</template>
