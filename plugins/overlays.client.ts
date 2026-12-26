/**
 * Global Overlay Stacking & Mutual-Exclusion Rule.
 *
 * Ensures only one overlay (Settings or Search Index) is open at a time,
 * and locks background scroll whenever one is active.
 */
export default defineNuxtPlugin((nuxtApp) => {
  if (!import.meta.client) return

  const { panelOpen, closePanel } = useSiteSettings()
  const indexOpen = useState<boolean>('dp-index-open', () => false)

  function syncOverlayLock() {
    const anyOpen = Boolean(panelOpen.value || indexOpen.value)
    if (anyOpen) {
      document.documentElement.setAttribute('data-overlay-open', 'true')
      document.body.style.overflow = 'hidden'
    } else {
      document.documentElement.removeAttribute('data-overlay-open')
      document.body.style.overflow = ''
    }
  }

  watch(panelOpen, (isOpen) => {
    if (isOpen && indexOpen.value) indexOpen.value = false
    syncOverlayLock()
  })

  watch(indexOpen, (isOpen) => {
    if (isOpen && panelOpen.value) closePanel()
    syncOverlayLock()
  })

  nuxtApp.hook('page:start', () => {
    if (panelOpen.value) closePanel()
    if (indexOpen.value) indexOpen.value = false
    syncOverlayLock()
  })
})
