<script setup lang="ts">
/** Your sky crew hangs above one panel: tap somebody, or let them take turns. */
import { hangsAt } from './Mobile.vue'
import { BODY_FILL, CREW, type BuddyKind } from '~/utils/astro/cast'

const props = defineProps<{
  headline: string
  checks: ReadonlyArray<{ key: string; sa: string; good: boolean; line: string; when: string }>
  score: number
  /** What Rahu has to say about today's hours. */
  rahu: string
}>()

const crew = computed(() => [
  ...props.checks.map((c, i) => ({ kind: CREW[i]!.kind, name: CREW[i]!.name, label: c.key, glum: !c.good, job: CREW[i]!.job, line: c.line, note: `${c.good ? 'In your favour' : 'Go easy'}. ${c.when}.` })),
  { kind: 'coil' as BuddyKind, name: 'Rahu', label: 'Hold', glum: false, job: 'I am a shadow with a stretch of every day to myself. Tradition says not to start things on my watch.', line: props.rahu, note: 'Rahu Kalam' }
])
const charms = computed(() => crew.value.map((c, i) => ({ key: c.name, kind: c.kind, label: c.label, glum: c.glum, aria: `${c.name}, ${c.label}${i < 5 ? (c.glum ? ', go easy' : ', in your favour') : ''}` })))
/** -1 is the hello, before anyone has been picked. */
const at = ref(-1)
const one = computed(() => crew.value[at.value])
</script>

<template>
  <section class="cr" aria-label="Your sky crew">
    <EdAstroMobile class="cr__hang" :items="charms" :active="at" @pick="at = $event" />
    <EdAstroSay class="cr__say" :title="one?.name ?? headline" :fill="one ? BODY_FILL[one.kind] : '#FDFBF5'" :at="one ? hangsAt(at) : undefined">
      <template v-if="one">
        <p>{{ one.job }} <b>{{ one.line }}</b></p>
      </template>
      <p v-else>{{ score }} of our five checks are cheering for you today. Tap one of us, or let us take turns.</p>
      <div class="cr__foot">
        <span>{{ one?.note }}</span>
        <button type="button" @click="at = at >= crew.length - 1 ? -1 : at + 1">{{ at < 0 ? 'Take turns' : at >= crew.length - 1 ? 'Start over' : `Next: ${crew[at + 1]!.name}` }}</button>
      </div>
    </EdAstroSay>
  </section>
</template>

<style scoped>
.cr { display: flex; flex: 1; flex-direction: column; gap: 14px; width: 100%; }
.cr__hang { flex: 1 1 0; }
.cr__say { min-height: clamp(168px, 27dvh, 212px); }
.cr__say b { font-weight: 600; }
.cr__foot { display: flex; align-items: center; justify-content: space-between; gap: 12px; margin-top: auto; }
.cr__foot span { font-size: 13px; line-height: 1.3; }
.cr__foot button { flex: none; min-height: 44px; padding: 0 18px; border: 0; border-radius: 999px; background: #17181b; color: #fdfbf5; font: 500 14.5px/1 var(--font-ui); cursor: pointer; }
</style>
