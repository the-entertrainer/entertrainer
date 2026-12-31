/**
 * What makes the little ones seem to watch you. One shared clock and one set of listeners:
 * they follow your finger, glance where you scroll or type, look at whoever is speaking,
 * and when nothing is happening they blink, look about and come back to you.
 */
interface One { el: SVGSVGElement; seen: boolean; blink: number; wander: number; busy: number }

const all = new Set<One>()
let clock = 0
let watcher: IntersectionObserver | null = null
let lastScroll = 0

const still = () => matchMedia('(prefers-reduced-motion: reduce)').matches || document.documentElement.dataset.reduceMotion === 'on'
const rand = (a: number, b: number) => a + Math.random() * (b - a)
const flash = (el: Element, name: string, ms: number) => { el.classList.add(name); setTimeout(() => el.classList.remove(name), ms) }

function gaze(o: One, x: number, y: number, lean: number, near = false) {
  o.el.style.setProperty('--lx', `${x.toFixed(1)}px`)
  o.el.style.setProperty('--ly', `${y.toFixed(1)}px`)
  o.el.style.setProperty('--lean', `${lean.toFixed(1)}deg`)
  o.el.classList.toggle('is-near', near)
}
/** Turn one of them toward a point on the screen. */
function aim(o: One, px: number, py: number, hold: number) {
  const box = o.el.getBoundingClientRect()
  const dx = px - box.x - box.width / 2, dy = py - box.y - box.height / 2
  const far = Math.hypot(dx, dy)
  const k = 1 / Math.max(far, 50)
  gaze(o, dx * k * 3.8, dy * k * 4.4, Math.max(-7, Math.min(7, dx / 30)), far < box.width * 1.2)
  o.busy = Date.now() + hold
}
const each = (fn: (o: One) => void) => { if (!still()) all.forEach((o) => o.seen && fn(o)) }

const point = (e: PointerEvent) => each((o) => aim(o, e.clientX, e.clientY, 1600))
const focus = (e: FocusEvent) => {
  const t = e.target as HTMLElement
  if (!t.matches?.('input, select, textarea')) return
  const box = t.getBoundingClientRect()
  each((o) => aim(o, box.x + box.width / 2, box.y + box.height / 2, 5000))
}
const scroll = (e: Event) => {
  const y = e.target instanceof Element ? e.target.scrollTop : window.scrollY
  const way = y > lastScroll ? 1 : -1
  lastScroll = y
  each((o) => { gaze(o, 0, way * 4, 0); o.busy = Date.now() + 700 })
}

/** A new line is being said: the others turn to listen. */
export function speaking(el: SVGSVGElement) {
  const box = el.getBoundingClientRect()
  each((o) => { if (o.el !== el) aim(o, box.x + box.width / 2, box.y + box.height / 2, 1900) })
}

function tick() {
  if (document.hidden) return
  const now = Date.now()
  each((o) => {
    if (now > o.blink) {
      flash(o.el, 'is-blink', 130)
      // Now and then a double blink, as people do.
      if (Math.random() < 0.18) setTimeout(() => flash(o.el, 'is-blink', 110), 260)
      o.blink = now + rand(1800, 5200)
    }
    if (now < o.busy || now < o.wander) return
    o.wander = now + rand(900, 2600)
    const dice = Math.random()
    if (dice < 0.5) gaze(o, 0, 0.6, 0, dice < 0.2) // straight at you
    else if (dice < 0.86) gaze(o, rand(-3.6, 3.6), rand(-2.5, 3), rand(-4, 4))
    else flash(o.el, dice < 0.93 ? 'is-wink' : 'is-fidget', 620)
  })
}

export function bringToLife(el: SVGSVGElement) {
  const one: One = { el, seen: false, blink: Date.now() + rand(400, 3000), wander: Date.now() + rand(600, 2000), busy: 0 }
  if (!all.size) {
    watcher = new IntersectionObserver((list) => list.forEach((x) => all.forEach((o) => { if (o.el === x.target) o.seen = x.isIntersecting })))
    window.addEventListener('pointermove', point, { passive: true })
    window.addEventListener('pointerdown', point, { passive: true })
    window.addEventListener('scroll', scroll, { passive: true, capture: true })
    window.addEventListener('focusin', focus)
    clock = window.setInterval(tick, 140)
  }
  all.add(one)
  watcher!.observe(el)
  const poke = () => { if (!still()) flash(el, 'is-poked', 650) }
  el.addEventListener('pointerdown', poke)
  return () => {
    el.removeEventListener('pointerdown', poke)
    watcher?.unobserve(el)
    all.delete(one)
    if (all.size) return
    window.removeEventListener('pointermove', point)
    window.removeEventListener('pointerdown', point)
    window.removeEventListener('scroll', scroll, { capture: true })
    window.removeEventListener('focusin', focus)
    window.clearInterval(clock)
    watcher?.disconnect()
  }
}
