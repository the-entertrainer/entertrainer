<script setup lang="ts">
/** A character and its speech bubble. Poke it and it squishes. */
import type { Graha } from '~/utils/astro/engine'
import type { BuddyKind } from '~/utils/astro/cast'

defineProps<{ kind: BuddyKind; planet?: Graha; glum?: boolean; name: string; say: string }>()
</script>

<template>
  <div class="st">
    <span class="st__who">
      <EdAstroBuddy :key="say" :kind="kind" :planet="planet" :glum="glum" talking />
    </span>
    <div class="st__say" aria-live="polite">
      <p :key="say"><b>{{ name }}.</b> {{ say }}</p>
      <slot />
    </div>
  </div>
</template>

<style scoped>
.st { display: grid; grid-template-columns: clamp(76px, 24%, 110px) minmax(0, 1fr); gap: 14px; align-items: end; width: 100%; text-align: left; }
.st__who { display: block; cursor: pointer; touch-action: manipulation; }
.st__say { position: relative; display: grid; gap: 10px; justify-items: start; padding: 14px 16px; border: 2.5px solid #17181b; border-radius: 22px; background: #fdfbf5; color: #17181b; line-height: 1.45; }
.st__say::before { content: ''; position: absolute; left: -9px; bottom: 24px; width: 14px; height: 14px; border: solid #17181b; border-width: 0 0 2.5px 2.5px; background: #fdfbf5; rotate: 45deg; }
p { margin: 0; animation: pop 0.35s cubic-bezier(0.3, 1.5, 0.4, 1); }
@keyframes pop { from { opacity: 0; transform: translateY(6px); } }
@media (prefers-reduced-motion: reduce) { p { animation: none; } }
:global(html[data-reduce-motion="on"] .st p) { animation: none; }
@media (max-height: 660px) {
  .st { grid-template-columns: 62px minmax(0, 1fr); gap: 12px; font-size: 14px; }
  .st__say { gap: 6px; padding: 10px 12px; border-radius: 18px; line-height: 1.35; }
}
</style>
