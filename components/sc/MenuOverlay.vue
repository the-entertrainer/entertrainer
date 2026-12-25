<script setup lang="ts">
const props = defineProps<{ open: boolean }>()
const emit = defineEmits<{ close: [] }>()
const { pop, hover, soundOn, toggleSound } = usePlayfulSfx()

const preview = ref('/art/art-rise.png')

const ITEMS = [
  { num: '00', label: 'Home', desc: 'Interactive illustrated studio room', to: '/', art: '/art/hero-mascot.png' },
  { num: '01', label: 'Mind Glitch', desc: 'Bilingual psychology films & ID notes', to: '/elevate', art: '/art/art-films.png' },
  { num: '02', label: 'Rise Studio', desc: 'Visual code block builder for Articulate Rise', to: '/empower#rise-studio', art: '/art/art-rise.png' },
  { num: '03', label: 'Cognitive Labs', desc: 'Four playable perception & memory experiments', to: '/engage', art: '/art/art-labs.png' },
  { num: '04', label: 'AI Skills', desc: 'Portable Markdown playbooks for any LLM', to: '/empower#portable-skills', art: '/art/art-skills.png' }
]

function go(to: string) {
  pop()
  emit('close')
  void navigateTo(to)
}
</script>

<template>
  <Transition name="scm">
    <div v-if="props.open" class="scm" role="dialog" aria-modal="true" aria-label="Site navigation">
      <div class="scm__top">
        <span class="scm__brand">entertrainer</span>
        <div class="scm__ctrl">
          <button type="button" class="scm__text-btn" @click="toggleSound">
            Sound {{ soundOn ? 'on' : 'off' }}
          </button>
          <button type="button" class="scm__text-btn scm__close" @click="pop(); emit('close')">
            Close
          </button>
        </div>
      </div>

      <div class="scm__body">
        <nav class="scm__list" aria-label="Chapters">
          <button
            v-for="item in ITEMS"
            :key="item.to"
            type="button"
            class="scm__row"
            @mouseenter="preview = item.art; hover()"
            @focus="preview = item.art"
            @click="go(item.to)"
          >
            <span class="scm__num">{{ item.num }}</span>
            <span class="scm__name">{{ item.label }}</span>
            <span class="scm__desc">{{ item.desc }}</span>
          </button>
        </nav>

        <div class="scm__preview" aria-hidden="true">
          <Transition name="artfade" mode="out-in">
            <img :key="preview" :src="preview" alt="" width="480" height="360" />
          </Transition>
        </div>
      </div>

      <div class="scm__foot">
        <a href="mailto:mail@entertrainer.in">mail@entertrainer.in</a>
        <a href="https://linkedin.com/in/entertrainer" target="_blank" rel="noopener noreferrer">LinkedIn</a>
        <span>~ Curiosity first ~</span>
      </div>
    </div>
  </Transition>
</template>

<style scoped>
.scm {
  position: fixed;
  inset: 0;
  z-index: 9000;
  background: #FDF4F5;
  color: #231C22;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: clamp(20px, 3.5vw, 34px) clamp(20px, 5vw, 56px) calc(24px + var(--safe-bottom, 0px));
  overflow-y: auto;
}

.scm__top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 16px;
}
.scm__brand { font-family: var(--font-sc-display); font-size: 20px; font-weight: 500; letter-spacing: -0.02em; }
.scm__ctrl { display: flex; align-items: center; gap: 20px; }
.scm__text-btn {
  border: 0; background: transparent; color: #231C22;
  font-family: var(--font-sc-body); font-size: 13.5px; cursor: pointer;
  opacity: 0.72; padding: 6px 2px;
}
.scm__text-btn:hover { opacity: 1; color: #C23B65; }
.scm__close { opacity: 1; font-weight: 600; border-bottom: 1.5px solid #231C22; }

.scm__body {
  max-width: 1120px;
  width: 100%;
  margin: auto;
  display: grid;
  grid-template-columns: minmax(0, 1.2fr) minmax(0, 0.8fr);
  gap: clamp(24px, 5vw, 64px);
  align-items: center;
  padding-block: 24px;
}

.scm__list { display: grid; border-top: 1px solid rgba(35, 28, 34, 0.14); }
.scm__row {
  border: 0;
  border-bottom: 1px solid rgba(35, 28, 34, 0.14);
  background: transparent;
  padding: clamp(14px, 2.2vw, 22px) 4px;
  display: grid;
  grid-template-columns: 36px auto minmax(0, 1fr);
  align-items: baseline;
  gap: 8px 18px;
  text-align: left;
  cursor: pointer;
  color: #231C22;
  transition: padding-inline 0.28s var(--sc-ease), color 0.2s ease;
}
.scm__row:hover { padding-inline: 14px 4px; color: #C23B65; }
.scm__num { font-family: var(--font-sc-mono); font-size: 11px; color: #C23B65; opacity: 0.8; }
.scm__name { font-family: var(--font-sc-display); font-size: clamp(24px, 3.6vw, 40px); font-weight: 500; line-height: 1.05; letter-spacing: -0.02em; }
.scm__desc { font-family: var(--font-sc-body); font-size: 13px; color: #655A63; justify-self: end; text-align: right; }

.scm__preview {
  display: grid;
  place-items: center;
  aspect-ratio: 4 / 3;
}
.scm__preview img {
  width: 100%;
  height: 100%;
  object-fit: contain;
  mix-blend-mode: multiply;
}

.scm__foot {
  display: flex; flex-wrap: wrap; justify-content: space-between; gap: 10px 24px;
  border-top: 1px solid rgba(35, 28, 34, 0.12);
  padding-top: 16px;
  font-family: var(--font-sc-mono);
  font-size: 11.5px;
  color: #655A63;
}
.scm__foot a { color: #231C22; text-decoration: none; border-bottom: 1px solid rgba(35, 28, 34, 0.28); }
.scm__foot a:hover { color: #C23B65; border-bottom-color: #C23B65; }

.scm-enter-active, .scm-leave-active { transition: opacity 0.34s ease; }
.scm-enter-from, .scm-leave-to { opacity: 0; }
.artfade-enter-active, .artfade-leave-active { transition: opacity 0.28s ease, transform 0.34s var(--sc-ease); }
.artfade-enter-from { opacity: 0; transform: scale(0.96); }
.artfade-leave-to { opacity: 0; transform: scale(1.02); }

@media (max-width: 820px) {
  .scm__body { grid-template-columns: 1fr; }
  .scm__preview { display: none; }
  .scm__row { grid-template-columns: 30px 1fr; }
  .scm__desc { grid-column: 2; justify-self: start; text-align: left; }
}
</style>
