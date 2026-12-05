<script setup lang="ts">
useSeoMeta({
  title: 'Engage — Stack 3D Arcade · Entertrainer',
  description: 'Play Stack — a 3D Three.js block-stacking timing arcade built for focus and precision.',
  ogTitle: 'Engage — Stack 3D Arcade · Entertrainer',
  ogDescription: 'Play Stack — a 3D Three.js block-stacking timing arcade built for focus and precision.',
  ogUrl: 'https://www.entertrainer.in/engage'
})
</script>

<template>
  <FoldPressSheet
    folio="A4 Engage"
    ear-left-label="Section · A4"
    ear-left-val="Engage"
    ear-left-sub="3D Arcade"
    ear-right-label="Engine"
    ear-right-val="Three.js WebGL"
    ear-right-sub="60fps · Touch & Space"
  >
    <div class="half--top">
      <section class="band eng-lead">
        <div class="eng-lead__copy">
          <p class="band__kicker"><i aria-hidden="true" /> Featured Game · Timing &amp; Focus</p>
          <h2 class="band__hed">Stack</h2>
          <p class="band__deck">
            One slab glides across the tower. Drop it dead-center to keep full width — every millimeter of overhang slices off and drops into the void.
          </p>
          <NuxtLink to="/engage/stack" class="fold-cta">
            <span>Launch Stack 3D</span>
            <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /></svg>
          </NuxtLink>
        </div>

        <NuxtLink to="/engage/stack" class="fold-fig eng-lead__card" data-tilt-3d>
          <div class="eng-lead__art" aria-hidden="true">
            <span class="sl sl--1" />
            <span class="sl sl--2" />
            <span class="sl sl--3" />
            <span class="sl sl--4" />
            <span class="sl sl--5" />
          </div>
          <div class="fold-fig__cap">
            <span>Fig. 01 · Stack 3D Tower</span>
            <span>Click or tap to play</span>
          </div>
        </NuxtLink>
      </section>
    </div>

    <div class="fold" aria-hidden="true" />

    <div class="half--low">
      <section class="band eng-rules" data-fold-sheet aria-label="How to play">
        <div class="eng-rule">
          <p class="band__kicker"><i aria-hidden="true" /> 01 · Controls</p>
          <p class="band__deck">Tap anywhere on mobile or press Space / Click on desktop to drop the moving slab.</p>
        </div>
        <div class="eng-rule band__col-rule">
          <p class="band__kicker"><i aria-hidden="true" /> 02 · Precision</p>
          <p class="band__deck">Align perfectly to chain combos and keep your tower wide as speed increases.</p>
        </div>
      </section>
    </div>
  </FoldPressSheet>
</template>

<style scoped>
.eng-lead__copy { grid-column: span 3; display: flex; flex-direction: column; justify-content: center; }
.eng-lead__card { grid-column: span 3; display: block; text-decoration: none; color: inherit; }
.eng-lead__art {
  height: 280px;
  background: #161618;
  display: grid;
  place-items: center;
  position: relative;
  overflow: hidden;
}
.sl {
  position: absolute;
  height: 24px;
  border-radius: 2px;
  border: 1px solid rgba(255, 255, 255, 0.22);
  transform: perspective(520px) rotateX(48deg) rotateZ(-32deg);
}
.sl--1 { width: 150px; background: #FFD43B; translate: 0 54px; }
.sl--2 { width: 136px; background: #FFFAF0; translate: -4px 27px; }
.sl--3 { width: 122px; background: #E8542A; translate: 5px 0; }
.sl--4 { width: 108px; background: #FFD43B; translate: -3px -27px; }
.sl--5 { width: 94px; background: #FFFAF0; translate: 4px -54px; }
.eng-rule { grid-column: span 3; }

@media (max-width: 1020px) {
  .eng-lead__copy, .eng-lead__card, .eng-rule { grid-column: span 4; }
}
@media (max-width: 680px) {
  .eng-lead__copy, .eng-lead__card, .eng-rule { grid-column: span 2; }
}
</style>
