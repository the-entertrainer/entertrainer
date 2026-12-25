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
        <EdWordmark variant="full" :size="26" />
      </NuxtLink>

      <nav class="sc-nav__right" aria-label="Primary navigation">
        <NuxtLink v-if="isSub" to="/" class="sc-nav__link" @mouseenter="hover()" @click="pop()">
          &larr; Studio Room
        </NuxtLink>

        <button
          type="button"
          class="sc-nav__sound"
          :class="{ 'is-on': soundOn }"
          :aria-pressed="soundOn"
          :aria-label="soundOn ? 'Mute sound' : 'Enable sound'"
          @click="toggleSound"
        >
          <span class="sc-nav__dot" aria-hidden="true" />
          <span>{{ soundOn ? 'Sound on' : 'Sound' }}</span>
        </button>

        <button
          type="button"
          class="sc-nav__menu"
          :aria-expanded="menuOpen"
          aria-label="Open menu"
          @mouseenter="hover()"
          @click="pop(); menuOpen = true"
        >
          Menu
        </button>
      </nav>
    </div>

    <ScMenuOverlay :open="menuOpen" @close="menuOpen = false" />
  </header>
</template>

<style scoped>
.sc-nav {
  position: relative;
  z-index: 600;
  background: transparent;
  padding-top: var(--safe-top, 0px);
}

.sc-skip {
  position: fixed;
  left: 14px;
  top: 14px;
  z-index: 9999;
  transform: translateY(-220%);
  background: #231C22;
  color: #FDF4F5;
  padding: 10px 14px;
  border-radius: 999px;
  font: 500 13px/1 var(--font-sc-body);
}
.sc-skip:focus-visible { transform: none; }

.sc-nav__in {
  max-width: 1120px;
  margin: 0 auto;
  padding: clamp(18px, 3vw, 28px) clamp(18px, 4vw, 40px) 8px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.sc-nav__brand {
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  opacity: 0.92;
  transition: opacity 0.25s ease;
}
.sc-nav__brand:hover { opacity: 1; }

.sc-nav__right {
  display: flex;
  align-items: center;
  gap: 18px;
}

.sc-nav__link,
.sc-nav__sound,
.sc-nav__menu {
  border: 0;
  background: transparent;
  padding: 6px 2px;
  min-height: 36px;
  display: inline-flex;
  align-items: center;
  gap: 7px;
  color: #231C22;
  font-family: var(--font-sc-body);
  font-size: 13.5px;
  font-weight: 500;
  letter-spacing: -0.005em;
  text-decoration: none;
  cursor: pointer;
  opacity: 0.72;
  transition: opacity 0.2s ease, color 0.2s ease;
}
.sc-nav__link:hover,
.sc-nav__sound:hover,
.sc-nav__menu:hover { opacity: 1; color: #C23B65; }

.sc-nav__dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: rgba(35, 28, 34, 0.28);
  transition: background-color 0.2s ease, transform 0.2s ease;
}
.sc-nav__sound.is-on { opacity: 1; }
.sc-nav__sound.is-on .sc-nav__dot { background: #F67499; transform: scale(1.25); }

.sc-nav__menu {
  opacity: 1;
  font-weight: 600;
  border-bottom: 1.5px solid rgba(35, 28, 34, 0.35);
  border-radius: 0;
  padding-bottom: 2px;
  min-height: 0;
}
.sc-nav__menu:hover { border-bottom-color: #C23B65; }

@media (max-width: 560px) {
  .sc-nav__sound { display: none; }
  .sc-nav__right { gap: 14px; }
}
</style>
