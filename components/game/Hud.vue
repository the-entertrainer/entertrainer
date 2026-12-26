<script setup lang="ts">
const route = useRoute()
const { soundOn, toggleSound, pop, hover } = usePlayfulSfx()
const { isNight, toggleNight, dialogue, mapOpen, visitedRooms, markVisited, clearDialogue } = useGameWorld()

const isHome = computed(() => route.path === '/')

const ROOM_META = computed(() => {
  const p = route.path
  if (p === '/') return { title: 'Entertrainer Loft', sub: 'Main Hub Room' }
  if (p === '/elevate') return { title: 'Velvet Cinema', sub: 'Mind Glitch Shorts' }
  if (p.startsWith('/elevate/')) return { title: 'Projector Booth', sub: 'Episode Playbook' }
  if (p === '/empower') return { title: 'Inventor Workshop', sub: 'Rise Studio & AI Tome Shelf' }
  if (p.startsWith('/empower/')) return { title: 'Grimoire Table', sub: 'Portable AI Skill' }
  if (p === '/engage') return { title: 'Cognitive Arcade', sub: '4 Interactive Labs' }
  if (p.startsWith('/engage/')) return { title: 'Arcade Cabinet', sub: 'Active Brain Lab' }
  if (p === '/work') return { title: 'Studio Curio Room', sub: 'Archive & Artifacts' }
  if (p === '/about') return { title: 'Designer Study', sub: 'Naveen Jose' }
  return { title: 'Entertrainer', sub: 'Studio World' }
})

const MAP_ROOMS = [
  { to: '/', label: 'Entertrainer Loft', desc: 'Interactive Studio Hub', icon: '/game/char/snake-idle.png' },
  { to: '/elevate', label: 'Velvet Cinema', desc: '5 Bilingual Mind Glitch Films', icon: '/game/sprites/cinema-door.png' },
  { to: '/empower#rise-studio', label: 'Rise Blueprint Table', desc: 'Free Canva-like Code Studio', icon: '/game/sprites/rise-easel.png' },
  { to: '/engage', label: 'Cognitive Arcade', desc: '4 Playable 1-Minute Labs', icon: '/game/sprites/arcade-cab.png' },
  { to: '/empower#portable-skills', label: 'Grimoire Shelf', desc: '4 Portable AI Skill Playbooks', icon: '/game/sprites/grimoire-shelf.png' },
  { to: '/work', label: 'Work Monitor', desc: 'Complete Build Catalog', icon: '/game/sprites/work-desk.png' },
  { to: '/about', label: 'Moon Window', desc: 'Meet Naveen Jose', icon: '/game/sprites/moon-frame.png' }
]

watch(() => route.path, (p) => {
  markVisited(p)
  clearDialogue()
  mapOpen.value = false
}, { immediate: true })

function onKey(e: KeyboardEvent) {
  if (e.target instanceof HTMLInputElement || e.target instanceof HTMLTextAreaElement || e.target instanceof HTMLSelectElement) return
  if (e.key === 'm' || e.key === 'M') {
    pop()
    mapOpen.value = !mapOpen.value
  } else if (e.key === 'Escape') {
    mapOpen.value = false
    clearDialogue()
  }
}

onMounted(() => window.addEventListener('keydown', onKey))
onBeforeUnmount(() => window.removeEventListener('keydown', onKey))
</script>

<template>
  <!-- Diegetic Top Corner HUD -->
  <header class="gh-bar" :class="{ 'is-night': isNight }">
    <div class="gh-left">
      <NuxtLink
        v-if="!isHome"
        to="/"
        class="gh-plaque gh-plaque--exit"
        aria-label="Walk back out to Entertrainer Loft"
        @mouseenter="hover()"
        @click="pop()"
      >
        <img src="/game/char/snake-idle.png" alt="" width="28" height="28" />
        <span class="gh-plaque__txt">
          <small>&larr; Back to Loft</small>
          <strong>{{ ROOM_META.title }}</strong>
        </span>
      </NuxtLink>

      <div v-else class="gh-plaque">
        <span class="gh-dot" aria-hidden="true" />
        <span class="gh-plaque__txt">
          <small>{{ ROOM_META.sub }} &middot; {{ visitedRooms.length }}/6 rooms</small>
          <strong>{{ ROOM_META.title }}</strong>
        </span>
      </div>
    </div>

    <div class="gh-right">
      <button
        type="button"
        class="gh-btn"
        :aria-pressed="isNight"
        :title="isNight ? 'Turn on Morning Sunlight' : 'Switch to Starlight Night'"
        @mouseenter="hover()"
        @click="pop(); toggleNight()"
      >
        <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <circle v-if="!isNight" cx="12" cy="12" r="4" />
          <path v-if="!isNight" d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" />
          <path v-else d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8Z" />
        </svg>
        <span class="gh-btn__lbl">{{ isNight ? 'Night' : 'Day' }}</span>
      </button>

      <button
        type="button"
        class="gh-btn"
        :class="{ 'is-active': soundOn }"
        :aria-pressed="soundOn"
        title="Toggle game sound effects"
        @click="toggleSound()"
      >
        <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5" />
          <path v-if="soundOn" d="M15.5 8.5a5 5 0 0 1 0 7M19 5.5a9.5 9.5 0 0 1 0 13" />
          <line v-else x1="22" y1="9" x2="16" y2="15" />
        </svg>
        <span class="gh-btn__lbl">{{ soundOn ? 'SFX' : 'Muted' }}</span>
      </button>

      <button
        type="button"
        class="gh-btn gh-btn--map"
        :aria-expanded="mapOpen"
        title="Open Studio Blueprint Map (M)"
        @mouseenter="hover()"
        @click="pop(); mapOpen = !mapOpen"
      >
        <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
          <polygon points="3 6 9 3 15 6 21 3 21 18 15 21 9 18 3 21" />
          <line x1="9" y1="3" x2="9" y2="18" />
          <line x1="15" y1="6" x2="15" y2="21" />
        </svg>
        <span>Map</span>
      </button>
    </div>
  </header>

  <!-- Diegetic RPG Dialogue Box (appears cleanly when inspecting or talking) -->
  <Transition name="dlg-pop">
    <div v-if="dialogue" class="gh-dlg-wrap" role="status" aria-live="polite">
      <div class="gh-dlg" :class="{ 'is-night': isNight }">
        <img src="/game/char/snake-wave.png" alt="Entertrainer explorer" class="gh-dlg__ava" width="68" height="68" />
        <div class="gh-dlg__body">
          <span class="gh-dlg__who">{{ dialogue.speaker }}</span>
          <p class="gh-dlg__txt">{{ dialogue.text }}</p>
        </div>
        <div class="gh-dlg__acts">
          <NuxtLink
            v-if="dialogue.actionTo"
            :to="dialogue.actionTo"
            class="gh-dlg__go"
            @click="pop(); clearDialogue()"
          >
            {{ dialogue.actionLabel || 'Enter' }} &rarr;
          </NuxtLink>
          <button type="button" class="gh-dlg__x" aria-label="Dismiss dialogue" @click="clearDialogue()">
            &times;
          </button>
        </div>
      </div>
    </div>
  </Transition>

  <!-- Blueprint Studio Floorplan Map Overlay -->
  <Transition name="map-fade">
    <div v-if="mapOpen" class="gh-map-backdrop" @click.self="mapOpen = false">
      <section class="gh-map" :class="{ 'is-night': isNight }" role="dialog" aria-label="Studio Floorplan Map">
        <header class="gh-map__head">
          <div>
            <small>FAST TRAVEL &middot; CLICK ANY ROOM</small>
            <h2>Entertrainer Studio Map</h2>
          </div>
          <button type="button" class="gh-map__close" aria-label="Close Studio Map" @click="pop(); mapOpen = false">
            &times;
          </button>
        </header>

        <div class="gh-map__grid">
          <NuxtLink
            v-for="room in MAP_ROOMS"
            :key="room.label"
            :to="room.to"
            class="gh-map__node"
            :class="{ 'is-here': route.path === room.to.split('#')[0] }"
            @mouseenter="hover()"
            @click="pop(); mapOpen = false"
          >
            <img :src="room.icon" alt="" width="56" height="56" />
            <div>
              <strong>{{ room.label }}</strong>
              <small>{{ room.desc }}</small>
            </div>
          </NuxtLink>
        </div>
      </section>
    </div>
  </Transition>
</template>

<style scoped>
.gh-bar {
  position: fixed;
  top: calc(12px + var(--safe-top, 0px));
  left: clamp(12px, 2vw, 24px);
  right: clamp(12px, 2vw, 24px);
  z-index: 680;
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 10px;
  pointer-events: none;
}
.gh-left, .gh-right {
  display: flex;
  align-items: center;
  gap: 8px;
  pointer-events: auto;
}

.gh-plaque {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  padding: 6px 14px 6px 11px;
  border-radius: 14px;
  background: #FFF9EE;
  color: #18141E;
  border: 2.5px solid #18141E;
  box-shadow: 0 4px 0 #18141E;
  text-decoration: none;
  transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1), background-color 0.2s ease;
}
.gh-plaque--exit:hover { transform: translateY(-2px); background: #FFD43B; }
.gh-bar.is-night .gh-plaque {
  background: #2A223D;
  color: #FDF4F5;
  border-color: rgba(255, 255, 255, 0.26);
  box-shadow: 0 4px 0 #09070E;
}
.gh-plaque img {
  width: 28px;
  height: 28px;
  object-fit: contain;
  display: block;
}
.gh-dot {
  width: 10px;
  height: 10px;
  border-radius: 50%;
  background: #32DAC8;
  border: 2px solid #18141E;
}
.gh-plaque__txt { display: grid; line-height: 1.08; }
.gh-plaque__txt small {
  font-family: var(--font-sc-mono);
  font-size: 9.5px;
  letter-spacing: 0.04em;
  opacity: 0.72;
}
.gh-plaque__txt strong {
  font-family: 'Nunito', sans-serif;
  font-weight: 800;
  font-size: 13px;
}

.gh-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  height: 40px;
  padding: 0 12px;
  border-radius: 12px;
  background: #FFF9EE;
  color: #18141E;
  border: 2.5px solid #18141E;
  box-shadow: 0 4px 0 #18141E;
  font-family: 'Nunito', sans-serif;
  font-weight: 800;
  font-size: 12.5px;
  cursor: pointer;
  transition: transform 0.18s ease, background-color 0.18s ease;
}
.gh-btn:hover { transform: translateY(-2px); background: #FFDDE6; }
.gh-btn--map { background: #FFD43B; }
.gh-btn--map:hover { background: #FFE066; }
.gh-btn.is-active { background: #D7FAF4; }
.gh-bar.is-night .gh-btn {
  background: #2A223D;
  color: #FDF4F5;
  border-color: rgba(255, 255, 255, 0.26);
  box-shadow: 0 4px 0 #09070E;
}
.gh-bar.is-night .gh-btn--map {
  background: #FFD43B;
  color: #18141E;
  border-color: #18141E;
}

/* RPG Dialogue Strip */
.gh-dlg-wrap {
  position: fixed;
  left: 50%;
  bottom: calc(16px + var(--safe-bottom, 0px));
  transform: translateX(-50%);
  width: min(640px, calc(100vw - 24px));
  z-index: 690;
  pointer-events: none;
}
.gh-dlg {
  pointer-events: auto;
  display: grid;
  grid-template-columns: auto minmax(0, 1fr) auto;
  align-items: center;
  gap: 12px;
  padding: 10px 14px;
  border-radius: 18px;
  background: #FFF9EE;
  color: #18141E;
  border: 3px solid #18141E;
  box-shadow: 0 7px 0 #18141E, 0 18px 36px -12px rgba(0, 0, 0, 0.35);
}
.gh-dlg.is-night {
  background: #261E38;
  color: #FDF4F5;
  border-color: rgba(255, 255, 255, 0.28);
  box-shadow: 0 7px 0 #09070E;
}
.gh-dlg__ava {
  width: 54px;
  height: 54px;
  object-fit: contain;
  border-radius: 12px;
  background: #FFDDE6;
  border: 2px solid #18141E;
  padding: 3px;
}
.gh-dlg__body { display: grid; gap: 2px; min-width: 0; }
.gh-dlg__who {
  font-family: var(--font-sc-mono);
  font-size: 10px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #C23B65;
}
.gh-dlg.is-night .gh-dlg__who { color: #FFD43B; }
.gh-dlg__txt {
  margin: 0;
  font-family: 'Nunito', sans-serif;
  font-weight: 700;
  font-size: 14px;
  line-height: 1.38;
}
.gh-dlg__acts { display: flex; align-items: center; gap: 6px; }
.gh-dlg__go {
  padding: 7px 13px;
  border-radius: 999px;
  background: #FFD43B;
  color: #18141E;
  border: 2px solid #18141E;
  font-family: 'Nunito', sans-serif;
  font-weight: 800;
  font-size: 12.5px;
  text-decoration: none;
  white-space: nowrap;
}
.gh-dlg__x {
  width: 30px;
  height: 30px;
  border-radius: 50%;
  border: 2px solid currentColor;
  background: transparent;
  color: inherit;
  font-size: 18px;
  line-height: 1;
  cursor: pointer;
}

/* Blueprint Map Modal */
.gh-map-backdrop {
  position: fixed;
  inset: 0;
  z-index: 750;
  background: rgba(16, 12, 26, 0.65);
  backdrop-filter: blur(6px);
  display: grid;
  place-items: center;
  padding: 18px;
}
.gh-map {
  width: min(680px, 100%);
  max-height: 86dvh;
  overflow-y: auto;
  border-radius: 24px;
  background: #FFF9EE;
  color: #18141E;
  border: 3px solid #18141E;
  box-shadow: 0 10px 0 #18141E;
  padding: 20px 22px 24px;
  display: grid;
  gap: 16px;
}
.gh-map.is-night {
  background: #231C35;
  color: #FDF4F5;
  border-color: rgba(255, 255, 255, 0.25);
  box-shadow: 0 10px 0 #09070E;
}
.gh-map__head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}
.gh-map__head small {
  font-family: var(--font-sc-mono);
  font-size: 10px;
  letter-spacing: 0.08em;
  color: #C23B65;
}
.gh-map.is-night .gh-map__head small { color: #FFD43B; }
.gh-map__head h2 {
  margin: 2px 0 0;
  font-family: 'Anton', sans-serif;
  font-weight: 400;
  font-size: clamp(26px, 4vw, 34px);
}
.gh-map__close {
  width: 38px;
  height: 38px;
  border-radius: 12px;
  border: 2.5px solid #18141E;
  background: #FFDDE6;
  color: #18141E;
  font-size: 22px;
  cursor: pointer;
}
.gh-map__grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 10px;
}
.gh-map__node {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 12px;
  border-radius: 16px;
  background: #FFFFFF;
  color: #18141E;
  border: 2.5px solid #18141E;
  box-shadow: 0 4px 0 #18141E;
  text-decoration: none;
  transition: transform 0.2s cubic-bezier(0.34, 1.56, 0.64, 1), background-color 0.2s ease;
}
.gh-map.is-night .gh-map__node {
  background: #2F2647;
  color: #FDF4F5;
  border-color: rgba(255, 255, 255, 0.22);
  box-shadow: 0 4px 0 #09070E;
}
.gh-map__node:hover { transform: translateY(-3px); background: #FFF2C6; }
.gh-map__node.is-here { background: #FFDDE6; border-color: #C23B65; }
.gh-map.is-night .gh-map__node.is-here { background: #3E305F; border-color: #FFD43B; color: #FFFFFF; }
.gh-map__node img { width: 46px; height: 46px; object-fit: contain; flex-shrink: 0; }
.gh-map__node strong { display: block; font-family: 'Nunito', sans-serif; font-weight: 800; font-size: 14px; }
.gh-map__node small { display: block; font-size: 11.5px; opacity: 0.74; }

.dlg-pop-enter-active, .dlg-pop-leave-active { transition: opacity 0.2s ease, transform 0.22s ease; }
.dlg-pop-enter-from, .dlg-pop-leave-to { opacity: 0; transform: translate(-50%, 10px); }
.map-fade-enter-active, .map-fade-leave-active { transition: opacity 0.2s ease; }
.map-fade-enter-from, .map-fade-leave-to { opacity: 0; }

@media (max-width: 640px) {
  .gh-btn__lbl { display: none; }
  .gh-map__grid { grid-template-columns: 1fr; }
}
</style>
