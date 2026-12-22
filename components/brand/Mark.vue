<script setup lang="ts">
/**
 * The Entertrainer family mark: one sun, one glyph. The fallback (house)
 * glyph is the spiral-e snake — the site logo, same art as favicon.svg.
 * Every app and game wears the same disc so they read as one family;
 * only the ink glyph inside changes. Drawn on a 48 grid, 3px strokes.
 */
const props = withDefaults(defineProps<{ id: string; size?: number; tone?: 'sun' | 'ink' | 'paper' }>(), { size: 48, tone: 'sun' })
const fill = computed(() => props.tone === 'ink' ? 'var(--br-ink)' : props.tone === 'paper' ? 'var(--br-paper)' : 'var(--br-sun)')
const stroke = computed(() => props.tone === 'ink' ? 'var(--br-sun)' : 'var(--br-ink)')
</script>

<template>
  <svg class="br-mark" :width="size" :height="size" viewBox="0 0 48 48" aria-hidden="true" focusable="false">
    <circle cx="24" cy="24" r="23" :fill="fill" />
    <g :stroke="stroke" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round">
      <!-- Aim: a target with one arrow home -->
      <template v-if="id === 'aim'">
        <circle cx="24" cy="24" r="11" />
        <circle cx="24" cy="24" r="3.5" :fill="stroke" stroke="none" />
        <path d="M24 24 L35 13 M30 13 h5 v5" />
      </template>
      <!-- Plain: a tangle becoming a straight line -->
      <template v-else-if="id === 'plain'">
        <path d="M11 19 c4 -6 7 6 11 0 s5 -4 6 0" />
        <path d="M11 29 H37" />
        <path d="M33 25 l4 4 -4 4" />
      </template>
      <!-- Cue: a clock face split into session beats -->
      <template v-else-if="id === 'cue'">
        <circle cx="24" cy="24" r="12" />
        <path d="M24 16 V24 L30 28" />
        <path d="M24 9.5 v2 M38.5 24 h-2 M24 38.5 v-2 M9.5 24 h2" />
      </template>
      <!-- Ladder: Bloom's rungs -->
      <template v-else-if="id === 'ladder'">
        <path d="M17 11 V37 M31 11 V37" />
        <path d="M17 16 H31 M17 24 H31 M17 32 H31" />
      </template>
      <!-- Pairs: two cards, one turned -->
      <template v-else-if="id === 'pairs'">
        <rect x="11" y="15" width="13" height="18" rx="2.5" />
        <rect x="24" y="13" width="13" height="18" rx="2.5" transform="rotate(12 30 22)" :fill="stroke" />
      </template>
      <!-- Steps: a staircase -->
      <template v-else-if="id === 'steps'">
        <path d="M11 35 H19 V27 H27 V19 H35 V12" />
        <circle cx="35" cy="12" r="2" :fill="stroke" stroke="none" />
      </template>
      <!-- Afterimage: rings around the fixation dot -->
      <template v-else-if="id === 'afterimage'">
        <circle cx="24" cy="24" r="12" />
        <circle cx="24" cy="24" r="6.5" />
        <circle cx="24" cy="24" r="2.4" :fill="stroke" stroke="none" />
      </template>
      <!-- Mind Reader: an eye that already knows -->
      <template v-else-if="id === 'mind-reader'">
        <path d="M9 24 C14 15.5 19 12 24 12 C29 12 34 15.5 39 24 C34 32.5 29 36 24 36 C19 36 14 32.5 9 24 Z" />
        <circle cx="24" cy="24" r="5" />
        <circle cx="24" cy="24" r="1.8" :fill="stroke" stroke="none" />
      </template>
      <!-- The house mark: the spiral-e snake (same art as favicon.svg /
           EdWordmark), scaled into the disc. -->
      <template v-else>
        <g transform="translate(6.2 4.6) scale(0.16)" stroke="none">
          <path d="M 104.00 128.50 L 109.33 128.53 L 114.67 128.60 L 120.00 128.73 L 125.33 128.90 L 130.67 129.11 L 136.00 129.35 L 141.33 129.61 L 147.91 129.78 L 155.19 129.49 L 164.83 124.40 L 166.62 117.31 L 166.00 108.84 L 164.73 104.59 L 163.05 100.47 L 160.98 96.54 L 158.53 92.84 L 155.73 89.40 L 152.60 86.26 L 149.18 83.46 L 145.51 81.01 L 141.62 78.94 L 137.56 77.26 L 133.35 76.00 L 129.03 75.17 L 124.66 74.78 L 120.28 74.84 L 115.92 75.33 L 111.63 76.27 L 107.45 77.63 L 103.42 79.40 L 99.58 81.57 L 95.97 84.10 L 92.61 86.99 L 89.54 90.18 L 86.79 93.67 L 84.36 97.40 L 82.30 101.35 L 80.60 105.49 L 79.29 109.76 L 78.38 114.15 L 77.87 118.60 L 77.76 123.08 L 78.06 127.55 L 78.77 131.98 L 79.88 136.32 L 81.37 140.53 L 83.25 144.58 L 85.49 148.43 L 88.08 152.05 L 90.99 155.40 L 94.20 158.45 L 97.60 161.10 L 101.07 163.32 L 104.55 165.30 L 108.04 167.18 L 111.74 168.93 L 115.75 170.53 L 120.05 171.90 L 124.61 172.99 L 129.43 173.73 L 134.49 174.09 L 139.76 174.02 L 145.22 173.48 L 150.81 172.43 L 156.56 170.83 L 162.40 168.63 L 166.83 166.14 L 171.15 163.20 L 175.02 160.07 L 178.68 156.59 L 182.10 152.80 L 185.25 148.69 L 188.11 144.30 L 190.64 139.65 L 192.84 134.75 L 194.67 129.65 L 196.12 124.36 L 197.15 118.92 L 197.74 113.36 L 197.91 107.71 L 197.64 102.02 L 196.92 96.32 L 195.77 90.63 L 194.18 85.01 L 192.14 79.48 L 189.68 74.08 L 186.80 68.84 L 183.51 63.79 L 179.82 58.98 L 175.76 54.42 L 171.34 50.15 L 166.58 46.20 L 161.52 42.60 L 156.17 39.36 L 150.56 36.51 L 144.73 34.08 L 138.70 32.07 L 132.52 30.50 L 126.20 29.39 L 119.79 28.75 L 113.33 28.58 L 106.84 28.89 L 100.38 29.68 L 93.96 30.94 L 87.63 32.68 L 81.43 34.88 L 75.38 37.54 L 69.53 40.64 L 63.91 44.17 L 58.55 48.12 L 53.47 52.45 L 48.72 57.16 L 44.31 62.20 L 40.28 67.57 L 36.64 73.22 L 33.41 79.13 L 30.62 85.27 L 28.28 91.60 L 26.41 98.09 L 25.00 104.71 L 24.08 111.42 L 23.65 118.18 L 23.71 124.95 L 24.26 131.71 L 25.30 138.41 L 26.82 145.02 L 28.81 151.50 L 31.26 157.82 L 34.16 163.94 L 37.50 169.84 L 41.24 175.47 L 45.39 180.82 L 49.90 185.85 L 54.75 190.54 L 59.93 194.87 L 65.39 198.81 L 71.12 202.34 L 77.07 205.45 L 83.23 208.12 L 89.55 210.34 L 96.00 212.09 L 102.51 213.38 L 109.10 214.20 L 109.41 212.57 L 102.95 211.42 L 96.60 209.81 L 90.42 207.78 L 84.41 205.31 L 78.61 202.43 L 73.04 199.15 L 67.73 195.48 L 62.71 191.46 L 58.00 187.10 L 53.63 182.43 L 49.62 177.47 L 45.98 172.25 L 42.73 166.79 L 39.89 161.14 L 37.48 155.31 L 35.49 149.35 L 33.95 143.28 L 32.85 137.14 L 32.20 130.96 L 31.99 124.77 L 32.23 118.61 L 32.91 112.50 L 34.03 106.49 L 35.57 100.60 L 37.52 94.86 L 39.87 89.31 L 42.60 83.96 L 45.69 78.86 L 49.13 74.01 L 52.89 69.46 L 56.95 65.21 L 61.28 61.29 L 65.85 57.72 L 70.64 54.51 L 75.63 51.67 L 80.77 49.22 L 86.03 47.17 L 91.40 45.51 L 96.83 44.26 L 102.30 43.42 L 107.78 42.98 L 113.22 42.94 L 118.62 43.30 L 123.92 44.04 L 129.12 45.17 L 134.17 46.65 L 139.05 48.49 L 143.74 50.66 L 148.22 53.15 L 152.46 55.93 L 156.44 58.98 L 160.14 62.29 L 163.55 65.82 L 166.66 69.55 L 169.45 73.45 L 171.91 77.51 L 174.04 81.68 L 175.82 85.95 L 177.27 90.28 L 178.37 94.65 L 179.14 99.03 L 179.57 103.40 L 179.67 107.71 L 179.45 111.97 L 178.92 116.13 L 178.10 120.17 L 177.03 124.09 L 175.67 127.85 L 174.06 131.44 L 172.21 134.84 L 170.14 138.02 L 167.86 140.98 L 165.41 143.70 L 162.81 146.17 L 160.07 148.38 L 157.49 150.17 L 154.79 151.77 L 150.65 153.30 L 146.56 154.43 L 142.53 155.17 L 138.65 155.55 L 134.94 155.59 L 131.42 155.34 L 128.08 154.81 L 124.91 154.06 L 121.91 153.09 L 119.04 151.93 L 116.21 150.58 L 113.48 149.10 L 110.88 147.64 L 108.43 146.11 L 106.27 144.43 L 104.35 142.61 L 102.60 140.59 L 101.03 138.39 L 99.66 136.03 L 98.50 133.54 L 97.57 130.93 L 96.89 128.23 L 96.45 125.47 L 96.26 122.68 L 96.32 119.87 L 96.64 117.09 L 97.21 114.36 L 98.02 111.71 L 99.07 109.15 L 100.34 106.73 L 101.82 104.45 L 103.49 102.34 L 105.33 100.42 L 107.33 98.71 L 109.46 97.21 L 111.71 95.94 L 114.05 94.91 L 116.47 94.12 L 118.94 93.58 L 121.44 93.30 L 123.95 93.27 L 126.46 93.49 L 128.94 93.97 L 131.37 94.70 L 133.73 95.67 L 136.01 96.88 L 138.17 98.33 L 140.20 99.99 L 142.10 101.85 L 143.84 103.89 L 145.43 106.10 L 146.83 108.46 L 148.04 110.97 L 149.04 113.60 L 150.06 112.20 L 152.84 112.32 L 148.81 114.51 L 145.43 114.22 L 141.33 114.39 L 136.00 114.65 L 130.67 114.89 L 125.33 115.10 L 120.00 115.27 L 114.67 115.40 L 109.33 115.47 L 104.00 115.50 Z" :fill="stroke" />
          <g :fill="fill"><polygon points="5.20,0 0,2.50 -5.20,0 0,-2.50" transform="translate(165.7,56.2) rotate(-137.3)"/><polygon points="4.70,0 0,2.26 -4.70,0 0,-2.26" transform="translate(119.2,36.0) rotate(-175.4)"/><polygon points="4.20,0 0,2.02 -4.20,0 0,-2.02" transform="translate(72.6,46.2) rotate(151.1)"/><polygon points="3.70,0 0,1.78 -3.70,0 0,-1.78" transform="translate(38.0,81.5) rotate(117.7)"/><polygon points="3.20,0 0,1.54 -3.20,0 0,-1.54" transform="translate(27.9,124.9) rotate(88.7)"/><polygon points="2.70,0 0,1.30 -2.70,0 0,-1.30" transform="translate(43.6,173.9) rotate(55.7)"/></g>
          <g transform="translate(106.0,122.0) rotate(180)">
            <path d="M 12 0 L 17.5 0 M 17.5 0 L 21.5 -3.0 M 17.5 0 L 21.5 3.0" fill="none" stroke="#E8542A" stroke-width="13" stroke-linecap="round" stroke-linejoin="round" />
            <path d="M -5 -6.5 C 2 -11.2, 9.5 -9.0, 15.5 -2.2 C 17.4 -0.7, 17.4 0.7, 15.5 2.2 C 9.5 9.0, 2 11.2, -5 6.5 Z" :fill="stroke" />
            <circle cx="7.4" cy="-3.4" r="3.4" :fill="fill" />
          </g>
        </g>
      </template>
    </g>
  </svg>
</template>

<style scoped>
.br-mark { display: block; flex: none; }
</style>
