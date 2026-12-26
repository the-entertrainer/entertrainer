<script setup lang="ts">
const route = useRoute()
const { isNight, toggleNight } = useStudioMood()
const { hover, pop, soundOn, toggleSound } = usePlayfulSfx()

const isHome = computed(() => route.path === '/')

function isActive(path: string) {
  if (path === '/') return route.path === '/'
  return route.path.startsWith(path)
}

const STATIONS = [
  { id: 'room', label: 'Room', sub: '2.5D Atelier', to: '/', kind: 'snake' },
  { id: 'work', label: 'Work', sub: 'Directory', to: '/work', kind: 'monitor' },
  { id: 'rise', label: 'Rise App', sub: 'Block Studio', to: '/empower#rise-studio', kind: 'cards' },
  { id: 'films', label: 'Mind Glitch', sub: '5 Films', to: '/elevate', kind: 'projector' },
  { id: 'labs', label: 'Cog Labs', sub: '4 Games', to: '/engage', kind: 'disc' },
  { id: 'about', label: 'About', sub: 'Naveen Jose', to: '/about', kind: 'frame' }
] as const

const hoveredStation = ref<string | null>(null)
</script>

<template>
  <!-- Top-left floating Snake Totem (only on inner pages to return into 3D Studio Room) -->
  <NuxtLink
    v-if="!isHome"
    to="/"
    class="sd-portal"
    :class="{ 'is-night': isNight }"
    aria-label="Step back into 2.5D Studio Room"
    @mouseenter="hover()"
    @click="pop()"
  >
    <span class="sd-portal__orb">
      <img src="/art/hero-mascot.png" alt="Entertrainer Studio Room" width="88" height="84" />
    </span>
    <span class="sd-portal__txt">
      <small>Back to</small>
      <strong>2.5D Room</strong>
    </span>
  </NuxtLink>

  <!-- Persistent 2.5D Visual Object Navigation Shelf -->
  <nav class="sd-wrap" :class="{ 'is-night': isNight }" aria-label="Visual 3D object navigation">
    <div class="sd-shelf">
      <NuxtLink
        v-for="item in STATIONS"
        :key="item.id"
        :to="item.to"
        class="sd-obj"
        :class="{ 'is-active': isActive(item.to.split('#')[0]!) }"
        :aria-label="`${item.label}: ${item.sub}`"
        @mouseenter="hoveredStation = item.id; hover()"
        @mouseleave="hoveredStation = null"
        @click="pop()"
      >
        <span class="sd-tag" :class="{ 'is-show': hoveredStation === item.id }">
          <strong>{{ item.label }}</strong>
          <small>{{ item.sub }}</small>
        </span>

        <span class="sd-totem">
          <!-- Coiled Snake Totem -->
          <img v-if="item.kind === 'snake'" src="/art/hero-mascot.png" alt="" width="44" height="42" class="sd-img" />

          <!-- Miniature 3D WORK Monitor -->
          <svg v-else-if="item.kind === 'monitor'" viewBox="0 0 44 40" class="sd-svg" aria-hidden="true">
            <rect x="4" y="4" width="36" height="25" rx="4" fill="#2A2730" stroke="#18141E" stroke-width="2.5" />
            <rect x="8" y="8" width="28" height="17" rx="1.5" fill="#16141C" />
            <path d="M12 19h8M12 14h16" stroke="#8FCAF0" stroke-width="2.4" stroke-linecap="round" />
            <rect x="18" y="29" width="8" height="5" fill="#D5D2DB" stroke="#18141E" stroke-width="2" />
            <rect x="12" y="34" width="20" height="3.5" rx="1.5" fill="#FFFDFC" stroke="#18141E" stroke-width="2" />
          </svg>

          <!-- Miniature Fanned Rise Cards -->
          <svg v-else-if="item.kind === 'cards'" viewBox="0 0 44 40" class="sd-svg" aria-hidden="true">
            <rect x="6" y="10" width="20" height="24" rx="3" transform="rotate(-12 16 22)" fill="#8FCAF0" stroke="#18141E" stroke-width="2.2" />
            <rect x="18" y="9" width="20" height="24" rx="3" transform="rotate(10 28 21)" fill="#34D1BF" stroke="#18141E" stroke-width="2.2" />
            <rect x="12" y="7" width="20" height="25" rx="3" fill="#F67499" stroke="#18141E" stroke-width="2.4" />
            <line x1="16" y1="14" x2="28" y2="14" stroke="#FFFDFC" stroke-width="2.4" stroke-linecap="round" />
            <line x1="16" y1="19" x2="24" y2="19" stroke="#FFFDFC" stroke-width="2" stroke-linecap="round" />
          </svg>

          <!-- Miniature 16mm Projector -->
          <svg v-else-if="item.kind === 'projector'" viewBox="0 0 44 40" class="sd-svg" aria-hidden="true">
            <circle cx="15" cy="12" r="7.5" fill="#FFD43B" stroke="#18141E" stroke-width="2.2" />
            <circle cx="29" cy="13" r="6" fill="#8FCAF0" stroke="#18141E" stroke-width="2.2" />
            <rect x="11" y="18" width="21" height="14" rx="3" fill="#46434E" stroke="#18141E" stroke-width="2.3" />
            <polygon points="32,21 40,18 40,32 32,29" fill="#F67499" stroke="#18141E" stroke-width="2" />
            <polygon points="40,20 44,16 44,34 40,30" fill="#FFE6A8" opacity="0.7" />
          </svg>

          <!-- Miniature Spinning Optical Disc -->
          <svg v-else-if="item.kind === 'disc'" viewBox="0 0 44 40" class="sd-svg sd-svg--spin" aria-hidden="true">
            <circle cx="22" cy="20" r="15" fill="#F67499" stroke="#18141E" stroke-width="2.4" />
            <circle cx="22" cy="20" r="10.5" fill="#34D1BF" stroke="#18141E" stroke-width="2" />
            <circle cx="22" cy="20" r="6" fill="#FFD43B" stroke="#18141E" stroke-width="2" />
            <circle cx="22" cy="20" r="2.2" fill="#18141E" />
          </svg>

          <!-- Miniature Framed Moon Portrait -->
          <svg v-else viewBox="0 0 44 40" class="sd-svg" aria-hidden="true">
            <rect x="7" y="5" width="30" height="30" rx="3" fill="#DFAA74" stroke="#18141E" stroke-width="2.4" />
            <rect x="11.5" y="9.5" width="21" height="21" :fill="isNight ? '#21284B' : '#7BC2F0'" stroke="#18141E" stroke-width="2" />
            <circle cx="24" cy="17" r="4.5" fill="#FFD43B" stroke="#18141E" stroke-width="1.6" />
          </svg>
        </span>

        <span class="sd-lbl">{{ item.label }}</span>
        <span class="sd-dot" aria-hidden="true" />
      </NuxtLink>

      <span class="sd-sep" aria-hidden="true" />

      <!-- 3D Ambient Light Switch & Audio Cubes -->
      <button
        type="button"
        class="sd-toggle"
        :aria-pressed="isNight"
        :aria-label="isNight ? 'Switch studio to Morning light' : 'Switch studio to Starlight Night'"
        @mouseenter="hover()"
        @click="pop(); toggleNight()"
      >
        <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <circle v-if="!isNight" cx="12" cy="12" r="4.2" />
          <path v-if="!isNight" d="M12 2.5v2M12 19.5v2M4.9 4.9l1.5 1.5M17.6 17.6l1.5 1.5M2.5 12h2M19.5 12h2M4.9 19.1l1.5-1.5M17.6 6.4l1.5-1.5" />
          <path v-else d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8Z" />
        </svg>
      </button>

      <button
        type="button"
        class="sd-toggle"
        :class="{ 'is-on': soundOn }"
        :aria-pressed="soundOn"
        :aria-label="soundOn ? 'Mute Web Audio SFX' : 'Enable Web Audio SFX'"
        @click="toggleSound"
      >
        <svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5" />
          <path v-if="soundOn" d="M15.5 8.5a5 5 0 0 1 0 7M19 5.5a9.5 9.5 0 0 1 0 13" />
          <line v-else x1="22" y1="9" x2="16" y2="15" />
        </svg>
      </button>
    </div>
  </nav>
</template>

<style scoped>
/* Top-left Snake Portal back to 3D Studio Room on Inner Pages */
.sd-portal {
  position: fixed;
  top: calc(14px + var(--safe-top, 0px));
  left: clamp(14px, 2.5vw, 26px);
  z-index: 660;
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 5px 14px 5px 6px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.92);
  color: #18141E;
  border: 2px solid #18141E;
  box-shadow: 0 6px 0 rgba(24, 20, 30, 0.16), 0 12px 26px -8px rgba(24, 20, 30, 0.2);
  backdrop-filter: blur(12px);
  text-decoration: none;
  transition: transform 0.28s cubic-bezier(0.34, 1.56, 0.64, 1), box-shadow 0.25s ease;
}
.sd-portal:hover {
  transform: translateY(-3px) rotate(-1.5deg) scale(1.03);
  box-shadow: 0 9px 0 rgba(24, 20, 30, 0.2), 0 18px 34px -8px rgba(194, 59, 101, 0.28);
}
.sd-portal.is-night {
  background: rgba(34, 28, 52, 0.92);
  color: #FDF4F5;
  border-color: rgba(255, 255, 255, 0.22);
}
.sd-portal__orb {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: #FFDDE6;
  border: 1.5px solid #18141E;
  display: grid;
  place-items: center;
  overflow: hidden;
  padding: 3px;
}
.sd-portal__orb img { width: 100%; height: 100%; object-fit: contain; display: block; }
.sd-portal__txt { display: grid; line-height: 1.05; }
.sd-portal__txt small { font-family: var(--font-sc-mono); font-size: 9px; opacity: 0.65; }
.sd-portal__txt strong { font-family: 'Nunito', sans-serif; font-weight: 800; font-size: 12.5px; }

/* Bottom 2.5D Object Shelf Dock */
.sd-wrap {
  position: fixed;
  left: 50%;
  bottom: calc(14px + var(--safe-bottom, 0px));
  transform: translateX(-50%);
  z-index: 660;
  perspective: 900px;
  max-width: calc(100vw - 16px);
}

.sd-shelf {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 7px 12px 9px;
  border-radius: 24px;
  background: rgba(255, 253, 252, 0.92);
  color: #18141E;
  border: 2.5px solid #18141E;
  box-shadow: 0 7px 0 #18141E, 0 20px 40px -12px rgba(24, 20, 30, 0.26);
  backdrop-filter: blur(14px);
  transform-style: preserve-3d;
  transform: rotateX(7deg);
  transition: transform 0.3s ease, background-color 0.45s ease;
}
.sd-shelf:hover { transform: rotateX(2deg); }
.sd-wrap.is-night .sd-shelf {
  background: rgba(34, 28, 52, 0.94);
  color: #FDF4F5;
  border-color: rgba(255, 255, 255, 0.24);
  box-shadow: 0 7px 0 #0B0814, 0 20px 40px -10px rgba(0, 0, 0, 0.55);
}

.sd-obj {
  position: relative;
  display: grid;
  justify-items: center;
  gap: 2px;
  padding: 4px 8px 2px;
  border-radius: 14px;
  text-decoration: none;
  color: inherit;
  transform-style: preserve-3d;
  transition: transform 0.32s cubic-bezier(0.34, 1.56, 0.64, 1), background-color 0.2s ease;
}
.sd-obj:hover {
  transform: translate3d(0, -10px, 22px) rotateY(-8deg) scale(1.12);
  background: rgba(246, 116, 153, 0.14);
}
.sd-obj.is-active {
  background: #FFDDE6;
  color: #C23B65;
}
.sd-wrap.is-night .sd-obj.is-active {
  background: rgba(246, 116, 153, 0.24);
  color: #FF8FAF;
}

.sd-totem {
  width: 36px;
  height: 32px;
  display: grid;
  place-items: center;
}
.sd-img, .sd-svg {
  width: 34px;
  height: 31px;
  object-fit: contain;
  display: block;
}
.sd-obj:hover .sd-svg--spin,
.sd-obj.is-active .sd-svg--spin {
  animation: sd-spin 5s linear infinite;
}

.sd-lbl {
  font-family: 'Nunito', sans-serif;
  font-weight: 800;
  font-size: 10px;
  line-height: 1;
  white-space: nowrap;
}
.sd-dot {
  width: 5px;
  height: 5px;
  border-radius: 50%;
  background: transparent;
  transition: background-color 0.2s ease;
}
.sd-obj.is-active .sd-dot { background: #C23B65; }
.sd-wrap.is-night .sd-obj.is-active .sd-dot { background: #FF8FAF; }

/* Floating 3D Tooltip Placard */
.sd-tag {
  position: absolute;
  bottom: calc(100% + 12px);
  left: 50%;
  transform: translateX(-50%) translateY(6px) scale(0.92);
  background: #18141E;
  color: #FFFFFF;
  border-radius: 10px;
  padding: 5px 10px;
  display: grid;
  text-align: center;
  white-space: nowrap;
  opacity: 0;
  pointer-events: none;
  box-shadow: 0 8px 20px rgba(0, 0, 0, 0.28);
  transition: opacity 0.18s ease, transform 0.22s cubic-bezier(0.34, 1.56, 0.64, 1);
}
.sd-tag strong { font-family: 'Nunito', sans-serif; font-weight: 800; font-size: 11.5px; line-height: 1.1; }
.sd-tag small { font-family: var(--font-sc-mono); font-size: 9px; opacity: 0.75; }
.sd-tag.is-show { opacity: 1; transform: translateX(-50%) translateY(0) scale(1); }

.sd-sep {
  width: 1.5px;
  height: 30px;
  background: rgba(24, 20, 30, 0.15);
  margin: 0 3px;
}
.sd-wrap.is-night .sd-sep { background: rgba(255, 255, 255, 0.2); }

.sd-toggle {
  width: 36px;
  height: 36px;
  border-radius: 12px;
  border: 2px solid rgba(24, 20, 30, 0.18);
  background: #FFF3F6;
  color: #18141E;
  display: grid;
  place-items: center;
  cursor: pointer;
  transition: transform 0.22s cubic-bezier(0.34, 1.56, 0.64, 1), background-color 0.2s ease;
}
.sd-toggle:hover { transform: translateY(-4px) scale(1.08); background: #FFDDE6; }
.sd-toggle.is-on { background: #34D1BF; border-color: #18141E; }
.sd-wrap.is-night .sd-toggle {
  background: rgba(255, 255, 255, 0.1);
  border-color: rgba(255, 255, 255, 0.22);
  color: #FDF4F5;
}
.sd-wrap.is-night .sd-toggle.is-on { background: #34D1BF; color: #18141E; }

@keyframes sd-spin { to { transform: rotate(360deg); } }

@media (max-width: 720px) {
  .sd-shelf {
    gap: 2px;
    padding: 6px 8px;
    border-radius: 20px;
    box-shadow: 0 5px 0 #18141E, 0 14px 28px -10px rgba(24, 20, 30, 0.26);
    transform: none;
  }
  .sd-obj { padding: 3px 5px 2px; }
  .sd-totem { width: 30px; height: 27px; }
  .sd-img, .sd-svg { width: 28px; height: 25px; }
  .sd-lbl { font-size: 8.5px; }
  .sd-toggle { width: 32px; height: 32px; border-radius: 10px; }
  .sd-portal { top: calc(10px + var(--safe-top, 0px)); left: 10px; padding: 4px 10px 4px 4px; }
  .sd-portal__orb { width: 30px; height: 30px; }
  .sd-portal__txt small { display: none; }
}

@media (prefers-reduced-motion: reduce) {
  .sd-obj.is-active .sd-svg--spin, .sd-obj:hover .sd-svg--spin { animation: none; }
}
html[data-reduce-motion="on"] .sd-obj.is-active .sd-svg--spin { animation: none; }
</style>
