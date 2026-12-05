/**
 * Lightweight Smooth Wheel Momentum & Subtle 3D Card Hover Tilt.
 * Native touch momentum is never intercepted.
 */
export default defineNuxtPlugin((nuxtApp) => {
  if (!import.meta.client) return

  const reduced = () =>
    window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'

  let targetY = window.scrollY
  let currentY = window.scrollY
  let wheelActive = false
  let rafId = 0

  function isScrollableAncestor(el: HTMLElement | null): boolean {
    let cur = el
    while (cur && cur !== document.body && cur !== document.documentElement) {
      const oy = getComputedStyle(cur).overflowY
      if ((oy === 'auto' || oy === 'scroll') && cur.scrollHeight > cur.clientHeight + 2) return true
      cur = cur.parentElement
    }
    return false
  }

  function onWheel(e: WheelEvent) {
    if (reduced() || e.ctrlKey || e.metaKey) return
    if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) return
    if (isScrollableAncestor(e.target as HTMLElement | null)) return
    e.preventDefault()
    if (!wheelActive) {
      currentY = window.scrollY
      targetY = currentY
      wheelActive = true
    }
    const mult = e.deltaMode === 1 ? 32 : e.deltaMode === 2 ? window.innerHeight : 1
    const max = Math.max(0, document.documentElement.scrollHeight - window.innerHeight)
    targetY = Math.max(0, Math.min(max, targetY + e.deltaY * mult * 1.05))
    if (!rafId) rafId = requestAnimationFrame(tick)
  }

  function tick() {
    rafId = 0
    if (!wheelActive) return
    const diff = targetY - currentY
    if (Math.abs(diff) < 0.45) {
      currentY = targetY
      window.scrollTo(0, currentY)
      wheelActive = false
    } else {
      currentY += diff * 0.115
      window.scrollTo(0, currentY)
      rafId = requestAnimationFrame(tick)
    }
  }

  const isTouch = window.matchMedia?.('(pointer: coarse)').matches
  if (!isTouch) window.addEventListener('wheel', onWheel, { passive: false })
  window.addEventListener('pointerdown', () => { wheelActive = false }, { passive: true })
  window.addEventListener('keydown', (e) => {
    if (['ArrowUp', 'ArrowDown', 'PageUp', 'PageDown', 'Home', 'End', ' '].includes(e.key)) wheelActive = false
  }, { passive: true })

  nuxtApp.hook('page:finish', () => {
    wheelActive = false
    currentY = window.scrollY
    targetY = currentY
  })
})
