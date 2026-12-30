<script setup lang="ts">
/** What the Vedas say, what came later, and what testing found. */
</script>

<template>
  <div class="tr">
    <h2>The honest bit.</h2>

    <section class="a">
      <h3>The Vedas do not read your horoscope</h3>
      <p>The oldest astrology text we have, the Vedanga Jyotisha, is about keeping time: it follows the Sun and the Moon so that rituals happen on the right day.</p>
      <p>Birth charts, twelve signs and houses show up in Sanskrit texts written centuries later. Some of it arrived from Greek astrology, and scholars still argue about how much.</p>
    </section>

    <section class="b">
      <h3>What they do say about destiny</h3>
      <p class="tr__sa" lang="sa">yathākāmo bhavati tatkratur bhavati, yatkratur bhavati tat karma kurute, yat karma kurute tad abhisampadyate</p>
      <p class="tr__q">As is your desire, so is your will. As is your will, so is your deed. As is your deed, so you become.</p>
      <p>Brihadaranyaka Upanishad 4.4.5, in plain words.</p>
    </section>

    <section class="c">
      <h3>And about what you look for</h3>
      <p class="tr__sa" lang="sa">bhadraṃ karṇebhiḥ śṛṇuyāma devā, bhadraṃ paśyemākṣabhir yajatrāḥ</p>
      <p class="tr__q">May we hear what is good with our ears, and see what is good with our eyes.</p>
      <p>Rigveda 1.89.8, in plain words.</p>
    </section>

    <section class="d">
      <h3>What testing found</h3>
      <p>The positions here are real astronomy and can be checked. The meanings cannot be checked that way. When astrologers have been tested blind, in a study in Nature in 1985 and in an Indian study led by the astrophysicist Jayant Narlikar in 2008, they did no better than chance.</p>
    </section>

    <section class="e">
      <p class="tr__end">Your destiny leans toward what you choose to see, and keep acting on. If you wish to see good, even the astrology won't argue.</p>
      <p>That last line is our take, not scripture. Use this for a moment's reflection, never for health, money or legal decisions.</p>
    </section>
  </div>
</template>

<style scoped>
.tr { display: grid; gap: 14px; }
h2 { margin: 0; font: 400 clamp(40px, 11vw, 62px)/0.95 var(--font-display); font-variation-settings: "opsz" 144, "SOFT" 40, "WONK" 0; letter-spacing: -0.035em; }
h3 { margin: 0; font: 500 17px/1.3 var(--font-ui); }
p { margin: 0; line-height: 1.55; text-wrap: pretty; }
section { display: grid; gap: 10px; padding: 22px; border-radius: 24px; }
.a { background: #fdfbf5; } .b { background: #ffcf33; } .c { background: #c8b8ff; } .d { background: #fdfbf5; }
.e { background: #17181b; color: #f4eedf; }
.tr__sa { font-size: 13.5px; font-style: italic; }
.tr__q, .tr__end { font: 400 clamp(25px, 6.6vw, 34px)/1.12 var(--font-display); letter-spacing: -0.02em; text-wrap: balance; }
</style>
