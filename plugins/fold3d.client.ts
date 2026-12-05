/**
 * Entertrainer Broadsheet Press Physics & Per-Word CMYK Ink-Slug Engine.
 *
 * 1. Weighted inertial smooth scroll on desktop mouse-wheel.
 * 2. Dual-sheet 3D FOLD crease ([data-fold-top] folds back while
 *    [data-fold-unfold] unfolds flat from behind it — exact 00:08 look).
 * 3. Per-word staggered CMYK ink-slug printing ([data-ink-print]): wraps words
 *    in tiny Cyan/Magenta/Yellow/Ink slug blocks that stamp rapidly into text
 *    word-by-word as each paragraph enters view (exact 00:11-00:13 look).
 * 4. Giant CMYK plate-snap numerals & headlines ([data-cmyk-snap]).
 */
export default defineNuxtPlugin((nuxtApp) => {
  if (!import.meta.client) return

  const reduced = () =>
    window.matchMedia?.('(prefers-reduced-motion: reduce)').matches ||
    document.documentElement.getAttribute('data-reduce-motion') === 'on'

  // ── 1. Smooth Inertial Wheel Momentum (desktop only) ─────────────────────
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

  // ── 2. Dual-Sheet 3D FOLD Crease Unfold (00:08) ──────────────────────────
  let foldTopEl: HTMLElement | null = null
  let unfoldEls: HTMLElement[] = []

  function updateFoldPhysics() {
    const off = reduced()
    const vh = window.innerHeight || 800

    for (const el of unfoldEls) {
      if (off) {
        el.style.setProperty('--unfold-rx', '0deg')
        el.style.setProperty('--unfold-shade', '0')
        if (foldTopEl) {
          foldTopEl.style.setProperty('--fold-top-rx', '0deg')
          foldTopEl.style.setProperty('--fold-top-sc', '1')
        }
        continue
      }
      const rect = el.getBoundingClientRect()
      const start = vh * 0.96
      const end = vh * 0.42
      const raw = (rect.top - end) / (start - end)
      const p = Math.max(0, Math.min(1, raw))
      const eased = p * p * (3 - 2 * p)

      // Bottom half unfolds from -54deg -> 0deg flat
      el.style.setProperty('--unfold-rx', `${(-eased * 54).toFixed(2)}deg`)
      el.style.setProperty('--unfold-shade', (eased * 0.55).toFixed(3))

      // Top half subtly tilts backward ONLY during the active crease crossing (0.15 < p < 0.85)
      if (foldTopEl) {
        const bell = Math.sin(p * Math.PI)
        foldTopEl.style.setProperty('--fold-top-rx', `${(bell * 14).toFixed(2)}deg`)
        foldTopEl.style.setProperty('--fold-top-sc', (1 - bell * 0.045).toFixed(4))
      }
    }
  }

  function syncScroll() {
    if (!wheelActive) {
      currentY = window.scrollY
      targetY = currentY
    }
    updateFoldPhysics()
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
    updateFoldPhysics()
  }

  function scheduleTick() {
    if (!rafId) rafId = requestAnimationFrame(tick)
  }

  // ── 3. Per-Word Staggered CMYK Ink-Slug Printing (00:11-00:13) ───────────
  const SLUG_COLORS = ['var(--cyan)', 'var(--magenta)', 'var(--yellow)', 'var(--ink)']
  let printIO: IntersectionObserver | null = null

  function splitWordsForInkPrint(el: HTMLElement) {
    if (el.dataset.inkSplit === '1') return
    el.dataset.inkSplit = '1'
    const text = (el.textContent || '').trim()
    if (!text) return
    const words = text.split(/\s+/)
    el.textContent = ''
    words.forEach((word, i) => {
      const sp = document.createElement('span')
      sp.className = 'ink-w'
      sp.textContent = word
      const delay = Math.min(480, i * 18)
      sp.style.setProperty('--slug-d', `${delay}ms`)
      sp.style.setProperty('--slug-c', SLUG_COLORS[i % SLUG_COLORS.length])
      el.appendChild(sp)
    })
  }

  function bindPressReveals() {
    printIO?.disconnect()
    const printEls = document.querySelectorAll<HTMLElement>('[data-ink-print]')
    const snapEls = document.querySelectorAll<HTMLElement>('[data-cmyk-snap], .cmyk-step')

    if (reduced()) {
      printEls.forEach((el) => el.classList.add('is-printed'))
      snapEls.forEach((el) => el.classList.add('is-printed'))
      return
    }

    printEls.forEach(splitWordsForInkPrint)

    printIO = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-printed')
          printIO?.unobserve(entry.target)
        }
      }
    }, { rootMargin: '0px 0px 60px 0px', threshold: 0.05 })

    printEls.forEach((el) => printIO!.observe(el))
    snapEls.forEach((el) => printIO!.observe(el))
  }

  function scanPage() {
    foldTopEl = document.querySelector<HTMLElement>('[data-fold-top]')
    unfoldEls = Array.from(document.querySelectorAll<HTMLElement>('[data-fold-unfold]'))
    updateFoldPhysics()
    bindPressReveals()
  }

  const isTouch = window.matchMedia?.('(pointer: coarse)').matches
  if (!isTouch) window.addEventListener('wheel', onWheel, { passive: false })
  window.addEventListener('scroll', syncScroll, { passive: true })
  window.addEventListener('resize', () => { wheelActive = false; updateFoldPhysics() }, { passive: true })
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
