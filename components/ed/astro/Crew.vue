<script setup lang="ts">
/** Your sky crew: tap a face, or press Next and they take turns. */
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
/** -1 is the hello, before anyone has been picked. */
const at = ref(-1)
const one = computed(() => crew.value[at.value])
const hello = computed(() => `Hello! We read your day, and ${props.score} of the five of us are cheering. Tap a face, or let us take turns.`)
</script>

<template>
  <section class="cr" aria-label="Your sky crew">
    <EdAstroStage :kind="one?.kind ?? 'moon'" :glum="one?.glum" :name="one?.name ?? 'Chandra'" :say="one?.say ?? hello">
      <p v-if="one" class="cr__note">{{ one.note }}</p>
      <button type="button" class="cr__next" @click="at = at >= crew.length - 1 ? -1 : at + 1">{{ at < 0 ? 'Take turns' : at >= crew.length - 1 ? 'Start over' : `Next: ${crew[at + 1]!.name}` }}</button>
    </EdAstroStage>
    <div class="cr__row">
      <button v-for="(c, i) in crew" :key="c.name" type="button" :aria-pressed="at === i" :aria-label="`${c.name}, ${c.label}${i < 5 ? (c.glum ? ', go easy' : ', in your favour') : ''}`" @click="at = i">
        <EdAstroBuddy :kind="c.kind" :glum="c.glum" />
        <span>{{ c.label }}</span>
      </button>
    </div>
  </section>
</template>

<style scoped>
.cr { display: flex; flex: 1; flex-direction: column; justify-content: center; gap: clamp(10px, 2.4dvh, 22px); width: 100%; }
.cr__note { margin: 0; font-size: 13px; color: #55534d; text-align: left; }
.cr__next { min-height: 44px; padding: 0 18px; border: 0; border-radius: 999px; background: #17181b; color: #fdfbf5; font: 500 14.5px/1 var(--font-ui); cursor: pointer; }
.cr__row { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 6px; }
.cr__row .bd { width: min(72px, 7.6dvh); }
.cr__row button { display: grid; justify-items: center; align-content: start; gap: 4px; min-width: 0; min-height: 44px; padding: 8px 2px 6px; border: 0; border-radius: 18px; background: none; color: #17181b; font: 500 11.5px/1.2 var(--font-ui); cursor: pointer; }
.cr__row button[aria-pressed="true"] { background: #ffcf33; }
@media (max-height: 660px) {
  .cr { gap: 8px; }
  .cr__row { grid-template-columns: repeat(6, minmax(0, 1fr)); gap: 2px; }
  .cr__row .bd { width: min(44px, 100%); }
  .cr__row button { padding: 6px 0; font-size: 10px; }
}
</style>
