<script setup lang="ts">
useSeoMeta({
  title: 'Engage · Entertrainer',
  description: 'Play Stack — a crisp 3D arcade game about timing and rhythm.',
  ogTitle: 'Engage · Stack',
  ogDescription: 'Tap to drop. Only the overlap stays.'
})
</script>

<template>
  <div class="eng">
    <div class="eng__wrap">
      <header class="eng__head">
        <span class="br-meta eng__kicker">Engage · Arcade</span>
        <h1 class="eng__title br-display">Stack</h1>
        <p class="eng__dek">Tap to drop each sliding block. Only the overlap stays. Hit dead-center to grow your streak.</p>
      </header>

      <NuxtLink to="/engage/stack" class="eng__card">
        <div class="eng__visual" aria-hidden="true">
          <svg viewBox="0 0 360 200" class="eng__svg">
            <rect x="70" y="136" width="220" height="28" rx="6" fill="#12110F" />
            <rect x="86" y="104" width="188" height="28" rx="6" fill="#2A2823" />
            <rect x="102" y="72" width="156" height="28" rx="6" fill="#FFD43B" />
            <rect x="132" y="40" width="126" height="28" rx="6" fill="#E8542A" />
          </svg>
        </div>
        <div class="eng__body">
          <span class="br-meta eng__tag">3D WebGL · Touch &amp; Keyboard</span>
          <h2 class="eng__name br-display">Play Stack</h2>
          <p class="eng__line">Real-time physics overhangs, tactile sound cues, and local high-score tracking.</p>
          <span class="fx-btn fx-btn--sun eng__cta">
            <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">
              <polygon points="7,4 20,12 7,20" fill="currentColor" />
            </svg>
            <span>Launch Stack</span>
          </span>
        </div>
      </NuxtLink>
    </div>
  </div>
</template>

<style scoped>
.eng { background: var(--paper); color: var(--ink); min-height: calc(100dvh - var(--nav-h, 55px)); padding: clamp(28px, 5vw, 56px) var(--hub-gutter, 21px) 96px; }
.eng__wrap { max-width: 960px; margin: 0 auto; }
.eng__kicker { color: var(--accent-text); display: block; margin-bottom: 10px; }
.eng__title { font-size: clamp(44px, 7vw, 88px); margin: 0; line-height: 0.94; }
.eng__dek { margin: 14px 0 34px; max-width: 46ch; font: 400 18px/1.55 var(--font-ui); color: var(--muted); }
.eng__card {
  display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.15fr); gap: 28px; align-items: center;
  padding: clamp(20px, 3vw, 34px); border-radius: 18px;
  background: var(--br-ink); color: var(--br-paper);
  text-decoration: none; border: 1px solid var(--line-strong);
  transition: transform 0.2s var(--br-ease);
}
.eng__card:hover { transform: translateY(-3px); }
@media (max-width: 720px) { .eng__card { grid-template-columns: 1fr; } }
.eng__visual {
  aspect-ratio: 16 / 10; border-radius: 12px; background: var(--br-paper);
  display: grid; place-items: center; padding: 16px;
}
.eng__svg { width: 100%; height: auto; display: block; }
.eng__tag { color: var(--br-sun); display: block; margin-bottom: 8px; }
.eng__name { font-size: clamp(30px, 3.6vw, 44px); margin: 0 0 10px; color: var(--br-paper); }
.eng__line { margin: 0 0 22px; font: 400 15px/1.55 var(--font-ui); color: rgba(247, 241, 228, 0.78); }
.eng__cta { pointer-events: none; }
</style>
