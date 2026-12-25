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
    <p class="br-meta slb__label">Open in your AI tool</p>
    <div class="slb__llms">
      <a :href="claudeUrl" target="_blank" rel="noopener noreferrer" class="slb__llm slb__llm--primary">
        <span>Open in Claude</span>
        <EdSignalIcon name="external" />
      </a>
      <a :href="chatgptUrl" target="_blank" rel="noopener noreferrer" class="slb__llm">
        <span>Open in ChatGPT</span>
        <EdSignalIcon name="external" />
      </a>
      <a :href="geminiUrl" target="_blank" rel="noopener noreferrer" class="slb__llm" @click="copyPromptQuietly">
        <span>Open in Gemini</span>
        <EdSignalIcon name="external" />
      </a>
      <a :href="perplexityUrl" target="_blank" rel="noopener noreferrer" class="slb__llm">
        <span>Open in Perplexity</span>
        <EdSignalIcon name="external" />
      </a>
    </div>

    <div class="slb__utils">
      <button type="button" class="slb__util br-meta" @click="copyStarterPrompt">
        <EdSignalIcon name="word" />
        <span>Copy Prompt</span>
      </button>
      <button type="button" class="slb__util br-meta" @click="copyFullSkill">
        <EdSignalIcon name="word" />
        <span>Copy SKILL.md</span>
      </button>
      <a :href="skill.skillPath" :download="`${skill.slug}-SKILL.md`" class="slb__util br-meta">
        <EdSignalIcon name="arrow" />
        <span>Download SKILL.md</span>
      </a>
      <span v-if="statusMsg" class="slb__toast br-meta" role="status">{{ statusMsg }}</span>
    </div>
  </div>
</template>

<style scoped>
.slb { display: grid; gap: 12px; }
.slb__label { color: var(--accent-text); margin: 0; }
.slb__llms { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 10px; }
@media (max-width: 520px) { .slb__llms { grid-template-columns: 1fr; } }
.slb__llm {
  display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  min-height: var(--btn-h); padding: 0 16px; border-radius: var(--r-pill);
  border: 1px solid var(--line-strong);
  background: var(--surface);
  color: var(--ink); text-decoration: none;
  font: 700 13.5px/1 var(--font-ui); cursor: pointer;
  transition: transform 0.14s ease, background-color 0.14s ease, border-color 0.14s ease;
}
.slb__llm:hover { background: var(--paper-3); border-color: var(--ink); transform: translateY(-1px); }
.slb__llm :deep(.ps-icon) { width: 15px; height: 15px; }
.slb__llm--primary { background: var(--accent); color: var(--accent-ink); border-color: var(--accent); }
.slb__llm--primary:hover { background: var(--accent-strong); border-color: var(--accent-strong); color: var(--accent-ink); }
.slb__utils { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-top: 2px; }
.slb__util {
  display: inline-flex; align-items: center; gap: 6px;
  min-height: var(--btn-h); padding: 0 14px; border-radius: var(--r-pill);
  border: 1px solid var(--line);
  background: transparent; color: var(--ink-soft);
  text-decoration: none; cursor: pointer;
  transition: border-color 0.14s ease, color 0.14s ease, background-color 0.14s ease;
}
.slb__util :deep(.ps-icon) { width: 14px; height: 14px; }
.slb__util:hover { border-color: var(--ink); color: var(--ink); background: var(--surface); }
.slb__toast { color: var(--accent-text); }
@media (prefers-reduced-motion: reduce) { .slb__llm, .slb__util { transition: none; } }
html[data-reduce-motion="on"] .slb__llm,
html[data-reduce-motion="on"] .slb__util { transition: none; }
</style>
