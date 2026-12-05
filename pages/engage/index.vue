<script setup lang="ts">
useSeoMeta({
  title: 'Engage · Stack · Entertrainer',
  description: 'Play Stack — a crisp 3D WebGL arcade game about timing and rhythm.',
  ogTitle: 'Engage · Stack',
  ogDescription: 'Tap to drop. Only the overlap stays.'
})
</script>

<template>
  <div class="eng">
    <div class="eng__wrap">
      <header class="eng__head">
        <span class="br-meta eng__kicker">Engage · 3D Arcade</span>
        <h1 class="eng__title br-display">Stack</h1>
      </header>

      <NuxtLink to="/engage/stack" class="eng__card" data-fold-sheet data-tilt-3d>
        <div class="eng__visual" aria-hidden="true">
          <svg viewBox="0 0 360 170" class="eng__svg">
            <rect x="74" y="122" width="212" height="24" rx="5" fill="#12110F" />
            <rect x="90" y="94" width="180" height="24" rx="5" fill="#2A2823" />
            <rect x="106" y="66" width="148" height="24" rx="5" fill="#FFD43B" />
            <rect x="134" y="38" width="120" height="24" rx="5" fill="#E8542A" />
          </svg>
        </div>
        <div class="eng__body">
          <span class="br-meta eng__tag">WebGL · Touch &amp; Keyboard</span>
          <p class="eng__line">Tap to drop each sliding block. Only the overlap stays.</p>
          <span class="fx-btn fx-btn--sun eng__cta">
            <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">
              <polygon points="7,4 20,12 7,20" fill="currentColor" />
            </svg>
            <span>Play Stack</span>
          </span>
        </div>
      </NuxtLink>
    </div>
  </div>
</template>

<style scoped>
.eng { background: var(--paper); color: var(--ink); padding: 18px var(--hub-gutter, 16px) 84px; }
.eng__wrap { max-width: 820px; margin: 0 auto; display: grid; gap: 14px; }
.eng__kicker { color: var(--accent-text); display: block; margin-bottom: 4px; }
.eng__title { font-size: clamp(32px, 5vw, 56px); margin: 0; line-height: 0.96; }
.eng__card {
  display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.1fr); gap: 18px; align-items: center;
  padding: 18px; border-radius: 16px;
  background: var(--br-ink); color: var(--br-paper);
  text-decoration: none; border: 1px solid var(--line-strong);
  transition: transform 0.18s var(--br-ease);
}
.eng__card:hover { transform: translateY(-2px); }
@media (max-width: 680px) { .eng__card { grid-template-columns: 1fr; gap: 14px; } }
.eng__visual { aspect-ratio: 16 / 9; border-radius: 10px; background: var(--br-paper); display: grid; place-items: center; padding: 10px; }
.eng__svg { width: 100%; height: auto; display: block; }
.eng__tag { color: var(--br-sun); display: block; margin-bottom: 6px; }
.eng__line { margin: 0 0 14px; font: 400 14.5px/1.45 var(--font-ui); color: rgba(247, 241, 228, 0.82); }
.eng__cta { min-height: 40px; padding: 0 18px; font-size: 14px; pointer-events: none; }
</style>
