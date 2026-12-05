<script setup lang="ts">
const route = useRoute()
const slug = computed(() => String(route.params.slug || ''))
</script>

<template>
  <div class="el-sub">
    <div class="el-sub__wrap">
      <NuxtLink to="/elevate" class="el-sub__back br-meta">
        <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">
          <path d="M15 18l-6-6 6-6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
        </svg>
        <span>Back to Elevate</span>
      </NuxtLink>
      <EdElevateVideoPlayer :slug="slug" />
    </div>
  </div>
</template>

<style scoped>
.el-sub { background: var(--paper); color: var(--ink); min-height: 80dvh; padding: 24px var(--hub-gutter, 21px) 96px; }
.el-sub__wrap { max-width: 1080px; margin: 0 auto; display: grid; gap: 18px; }
.el-sub__back { display: inline-flex; align-items: center; gap: 6px; color: var(--ink); text-decoration: none; justify-self: start; }
</style>
