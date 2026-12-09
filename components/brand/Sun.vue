<script setup lang="ts">
/**
 * Luminous breathing sun centerpiece for the Entertrainer Home hero.
 * Layered with a radiant core, soft solar corona, slow atmospheric haze drift,
 * and subtle ray shimmer — sculpted for both daylight paper and night ink themes.
 */
</script>

<template>
  <div class="sun" aria-hidden="true">
    <div class="sun__haze sun__haze--outer" />
    <div class="sun__haze sun__haze--mid" />
    <div class="sun__corona" />
    <div class="sun__rays" />
    <div class="sun__ring" />
    <div class="sun__disc">
      <div class="sun__core" />
      <div class="sun__sheen" />
    </div>
  </div>
</template>

<style scoped>
.sun {
  position: relative;
  width: clamp(236px, 34vw, 376px);
  aspect-ratio: 1;
  display: grid;
  place-items: center;
  pointer-events: none;
  isolation: isolate;
}

.sun__haze {
  position: absolute;
  border-radius: 50%;
  pointer-events: none;
  will-change: transform, opacity;
}

.sun__haze--outer {
  inset: -44%;
  background: radial-gradient(
    circle at 50% 48%,
    rgba(255, 214, 70, 0.36) 0%,
    rgba(255, 178, 56, 0.16) 36%,
    rgba(255, 148, 58, 0.05) 62%,
    transparent 78%
  );
  filter: blur(34px);
  animation: sun-breathe-outer 13s ease-in-out infinite;
}

.sun__haze--mid {
  inset: -18%;
  background: radial-gradient(
    circle at 50% 50%,
    rgba(255, 224, 102, 0.56) 0%,
    rgba(255, 196, 54, 0.28) 44%,
    rgba(255, 162, 52, 0.08) 70%,
    transparent 86%
  );
  filter: blur(18px);
  animation: sun-breathe-mid 9.5s ease-in-out infinite;
}

.sun__corona {
  position: absolute;
  inset: -5%;
  border-radius: 50%;
  background: radial-gradient(
    circle,
    transparent 56%,
    rgba(255, 218, 88, 0.42) 69%,
    rgba(255, 184, 52, 0.18) 80%,
    transparent 96%
  );
  filter: blur(8px);
  animation: sun-corona 11s ease-in-out infinite;
}

.sun__rays {
  position: absolute;
  inset: -10%;
  border-radius: 50%;
  background: repeating-conic-gradient(
    from 0deg,
    rgba(255, 222, 108, 0.14) 0deg 8deg,
    transparent 8deg 24deg
  );
  -webkit-mask-image: radial-gradient(circle, transparent 48%, #000 62%, transparent 94%);
  mask-image: radial-gradient(circle, transparent 48%, #000 62%, transparent 94%);
  filter: blur(4px);
  animation: sun-spin 64s linear infinite;
}

.sun__ring {
  position: absolute;
  inset: 4.5%;
  border-radius: 50%;
  border: 1px solid rgba(255, 232, 148, 0.45);
  box-shadow: 0 0 26px rgba(255, 206, 68, 0.25);
  animation: sun-ring-pulse 10s ease-in-out infinite;
}

.sun__disc {
  position: relative;
  width: 72%;
  height: 72%;
  border-radius: 50%;
  overflow: hidden;
  background: radial-gradient(
    circle at 38% 34%,
    #FFF7D1 0%,
    #FFE373 28%,
    #FFD036 58%,
    #F5A924 88%,
    #E6861C 100%
  );
  box-shadow:
    inset 0 0 28px rgba(255, 250, 224, 0.8),
    inset -14px -18px 34px rgba(220, 118, 16, 0.28),
    0 0 46px rgba(255, 208, 54, 0.48),
    0 0 96px rgba(255, 176, 48, 0.24);
  animation: sun-disc-pulse 9.5s ease-in-out infinite;
}

.sun__core {
  position: absolute;
  inset: 14%;
  border-radius: 50%;
  background: radial-gradient(
    circle at 44% 40%,
    rgba(255, 253, 240, 0.92) 0%,
    rgba(255, 236, 158, 0.45) 52%,
    transparent 78%
  );
  filter: blur(6px);
}

.sun__sheen {
  position: absolute;
  inset: -20%;
  background: conic-gradient(
    from 210deg,
    transparent 0deg 260deg,
    rgba(255, 255, 240, 0.22) 305deg,
    transparent 355deg
  );
  animation: sun-spin 42s linear infinite reverse;
}

:global(html[data-theme="dark"]) .sun__haze--outer {
  opacity: 0.72;
}
:global(html[data-theme="dark"]) .sun__haze--mid {
  opacity: 0.68;
}
:global(html[data-theme="dark"]) .sun__disc {
  box-shadow:
    inset 0 0 26px rgba(255, 248, 210, 0.65),
    0 0 54px rgba(255, 200, 48, 0.42),
    0 0 110px rgba(255, 152, 36, 0.22);
}

@keyframes sun-breathe-outer {
  0%, 100% { transform: scale(0.96) translateY(2px); opacity: 0.82; }
  50% { transform: scale(1.07) translateY(-4px); opacity: 1; }
}
@keyframes sun-breathe-mid {
  0%, 100% { transform: scale(0.97); opacity: 0.86; }
  50% { transform: scale(1.05); opacity: 1; }
}
@keyframes sun-corona {
  0%, 100% { transform: scale(0.98); opacity: 0.78; }
  50% { transform: scale(1.04); opacity: 1; }
}
@keyframes sun-ring-pulse {
  0%, 100% { transform: scale(0.985); opacity: 0.48; }
  50% { transform: scale(1.025); opacity: 0.85; }
}
@keyframes sun-disc-pulse {
  0%, 100% { transform: scale(0.992); }
  50% { transform: scale(1.016); }
}
@keyframes sun-spin {
  to { transform: rotate(360deg); }
}

@media (prefers-reduced-motion: reduce) {
  .sun__haze,
  .sun__corona,
  .sun__rays,
  .sun__ring,
  .sun__disc,
  .sun__sheen {
    animation: none;
  }
}
</style>
