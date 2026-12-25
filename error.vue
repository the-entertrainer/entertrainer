<script setup lang="ts">
const props = defineProps<{ error: { statusCode?: number; statusMessage?: string; message?: string } }>()
const code = computed(() => String(props.error?.statusCode ?? 500))
const isNotFound = computed(() => props.error?.statusCode === 404)
useHead({ title: () => (isNotFound.value ? 'Page not found · Entertrainer' : 'Error · Entertrainer') })
</script>

<template>
  <div class="sc-err">
    <EdMasthead />
    <main class="sc-err__main">
      <div class="sc-err__inner">
        <span class="sc-err__code">Error {{ code }}</span>
        <h1>{{ isNotFound ? 'This page wandered off.' : 'Something paused unexpectedly.' }}</h1>
        <p>{{ isNotFound ? 'That link does not lead anywhere. You can return to the studio index and keep exploring.' : 'Please head back to the index and try again.' }}</p>
        <NuxtLink to="/" class="sc-err__link">&larr; Back to index</NuxtLink>
      </div>
    </main>
    <EdFooter />
  </div>
</template>

<style scoped>
.sc-err {
  min-height: 100dvh;
  display: flex;
  flex-direction: column;
  background: #FDF4F5;
  color: #231C22;
}
.sc-err__main {
  flex: 1;
  display: grid;
  place-items: center;
  padding: clamp(48px, 10vw, 96px) clamp(20px, 5vw, 40px);
}
.sc-err__inner {
  max-width: 460px;
  display: grid;
  justify-items: center;
  text-align: center;
  gap: 14px;
}
.sc-err__code {
  font-family: var(--font-sc-mono);
  font-size: 11px;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: #C23B65;
}
.sc-err__inner h1 {
  margin: 0;
  font-family: var(--font-sc-display);
  font-weight: 500;
  font-size: clamp(30px, 5vw, 44px);
  line-height: 1.08;
  letter-spacing: -0.025em;
  color: #231C22;
}
.sc-err__inner p {
  margin: 0;
  font-family: var(--font-sc-body);
  font-size: 15.5px;
  line-height: 1.6;
  color: #655A63;
}
.sc-err__link {
  margin-top: 8px;
  font-family: var(--font-sc-body);
  font-weight: 600;
  font-size: 14.5px;
  color: #231C22;
  text-decoration: none;
  border-bottom: 1.5px solid #F67499;
  padding-bottom: 2px;
  transition: color 0.2s ease, border-color 0.2s ease;
}
.sc-err__link:hover {
  color: #C23B65;
  border-bottom-color: #C23B65;
}
</style>
