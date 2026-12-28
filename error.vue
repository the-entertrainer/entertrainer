<script setup lang="ts">
const props = defineProps<{ error: { statusCode?: number; statusMessage?: string; message?: string } }>()

const isNotFound = computed(() => props.error?.statusCode === 404)
const title = computed(() => isNotFound.value ? 'Nothing here' : 'Something went wrong')

useHead({ title: () => (isNotFound.value ? 'Not found · Entertrainer' : 'Error · Entertrainer') })
</script>

<template>
  <div class="err">
    <EdSnakeWorld veiled lit />
    <main id="main" class="err__body" tabindex="-1">
      <h1 class="err__title">{{ title }}</h1>
      <!-- A full load is the simplest way out of the error state. -->
      <a href="/" class="err__back">Go back to the start</a>
    </main>
  </div>
</template>

<style scoped>
.err { position: fixed; inset: 0; color: #f0eadb; background: radial-gradient(120% 90% at 50% 20%, #151e26, #0a0f14 70%); }
.err #main {
  position: absolute;
  inset: auto 0 max(9vh, 40px);
  display: grid;
  justify-items: center;
  gap: 12px;
  padding: 0 24px;
  text-align: center;
}
.err__title {
  margin: 0;
  font: 400 clamp(38px, 4.4vw, 68px)/1 var(--font-display);
  font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0;
  letter-spacing: -0.032em;
}
.err__back { display: inline-flex; align-items: center; min-height: 48px; color: inherit; font: 500 15.5px/1 var(--font-ui); text-underline-offset: 6px; text-decoration-thickness: 1px; }
</style>
