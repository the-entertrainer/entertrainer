<script setup lang="ts">
/** Your sky crew hangs under one speech bubble: tap one, or press Next and they take turns. */
import { CREW, type BuddyKind } from '~/utils/astro/cast'

const props = defineProps<{
  checks: ReadonlyArray<{ key: string; sa: string; good: boolean; line: string; when: string }>
  score: number
  /** What Rahu has to say about today's hours. */
  rahu: string
}>()

const crew = computed(() => [
  ...props.checks.map((c, i) => ({ kind: CREW[i]!.kind, name: CREW[i]!.name, label: c.key, glum: !c.good, say: `${CREW[i]!.job} ${c.line}`, note: `${c.when}. ${c.sa}.` })),
  { kind: 'coil' as BuddyKind, name: 'Rahu', label: 'Hold', glum: false, say: `I am a shadow with a stretch of every day to myself. Tradition says not to start things on my watch. ${props.rahu}`, note: 'Rahu Kalam.' }
])
const charms = computed(() => crew.value.map((c, i) => ({ key: c.name, kind: c.kind, label: c.label, glum: c.glum, aria: `${c.name}, ${c.label}${i < 5 ? (c.glum ? ', go easy' : ', in your favour') : ''}` })))
/** -1 is the hello, before anyone has been picked. */
const at = ref(-1)
const one = computed(() => crew.value[at.value])
const hello = computed(() => `Hello! We read your day, and ${props.score} of our five checks are cheering. Tap one of us, or let us take turns.`)
</script>

<template>
  <section class="cr" aria-label="Your sky crew">
    <div class="cr__say" :class="{ 'is-told': one }" :style="{ '--at': (at + 0.5) / 6 }" aria-live="polite">
      <p :key="at"><b>{{ one?.name ?? 'All of us' }}.</b> {{ one?.say ?? hello }}</p>
      <p v-if="one" class="cr__note">{{ one.note }}</p>
      <button type="button" class="cr__next" @click="at = at >= crew.length - 1 ? -1 : at + 1">{{ at < 0 ? 'Take turns' : at >= crew.length - 1 ? 'Start over' : `Next: ${crew[at + 1]!.name}` }}</button>
    </div>
    <EdAstroMobile class="cr__hang" :items="charms" :active="at" @pick="at = $event" />
  </section>
</template>

<style scoped>
.cr { display: flex; flex: 1; flex-direction: column; gap: 18px; width: 100%; }
.cr__say { position: relative; display: grid; flex: none; gap: 8px; justify-items: center; align-content: center; min-height: clamp(150px, 24dvh, 190px); padding: 12px 16px; border: 2px solid #17181b; border-radius: 22px; background: #fdfbf5; line-height: 1.4; }
/* The tail slides along to whoever is talking. */
.cr__say.is-told::after { content: ''; position: absolute; left: calc(18px + (100% - 36px) * var(--at) - 8px); bottom: -9px; width: 14px; height: 14px; border: solid #17181b; border-width: 0 2px 2px 0; background: #fdfbf5; rotate: 45deg; transition: left 450ms cubic-bezier(0.3, 1.5, 0.4, 1); }
.cr__say p { margin: 0; animation: pop 0.35s cubic-bezier(0.3, 1.5, 0.4, 1); }
.cr__say .cr__note { font-size: 12.5px; color: #55534d; }
.cr__next { min-height: 44px; padding: 0 18px; border: 0; border-radius: 999px; background: #17181b; color: #fdfbf5; font: 500 14.5px/1 var(--font-ui); cursor: pointer; }
.cr__hang { flex: 1 1 0; }
@keyframes pop { from { opacity: 0; transform: translateY(6px); } }
@media (max-height: 660px) { .cr { gap: 12px; } .cr__say { min-height: 140px; padding: 8px 12px; gap: 6px; font-size: 13.5px; line-height: 1.3; } }
@media (prefers-reduced-motion: reduce) { .cr__say p { animation: none; } .cr__say::after { transition: none; } }
</style>
