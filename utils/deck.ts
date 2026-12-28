/**
 * The deck: every card on the site, in the order they are stacked, and where a
 * card stands at each depth. Shared by the deck itself and by the film page,
 * which grows out of the front card and folds back into it.
 */
import { ELEVATE_VIDEOS, type ElevateVideo } from '~/content/elevate-videos'

export type Group = 'mind-glitch' | 'shorts' | 'about'
export interface Card { id: string; group: Group; title: string; note: string; film?: ElevateVideo; dark: boolean }

const film = (slug: string, dark: boolean): Card => {
  const v = ELEVATE_VIDEOS.find((x) => x.slug === slug)!
  return { id: slug, group: v.series, title: v.title, note: v.tracks.en.duration, film: v, dark }
}

export const CARDS: Card[] = [
  { id: 'ideas', group: 'about', title: 'I make ideas stick', note: 'Turn it over', dark: true },
  film('mind-glitch-zeigarnik-effect', false),
  film('google-willow-quantum-chip', true),
  film('mind-glitch-spotlight-effect', true),
  film('sharks-older-than-trees', false),
  { id: 'naveen', group: 'about', title: 'Naveen Jose', note: 'Turn it over', dark: true },
  film('mind-glitch-bamboo-principle', true),
  film('mythos-short', true),
  film('mind-glitch-dunning-kruger', false),
  { id: 'hello', group: 'about', title: 'Say hello', note: 'Turn it over', dark: false },
  film('mind-glitch-sunk-cost-fallacy', true)
]

export const FILTERS: Array<{ id: 'all' | Group; label: string }> = [
  { id: 'all', label: 'All' },
  { id: 'mind-glitch', label: 'Mind Glitch' },
  { id: 'shorts', label: 'Shorts' },
  { id: 'about', label: 'About' }
]

/** Cards are 8:5. */
export const RATIO = 0.625

/** Card size and the top of the front card, for a window. */
export function measure(vw: number, vh: number) {
  const top = vh < 560 ? 58 : 84
  const foot = vh < 560 ? 96 : 130
  const room = vh - top - foot
  // The stack behind the front card is as tall as 1.12 cards.
  const w = Math.min(vw * 0.88, 680, room / 2.12 / RATIO)
  const h = w * RATIO
  const spare = Math.max(0, room - h * 2.12)
  return { w, h, x: (vw - w) / 2, y: top + h * 1.12 + spare * 0.55 }
}
