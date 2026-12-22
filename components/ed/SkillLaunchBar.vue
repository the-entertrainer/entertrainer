<script setup lang="ts">
import type { LlmSkill } from '~/content/skills'

const props = defineProps<{ skill: LlmSkill }>()

const statusMsg = ref('')
let timer: ReturnType<typeof setTimeout> | undefined

function flash(msg: string) {
  statusMsg.value = msg
  clearTimeout(timer)
  timer = setTimeout(() => { statusMsg.value = '' }, 2800)
}

const encodedPrompt = computed(() => encodeURIComponent(props.skill.starterPrompt))
const claudeUrl = computed(() => `https://claude.ai/new?q=${encodedPrompt.value}`)
const chatgptUrl = computed(() => `https://chatgpt.com/?q=${encodedPrompt.value}`)
// Google AI Studio (Gemini) natively pre-populates the prompt via ?prompt=
const geminiUrl = computed(() => `https://aistudio.google.com/prompts/new_chat?prompt=${encodedPrompt.value}`)
const perplexityUrl = computed(() => `https://www.perplexity.ai/?q=${encodedPrompt.value}`)

async function copyPromptQuietly() {
  if (!import.meta.client) return
  try {
    await navigator.clipboard.writeText(props.skill.starterPrompt)
    flash('Prompt pre-filled in Gemini (also copied to clipboard)')
  } catch {
    // non-blocking
  }
}

async function copyStarterPrompt() {
  if (!import.meta.client) return
  try {
    await navigator.clipboard.writeText(props.skill.starterPrompt)
    flash('Starter prompt copied to clipboard')
  } catch {
    flash('Could not copy prompt')
  }
}

async function copyFullSkill() {
  if (!import.meta.client) return
  try {
    const text = await fetch(props.skill.skillPath).then((r) => r.text())
    await navigator.clipboard.writeText(text)
    flash('Full SKILL.md copied to clipboard')
  } catch {
    flash('Could not copy SKILL.md')
  }
}

onBeforeUnmount(() => clearTimeout(timer))
</script>

<template>
  <div class="slb">
    <p class="br-meta slb__label">Launch directly in your LLM</p>
    <div class="slb__llms">
      <a :href="claudeUrl" target="_blank" rel="noopener noreferrer" class="slb__llm slb__llm--primary">
        <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">
          <path d="M12 3l2.2 6.8L21 12l-6.8 2.2L12 21l-2.2-6.8L3 12l6.8-2.2z" fill="currentColor" />
        </svg>
        <span>Open in Claude</span>
      </a>
      <a :href="chatgptUrl" target="_blank" rel="noopener noreferrer" class="slb__llm">
        <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">
          <circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="1.9" />
          <path d="M8.5 12h7M12 8.5v7" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" />
        </svg>
        <span>Open in ChatGPT</span>
      </a>
      <a :href="geminiUrl" target="_blank" rel="noopener noreferrer" class="slb__llm" @click="copyPromptQuietly">
        <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">
          <path d="M12 2C12 8 16 12 22 12C16 12 12 16 12 22C12 16 8 12 2 12C8 12 12 8 12 2Z" fill="currentColor" />
        </svg>
        <span>Open in Gemini</span>
      </a>
      <a :href="perplexityUrl" target="_blank" rel="noopener noreferrer" class="slb__llm">
        <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">
          <circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="1.9" />
          <path d="M16 16l4.5 4.5" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" />
        </svg>
        <span>Perplexity</span>
      </a>
    </div>

    <div class="slb__utils">
      <button type="button" class="slb__util br-meta" @click="copyStarterPrompt">
        <svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true">
          <path d="M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" />
        </svg>
        <span>Copy Prompt</span>
      </button>
      <button type="button" class="slb__util br-meta" @click="copyFullSkill">
        <svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true">
          <rect x="9" y="9" width="11" height="11" rx="2" fill="none" stroke="currentColor" stroke-width="1.9" />
          <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1" fill="none" stroke="currentColor" stroke-width="1.9" />
        </svg>
        <span>Copy SKILL.md</span>
      </button>
      <a :href="skill.skillPath" :download="`${skill.slug}-SKILL.md`" class="slb__util br-meta">
        <svg viewBox="0 0 24 24" width="14" height="14" aria-hidden="true">
          <path d="M12 3v12m0 0l-4-4m4 4l4-4M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" />
        </svg>
        <span>Download SKILL.md</span>
      </a>
      <span v-if="statusMsg" class="slb__toast br-meta" role="status">{{ statusMsg }}</span>
    </div>
  </div>
</template>

<style scoped>
.slb { display: grid; gap: 10px; }
.slb__label { color: var(--br-sun, #FFD43B); margin: 0; }
.slb__llms { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }
.slb__llm {
  display: inline-flex; align-items: center; gap: 8px;
  min-height: 40px; padding: 0 14px; border-radius: 10px;
  border: 1px solid rgba(255, 255, 255, 0.24);
  background: rgba(255, 255, 255, 0.08);
  color: #FFFFFF; text-decoration: none;
  font: 700 13.5px/1 var(--font-ui); cursor: pointer;
  transition: transform 0.14s ease, background-color 0.14s ease, border-color 0.14s ease;
}
.slb__llm:hover { background: rgba(255, 255, 255, 0.16); border-color: #FFD43B; transform: translateY(-1px); }
.slb__llm--primary { background: #FFD43B; color: #161618; border-color: #FFD43B; }
.slb__llm--primary:hover { background: #FFE066; color: #161618; }
.slb__utils { display: flex; flex-wrap: wrap; align-items: center; gap: 10px; margin-top: 2px; }
.slb__util {
  display: inline-flex; align-items: center; gap: 6px;
  padding: 6px 10px; border-radius: 7px;
  border: 1px solid rgba(255, 255, 255, 0.2);
  background: transparent; color: rgba(255, 255, 255, 0.86);
  text-decoration: none; cursor: pointer;
}
.slb__util:hover { border-color: #FFD43B; color: #FFD43B; }
.slb__toast { color: #FFD43B; }
</style>
