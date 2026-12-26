<script setup lang="ts">
import { useContentStore } from '~/stores/content'

const store = useContentStore()
const year = new Date().getFullYear()
const linkedin = computed(() => store.socialLinks.find((s) => s.platform === 'linkedin')?.url ?? 'https://linkedin.com/in/entertrainer')
</script>

<template>
  <footer class="bw-ft">
    <div class="ts-wrap bw-ft__in">
      <div class="bw-ft__brand">
        <EdWordmark variant="full" :size="24" />
        <p class="bw-ft__note">Short films and explainers by Naveen Jose.</p>
      </div>

      <div class="bw-ft__links">
        <NuxtLink to="/">Videos</NuxtLink>
        <a :href="`mailto:${store.email}`">{{ store.email }}</a>
        <a :href="linkedin" target="_blank" rel="noopener noreferrer">LinkedIn</a>
      </div>
    </div>
    <div class="ts-wrap bw-ft__legal">
      <span>© {{ year }} {{ store.name }}</span>
    </div>
  </footer>
</template>

<style scoped>
.bw-ft {
  border-top: 1px solid var(--line);
  background: var(--paper);
  color: var(--ink);
  padding: 40px 0 calc(28px + var(--safe-bottom, 0px));
}
.bw-ft__in {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 20px 32px;
}
.bw-ft__brand {
  display: grid;
  gap: 8px;
}
.bw-ft__note {
  margin: 0;
  font: 400 13.5px/1.4 var(--font-ui);
  color: var(--muted);
}
.bw-ft__links {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px 22px;
}
.bw-ft__links a {
  display: inline-flex;
  align-items: center;
  min-height: 40px;
  font: 500 14px/1 var(--font-ui);
  color: var(--ink-soft);
  text-decoration: none;
  transition: color 150ms ease;
}
.bw-ft__links a:hover {
  color: var(--ink);
  text-decoration: underline;
  text-underline-offset: 4px;
}
.bw-ft__legal {
  margin-top: 20px;
  padding-top: 16px;
  border-top: 1px solid var(--line);
  font: 400 12px/1.4 var(--font-mono);
  color: var(--muted);
}
</style>
