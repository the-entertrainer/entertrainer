<script setup lang="ts">
const route = useRoute()
const startTab = computed(() => (route.hash === '#skills' ? 'skills' : 'rise'))

useSeoMeta({
  title: 'Empower · Rise 360 Studio & Portable AI Skills · Entertrainer',
  description: 'Build custom Articulate Rise 360 code blocks visually without HTML and copy four portable Markdown AI skills for instructional designers.',
  ogTitle: 'Empower · Rise 360 Studio & Portable AI Skills · Entertrainer',
  ogDescription: 'Build custom Articulate Rise 360 code blocks visually without HTML and copy four portable Markdown AI skills for instructional designers.'
})
</script>

<template>
  <AppCompactWorkspace :initial-tab="startTab" hide-hero />
</template>
