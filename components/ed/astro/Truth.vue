<script setup lang="ts">
/** What the Vedas say, what came later, and what testing found, one card at a time. */
const track = ref<HTMLElement>()
const at = ref(0)
const seen = () => { const t = track.value!; at.value = Math.round(t.scrollLeft / t.clientWidth) }
const show = (i: number) => track.value!.scrollTo({ left: i * track.value!.clientWidth, behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' })
</script>

<template>
  <div class="tr">
    <h2>The honest bit.</h2>
    <div ref="track" class="tr__track" data-noswipe tabindex="0" aria-label="Five cards, swipe sideways" @scroll.passive="seen">

    <section class="a">
      <EdAstroBuddy class="tr__who" kind="dawn" />
      <h3>The Vedas do not read your horoscope</h3>
      <p>The oldest astrology text we have, the Vedanga Jyotisha, is about keeping time: it follows the Sun and the Moon so that rituals happen on the right day.</p>
      <p>Birth charts, twelve signs and houses show up in Sanskrit texts written centuries later. Some of it arrived from Greek astrology, and scholars still argue about how much.</p>
    </section>

    <section class="b">
      <EdAstroBuddy class="tr__who" kind="moon" />
      <h3>What they do say about destiny</h3>
      <p class="tr__sa" lang="sa">yathākāmo bhavati tatkratur bhavati, yatkratur bhavati tat karma kurute, yat karma kurute tad abhisampadyate</p>
      <p class="tr__q">As is your desire, so is your will. As is your will, so is your deed. As is your deed, so you become.</p>
      <p>Brihadaranyaka Upanishad 4.4.5, in plain words.</p>
    </section>

    <section class="c">
      <EdAstroBuddy class="tr__who" kind="star" />
      <h3>And about what you look for</h3>
      <p class="tr__sa" lang="sa">bhadraṃ karṇebhiḥ śṛṇuyāma devā, bhadraṃ paśyemākṣabhir yajatrāḥ</p>
      <p class="tr__q">May we hear what is good with our ears, and see what is good with our eyes.</p>
      <p>Rigveda 1.89.8, in plain words.</p>
    </section>

    <section class="d">
      <EdAstroBuddy class="tr__who" kind="half" glum />
      <h3>What testing found</h3>
      <p>The positions here are real astronomy and can be checked. The meanings cannot be checked that way. When astrologers have been tested blind, in a study in Nature in 1985 and in an Indian study led by the astrophysicist Jayant Narlikar in 2008, they did no better than chance.</p>
    </section>

    <section class="e">
      <EdAstroBuddy class="tr__who" kind="coil" />
      <p class="tr__end">Your destiny leans toward what you choose to see, and keep acting on. If you wish to see good, even the astrology won't argue.</p>
      <p>That last line is our take, not scripture. Use this for a moment's reflection, never for health, money or legal decisions.</p>
    </section>
    </div>
    <div class="tr__dots">
      <button v-for="i in 5" :key="i" type="button" :aria-label="`Card ${i} of 5`" :aria-pressed="at === i - 1" @click="show(i - 1)" />
    </div>
  </div>
</template>

<style scoped>
.tr { display: flex; flex-direction: column; gap: 10px; min-height: 100%; }
.tr__track { display: grid; grid-auto-flow: column; grid-auto-columns: 100%; flex: 1 1 0; min-height: 260px; overflow-x: auto; scroll-snap-type: x mandatory; scrollbar-width: none; }
.tr__track::-webkit-scrollbar { display: none; }
.tr__dots { display: flex; justify-content: center; }
.tr__dots button { width: 36px; height: 36px; border: 0; background: radial-gradient(circle, #b9b4a6 0 5px, transparent 6px); cursor: pointer; }
.tr__dots button[aria-pressed="true"] { background: radial-gradient(circle, #17181b 0 7px, transparent 8px); }
h2 { margin: 0; font: 400 clamp(40px, 11vw, 62px)/0.95 var(--font-display); font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.035em; }
h3 { margin: 0; font: 400 clamp(24px, 3.8dvh, 31px)/1.04 var(--font-display); letter-spacing: -0.03em; text-wrap: balance; }
.tr__who { flex: 0 1 auto; width: clamp(48px, 14dvh, 118px); margin: 0 0 auto; }
p { margin: 0; line-height: 1.5; text-wrap: pretty; }
section { display: flex; flex-direction: column; gap: 12px; min-height: 0; margin: 0 3px; padding: 22px; overflow-y: auto; border: 2.5px solid #17181b; border-radius: 26px; scroll-snap-align: start; scroll-snap-stop: always; }
.a { background: #fdfbf5; } .b { background: #ffcf33; } .c { background: #c8b8ff; } .d { background: #fdfbf5; }
.e { background: #17181b; color: #f4eedf; }
.tr__track section > * { flex-shrink: 0; }
.tr__sa { font-size: 13.5px; font-style: italic; }
.tr__q, .tr__end { font: 400 clamp(25px, 6.6vw, 34px)/1.12 var(--font-display); letter-spacing: -0.02em; text-wrap: balance; }
@media (max-height: 660px) { h2 { font-size: 32px; } section { gap: 8px; padding: 16px; font-size: 14.5px; } .tr__q, .tr__end { font-size: 22px; } }
</style>
