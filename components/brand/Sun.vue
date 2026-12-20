<script setup lang="ts">
/**
 * Realistic sun for the home hero: granulated photosphere (SVG turbulence),
 * limb darkening, irregular corona streamers and prominences.
 * Pure SVG/CSS, no images, respects reduced motion.
 */
</script>

<template>
  <div class="sun" aria-hidden="true">
    <svg class="sun__svg" viewBox="0 0 600 600">
      <defs>
        <radialGradient id="sun-disc" cx="46%" cy="44%" r="58%">
          <stop offset="0%" stop-color="#FFF3C4" />
          <stop offset="34%" stop-color="#FFD94D" />
          <stop offset="62%" stop-color="#FFAA1E" />
          <stop offset="86%" stop-color="#F0760A" />
          <stop offset="100%" stop-color="#D95404" />
        </radialGradient>
        <radialGradient id="sun-limb" cx="50%" cy="50%" r="50%">
          <stop offset="72%" stop-color="#7A2E00" stop-opacity="0" />
          <stop offset="94%" stop-color="#7A2E00" stop-opacity="0.34" />
          <stop offset="100%" stop-color="#5C1E00" stop-opacity="0.55" />
        </radialGradient>
        <radialGradient id="sun-corona" cx="50%" cy="50%" r="50%">
          <stop offset="58%" stop-color="#FFC233" stop-opacity="0.55" />
          <stop offset="74%" stop-color="#FF9A1F" stop-opacity="0.22" />
          <stop offset="100%" stop-color="#FF8A00" stop-opacity="0" />
        </radialGradient>
        <filter id="sun-granule" x="-5%" y="-5%" width="110%" height="110%">
          <feTurbulence type="fractalNoise" baseFrequency="0.055 0.07" numOctaves="4" seed="7" result="n" />
          <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.55  0 0 0 0 0.22  0 0 0 0 0.02  0.9 0.9 0.9 0 -0.85" />
          <feComposite operator="in" in2="SourceGraphic" />
        </filter>
        <filter id="sun-granule2" x="-5%" y="-5%" width="110%" height="110%">
          <feTurbulence type="fractalNoise" baseFrequency="0.11 0.13" numOctaves="3" seed="19" result="n" />
          <feColorMatrix in="n" type="matrix" values="0 0 0 0 1  0 0 0 0 0.86  0 0 0 0 0.45  0.8 0.8 0.8 0 -0.95" />
          <feComposite operator="in" in2="SourceGraphic" />
        </filter>
        <filter id="sun-soft"><feGaussianBlur stdDeviation="7" /></filter>
        <filter id="sun-soft2"><feGaussianBlur stdDeviation="16" /></filter>
        <clipPath id="sun-clip"><circle cx="300" cy="300" r="196" /></clipPath>
      </defs>

      <circle class="sun__glow" cx="300" cy="300" r="298" fill="url(#sun-corona)" />
      <g class="sun__streamers" filter="url(#sun-soft2)" fill="#FFB52E" opacity="0.5">
        <path d="M300 96 L322 300 L278 300 Z" />
        <path d="M492 168 L330 322 L292 282 Z" />
        <path d="M508 408 L318 330 L306 288 Z" />
        <path d="M300 508 L282 300 L326 300 Z" />
        <path d="M104 430 L286 326 L312 292 Z" />
        <path d="M96 176 L284 284 L318 318 Z" />
      </g>
      <g class="sun__prom" fill="none" stroke="#FF7A08" stroke-linecap="round">
        <path d="M150 178 Q104 128 138 84" stroke-width="7" opacity="0.75" />
        <path d="M468 196 Q522 160 508 104" stroke-width="6" opacity="0.65" />
        <path d="M452 438 Q512 472 492 528" stroke-width="7" opacity="0.7" />
        <path d="M142 442 Q92 478 118 532" stroke-width="5" opacity="0.55" />
      </g>

      <circle cx="300" cy="300" r="196" fill="url(#sun-disc)" />
      <g clip-path="url(#sun-clip)">
        <circle class="sun__gran sun__gran--a" cx="300" cy="300" r="196" fill="#F0760A" filter="url(#sun-granule)" opacity="0.5" />
        <circle class="sun__gran sun__gran--b" cx="300" cy="300" r="196" fill="#FFE9A3" filter="url(#sun-granule2)" opacity="0.55" />
        <ellipse cx="238" cy="238" rx="118" ry="86" fill="#FFF8DC" opacity="0.5" filter="url(#sun-soft2)" />
        <circle cx="300" cy="300" r="196" fill="url(#sun-limb)" />
      </g>
      <circle cx="300" cy="300" r="196" fill="none" stroke="#FFC94D" stroke-width="2.5" opacity="0.8" />
    </svg>
  </div>
</template>

<style scoped>
.sun {
  position: relative;
  width: clamp(300px, 44vw, 480px);
  aspect-ratio: 1;
  display: grid;
  place-items: center;
  pointer-events: none;
}
.sun__svg { width: 100%; height: 100%; display: block; overflow: visible; }
.sun__glow { animation: sun-breathe 9s ease-in-out infinite; transform-origin: 300px 300px; }
.sun__streamers { animation: sun-spin 140s linear infinite; transform-origin: 300px 300px; }
.sun__prom { animation: sun-prom 7s ease-in-out infinite alternate; }
.sun__gran--a { animation: sun-gran 11s ease-in-out infinite alternate; }
.sun__gran--b { animation: sun-gran 8s ease-in-out infinite alternate-reverse; }
@keyframes sun-breathe { 0%,100% { opacity: .82; transform: scale(1); } 50% { opacity: 1; transform: scale(1.035); } }
@keyframes sun-spin { to { transform: rotate(360deg); } }
@keyframes sun-prom { from { opacity: .55; } to { opacity: 1; } }
@keyframes sun-gran { from { opacity: .34; } to { opacity: .62; } }
@media (prefers-reduced-motion: reduce) {
  .sun__glow, .sun__streamers, .sun__prom, .sun__gran { animation: none; }
}
</style>
