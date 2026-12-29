/**
 * A film page grows out of the front card and folds back into it. The sheet is
 * one element: it starts scaled to the card's width and clipped to its shape,
 * with the card's artwork laid over the player, then opens.
 */
import { RATIO, measure } from '~/utils/deck'

const quiet = () => window.matchMedia('(prefers-reduced-motion: reduce)').matches || document.documentElement.getAttribute('data-reduce-motion') === 'on'

function run(el: Element, back: boolean, done: () => void) {
  const sheet = el.querySelector?.<HTMLElement>('.ep__sheet')
  if (!sheet || quiet()) {
    if (!el.animate) return done()
    el.animate([{ opacity: back ? 1 : 0 }, { opacity: back ? 0 : 1 }], { duration: 160, fill: 'both' }).onfinish = done
    return
  }
  const card = measure(innerWidth, innerHeight)
  const box = sheet.getBoundingClientRect()
  const s = card.w / box.width
  const small = {
    transform: `translate(${card.x - box.left}px, ${card.y - box.top}px) scale(${s})`,
    clipPath: `inset(0 0 ${Math.max(0, box.height - box.width * RATIO)}px 0 round ${20 / s}px)`
  }
  const large = { transform: 'none', clipPath: 'inset(0 0 0px 0 round 26px)' }
  const time = { duration: back ? 560 : 820, easing: back ? 'cubic-bezier(0.5, 0, 0.12, 1)' : 'cubic-bezier(0.6, 0, 0.08, 1)', fill: 'both' as const }
  sheet.style.transformOrigin = '0 0'
  const main = sheet.animate(back ? [large, small] : [small, large], time)
  const art = sheet.querySelector<HTMLElement>('.ep__art')
  art?.animate(back ? [{ opacity: 0 }, { opacity: 1, offset: 0.4 }, { opacity: 1 }] : [{ opacity: 1 }, { opacity: 1, offset: 0.5 }, { opacity: 0 }], { duration: back ? 560 : 1050, fill: 'both' })
  el.querySelector('.ep__close')?.animate([{ opacity: back ? 1 : 0 }, { opacity: back ? 0 : 1 }], { duration: 260, delay: back ? 0 : 560, fill: 'both' })
  // The words and controls wait until the card has opened.
  sheet.querySelectorAll('.evp__bar, .ep__words').forEach((x) => x.animate([{ opacity: back ? 1 : 0 }, { opacity: back ? 0 : 1 }], { duration: back ? 140 : 480, delay: back ? 0 : 560, fill: 'both' }))
  main.onfinish = () => {
    if (!back) main.cancel()
    done()
  }
}

export const grow = {
  css: false,
  mode: undefined,
  onEnter: (el: Element, done: () => void) => run(el, false, done),
  onLeave: (el: Element, done: () => void) => run(el, true, done)
}
