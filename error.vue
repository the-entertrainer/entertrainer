<script setup lang="ts">
const props = defineProps<{ error: { statusCode?: number; statusMessage?: string; message?: string } }>()

const isNotFound = computed(() => props.error?.statusCode === 404)
const title = computed(() => isNotFound.value ? 'Nothing here' : 'Something went wrong')

useHead({ title: () => (isNotFound.value ? 'Not found · Entertrainer' : 'Error · Entertrainer') })
</script>

<template>
  <div class="err">
    <EdSnakeSpaceScene veiled />
    <main id="main" class="err__body" tabindex="-1">
      <h1 class="err__title">{{ title }}</h1>
      <!-- A full load is the simplest way out of the error state. -->
      <a href="/" class="err__back">Back to the studio</a>
    </main>
  </div>
</template>

<style scoped>
.err { position: fixed; inset: 0; color: var(--ink); }
.err #main {
  position: absolute;
  inset: 0;
  display: grid;
  place-content: start center;
  justify-items: center;
  gap: 16px;
  padding: max(16vh, env(safe-area-inset-top, 0px)) 24px 24px;
  text-align: center;
}
.err__title { margin: 0; font: 700 clamp(32px, 6vw, 56px)/1 var(--font-display); letter-spacing: -0.03em; }
.err__back {
  display: inline-flex;
  align-items: center;
  min-height: 48px;
  padding: 0 24px;
  border-radius: 999px;
  background: var(--accent);
  color: var(--accent-ink);
  font: 600 14px/1 var(--font-ui);
  text-decoration: none;
}
</style>
