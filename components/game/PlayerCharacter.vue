<script setup lang="ts">
import type { GamePose } from '~/composables/useGameWorld'

const props = withDefaults(defineProps<{
  walking?: boolean
  facing?: 'left' | 'right'
  poseOverride?: GamePose | null
  size?: number
  label?: string
}>(), {
  walking: false,
  facing: 'right',
  poseOverride: null,
  size: 168,
  label: 'Interact with studio explorer snake'
})

const emit = defineEmits<{ tap: [] }>()

const frameTick = ref(0)
const isBlinking = ref(false)
let walkTimer: ReturnType<typeof setInterval> | undefined
let blinkTimer: ReturnType<typeof setInterval> | undefined
let blinkOffTimer: ReturnType<typeof setTimeout> | undefined

watch(() => props.walking, (active) => {
  if (!import.meta.client) return
  if (walkTimer) clearInterval(walkTimer)
  if (active) {
    frameTick.value = 1
    walkTimer = setInterval(() => {
      frameTick.value = frameTick.value === 1 ? 0 : 1
    }, 145)
  } else {
    frameTick.value = 0
  }
}, { immediate: true })

onMounted(() => {
  blinkTimer = setInterval(() => {
    if (props.walking || props.poseOverride) return
    isBlinking.value = true
    blinkOffTimer = setTimeout(() => { isBlinking.value = false }, 200)
  }, 3400)
})

onBeforeUnmount(() => {
  if (walkTimer) clearInterval(walkTimer)
  if (blinkTimer) clearInterval(blinkTimer)
  if (blinkOffTimer) clearTimeout(blinkOffTimer)
})

const spriteSrc = computed(() => {
  if (props.poseOverride === 'wave') return '/game/char/snake-wave.png'
  if (props.poseOverride === 'hop') return '/game/char/snake-hop.png'
  if (props.poseOverride === 'blink') return '/game/char/snake-blink.png'
  if (props.walking) {
    return frameTick.value === 1 ? '/game/char/snake-hop.png' : '/game/char/snake-idle.png'
  }
  if (isBlinking.value) return '/game/char/snake-blink.png'
  return '/game/char/snake-idle.png'
})

const hoppingAir = computed(() => (props.walking && frameTick.value === 1) || props.poseOverride === 'hop')
</script>

<template>
  <button
    type="button"
    class="pc"
    :class="{
      'is-walking': walking,
      'is-hop': hoppingAir,
      'is-left': facing === 'left',
      'is-wave': poseOverride === 'wave'
    }"
    :style="{ width: `${size}px` }"
    :aria-label="label"
    @click.stop="emit('tap')"
  >
    <span class="pc__shadow" aria-hidden="true" />
    <span class="pc__body">
      <img
        :src="spriteSrc"
        alt="Animated golden coiled snake character in glasses"
        width="380"
        height="380"
      />
    </span>
    <span v-if="walking" class="pc__dust" aria-hidden="true">
      <i /><i /><i />
    </span>
  </button>
</template>

<style scoped>
.pc {
  position: relative;
  border: 0;
  padding: 0;
  background: transparent;
  cursor: pointer;
  display: block;
  user-select: none;
  -webkit-tap-highlight-color: transparent;
}

.pc__shadow {
  position: absolute;
  left: 18%;
  right: 18%;
  bottom: 4px;
  height: 16px;
  border-radius: 50%;
  background: radial-gradient(ellipse at center, rgba(24, 16, 12, 0.45) 0%, transparent 72%);
  transition: transform 0.14s ease, opacity 0.14s ease;
  pointer-events: none;
}
.pc.is-hop .pc__shadow {
  transform: scale(0.76);
  opacity: 0.6;
}

.pc__body {
  display: block;
  width: 100%;
  transform-origin: 50% 94%;
  transition: transform 0.13s cubic-bezier(0.34, 1.56, 0.64, 1);
  pointer-events: none;
}
.pc.is-left .pc__body {
  transform: scaleX(-1);
}
.pc.is-hop .pc__body {
  transform: translateY(-10px) scale(0.97, 1.05);
}
.pc.is-left.is-hop .pc__body {
  transform: scaleX(-1) translateY(-10px) scale(0.97, 1.05);
}
.pc.is-wave .pc__body {
  transform: translateY(-6px) scale(1.04, 0.96);
}
.pc.is-left.is-wave .pc__body {
  transform: scaleX(-1) translateY(-6px) scale(1.04, 0.96);
}

.pc__body img {
  width: 100%;
  height: auto;
  display: block;
  filter: drop-shadow(0 6px 10px rgba(24, 20, 30, 0.2));
  animation: pc-breathe 3.6s ease-in-out infinite;
}
.pc.is-walking .pc__body img {
  animation: none;
}

.pc__dust {
  position: absolute;
  left: 50%;
  bottom: 8px;
  pointer-events: none;
}
.pc__dust i {
  position: absolute;
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: rgba(255, 246, 224, 0.72);
  border: 1.5px solid rgba(40, 28, 22, 0.35);
  animation: pc-dust 0.42s ease-out infinite;
}
.pc__dust i:nth-child(2) { animation-delay: 0.14s; left: -12px; }
.pc__dust i:nth-child(3) { animation-delay: 0.26s; left: 8px; }

@keyframes pc-breathe {
  0%, 100% { transform: scaleY(1); }
  50% { transform: scaleY(0.97) scaleX(1.02); }
}
@keyframes pc-dust {
  0% { transform: translate(0, 0) scale(0.5); opacity: 0.85; }
  100% { transform: translate(-18px, -12px) scale(1.25); opacity: 0; }
}

@media (prefers-reduced-motion: reduce) {
  .pc__body img, .pc__dust i { animation: none !important; }
  .pc__body { transition: none; }
}
html[data-reduce-motion="on"] .pc__body img,
html[data-reduce-motion="on"] .pc__dust i { animation: none !important; }
</style>
