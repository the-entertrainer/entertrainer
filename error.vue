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
      <div class="sc-err__card">
        <span class="sc-err__badge">ERROR {{ code }}</span>
        <h1>{{ isNotFound ? 'Oops! This page wandered off.' : 'Something hiccuped.' }}</h1>
        <p>{{ isNotFound ? 'That link does not exist. Jump back to the studio and keep exploring.' : 'Please head back home and try again.' }}</p>
        <NuxtLink to="/" class="sc-err__btn">&larr; Back home</NuxtLink>
      </div>
    </main>
    <EdFooter />
  </div>
</template>

<style scoped>
.sc-err { min-height: 100dvh; display: flex; flex-direction: column; background: #FFF8F3; color: #1F1D2B; }
.sc-err__main { flex: 1; display: grid; place-items: center; padding: 48px 16px; }
.sc-err__card {
  max-width: 520px; width: 100%;
  background: #FFFFFF; border: 2.5px solid #1F1D2B; box-shadow: 0 8px 0 #1F1D2B;
  border-radius: 26px; padding: 36px 28px; display: grid; justify-items: center; text-align: center; gap: 14px;
}
.sc-err__badge {
  background: #F67499; color: #1F1D2B; border: 2px solid #1F1D2B; border-radius: 999px;
  padding: 5px 14px; font: 600 11px/1 var(--font-sc-mono);
}
.sc-err__card h1 { margin: 0; font-family: var(--font-sc-display); font-size: clamp(28px, 5vw, 40px); line-height: 1.05; }
.sc-err__card p { margin: 0; font-family: var(--font-sc-body); font-size: 16px; color: #5C5570; line-height: 1.5; }
.sc-err__btn {
  display: inline-flex; align-items: center; min-height: 46px; padding: 0 22px;
  background: #FFD43B; color: #1F1D2B; border: 2.5px solid #1F1D2B; box-shadow: 0 4px 0 #1F1D2B;
  border-radius: 999px; font-family: var(--font-sc-display); font-weight: 600; text-decoration: none;
}
</style>
