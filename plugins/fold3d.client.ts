/**
 * Entertrainer 3D Fold, Smooth Momentum & CMYK Press-Print Engine.
 *
 * 1. Weighted inertial smooth scroll on desktop mouse-wheel (native touch untouched).
 * 2. Physical 3D paper unfold at the Page 1 FOLD crease ([data-fold-unfold]):
 *    unfolds from -54deg to 0deg as you scroll across the crease, then locks dead-flat.
 * 3. Scroll-triggered CMYK plate-snap ([data-cmyk-snap]) & CMYK ink-block print
 *    wipe ([data-ink-print]) as headlines and paragraphs enter the viewport.
 * 4. Tactile 3D pointer-tilt + specular sheen on figure plates ([data-tilt-3d]).
 */
export default defineNuxtPlugin((nuxtApp) => {
  if (!import.meta.client) return

  const reduced = () =>
    window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'

  // ── 1. Weighted Inertial Wheel Momentum (desktop only) ───────────────────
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

  function maxScrollY() {
    return Math.max(0, document.documentElement.scrollHeight - window.innerHeight)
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
    targetY = Math.max(0, Math.min(maxScrollY(), targetY + e.deltaY * mult * 1.05))
    scheduleTick()
  }

  // ── 2. Physical 3D FOLD Crease Unfold ([data-fold-unfold]) ───────────────
  let unfoldEls: HTMLElement[] = []

  function updateUnfold() {
    if (!unfoldEls.length) return
    const off = reduced()
    const vh = window.innerHeight || 800

    for (const el of unfoldEls) {
      if (off) {
        el.style.setProperty('--unfold-rx', '0deg')
        el.style.setProperty('--unfold-shade', '0')
        continue
      }
      const rect = el.getBoundingClientRect()
      // Unfolds smoothly as top crease rises from 95% viewport height to 48%, then locks dead-flat (0deg)!
      const start = vh * 0.96
      const end = vh * 0.46
      const raw = (rect.top - end) / (start - end)
      const p = Math.max(0, Math.min(1, raw))
      const eased = p * p * (3 - 2 * p)

      const rx = -eased * 52 // physical 3D unfold from -52deg to 0deg flat
      const shade = eased * 0.52
      el.style.setProperty('--unfold-rx', `${rx.toFixed(2)}deg`)
      el.style.setProperty('--unfold-shade', shade.toFixed(3))
    }
  }

  function syncScroll() {
    if (!wheelActive) {
      currentY = window.scrollY
      targetY = currentY
    }
    updateUnfold()
  }

  function tick() {
    rafId = 0
    if (wheelActive) {
      const diff = targetY - currentY
      if (Math.abs(diff) < 0.45) {
        currentY = targetY
        window.scrollTo(0, currentY)
        wheelActive = false
      } else {
        currentY += diff * 0.115
        window.scrollTo(0, currentY)
        scheduleTick()
      }
    }
    updateUnfold()
  }

  function scheduleTick() {
    if (!rafId) rafId = requestAnimationFrame(tick)
  }

  // ── 3. Scroll-Triggered CMYK Ink-Block Printing & Plate Snap ─────────────
  let printIO: IntersectionObserver | null = null

  function bindPressReveals() {
    printIO?.disconnect()
    const els = document.querySelectorAll<HTMLElement>('[data-ink-print], [data-cmyk-snap]')
    if (!els.length) return
    if (reduced()) {
      els.forEach((el) => el.classList.add('is-printed'))
      return
    }
    printIO = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-printed')
          printIO?.unobserve(entry.target)
        }
      }
    }, { rootMargin: '0px 0px 80px 0px', threshold: 0.01 })
    els.forEach((el) => printIO!.observe(el))
  }

  // ── 4. Tactile 3D Pointer-Tilt Plates ([data-tilt-3d]) ───────────────────
  function bindTiltCards() {
    const finePointer = window.matchMedia?.('(hover: hover) and (pointer: fine)').matches
    if (!finePointer) return
    document.querySelectorAll<HTMLElement>('[data-tilt-3d]').forEach((card) => {
      if (card.dataset.tiltBound === '1') return
      card.dataset.tiltBound = '1'
      card.addEventListener('pointerenter', () => {
        if (reduced()) return
        card.classList.add('is-tilting')
        card.style.setProperty('--tilt-z', '8px')
        card.style.setProperty('--tilt-glow', '1')
      })
      card.addEventListener('pointermove', (e: PointerEvent) => {
        if (reduced()) return
        const r = card.getBoundingClientRect()
        if (!r.width || !r.height) return
        const nx = (e.clientX - r.left) / r.width
        const ny = (e.clientY - r.top) / r.height
        card.style.setProperty('--tilt-rx', `${((0.5 - ny) * 6).toFixed(2)}deg`)
        card.style.setProperty('--tilt-ry', `${((nx - 0.5) * 7).toFixed(2)}deg`)
        card.style.setProperty('--mx', `${(nx * 100).toFixed(1)}%`)
        card.style.setProperty('--my', `${(ny * 100).toFixed(1)}%`)
      })
      card.addEventListener('pointerleave', () => {
        card.classList.remove('is-tilting')
        card.style.setProperty('--tilt-rx', '0deg')
        card.style.setProperty('--tilt-ry', '0deg')
        card.style.setProperty('--tilt-z', '0px')
        card.style.setProperty('--tilt-glow', '0')
      })
    })
  }

  function scanPage() {
    unfoldEls = Array.from(document.querySelectorAll<HTMLElement>('[data-fold-unfold]'))
    updateUnfold()
    bindPressReveals()
    bindTiltCards()
  }

  const isTouch = window.matchMedia?.('(pointer: coarse)').matches
  if (!isTouch) window.addEventListener('wheel', onWheel, { passive: false })
  window.addEventListener('scroll', syncScroll, { passive: true })
  window.addEventListener('resize', () => { wheelActive = false; updateUnfold() }, { passive: true })
  window.addEventListener('pointerdown', () => { wheelActive = false }, { passive: true })
  window.addEventListener('keydown', (e) => {
    if (['ArrowUp', 'ArrowDown', 'PageUp', 'PageDown', 'Home', 'End', ' '].includes(e.key)) wheelActive = false
  }, { passive: true })

  nuxtApp.hook('page:finish', () => {
    wheelActive = false
    currentY = window.scrollY
    targetY = currentY
    requestAnimationFrame(scanPage)
  })

  requestAnimationFrame(scanPage)
})
