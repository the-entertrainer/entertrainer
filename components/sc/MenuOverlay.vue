<script setup lang="ts">
const props = defineProps<{ open: boolean }>()
const emit = defineEmits<{ close: [] }>()
const { pop, hover, soundOn, toggleSound } = usePlayfulSfx()

const ITEMS = [
  { label: 'Home', hint: 'Meet the studio & interactive desk', to: '/', art: '/art/hero-mascot.jpg', bg: '#FFF8F3' },
  { label: 'Mind Glitch', hint: 'Bilingual psychology shorts + ID playbook', to: '/elevate', art: '/art/card-mind-glitch.jpg', bg: '#FDE8EF' },
  { label: 'Rise Studio & Skills', hint: 'Visual Rise code block builder + AI skills', to: '/empower', art: '/art/card-storyline.jpg', bg: '#E6F5FE' },
  { label: 'Cognitive Labs', hint: '4 one-minute perception & recall games', to: '/engage', art: '/art/card-games.jpg', bg: '#E3FAF6' }
]

function go(to: string) {
  pop()
  emit('close')
  void navigateTo(to)
}
</script>

<template>
  <Transition name="menu">
    <div v-if="props.open" class="scm" role="dialog" aria-modal="true" aria-label="Site navigation menu">
      <div class="scm__top">
        <span class="scm__brand">entertrainer</span>
        <div class="scm__actions">
          <button type="button" class="scm__pill" @click="toggleSound">
            Sound: {{ soundOn ? 'ON' : 'OFF' }}
          </button>
          <button type="button" class="scm__close" aria-label="Close menu" @click="pop(); emit('close')">
            Close &times;
          </button>
        </div>
      </div>

      <div class="scm__grid">
        <button
          v-for="item in ITEMS"
          :key="item.to"
          type="button"
          class="scm__card"
          :style="{ background: item.bg }"
          @mouseenter="hover()"
          @click="go(item.to)"
        >
          <div class="scm__thumb">
            <img :src="item.art" :alt="item.label" width="320" height="240" />
          </div>
          <div class="scm__body">
            <strong>{{ item.label }}</strong>
            <span>{{ item.hint }}</span>
          </div>
        </button>
      </div>

      <div class="scm__foot">
        <a href="mailto:mail@entertrainer.in">mail@entertrainer.in</a>
        <a href="https://linkedin.com/in/entertrainer" target="_blank" rel="noopener noreferrer">LinkedIn</a>
        <span>Entertrainer is not a typo.</span>
      </div>
    </div>
  </Transition>
</template>

<style scoped>
.scm {
  position: fixed;
  inset: 0;
  z-index: 9000;
  background: #FFF8F3;
  color: #1F1D2B;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 24px;
  padding: calc(18px + var(--safe-top, 0px)) clamp(16px, 4vw, 48px) calc(22px + var(--safe-bottom, 0px));
  overflow-y: auto;
}

.scm__top {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}
.scm__brand {
  font-family: var(--font-sc-display);
  font-weight: 700;
  font-size: 24px;
}
.scm__actions { display: flex; gap: 10px; }
.scm__pill,
.scm__close {
  border: 2.5px solid #1F1D2B;
  box-shadow: 0 3px 0 #1F1D2B;
  border-radius: 999px;
  padding: 10px 18px;
  font-family: var(--font-sc-display);
  font-weight: 600;
  font-size: 14px;
  cursor: pointer;
  color: #1F1D2B;
  transition: transform 0.16s var(--sc-ease), box-shadow 0.16s ease;
}
.scm__pill { background: #8FCAF0; }
.scm__close { background: #F67499; }
.scm__pill:hover, .scm__close:hover { transform: translateY(-2px); box-shadow: 0 5px 0 #1F1D2B; }

.scm__grid {
  max-width: 1120px;
  width: 100%;
  margin: auto;
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 18px;
}

.scm__card {
  border: 2.5px solid #1F1D2B;
  box-shadow: 0 6px 0 #1F1D2B;
  border-radius: 22px;
  padding: 14px;
  display: grid;
  grid-template-columns: 140px minmax(0, 1fr);
  gap: 16px;
  align-items: center;
  text-align: left;
  cursor: pointer;
  color: #1F1D2B;
  transition: transform 0.22s var(--sc-ease), box-shadow 0.22s ease;
}
.scm__card:hover { transform: translate(-2px, -4px); box-shadow: 0 10px 0 #1F1D2B; }
.scm__thumb {
  aspect-ratio: 4 / 3;
  border-radius: 14px;
  overflow: hidden;
  border: 2px solid #1F1D2B;
  background: #FFF8F3;
}
.scm__thumb img { width: 100%; height: 100%; object-fit: cover; display: block; }
.scm__body { display: grid; gap: 4px; }
.scm__body strong { font-family: var(--font-sc-display); font-size: 22px; font-weight: 700; line-height: 1.05; }
.scm__body span { font-family: var(--font-sc-body); font-size: 13.5px; color: #3E3A52; line-height: 1.4; }

.scm__foot {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: 10px 20px;
  border-top: 2px solid rgba(31, 29, 43, 0.16);
  padding-top: 14px;
  font-family: var(--font-sc-mono);
  font-size: 12px;
}
.scm__foot a { color: #1F1D2B; font-weight: 600; text-decoration: underline; text-underline-offset: 4px; }

.menu-enter-active, .menu-leave-active { transition: opacity 0.28s ease, transform 0.35s cubic-bezier(0.34, 1.56, 0.64, 1); }
.menu-enter-from, .menu-leave-to { opacity: 0; transform: scale(0.96); }

@media (max-width: 760px) {
  .scm__grid { grid-template-columns: 1fr; }
  .scm__card { grid-template-columns: 96px minmax(0, 1fr); gap: 12px; }
  .scm__body strong { font-size: 18px; }
}
</style>
