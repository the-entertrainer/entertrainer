/**
 * Global Overlay Stacking & Mutual-Exclusion Rule.
 *
 * Enforces two hard invariants across the entire app:
 * 1. Only ONE modal/overlay (Word of the Day, Settings, Search Index) may ever
 *    be open at a time — opening one automatically closes any other open modal.
 * 2. Whenever any overlay is active, `html[data-overlay-open="true"]` is set,
 *    which cleanly slides the bottom TabBar out of view and locks background
 *    scroll so no two overlays or chrome bars can ever obstruct or glitch.
 */
export default defineNuxtPlugin((nuxtApp) => {
  if (!import.meta.client) return

  const { panelOpen, closePanel } = useSiteSettings()
  const indexOpen = useState<boolean>('dp-index-open', () => false)
  const { open: wotdOpen, close: closeWotd } = useDailyWord()

  function syncOverlayLock() {
    const anyOpen = Boolean(panelOpen.value || indexOpen.value || wotdOpen.value)
    if (anyOpen) {
      document.documentElement.setAttribute('data-overlay-open', 'true')
      document.body.style.overflow = 'hidden'
    } else {
      document.documentElement.removeAttribute('data-overlay-open')
      document.body.style.overflow = ''
    }
  }

  watch(panelOpen, (isOpen) => {
    if (isOpen) {
      if (indexOpen.value) indexOpen.value = false
      if (wotdOpen.value) closeWotd()
    }
    syncOverlayLock()
  })

  watch(indexOpen, (isOpen) => {
    if (isOpen) {
      if (panelOpen.value) closePanel()
      if (wotdOpen.value) closeWotd()
    }
    syncOverlayLock()
  })

  watch(wotdOpen, (isOpen) => {
    if (isOpen) {
      if (panelOpen.value) closePanel()
      if (indexOpen.value) indexOpen.value = false
    }
    syncOverlayLock()
  })

  // Always close overlays cleanly on route navigation
  nuxtApp.hook('page:start', () => {
    if (panelOpen.value) closePanel()
    if (indexOpen.value) indexOpen.value = false
    if (wotdOpen.value) closeWotd()
    syncOverlayLock()
  })
})
