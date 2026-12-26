<script setup lang="ts">
const props = withDefaults(defineProps<{
  mascotTip?: string
  guideArt?: string
  guideAlt?: string
}>(), {
  mascotTip: 'Explore any interactive panel below.',
  guideArt: '',
  guideAlt: ''
})

const { isNight } = useStudioMood()
const { boop } = usePlayfulSfx()

const bob = ref(false)
const showTip = ref(false)
let tipTimer: ReturnType<typeof setTimeout> | undefined

function nudgeGuide() {
  boop()
  showTip.value = true
  bob.value = false
  requestAnimationFrame(() => { bob.value = true })
  clearTimeout(tipTimer)
  tipTimer = setTimeout(() => { showTip.value = false }, 3200)
}

onBeforeUnmount(() => clearTimeout(tipTimer))
</script>

<template>
  <div class="ss-world" :class="{ 'is-night': isNight }">
    <!-- 2.5D Architectural Perspective Room Planes -->
    <div class="ss-bg" aria-hidden="true">
      <div class="ss-wall" />
      <div class="ss-floor" />
      <div v-if="isNight" class="ss-stars">
        <i style="top:12%;left:18%" /><i style="top:18%;left:74%" />
        <i style="top:26%;left:42%" /><i style="top:10%;left:88%" />
      </div>
    </div>

    <!-- Optional Animated 2.5D Floating Corner Character Guide -->
    <button
      v-if="props.guideArt"
      type="button"
      class="ss-guide"
      :class="{ 'is-bob': bob }"
      aria-label="Tap companion artwork"
      @click="nudgeGuide"
      @animationend="bob = false"
    >
      <img :src="props.guideArt" :alt="props.guideAlt" width="220" height="190" />
      <Transition name="ss-pop">
        <span v-if="showTip" class="ss-tip" role="status">{{ props.mascotTip }}</span>
      </Transition>
    </button>

    <!-- Page Stage Content -->
    <div class="ss-content">
      <slot />
    </div>
  </div>
</template>

<style scoped>
.ss-world {
  position: relative;
  min-height: 100dvh;
  background: #FFDDE6;
  color: #18141E;
  overflow-x: clip;
  padding-top: calc(58px + var(--safe-top, 0px));
  padding-bottom: calc(108px + var(--safe-bottom, 0px));
  transition: background-color 0.65s ease, color 0.65s ease;
}
.ss-world.is-night {
  background: #1B1726;
  color: #FDF4F5;
}

.ss-bg {
  position: fixed;
  inset: 0;
  pointer-events: none;
  perspective: 960px;
  overflow: hidden;
  z-index: 0;
}
.ss-wall {
  position: absolute;
  inset: 0 0 26% 0;
  background: radial-gradient(circle at 50% 18%, rgba(255, 255, 255, 0.36), transparent 64%);
}
.ss-world.is-night .ss-wall {
  background: radial-gradient(circle at 50% 18%, rgba(120, 96, 198, 0.14), transparent 64%);
}

.ss-floor {
  position: absolute;
  left: -30%;
  right: -30%;
  bottom: -6%;
  height: 44%;
  transform: rotateX(68deg);
  transform-origin: bottom center;
  border-top: 2px solid rgba(24, 20, 30, 0.12);
  background-image:
    linear-gradient(rgba(24, 20, 30, 0.06) 1px, transparent 1px),
    linear-gradient(90deg, rgba(24, 20, 30, 0.06) 1px, transparent 1px);
  background-size: 56px 56px;
}
.ss-world.is-night .ss-floor {
  border-top-color: rgba(255, 255, 255, 0.14);
  background-image:
    linear-gradient(rgba(255, 255, 255, 0.06) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255, 255, 255, 0.06) 1px, transparent 1px);
}

.ss-stars i {
  position: absolute;
  width: 3.5px;
  height: 3.5px;
  border-radius: 50%;
  background: #FFF3BA;
  opacity: 0.78;
}

.ss-guide {
  position: fixed;
  right: 12px;
  bottom: 20px;
  z-index: 40;
  width: clamp(62px, 5.2vw, 80px);
  border: 0;
  padding: 0;
  background: transparent;
  cursor: pointer;
  filter: drop-shadow(0 8px 14px rgba(24, 20, 30, 0.18));
  transition: transform 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
}
.ss-guide img {
  width: 100%;
  height: auto;
  display: block;
  animation: ss-float 5s ease-in-out infinite;
}
.ss-guide:hover { transform: translateY(-6px) rotate(-3deg) scale(1.06); }
.ss-guide.is-bob img { animation: ss-bob 0.48s cubic-bezier(0.34, 1.56, 0.64, 1); }

.ss-tip {
  position: absolute;
  right: 0;
  bottom: calc(100% + 8px);
  max-width: 230px;
  background: #FFFFFF;
  color: #18141E;
  border: 2px solid #18141E;
  box-shadow: 0 4px 0 #18141E;
  border-radius: 14px;
  padding: 7px 12px;
  font-family: 'Nunito', sans-serif;
  font-weight: 700;
  font-size: 12px;
  white-space: normal;
  text-align: left;
}

.ss-content {
  position: relative;
  z-index: 2;
}

.ss-pop-enter-active, .ss-pop-leave-active { transition: opacity 0.2s ease, transform 0.22s ease; }
.ss-pop-enter-from, .ss-pop-leave-to { opacity: 0; transform: translateY(6px) scale(0.92); }

@keyframes ss-float { 0%, 100% { translate: 0 0; } 50% { translate: 0 -7px; } }
@keyframes ss-bob { 0% { scale: 1 1; } 35% { scale: 1.09 0.91; } 70% { scale: 0.97 1.03; } 100% { scale: 1 1; } }

@media (max-width: 1360px) {
  .ss-guide { display: none; }
}
@media (prefers-reduced-motion: reduce) {
  .ss-guide img { animation: none !important; }
}
html[data-reduce-motion="on"] .ss-guide img { animation: none !important; }
</style>
