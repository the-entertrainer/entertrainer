<script setup lang="ts">
/** A character and its speech bubble. Its eyes follow your finger or pointer. */
import type { Graha } from '~/utils/astro/engine'
import type { BuddyKind } from '~/utils/astro/cast'

const props = defineProps<{ kind: BuddyKind; planet?: Graha; glum?: boolean; name: string; say: string }>()
const root = ref<HTMLElement>()
function look(e: PointerEvent) {
  const box = root.value?.querySelector('.st__who')?.getBoundingClientRect()
  if (!box) return
  const dx = e.clientX - box.x - box.width / 2, dy = e.clientY - box.y - box.height / 2
  const far = Math.max(Math.hypot(dx, dy), 60)
  root.value!.style.setProperty('--lx', `${((dx / far) * 3.4).toFixed(1)}px`)
  root.value!.style.setProperty('--ly', `${((dy / far) * 4).toFixed(1)}px`)
}
onMounted(() => { window.addEventListener('pointermove', look, { passive: true }); window.addEventListener('pointerdown', look, { passive: true }) })
onBeforeUnmount(() => { window.removeEventListener('pointermove', look); window.removeEventListener('pointerdown', look) })
</script>

<template>
  <div ref="root" class="st">
    <button type="button" class="st__who" tabindex="-1" aria-hidden="true" @click="root?.querySelector('.st__say')?.animate?.([{ rotate: '-1.5deg' }, { rotate: '1.5deg' }, { rotate: '0deg' }], 260)">
      <EdAstroBuddy :key="say" :kind="kind" :planet="planet" :glum="glum" talking />
    </button>
    <div class="st__say" aria-live="polite">
      <p :key="say"><b>{{ name }}.</b> {{ say }}</p>
      <slot />
    </div>
  </div>
</template>

<style scoped>
.st { display: grid; grid-template-columns: clamp(76px, 24%, 110px) minmax(0, 1fr); gap: 14px; align-items: end; width: 100%; text-align: left; }
.st__who { padding: 0; border: 0; background: none; cursor: pointer; }
.st__say { position: relative; display: grid; gap: 10px; justify-items: start; padding: 14px 16px; border: 2px solid #17181b; border-radius: 22px; background: #fdfbf5; color: #17181b; line-height: 1.45; }
.st__say::before { content: ''; position: absolute; left: -9px; bottom: 24px; width: 14px; height: 14px; border: solid #17181b; border-width: 0 0 2px 2px; background: #fdfbf5; rotate: 45deg; }
p { margin: 0; animation: pop 0.35s cubic-bezier(0.3, 1.5, 0.4, 1); }
@keyframes pop { from { opacity: 0; transform: translateY(6px); } }
@media (prefers-reduced-motion: reduce) { p { animation: none; } }
:global(html[data-reduce-motion="on"] .st p) { animation: none; }
</style>
