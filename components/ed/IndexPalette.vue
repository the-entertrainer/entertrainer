<script setup lang="ts">
/**
 * The Index: a command palette for the whole publication.
 * Ctrl/Cmd+K anywhere (except the studios that own that shortcut), or "/"
 * on chrome pages when no field has focus. Accessible combobox: the input
 * owns focus, arrow keys move aria-activedescendant, Enter opens, Escape
 * closes and returns focus to whatever opened it.
 */
import { siteIndex, scoreEntry, type IndexEntry } from '~/content/site-index'

const open = useState<boolean>('dp-index-open', () => false)
const route = useRoute()
const router = useRouter()
const query = ref('')
const active = ref(0)
const input = ref<HTMLInputElement | null>(null)
const listEl = ref<HTMLElement | null>(null)
let opener: HTMLElement | null = null

const all = siteIndex()
const results = computed<IndexEntry[]>(() => {
  const q = query.value
  if (!q.trim()) return all
  return all
    .map(e => ({ e, s: scoreEntry(e, q) }))
    .filter(x => x.s > 0)
    .sort((a, b) => b.s - a.s)
    .slice(0, 12)
    .map(x => x.e)
})

watch(results, () => { active.value = 0 })

const ownsShortcut = computed(() => false)
const isBare = computed(() => false)

function isTyping(el: Element | null) {
  if (!el) return false
  const tag = el.tagName
  return tag === 'INPUT' || tag === 'TEXTAREA' || tag === 'SELECT' || (el as HTMLElement).isContentEditable
}

watch(open, async (isOpen) => {
  if (isOpen) {
    if (!opener) opener = document.activeElement as HTMLElement | null
    query.value = ''
    active.value = 0
    document.documentElement.setAttribute('data-overlay-open', 'true')
    playPress('tap')
    await nextTick()
    input.value?.focus()
  } else {
    document.documentElement.removeAttribute('data-overlay-open')
  }
})

async function show() {
  opener = document.activeElement as HTMLElement | null
  open.value = true
}
function hide(restore = true) {
  open.value = false
  if (restore) opener?.focus?.()
  opener = null
}

function onGlobalKey(e: KeyboardEvent) {
  if (open.value) {
    if (e.key === 'Escape') {
      e.preventDefault()
      hide()
    }
    return
  }
  if ((e.key === 'k' || e.key === 'K') && (e.metaKey || e.ctrlKey) && !e.altKey) {
    if (ownsShortcut.value) return
    e.preventDefault()
    void show()
  } else if (e.key === '/' && !e.metaKey && !e.ctrlKey && !e.altKey && !isBare.value && !ownsShortcut.value && !isTyping(document.activeElement)) {
    e.preventDefault()
    void show()
  }
}

function onInputKey(e: KeyboardEvent) {
  const n = results.value.length
  if (e.key === 'ArrowDown') { e.preventDefault(); if (n) active.value = (active.value + 1) % n; scrollActive() }
  else if (e.key === 'ArrowUp') { e.preventDefault(); if (n) active.value = (active.value - 1 + n) % n; scrollActive() }
  else if (e.key === 'Home' && e.ctrlKey) { e.preventDefault(); active.value = 0; scrollActive() }
  else if (e.key === 'End' && e.ctrlKey) { e.preventDefault(); active.value = Math.max(0, n - 1); scrollActive() }
  else if (e.key === 'Enter') { e.preventDefault(); const r = results.value[active.value]; if (r) go(r) }
  else if (e.key === 'Escape') { e.preventDefault(); hide() }
  else if (e.key === 'Tab') { e.preventDefault() }
}

function scrollActive() {
  nextTick(() => listEl.value?.querySelector('[aria-selected="true"]')?.scrollIntoView({ block: 'nearest' }))
}

function go(entry: IndexEntry) {
  hide(false)
  playPress('page')
  if (entry.href.startsWith('/dialogue')) window.location.assign(entry.href)
  else void router.push(entry.href)
}

watch(() => route.fullPath, () => { if (open.value) hide(false) })

onMounted(() => window.addEventListener('keydown', onGlobalKey))
onBeforeUnmount(() => window.removeEventListener('keydown', onGlobalKey))

const optId = (e: IndexEntry) => `dp-index-opt-${e.id}`
</script>

<template>
  <Teleport to="body">
    <Transition name="dp-index">
      <div v-if="open" class="dpx" role="presentation" @click.self="hide()">
        <div class="dpx__panel" role="dialog" aria-modal="true" aria-labelledby="dpx-title">
          <h2 id="dpx-title" class="dp-sr">Search Entertrainer</h2>
          <div class="dpx__field">
            <EdSignalIcon name="search" />
            <input
              ref="input"
              v-model="query"
              class="dpx__input"
              type="text"
              role="combobox"
              aria-autocomplete="list"
              aria-expanded="true"
              aria-controls="dpx-list"
              :aria-activedescendant="results[active] ? optId(results[active]) : undefined"
              placeholder="Search films, series, languages"
              autocomplete="off"
              spellcheck="false"
              @keydown="onInputKey"
            >
            <button type="button" class="dpx__close" aria-label="Close search" @click="hide()">Esc</button>
          </div>
          <ul id="dpx-list" ref="listEl" class="dpx__list" role="listbox" aria-label="Results">
            <li
              v-for="(r, i) in results"
              :id="optId(r)"
              :key="r.id"
              role="option"
              class="dpx__opt"
              :aria-selected="i === active"
              @mousemove="active = i"
              @click="go(r)"
            >
              <span class="dpx__kind">{{ r.kind }}</span>
              <span class="dpx__text">
                <strong class="dpx__title">{{ r.title }}</strong>
                <span class="dpx__hint">{{ r.hint }}</span>
              </span>
              <span class="dpx__go" aria-hidden="true">Open</span>
            </li>
          </ul>
          <p v-if="!results.length" class="dpx__empty" role="status">
            Nothing matches “{{ query }}”. Try <em>mind</em>, <em>shark</em>, <em>willow</em>, or <em>mythos</em>.
          </p>
          <p class="dpx__foot" aria-hidden="true">
            <span><kbd>↑</kbd><kbd>↓</kbd> move</span><span><kbd>Enter</kbd> open</span><span><kbd>Ctrl</kbd><kbd>K</kbd> or <kbd>/</kbd> anywhere</span>
          </p>
          <p class="dp-sr" role="status" aria-live="polite">{{ results.length }} results</p>
        </div>
      </div>
    </Transition>
  </Teleport>
</template>

<style scoped>
.dpx {
  position: fixed;
  inset: 0;
  z-index: calc(var(--z-overlay) + 30);
  display: grid;
  justify-items: center;
  align-items: start;
  padding: max(10vh, 56px) 16px 24px;
  background: var(--backdrop);
  backdrop-filter: blur(8px);
  -webkit-backdrop-filter: blur(8px);
}
.dpx__panel {
  width: min(640px, 100%);
  max-height: min(560px, 78dvh);
  display: flex;
  flex-direction: column;
  background: var(--surface-elevated);
  color: var(--ink);
  border: 1px solid var(--line-strong);
  border-radius: var(--r-card);
  box-shadow: var(--shadow-overlay);
  overflow: hidden;
}
.dpx__field {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 18px;
  border-bottom: 1px solid var(--line);
}
.dpx__field :deep(.ps-icon) { width: 20px; height: 20px; flex: none; color: var(--muted); }
.dpx__input {
  flex: 1;
  min-width: 0;
  min-height: 44px;
  border: 0;
  background: transparent;
  color: var(--ink);
  font: 500 20px/1.2 var(--font-display);
  letter-spacing: -.015em;
}
.dpx__input::placeholder { color: var(--muted); }
.dpx__input:focus-visible { outline: none; box-shadow: none; }
.dpx__close, .dpx__foot kbd {
  font: 500 10.5px/1 var(--font-mono);
  padding: 6px 10px;
  min-height: 32px;
  border: 1px solid var(--line-strong);
  border-radius: 6px;
  color: var(--muted);
  background: var(--surface);
  cursor: pointer;
}
.dpx__close:hover {
  color: var(--ink);
  border-color: var(--ink);
}
.dpx__list { list-style: none; margin: 0; padding: 8px; overflow-y: auto; }
.dpx__opt {
  display: grid;
  grid-template-columns: 68px minmax(0, 1fr) auto;
  align-items: center;
  gap: 12px;
  min-height: 52px;
  padding: 8px 12px;
  border-radius: var(--r-media);
  cursor: pointer;
}
.dpx__opt[aria-selected="true"] { background: var(--accent); color: var(--accent-ink); }
.dpx__kind {
  justify-self: start;
  font: 600 10px/1 var(--font-mono);
  letter-spacing: .1em;
  text-transform: uppercase;
  padding: 4px 8px;
  border: 1px solid currentColor;
  border-radius: var(--r-pill);
}
.dpx__text { display: grid; gap: 2px; min-width: 0; }
.dpx__title { font: 600 16px/1.2 var(--font-display); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.dpx__hint { font-size: 13px; line-height: 1.3; color: var(--muted); overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.dpx__opt[aria-selected="true"] .dpx__hint { color: color-mix(in srgb, var(--accent-ink) 78%, transparent); }
.dpx__go { font: 500 11px/1 var(--font-mono); letter-spacing: .08em; text-transform: uppercase; opacity: 0; }
.dpx__opt[aria-selected="true"] .dpx__go { opacity: 1; }
.dpx__empty { margin: 0; padding: 20px; color: var(--muted); }
.dpx__foot {
  display: flex; flex-wrap: wrap; gap: 8px 18px;
  margin: 0; padding: 10px 18px;
  border-top: 1px solid var(--line);
  font: 500 11px/1.6 var(--font-mono); color: var(--muted);
}
.dpx__foot kbd { padding: 2rem 5rem; margin-right: 3rem; }
@media (max-width: 560px) {
  .dpx { padding-top: var(--space-21); }
  .dpx__opt { grid-template-columns: minmax(0, 1fr); gap: 4rem; }
  .dpx__go { display: none; }
  .dpx__foot { display: none; }
}

.dp-index-enter-active { transition: opacity 180ms var(--ease-out); }
.dp-index-enter-active .dpx__panel { transition: transform 320ms var(--ease-stamp), opacity 180ms var(--ease-out); }
.dp-index-leave-active { transition: opacity 120ms var(--ease-exit); }
.dp-index-enter-from { opacity: 0; }
.dp-index-enter-from .dpx__panel { transform: translateY(-8rem) scale(.98); opacity: 0; }
.dp-index-leave-to { opacity: 0; }
@media (prefers-reduced-motion: reduce) {
  .dp-index-enter-active, .dp-index-enter-active .dpx__panel, .dp-index-leave-active { transition: opacity 100ms linear; }
  .dp-index-enter-from .dpx__panel { transform: none; }
}
html[data-reduce-motion="on"] .dp-index-enter-from .dpx__panel { transform: none; }
</style>
