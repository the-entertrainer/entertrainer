<script setup lang="ts">
import { useContentStore } from '~/stores/content'

const store = useContentStore()
const year = new Date().getFullYear()
const linkedin = computed(() => store.socialLinks.find((s) => s.platform === 'linkedin')?.url ?? 'https://linkedin.com/in/entertrainer')
</script>

<template>
  <footer class="ft">
    <div class="ft__in br-meta">
      <span>© {{ year }} {{ store.name }}</span>
      <a :href="`mailto:${store.email}`">{{ store.email }}</a>
      <a :href="linkedin" target="_blank" rel="noopener noreferrer">LinkedIn</a>
    </div>
  </footer>
</template>

<style scoped>
.ft {
  border-top: 1px solid var(--line);
  background: var(--paper);
  color: var(--muted);
  margin-top: 32px;
}
.ft__in {
  max-width: var(--shell-max);
  margin: 0 auto;
  padding: 8px var(--shell-gutter) calc(20px + var(--safe-bottom, 0px));
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 10px 24px;
}
.ft__in a {
  display: inline-flex; align-items: center; min-height: 44px;
  color: var(--ink);
  text-decoration: none;
}
.ft__in a:hover {
  text-decoration: underline;
}
@media (min-width: 861px) {
  .ft__in {
    padding-bottom: 24px;
  }
}
</style>
