<script setup lang="ts">
const props = withDefaults(defineProps<{
  room: 'loft' | 'cinema' | 'workshop' | 'arcade'
  companionTip?: string
  speaker?: string
}>(), {
  companionTip: 'Tap any station in this room to inspect or play.',
  speaker: 'Entertrainer'
})

const { isNight, say } = useGameWorld()
const { boop } = usePlayfulSfx()

const backdropUrl = computed(() => {
  if (props.room === 'cinema') return '/game/rooms/cinema.webp'
  if (props.room === 'workshop') return '/game/rooms/workshop.webp'
  if (props.room === 'arcade') return '/game/rooms/arcade.webp'
  return isNight.value ? '/game/rooms/hub-night.webp' : '/game/rooms/hub-day.webp'
})

const waving = ref(false)
let waveTimer: ReturnType<typeof setTimeout> | undefined

function greet() {
  boop()
  waving.value = true
  say(props.speaker, props.companionTip, { autoHideMs: 4200 })
  clearTimeout(waveTimer)
  waveTimer = setTimeout(() => { waving.value = false }, 900)
}

onBeforeUnmount(() => clearTimeout(waveTimer))
</script>

<template>
  <div class="grs" :class="[`grs--${room}`, { 'is-night': isNight }]">
    <!-- Full Sogni Painted Room Backdrop -->
    <div
      class="grs__bg"
      :style="{ backgroundImage: `url(${backdropUrl})` }"
      aria-hidden="true"
    />
    <div class="grs__veil" aria-hidden="true" />

    <!-- Room Stage Content -->
    <main class="grs__stage">
      <slot />
    </main>

    <!-- Live Animated Snake Companion standing inside the room floor -->
    <div class="grs__buddy">
      <GamePlayerCharacter
        :pose-override="waving ? 'wave' : null"
        :size="108"
        label="Tap Entertrainer guide for a room hint"
        @tap="greet"
      />
    </div>
  </div>
</template>

<style scoped>
.grs {
  position: relative;
  min-height: 100dvh;
  padding: calc(74px + var(--safe-top, 0px)) clamp(12px, 3vw, 28px) calc(84px + var(--safe-bottom, 0px));
  overflow-x: hidden;
  color: #18141E;
}

.grs__bg {
  position: fixed;
  inset: 0;
  z-index: 0;
  background-size: cover;
  background-position: center bottom;
  background-repeat: no-repeat;
  transition: background-image 0.45s ease, filter 0.5s ease;
  pointer-events: none;
}

.grs__veil {
  position: fixed;
  inset: 0;
  z-index: 1;
  background: radial-gradient(circle at 50% 42%, rgba(255, 249, 238, 0.22) 0%, rgba(24, 18, 28, 0.34) 100%);
  pointer-events: none;
}
.grs.is-night .grs__veil {
  background: radial-gradient(circle at 50% 42%, rgba(24, 18, 42, 0.28) 0%, rgba(9, 7, 16, 0.62) 100%);
}

.grs__stage {
  position: relative;
  z-index: 2;
}

.grs__buddy {
  position: fixed;
  right: clamp(10px, 2vw, 24px);
  bottom: calc(10px + var(--safe-bottom, 0px));
  z-index: 50;
}

@media (max-width: 1200px) {
  .grs__buddy { display: none; }
}
</style>
