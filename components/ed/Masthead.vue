<script setup lang="ts">
const route = useRoute()
const isArchive = computed(() => route.path.startsWith('/engage') && route.path === '/engage')
const isHome = computed(() => route.path === '/')
const backHref = computed(() => {
  if (route.path.startsWith('/elevate/')) return '/elevate'
  if (route.path.startsWith('/empower/')) return '/empower'
  if (route.path.startsWith('/engage/')) return '/engage'
  return '/'
})
const topRightLabel = computed(() => {
  if (route.path === '/elevate') return 'CASE FILE 001 / Mind Glitch / EN & HI'
  if (route.path === '/empower') return 'CASE FILE 002 / Storyline 360 & Skills'
  if (route.path === '/engage') return "Entertrainer's Visual Archive"
  return ''
})
const indexOpen = useState<boolean>('dp-index-open', () => false)
</script>

<template>
  <header class="ksh" :class="{ 'is-light': isArchive }">
    <a class="ksh__skip" href="#main">Skip to content</a>

    <div class="ksh__left">
      <NuxtLink v-if="!isHome" :to="backHref" class="ksh__back" aria-label="Go back">
        <svg viewBox="0 0 36 16" width="28" height="14" aria-hidden="true">
          <path d="M35 8H2M9 1L2 8l7 7" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" />
        </svg>
      </NuxtLink>
      <button
        v-else
        type="button"
        class="ksh__index-btn"
        aria-label="Open site search"
        aria-keyshortcuts="Control+K Meta+K /"
        @click="indexOpen = true"
      >
        index
      </button>
    </div>

    <NuxtLink to="/" class="ksh__sig" aria-label="entertrainer, home">
      <span class="ksh__sig-text">entertrainer</span>
    </NuxtLink>

    <div class="ksh__right">
      <span v-if="topRightLabel" class="ksh__meta">{{ topRightLabel }}</span>
      <NuxtLink v-else to="/engage" class="ksh__meta ksh__meta--link">archive</NuxtLink>
    </div>
  </header>
</template>

<style scoped>
.ksh {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 600;
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: center;
  gap: 12px;
  padding: calc(14px + var(--safe-top, 0px)) clamp(14px, 3vw, 34px) 18px;
  color: #ffffff;
  background: linear-gradient(180deg, rgba(0, 0, 0, 0.86) 0%, rgba(0, 0, 0, 0.45) 68%, rgba(0, 0, 0, 0) 100%);
  pointer-events: none;
}

.ksh.is-light {
  color: #000000;
  background: linear-gradient(180deg, rgba(255, 255, 255, 0.92) 0%, rgba(255, 255, 255, 0.52) 68%, rgba(255, 255, 255, 0) 100%);
}

.ksh__skip {
  position: fixed;
  left: 12px;
  top: 12px;
  z-index: 9999;
  transform: translateY(-220%);
  background: #ffffff;
  color: #000000;
  padding: 10px 14px;
  font: 400 11px/1 var(--font-ks-meta);
  pointer-events: auto;
}
.ksh__skip:focus-visible { transform: none; }

.ksh__left {
  display: flex;
  align-items: center;
  justify-self: start;
  pointer-events: auto;
}

.ksh__back {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 44px;
  min-height: 44px;
  color: inherit;
  text-decoration: none;
  opacity: 0.9;
  transition: transform 0.2s ease, opacity 0.2s ease;
}
.ksh__back:hover { transform: translateX(-4px); opacity: 1; }

.ksh__index-btn {
  border: 0;
  background: transparent;
  color: inherit;
  font: 400 10px/1 var(--font-ks-meta);
  letter-spacing: 0.28em;
  text-transform: lowercase;
  opacity: 0.56;
  cursor: pointer;
  min-height: 44px;
  padding: 0 4px;
  transition: opacity 0.2s ease;
}
.ksh__index-btn:hover { opacity: 1; }

.ksh__sig {
  justify-self: center;
  pointer-events: auto;
  color: inherit;
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  min-height: 44px;
  padding-inline: 8px;
  mix-blend-mode: difference;
}
.ksh.is-light .ksh__sig { mix-blend-mode: normal; }

.ksh__sig-text {
  font-family: var(--font-ks-script);
  font-weight: 400;
  font-size: clamp(14px, 1.45vw, 19px);
  line-height: 1;
  letter-spacing: 0.01em;
  white-space: nowrap;
}

.ksh__right {
  justify-self: end;
  display: flex;
  align-items: center;
  pointer-events: auto;
  text-align: right;
}

.ksh__meta {
  font: 400 10px/1.3 var(--font-ks-meta);
  letter-spacing: 0.06em;
  opacity: 0.67;
  white-space: nowrap;
}

.ksh__meta--link {
  color: inherit;
  text-decoration: none;
  letter-spacing: 0.28em;
  text-transform: lowercase;
  min-height: 44px;
  display: inline-flex;
  align-items: center;
  padding: 0 4px;
  opacity: 0.56;
  transition: opacity 0.2s ease;
}
.ksh__meta--link:hover { opacity: 1; }

@media (max-width: 680px) {
  .ksh {
    padding: calc(10px + var(--safe-top, 0px)) 14px 8px;
  }
  .ksh__meta:not(.ksh__meta--link) {
    display: none;
  }
  .ksh__sig-text {
    font-size: 13px;
  }
  .ksh__index-btn,
  .ksh__meta--link {
    font-size: 9px;
    letter-spacing: 0.2em;
  }
}
</style>
