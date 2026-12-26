<script setup lang="ts">
import { useContentStore } from '~/stores/content'

const store = useContentStore()
const year = new Date().getFullYear()
const linkedin = computed(() => store.socialLinks.find((s) => s.platform === 'linkedin')?.url ?? 'https://linkedin.com/in/entertrainer')
</script>

<template>
  <footer class="ts-ft">
    <div class="ts-wrap ts-ft__in">
      <div class="ts-ft__row">
        <div class="ts-ft__brand">
          <EdWordmark variant="full" :size="26" />
          <p class="ts-ft__note">Browser studio and cognitive lab tools by Naveen Jose.</p>
        </div>

        <div class="ts-ft__cols">
          <div class="ts-ft__col">
            <h3 class="ts-ft__head">App modules</h3>
            <NuxtLink to="/?tab=rise#workspace">Rise Studio</NuxtLink>
            <NuxtLink to="/?tab=cogsci#workspace">CogSci Lab</NuxtLink>
            <NuxtLink to="/elevate">Mind Glitch</NuxtLink>
            <NuxtLink to="/empower">AI Skills</NuxtLink>
            <NuxtLink to="/engage">1-Min Games</NuxtLink>
          </div>

          <div class="ts-ft__col">
            <h3 class="ts-ft__head">Direct</h3>
            <a :href="`mailto:${store.email}`">{{ store.email }}</a>
            <a :href="linkedin" target="_blank" rel="noopener noreferrer">LinkedIn</a>
          </div>
        </div>
      </div>

      <div class="ts-ft__legal">
        <span>© {{ year }} {{ store.name }}</span>
        <span>All tools run in your browser without an account.</span>
      </div>
    </div>
  </footer>
</template>

<style scoped>
.ts-ft {
  border-top: 1px solid var(--line-strong);
  background: var(--surface);
  color: var(--ink);
  padding: 56px 0 calc(36px + var(--safe-bottom, 0px));
}
.ts-ft__in {
  display: grid;
  gap: 36px;
}
.ts-ft__row {
  display: grid;
  grid-template-columns: 1.2fr 1fr;
  gap: 32px;
  align-items: start;
}
.ts-ft__brand {
  display: grid;
  gap: 12px;
  justify-items: start;
}
.ts-ft__note {
  margin: 0;
  max-width: 34ch;
  font: 400 15px/1.5 var(--font-ui);
  color: var(--ink-soft);
}
.ts-ft__cols {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 24px;
}
.ts-ft__col {
  display: grid;
  gap: 8px;
  align-content: start;
}
.ts-ft__head {
  margin: 0 0 4px;
  font: 500 13px/1.3 var(--font-ui);
  color: var(--muted);
}
.ts-ft__col a {
  display: inline-flex;
  align-items: center;
  min-height: 36px;
  font: 500 15px/1.3 var(--font-ui);
  color: var(--ink);
  text-decoration: none;
}
.ts-ft__col a:hover {
  text-decoration: underline;
  text-underline-offset: 4px;
}
.ts-ft__legal {
  padding-top: 20px;
  border-top: 1px solid var(--line);
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 10px 24px;
  font: 400 13px/1.4 var(--font-ui);
  color: var(--muted);
}
@media (max-width: 760px) {
  .ts-ft__row { grid-template-columns: 1fr; }
}
</style>
