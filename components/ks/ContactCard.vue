<script setup lang="ts">
const card = ref<HTMLElement | null>(null)
const tilt = reactive({ x: 0, y: 0 })

function onMove(e: PointerEvent) {
  if (!card.value) return
  const r = card.value.getBoundingClientRect()
  tilt.y = ((e.clientX - r.left) / Math.max(1, r.width) - 0.5) * 9
  tilt.x = -((e.clientY - r.top) / Math.max(1, r.height) - 0.5) * 7
}
function onLeave() {
  tilt.x = 0
  tilt.y = 0
}
</script>

<template>
  <section class="kcc" aria-label="Contact Entertrainer">
    <div
      ref="card"
      class="kcc__stage"
      @pointermove="onMove"
      @pointerleave="onLeave"
    >
      <!-- Minimal sculpted pin stem above card -->
      <div class="kcc__stem" aria-hidden="true" />

      <a
        href="mailto:mail@entertrainer.in"
        class="kcc__card"
        :style="{ transform: `perspective(900px) rotateX(${tilt.x}deg) rotateY(${tilt.y}deg)` }"
      >
        <h2 class="kcc__headline">Let’s work together!</h2>

        <div class="kcc__box">
          <span class="kcc__label">CONTACT</span>
          <span class="kcc__name">entertrainer</span>
        </div>

        <div class="kcc__foot">
          <span>mail@entertrainer.in</span>
          <span>/in/entertrainer</span>
        </div>
      </a>
    </div>
  </section>
</template>

<style scoped>
.kcc {
  position: relative;
  width: 100%;
  box-sizing: border-box;
  overflow-x: clip;
  min-height: clamp(460px, 72svh, 660px);
  background: #000000;
  color: #ffffff;
  display: grid;
  place-items: center;
  padding: clamp(56px, 8vw, 96px) clamp(16px, 4vw, 48px);
}

.kcc__stage {
  position: relative;
  display: grid;
  justify-items: center;
  width: 100%;
  max-width: 560px;
  min-width: 0;
  box-sizing: border-box;
}

.kcc__stem {
  width: 1px;
  height: 74px;
  background: linear-gradient(180deg, transparent, rgba(255, 255, 255, 0.55));
  margin-bottom: -1px;
}

.kcc__card {
  display: grid;
  justify-items: center;
  align-content: space-between;
  gap: 24px;
  width: 100%;
  max-width: 100%;
  min-width: 0;
  box-sizing: border-box;
  aspect-ratio: 1.72 / 1;
  background: #e6e5e1;
  color: #222222;
  padding: clamp(22px, 4vw, 44px) clamp(18px, 4vw, 38px) clamp(16px, 3vw, 26px);
  text-decoration: none;
  box-shadow: 0 34px 90px rgba(0, 0, 0, 0.9), 0 0 0 1px rgba(255, 255, 255, 0.12);
  transition: transform 0.25s cubic-bezier(.19, 1, .22, 1), box-shadow 0.25s ease;
  will-change: transform;
}
.kcc__card:hover {
  box-shadow: 0 44px 110px rgba(255, 212, 59, 0.16), 0 0 0 1px #ffd43b;
}

.kcc__headline {
  margin: 0;
  font-family: var(--font-ks-serif);
  font-weight: 400;
  font-size: clamp(22px, 4vw, 40px);
  line-height: 1.1;
  letter-spacing: -0.015em;
  color: #2c2c2a;
  text-align: center;
}

.kcc__box {
  border: 1px solid #3c3c39;
  padding: 12px clamp(20px, 5vw, 34px) 14px;
  display: grid;
  gap: 4px;
  text-align: center;
  max-width: 100%;
  box-sizing: border-box;
}

@media (max-width: 520px) {
  .kcc__card {
    aspect-ratio: auto;
    min-height: 224px;
    gap: 18px;
  }
  .kcc__foot {
    justify-content: center;
    text-align: center;
  }
}
.kcc__label {
  font-family: var(--font-ks-meta);
  font-size: 9px;
  letter-spacing: 0.22em;
  color: #444;
}
.kcc__name {
  font-family: var(--font-ks-serif);
  font-size: clamp(19px, 2.5vw, 24px);
  line-height: 1.1;
}

.kcc__foot {
  width: 100%;
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 6px 16px;
  font-family: var(--font-ks-serif);
  font-size: clamp(11px, 1.4vw, 13px);
  color: #3a3a37;
}
</style>
