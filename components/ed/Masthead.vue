<script setup lang="ts">
const menuOpen = ref(false)
const { soundOn, toggleSound, pop, hover } = usePlayfulSfx()
const route = useRoute()
const isSub = computed(() => route.path !== '/')
</script>

<template>
  <header class="sc-nav">
    <a class="sc-skip" href="#main">Skip to content</a>

    <div class="sc-nav__in">
      <NuxtLink to="/" class="sc-nav__brand" aria-label="Entertrainer, home" @click="pop()">
        <EdWordmark variant="full" :size="30" />
      </NuxtLink>

      <div class="sc-nav__right">
        <NuxtLink v-if="isSub" to="/" class="sc-nav__pill sc-nav__pill--back" @mouseenter="hover()" @click="pop()">
          &larr; Home
        </NuxtLink>

        <button
          type="button"
          class="sc-nav__pill sc-nav__pill--sound"
          :class="{ 'is-on': soundOn }"
          :aria-pressed="soundOn"
          :aria-label="soundOn ? 'Mute playful sounds' : 'Enable playful sounds'"
          @click="toggleSound"
        >
          {{ soundOn ? 'SFX ON' : 'SFX OFF' }}
        </button>

        <button
          type="button"
          class="sc-nav__pill sc-nav__pill--menu"
          :aria-expanded="menuOpen"
          aria-label="Open menu"
          @mouseenter="hover()"
          @click="pop(); menuOpen = true"
        >
          Menu
        </button>
      </div>
    </div>

    <ScMenuOverlay :open="menuOpen" @close="menuOpen = false" />
  </header>
</template>

<style scoped>
.sc-nav {
  position: sticky;
  top: 0;
  z-index: 600;
  background: rgba(255, 248, 243, 0.9);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-bottom: 2px solid rgba(31, 29, 43, 0.12);
  padding-top: var(--safe-top, 0px);
}

.sc-skip {
  position: fixed;
  left: 12px;
  top: 12px;
  z-index: 9999;
  transform: translateY(-220%);
  background: #1F1D2B;
  color: #FFF8F3;
  padding: 10px 16px;
  border-radius: 999px;
  font: 700 13px/1 var(--font-sc-display);
}
.sc-skip:focus-visible { transform: none; }

.sc-nav__in {
  max-width: 1180px;
  margin: 0 auto;
  min-height: 66px;
  padding: 8px clamp(14px, 4vw, 36px);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}

.sc-nav__brand {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  transition: transform 0.22s var(--sc-ease);
}
.sc-nav__brand:hover { transform: rotate(-2deg) scale(1.03); }

.sc-nav__right {
  display: flex;
  align-items: center;
  gap: 8px;
}

.sc-nav__pill {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 40px;
  padding: 0 16px;
  border-radius: 999px;
  border: 2.5px solid #1F1D2B;
  box-shadow: 0 3px 0 #1F1D2B;
  color: #1F1D2B;
  font-family: var(--font-sc-display);
  font-weight: 600;
  font-size: 13.5px;
  text-decoration: none;
  cursor: pointer;
  transition: transform 0.16s var(--sc-ease), box-shadow 0.16s ease, background-color 0.16s ease;
}
.sc-nav__pill:hover { transform: translateY(-2px); box-shadow: 0 5px 0 #1F1D2B; }
.sc-nav__pill:active { transform: translateY(1px); box-shadow: 0 1px 0 #1F1D2B; }

.sc-nav__pill--back { background: #FFFFFF; }
.sc-nav__pill--sound { background: #FFFFFF; font-family: var(--font-sc-mono); font-size: 11px; padding: 0 12px; }
.sc-nav__pill--sound.is-on { background: #34D1BF; }
.sc-nav__pill--menu { background: #FFD43B; }

@media (max-width: 560px) {
  .sc-nav__pill--sound { display: none; }
  .sc-nav__pill { min-height: 38px; padding: 0 13px; font-size: 12.5px; }
}
</style>
