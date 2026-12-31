<script setup lang="ts">
import type { Place } from '~/utils/astro/engine'
import type { Saved } from '~/utils/astro/saved'
import { playPress } from '~/utils/pressSound'

const props = defineProps<{ saved: Saved | null }>()
const emit = defineEmits<{ done: [Saved] }>()

const date = ref(props.saved?.birth.date ?? '')
const time = ref(props.saved?.birth.time ?? '')
const noTime = ref(!!props.saved && !props.saved.birth.time)
const born = ref<Place | null>(props.saved?.birth.place ?? null)
const moved = ref(!!props.saved && props.saved.here.name !== props.saved.birth.place.name)
const here = ref<Place | null>(props.saved?.here ?? null)
const today = new Date().toISOString().slice(0, 10)
const ready = computed(() => !!date.value && (noTime.value || !!time.value) && !!born.value && (!moved.value || !!here.value))
/** Chandra keeps you company while you fill this in. */
const say = computed(() => {
  if (!date.value) return 'Hi, I am your Moon guide. Tell me when you showed up, and I will fetch the sky of that day.'
  if (!noTime.value && !time.value) return 'Lovely date. What did the clock say? A birth certificate or a parent usually knows.'
  if (!born.value) return `${noTime.value ? 'No worries, I will use noon.' : 'Got the time.'} Now which town or city was it? The sky looks different from each one.`
  if (moved.value && !here.value) return 'And where are you these days? Sunrise depends on it.'
  return 'That is everything I need. Press the button and meet the others.'
})
function go() {
  if (!ready.value) return
  playPress('page')
  emit('done', { birth: { date: date.value, time: noTime.value ? null : time.value, place: born.value! }, here: moved.value ? here.value! : born.value!, wish: props.saved?.wish })
}
</script>

<template>
  <form class="su" @submit.prevent="go">
    <h2>When did you show up?</h2>
    <EdAstroStage kind="moon" name="Chandra" :say="say" />
    <p>Three things, and the sky of that minute is yours. It all stays on this device.</p>
    <label class="su__f">Date of birth<input v-model="date" type="date" min="1900-01-01" :max="today" required></label>
    <label class="su__f">Time on the clock there<input v-model="time" type="time" :disabled="noTime" :required="!noTime"></label>
    <label class="su__c"><input v-model="noTime" type="checkbox"> I don't know the time</label>
    <p v-if="noTime" class="su__n">Fine. You get your Moon sign and star, without a rising sign or houses.</p>
    <EdAstroPlace v-model="born" label="Where you were born" />
    <label class="su__c"><input v-model="moved" type="checkbox"> I live somewhere else now</label>
    <EdAstroPlace v-if="moved" v-model="here" label="Where you are now (for sunrise)" />
    <button type="submit" :disabled="!ready">Show me my day</button>
  </form>
</template>

<style scoped>
.su { display: grid; gap: 14px; }
h2 { margin: 0; font: 400 clamp(38px, 10vw, 58px)/0.95 var(--font-display); font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.035em; }
p { margin: 0; line-height: 1.5; }
.su__f { display: grid; gap: 6px; font-weight: 500; }
.su__f input { width: 100%; min-width: 0; min-height: 50px; padding: 0 14px; border: 2px solid #17181b; border-radius: 14px; background: #fdfbf5; color: #17181b; font: 400 16px/1.2 var(--font-ui); -webkit-appearance: none; appearance: none; }
.su__f input:disabled { opacity: 0.4; }
.su__c { display: flex; align-items: center; gap: 10px; min-height: 44px; }
.su__c input { width: 20px; height: 20px; accent-color: #17181b; }
.su__n { font-size: 14px; color: #55534d; }
button { min-height: 58px; margin-top: 8px; border: 0; border-radius: 999px; background: #17181b; color: #fdfbf5; font: 500 18px/1 var(--font-ui); cursor: pointer; }
button:disabled { opacity: 0.35; cursor: default; }
</style>
