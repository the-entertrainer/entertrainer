<script setup lang="ts">
useSeoMeta({
  title: 'Empower · Any LLM Skills · Entertrainer',
  description: 'Portable skills for Claude, ChatGPT, and Gemini — starting with master-chief, a Microsoft Writing Style Guide editorial skill.',
  ogTitle: 'Empower · Any LLM Skills',
  ogDescription: 'Portable skills for any LLM, from basic to advanced.'
})

const copied = ref(false)
async function copySkill() {
  if (!import.meta.client) return
  try {
    const text = await fetch('/skills/master-chief/SKILL.md').then((r) => r.text())
    await navigator.clipboard.writeText(text)
    copied.value = true
    setTimeout(() => { copied.value = false }, 2000)
  } catch { /* ignore */ }
}

const tiers = [
  { level: '01 · Basic', title: 'Foundations', desc: 'Clear prompting and reliable first-pass answers.' },
  { level: '02 · Intermediate', title: 'Editorial & Workflows', desc: 'Style guides, document polish, and critique.' },
  { level: '03 · Advanced', title: 'Agent Systems', desc: 'Multi-step skills, audits, and tool pipelines.' }
]
</script>

<template>
  <div class="emp">
    <div class="emp__wrap">
      <header class="emp__head">
        <span class="br-meta emp__kicker">Empower · Any LLM Skills</span>
        <h1 class="emp__title br-display">Skills for any LLM.</h1>
        <p class="emp__dek">Portable skill files for Claude, ChatGPT, and Gemini.</p>
      </header>

      <!-- Featured Skill: master-chief -->
      <article class="emp__feat">
        <div class="emp__feat-top">
          <span class="br-meta emp__badge">Editorial · Microsoft Style Guide</span>
          <span class="br-meta emp__lvl-tag">Live</span>
        </div>
        <h2 class="emp__feat-title br-display">master-chief</h2>
        <p class="emp__feat-desc">Edits any text or document to the latest Microsoft Writing Style Guide—warm, bias-free, scannable, and layout-safe. Asks your preferences before editing.</p>
        <div class="emp__actions">
          <button type="button" class="fx-btn fx-btn--sun emp__btn" @click="copySkill">
            <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">
              <rect x="9" y="9" width="11" height="11" rx="2" fill="none" stroke="currentColor" stroke-width="2" />
              <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1" fill="none" stroke="currentColor" stroke-width="2" />
            </svg>
            <span>{{ copied ? 'Copied SKILL.md' : 'Copy Skill' }}</span>
          </button>
          <a href="/skills/master-chief/SKILL.md" download="SKILL.md" class="fx-btn fx-btn--ghost emp__btn emp__btn--dl">
            <svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true">
              <path d="M12 3v12m0 0l-4-4m4 4l4-4M4 17v2a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-2" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" />
            </svg>
            <span>Download</span>
          </a>
        </div>
      </article>

      <!-- Compact Roadmap Strip -->
      <div class="emp__tiers">
        <article v-for="t in tiers" :key="t.level" class="emp__tier">
          <span class="br-meta emp__lvl">{{ t.level }}</span>
          <h3 class="emp__name br-display">{{ t.title }}</h3>
          <p class="emp__sum">{{ t.desc }}</p>
        </article>
      </div>
    </div>
  </div>
</template>

<style scoped>
.emp { background: var(--paper); color: var(--ink); padding: 18px var(--hub-gutter, 16px) 84px; }
.emp__wrap { max-width: 960px; margin: 0 auto; display: grid; gap: 16px; }
.emp__kicker { color: var(--accent-text); display: block; margin-bottom: 6px; }
.emp__title { font-size: clamp(32px, 5.2vw, 58px); margin: 0; line-height: 0.96; }
.emp__dek { margin: 8px 0 0; font: 400 15px/1.45 var(--font-ui); color: var(--muted); }

.emp__feat {
  padding: 20px; border-radius: 16px;
  background: var(--br-ink); color: var(--br-paper);
  display: grid; gap: 10px;
}
.emp__feat-top { display: flex; justify-content: space-between; align-items: center; gap: 10px; }
.emp__badge { color: var(--br-sun); }
.emp__lvl-tag { padding: 3px 8px; border-radius: 999px; background: rgba(255, 212, 59, 0.16); color: var(--br-sun); }
.emp__feat-title { font-size: clamp(26px, 4vw, 38px); margin: 0; color: var(--br-paper); }
.emp__feat-desc { margin: 0; font: 400 14.5px/1.5 var(--font-ui); color: rgba(247, 241, 228, 0.8); max-width: 56ch; }
.emp__actions { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 6px; }
.emp__btn { min-height: 40px; padding: 0 16px; font-size: 14px; }
.emp__btn--dl { color: var(--br-paper); border-color: rgba(247, 241, 228, 0.32); }

.emp__tiers { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 10px; }
@media (max-width: 720px) { .emp__tiers { grid-template-columns: 1fr; } }
.emp__tier {
  padding: 14px 16px; border-radius: 12px;
  background: var(--paper-2); border: 1px solid var(--line);
  display: grid; gap: 4px;
}
.emp__lvl { color: var(--accent-text); }
.emp__name { font-size: 19px; margin: 0; }
.emp__sum { margin: 0; font: 400 13.5px/1.4 var(--font-ui); color: var(--muted); }
</style>
