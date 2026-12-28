<script setup lang="ts">
const props = defineProps<{ error: { statusCode?: number; statusMessage?: string; message?: string } }>()

const isNotFound = computed(() => props.error?.statusCode === 404)
const title = computed(() => isNotFound.value ? 'This card is missing' : 'Something went wrong')

useHead({ title: () => (isNotFound.value ? 'Not found · Entertrainer' : 'Error · Entertrainer') })
</script>

<template>
  <main id="main" class="err" tabindex="-1">
    <!-- A gap in the deck, the size of a card. -->
    <div class="err__stack" aria-hidden="true">
      <div v-for="id in ['mind-glitch-bamboo-principle', 'mind-glitch-zeigarnik-effect', 'mind-glitch-sunk-cost-fallacy']" :key="id" class="err__card"><EdCardArt :id="id" /></div>
      <div class="err__gap" />
    </div>
    <h1 class="err__title">{{ title }}</h1>
    <!-- A full load is the simplest way out of the error state. -->
    <a href="/" class="err__back">Go back to the deck</a>
  </main>
</template>

<style scoped>
.err { position: fixed; inset: 0; display: grid; place-content: center; justify-items: center; gap: 12px; padding: 24px; background: #ebe7dc; color: #17181b; text-align: center; }
.err__stack { --w: min(80vw, 400px, 58svh); position: relative; width: var(--w); height: calc(var(--w) * 1.25); margin-bottom: 14px; }
.err__card, .err__gap { position: absolute; left: 0; right: 0; aspect-ratio: 8 / 5; border-radius: 20px; overflow: hidden; }
.err__card:nth-child(1) { top: 0; transform: scale(0.72); transform-origin: 50% 0; }
.err__card:nth-child(2) { top: 13%; transform: scale(0.81); transform-origin: 50% 0; }
.err__card:nth-child(3) { top: 29%; transform: scale(0.9); transform-origin: 50% 0; }
.err__gap { top: 50%; background: #ebe7dc; border: 2px dashed #17181b80; }
.err__title { margin: 0; font: 400 clamp(32px, 4.4vw, 56px)/1 var(--font-display); font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.032em; }
.err__back { display: inline-flex; align-items: center; min-height: 48px; color: inherit; font: 500 16px/1 var(--font-ui); text-underline-offset: 6px; text-decoration-thickness: 1px; }
</style>
