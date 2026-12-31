<script setup lang="ts">
/** The back of the AstroClock card: your day at a glance. */
import { chart } from '~/utils/astro/engine'
import { load } from '~/utils/astro/saved'
import { reading } from '~/utils/astro/reading'

const saved = load()
const r = saved ? reading(chart(saved.birth), saved.here, new Date()) : null
/** The first sentence of the day, which is all a card can hold. */
const line = r ? r.areas[0]!.text.split(/(?<=\.) /)[0]! : ''
</script>

<template>
  <div v-if="r" class="wg">
    <p class="wg__top"><span>Today</span><span>{{ r.score }} of 5 in your favour</span></p>
    <div class="wg__row">
      <EdAstroBuddy class="wg__face" kind="moon" :glum="!r.a.chandra.good" />
      <p class="wg__head">{{ r.headline }}</p>
    </div>
    <p class="wg__line">{{ line }}</p>
    <div class="wg__foot">
      <span>{{ r.rahu }}</span>
      <NuxtLink to="/astroclock" @click.stop>Open my day</NuxtLink>
    </div>
  </div>
</template>

<style scoped>
.wg { display: flex; flex-direction: column; gap: 0.35em; width: 100%; height: 100%; font: 400 clamp(12.5px, calc(var(--w, 420px) * 0.029), 18px)/1.35 var(--font-ui); text-align: left; }
p { margin: 0; }
.wg__top { display: flex; justify-content: space-between; gap: 8px; font-size: 0.9em; color: #c9c4b8; }
.wg__row { display: flex; align-items: center; gap: 0.6em; }
.wg__face { flex: none; width: 2.9em; }
.wg__head { font: 400 clamp(23px, calc(var(--w, 420px) * 0.074), 46px)/1.02 var(--font-display); font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.03em; color: #ffcf33; }
.wg__line { display: -webkit-box; -webkit-line-clamp: 3; line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden; }
.wg__foot { display: flex; align-items: flex-end; justify-content: space-between; gap: 8px; margin-top: auto; }
.wg__foot span { font-size: 0.9em; color: #c9c4b8; }
.wg__foot a { flex: none; display: inline-flex; align-items: center; min-height: 44px; padding: 0 16px; border-radius: 999px; background: #fdfbf5; color: #17181b; font-weight: 500; text-decoration: none; }
.wg__foot a:focus-visible { outline: 2px solid #fdfbf5; outline-offset: 3px; }
</style>
