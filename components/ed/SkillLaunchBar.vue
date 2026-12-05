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
const geminiUrl = computed(() => `https://aistudio.google.com/prompts/new_chat?prompt=${encodedPrompt.value}`)
const perplexityUrl = computed(() => `https://www.perplexity.ai/?q=${encodedPrompt.value}`)

async function copyPromptQuietly() {
  if (!import.meta.client) return
  try {
    await navigator.clipboard.writeText(props.skill.starterPrompt)
    flash('Prompt pre-filled in Gemini (also copied)')
  } catch {
    // non-blocking
  }
}

async function copyStarterPrompt() {
  if (!import.meta.client) return
  try {
    await navigator.clipboard.writeText(props.skill.starterPrompt)
    flash('Starter prompt copied')
  } catch {
    flash('Could not copy prompt')
  }
}

async function copyFullSkill() {
  if (!import.meta.client) return
  try {
    const text = await fetch(props.skill.skillPath).then((r) => r.text())
    await navigator.clipboard.writeText(text)
    flash('Full SKILL.md copied')
  } catch {
    flash('Could not copy SKILL.md')
  }
}

onBeforeUnmount(() => clearTimeout(timer))
</script>

<template>
  <div class="slb">
    <p class="slb__label">Launch directly in your LLM</p>
    <div class="slb__llms">
      <a :href="claudeUrl" target="_blank" rel="noopener noreferrer" class="slb__llm slb__llm--primary">
        <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">
          <path d="M12 3l2.2 6.8L21 12l-6.8 2.2L12 21l-2.2-6.8L3 12l6.8-2.2z" fill="currentColor" />
        </svg>
        <span>Open in Claude</span>
      </a>
      <a :href="chatgptUrl" target="_blank" rel="noopener noreferrer" class="slb__llm">
        <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">
          <circle cx="12" cy="12" r="8.5" fill="none" stroke="currentColor" stroke-width="2" />
          <path d="M8.5 12h7M12 8.5v7" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
        </svg>
        <span>Open in ChatGPT</span>
      </a>
      <a :href="geminiUrl" target="_blank" rel="noopener noreferrer" class="slb__llm" @click="copyPromptQuietly">
        <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">
          <path d="M12 2C12 8 16 12 22 12C16 12 12 16 12 22C12 16 8 12 2 12C8 12 12 8 12 2Z" fill="currentColor" />
        </svg>
        <span>Open in Gemini</span>
      </a>
      <a :href="perplexityUrl" target="_blank" rel="noopener noreferrer" class="slb__llm">
        <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true">
          <circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="2" />
          <path d="M16 16l4.5 4.5" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
        </svg>
        <span>Perplexity</span>
      </a>
    </div>

    <div class="slb__utils">
      <button type="button" class="slb__util" @click="copyStarterPrompt">
        <span>Copy Prompt</span>
      </button>
      <button type="button" class="slb__util" @click="copyFullSkill">
        <span>Copy SKILL.md</span>
      </button>
      <a :href="skill.skillPath" :download="`${skill.slug}-SKILL.md`" class="slb__util">
        <span>Download SKILL.md</span>
      </a>
      <span v-if="statusMsg" class="slb__toast" role="status">{{ statusMsg }}</span>
    </div>
  </div>
</template>

<style scoped>
.slb { display: grid; gap: 10px; }
.slb__label {
  margin: 0;
  font: 700 10.5px/1.2 var(--font-mono);
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--muted);
}
.slb__llms { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 8px; }
.slb__llm {
  display: inline-flex;
  align-items: center;
  gap: 7px;
  min-height: 36px;
  padding: 0 12px;
  justify-content: center;
  border: 1px solid var(--ink);
  background: var(--fold-paper);
  color: var(--ink);
  text-decoration: none;
  font: 700 12px/1 var(--font-ui);
  letter-spacing: 0.02em;
  text-transform: uppercase;
  cursor: pointer;
  transition: background-color 0.14s ease, color 0.14s ease;
}
.slb__llm:hover {
  background: #ffd43b;
  color: #2d2926;
  border-color: #2d2926;
}
.slb__llm--primary {
  background: var(--ink);
  color: var(--fold-paper);
}
.slb__llm--primary:hover {
  background: #ffd43b;
  color: #2d2926;
  border-color: #2d2926;
}
.slb__utils { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; }
.slb__util {
  display: inline-flex;
  align-items: center;
  padding: 5px 9px;
  border: 1px solid var(--fold-rule);
  background: transparent;
  color: var(--ink);
  text-decoration: none;
  font: 600 10.5px/1 var(--font-mono);
  letter-spacing: 0.06em;
  text-transform: uppercase;
  cursor: pointer;
}
.slb__util:hover { border-color: var(--ink); background: var(--fold-paper-shade); }
.slb__toast {
  font: 700 10.5px/1 var(--font-mono);
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--ink);
}
</style>
