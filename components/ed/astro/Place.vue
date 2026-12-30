<script setup lang="ts">
/** Type a town, pick it. The list ships with the site, so nothing you type leaves your device. */
import type { Place } from '~/utils/astro/engine'

const props = defineProps<{ label: string }>()
const model = defineModel<Place | null>({ required: true })
const text = ref(model.value?.name ?? '')
const open = ref(false)
const failed = ref(false)
const id = useId()

type Data = { zones: string[]; regions: string[]; places: Array<[string, number, number, number, number]> }
const data = shallowRef<Data>()
async function fetchList() {
  if (data.value) return
  failed.value = false
  try { data.value = await $fetch<Data>('/astro/places.json') } catch { failed.value = true }
}
const fold = (s: string) => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase()
const hits = computed<Place[]>(() => {
  const q = fold(text.value.trim())
  const d = data.value
  if (!d || q.length < 2) return []
  const found: Place[] = []
  // The list is in order of size, so the best-known place of a name comes first.
  for (const [name, r, lat, lon, z] of d.places) {
    if (!fold(name).startsWith(q)) continue
    found.push({ name, region: d.regions[r]!, lat, lon, zone: d.zones[z]! })
    if (found.length === 6) break
  }
  return found
})
function type(e: Event) { text.value = (e.target as HTMLInputElement).value; model.value = null; open.value = true; void fetchList() }
function choose(p: Place) { model.value = p; text.value = p.name; open.value = false }
watch(model, (p) => { if (p) text.value = p.name })
</script>

<template>
  <div class="pl">
    <label :for="id">{{ props.label }}</label>
    <input :id="id" :value="text" type="text" autocomplete="off" placeholder="Start typing a town or city" @focus="fetchList" @input="type" @keydown.enter.prevent="hits[0] && choose(hits[0])">
    <p v-if="model" class="pl__got">{{ model.region }} ({{ model.zone.replace('_', ' ') }})</p>
    <ul v-else-if="open && hits.length">
      <li v-for="p in hits" :key="`${p.lat},${p.lon}`"><button type="button" @click="choose(p)"><b>{{ p.name }}</b> {{ p.region }}</button></li>
    </ul>
    <p v-else-if="failed" class="pl__got" role="alert">The list of places did not load. Check your connection and type again.</p>
    <p v-else-if="open && data && text.trim().length > 1" class="pl__got">No match. Try the nearest bigger town.</p>
  </div>
</template>

<style scoped>
.pl { display: grid; gap: 6px; }
.pl label { font-weight: 500; }
.pl input { width: 100%; min-height: 50px; padding: 0 14px; border: 2px solid #17181b; border-radius: 14px; background: #fdfbf5; color: #17181b; font: 400 16px/1.2 var(--font-ui); }
.pl ul { margin: 0; padding: 4px; list-style: none; border: 2px solid #17181b; border-radius: 14px; background: #fdfbf5; }
.pl li button { width: 100%; min-height: 44px; padding: 6px 10px; border: 0; border-radius: 10px; background: none; color: #55534d; text-align: left; font: 400 14px/1.3 var(--font-ui); cursor: pointer; }
.pl li button b { color: #17181b; font-size: 16px; font-weight: 500; }
.pl li button:hover, .pl li button:focus-visible { background: #c8b8ff; color: #17181b; }
.pl__got { margin: 0; font-size: 13.5px; color: #55534d; }
</style>
