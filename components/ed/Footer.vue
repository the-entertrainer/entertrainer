<script setup lang="ts">
const route = useRoute()
const isLight = computed(() => route.path === '/engage')
const year = new Date().getFullYear()

function scrollTop() {
  if (!import.meta.client) return
  window.scrollTo({ top: 0, behavior: 'smooth' })
}
</script>

<template>
  <footer class="ksf" :class="{ 'is-light': isLight }">
    <div class="ksf__inner">
      <div class="ksf__left">
        <button type="button" class="ksf__up" aria-label="Back to top" @click="scrollTop">
          <svg viewBox="0 0 18 12" width="14" height="10" aria-hidden="true">
            <path d="M2 10L9 2l7 8" fill="none" stroke="currentColor" stroke-width="1.2" stroke-linecap="square" />
          </svg>
        </button>
        <NuxtLink to="/" class="ksf__sig">entertrainer</NuxtLink>
      </div>

      <p class="ksf__copy">ALL RIGHTS RESERVED. &copy; ENTERTRAINER {{ year }}</p>

      <nav class="ksf__links" aria-label="Footer navigation">
        <NuxtLink to="/elevate">/elevate/</NuxtLink>
        <NuxtLink to="/empower">/empower/</NuxtLink>
        <NuxtLink to="/engage">/engage/</NuxtLink>
        <a href="mailto:mail@entertrainer.in">/mail/</a>
      </nav>
    </div>
  </footer>
</template>

<style scoped>
.ksf {
  width: 100%;
  background: #000000;
  color: #ffffff;
  border-top: 1px solid rgba(255, 255, 255, 0.28);
}

.ksf.is-light {
  background: #ffffff;
  color: #000000;
  border-top-color: rgba(0, 0, 0, 0.22);
}

.ksf__inner {
  width: 100%;
  max-width: 1440px;
  margin: 0 auto;
  padding: 20px clamp(16px, 3vw, 40px) calc(22px + var(--safe-bottom, 0px));
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  align-items: end;
  gap: 18px 24px;
}

.ksf__left {
  display: grid;
  gap: 8px;
  justify-items: start;
}

.ksf__up {
  border: 0;
  background: transparent;
  color: inherit;
  cursor: pointer;
  padding: 4px 0;
  min-width: 36px;
  min-height: 28px;
  display: inline-flex;
  align-items: center;
  opacity: 0.72;
  transition: transform 0.2s ease, opacity 0.2s ease;
}
.ksf__up:hover { transform: translateY(-2px); opacity: 1; }

.ksf__sig {
  font-family: var(--font-ks-script);
  font-size: 13.5px;
  line-height: 1.2;
  color: inherit;
  text-decoration: none;
  opacity: 0.92;
}

.ksf__copy {
  margin: 0;
  font-family: 'Gill Sans', 'Lato', sans-serif;
  font-size: 8.5px;
  line-height: 1.4;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  opacity: 0.6;
  text-align: center;
}

.ksf__links {
  justify-self: end;
  display: grid;
  grid-template-columns: repeat(2, auto);
  gap: 6px 28px;
  text-align: left;
}

.ksf__links a {
  font-family: var(--font-ks-mono);
  font-size: 10.5px;
  line-height: 20px;
  letter-spacing: 0.45em;
  color: inherit;
  text-decoration: underline;
  text-underline-offset: 4px;
  text-decoration-thickness: 1px;
  opacity: 0.88;
  transition: opacity 0.18s ease;
}
.ksf__links a:hover { opacity: 1; }

@media (max-width: 760px) {
  .ksf__inner {
    grid-template-columns: 1fr auto;
    align-items: end;
    gap: 14px 12px;
    padding: 18px 16px calc(20px + var(--safe-bottom, 0px));
  }
  .ksf__copy {
    grid-column: 1 / -1;
    order: 3;
    text-align: left;
    font-size: 7.5px;
  }
  .ksf__sig { font-size: 11px; }
  .ksf__links {
    gap: 6px 14px;
  }
  .ksf__links a {
    font-size: 9px;
    letter-spacing: 0.24em;
    line-height: 22px;
  }
}
</style>
