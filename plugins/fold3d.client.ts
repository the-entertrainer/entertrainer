/**
 * Entertrainer 3D Fold & Smooth Momentum Engine (inspired by thefold.news).
 *
 * 1. Weighted inertial smooth scroll on desktop mouse-wheel (never hijacks
 *    native touch momentum, trackpad pinch-zoom, or inner scroll containers).
 * 2. Scroll-linked 3D sheet unfolding ([data-fold-sheet]) with live directional
 *    crease lighting coupled to the fold angle.
 * 3. Tactile 3D pointer-tilt + specular sheen on cards ([data-tilt-3d]).
 */
export default defineNuxtPlugin((nuxtApp) => {
  if (!import.meta.client) return

  const reduced = () =>
    window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'

  // ── 1. Smooth Inertial Wheel Momentum (desktop fine pointer only) ────────
  let targetY = window.scrollY
  let currentY = window.scrollY
  let wheelActive = false
  let rafId = 0

  function isScrollableAncestor(el: HTMLElement | null): boolean {
    let cur = el
    while (cur && cur !== document.body && cur !== document.documentElement) {
      const style = getComputedStyle(cur)
      const oy = style.overflowY
      if ((oy === 'auto' || oy === 'scroll') && cur.scrollHeight > cur.clientHeight + 2) {
        return true
      }
      cur = cur.parentElement
    }
    return false
  }

  function maxScrollY() {
    return Math.max(0, document.documentElement.scrollHeight - window.innerHeight)
  }

  function onWheel(e: WheelEvent) {
    if (reduced() || e.ctrlKey || e.metaKey) return
    // Only apply inertia to discrete/desktop wheels; ignore horizontal gestures
    if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) return
    if (isScrollableAncestor(e.target as HTMLElement | null)) return

    e.preventDefault()
    if (!wheelActive) {
      currentY = window.scrollY
      targetY = currentY
      wheelActive = true
    }
    // Normalize line/page wheel deltas
    const mult = e.deltaMode === 1 ? 32 : e.deltaMode === 2 ? window.innerHeight : 1
    targetY = Math.max(0, Math.min(maxScrollY(), targetY + e.deltaY * mult * 1.05))
    scheduleTick()
  }

  // Keep inertia target synced when user drags scrollbar, uses keyboard, or navigates
  function syncScroll() {
    if (!wheelActive) {
      currentY = window.scrollY
      targetY = currentY
    }
    updateFoldSheets()
  }

  // ── 2. Scroll-Linked 3D Sheet Unfolding ([data-fold-sheet]) ──────────────
  let sheets: HTMLElement[] = []

  function scanSheets() {
    sheets = Array.from(document.querySelectorAll<HTMLElement>('[data-fold-sheet]'))
    updateFoldSheets()
  }

  function updateFoldSheets() {
    if (!sheets.length) return
    const off = reduced()
    const vh = window.innerHeight || 800

    for (const el of sheets) {
      if (off) {
        el.style.setProperty('--fold-rx', '0deg')
        el.style.setProperty('--fold-z', '0px')
        el.style.setProperty('--fold-y', '0px')
        el.style.setProperty('--fold-scale', '1')
        el.style.setProperty('--fold-shade', '0')
        continue
      }

      const rect = el.getBoundingClientRect()
      // Progress as top edge rises from bottom of viewport (1) to settling near top (0)
      const enterStart = vh * 1.04
      const enterEnd = vh * 0.24
      const raw = (rect.top - enterEnd) / (enterStart - enterEnd)
      const p = Math.max(0, Math.min(1, raw))
      // Smooth ease-out curve so once inside the reading zone it locks dead-flat
      const eased = p * p * (3 - 2 * p)

      const rx = -eased * 13.5 // unfolds from -13.5deg into 0deg flat
      const tz = -eased * 44
      const ty = eased * 18
      const sc = 1 - eased * 0.028
      const shade = Math.min(0.75, eased * 0.85)

      el.style.setProperty('--fold-rx', `${rx.toFixed(2)}deg`)
      el.style.setProperty('--fold-z', `${tz.toFixed(1)}px`)
      el.style.setProperty('--fold-y', `${ty.toFixed(1)}px`)
      el.style.setProperty('--fold-scale', sc.toFixed(4))
      el.style.setProperty('--fold-shade', shade.toFixed(3))
    }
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
        // Silky Lenis-like exponential damping (0.115 per 60fps frame)
        currentY += diff * 0.115
        window.scrollTo(0, currentY)
        scheduleTick()
      }
    }
    updateFoldSheets()
  }

  function scheduleTick() {
    if (!rafId) rafId = requestAnimationFrame(tick)
  }

  // ── 3. Tactile 3D Pointer-Tilt Cards ([data-tilt-3d]) ────────────────────
  function bindTiltCards() {
    const finePointer = window.matchMedia?.('(hover: hover) and (pointer: fine)').matches
    if (!finePointer) return

    const cards = document.querySelectorAll<HTMLElement>('[data-tilt-3d]')
    cards.forEach((card) => {
      if (card.dataset.tiltBound === '1') return
      card.dataset.tiltBound = '1'

      card.addEventListener('pointerenter', () => {
        if (reduced()) return
        card.classList.add('is-tilting')
        card.style.setProperty('--tilt-z', '10px')
        card.style.setProperty('--tilt-glow', '1')
      })

      card.addEventListener('pointermove', (e: PointerEvent) => {
        if (reduced()) return
        const r = card.getBoundingClientRect()
        if (!r.width || !r.height) return
        const nx = (e.clientX - r.left) / r.width // 0..1
        const ny = (e.clientY - r.top) / r.height // 0..1
        const ry = (nx - 0.5) * 10 // -5..+5 deg
        const rx = (0.5 - ny) * 8  // -4..+4 deg
        card.style.setProperty('--tilt-rx', `${rx.toFixed(2)}deg`)
        card.style.setProperty('--tilt-ry', `${ry.toFixed(2)}deg`)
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

  // Initialize listeners
  const isTouch = window.matchMedia?.('(pointer: coarse)').matches
  if (!isTouch) {
    window.addEventListener('wheel', onWheel, { passive: false })
  }
  window.addEventListener('scroll', syncScroll, { passive: true })
  window.addEventListener('resize', () => {
    wheelActive = false
    updateFoldSheets()
  }, { passive: true })

  // Stop wheel inertia on direct pointer/key scroll overrides
  window.addEventListener('pointerdown', () => { wheelActive = false }, { passive: true })
  window.addEventListener('keydown', (e) => {
    if (['ArrowUp', 'ArrowDown', 'PageUp', 'PageDown', 'Home', 'End', ' '].includes(e.key)) {
      wheelActive = false
    }
  }, { passive: true })

  nuxtApp.hook('page:finish', () => {
    wheelActive = false
    currentY = window.scrollY
    targetY = currentY
    requestAnimationFrame(() => {
      scanSheets()
      bindTiltCards()
    })
  })

  // Initial scan on mount
  requestAnimationFrame(() => {
    scanSheets()
    bindTiltCards()
  })
})
