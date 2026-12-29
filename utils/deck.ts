/**
 * The deck: every card on the site, in the order they are stacked, and where a
 * card stands at each depth. Shared by the deck itself and by the film page,
 * which grows out of the front card and folds back into it.
 */
import { ELEVATE_VIDEOS, type ElevateVideo } from '~/content/elevate-videos'

export type Group = 'originals' | 'mind-glitch' | 'about'
export interface Card { id: string; group: Group; title: string; note: string; film?: ElevateVideo; opens?: Group }

const films: Card[] = ELEVATE_VIDEOS.map((v) => ({ id: v.slug, group: v.series, title: v.title, note: (v.tracks.en ?? v.tracks.hi)!.duration, film: v }))

/** The card of a series. With films it opens onto them, one card each. Without, it turns over. */
function series(id: string, group: Group, title: string, empty: string, unit = 'film', lead = ''): Card {
  const n = films.filter((c) => c.group === group).length
  return n ? { id, group, title, note: `${lead}${n} ${unit}${n === 1 ? '' : 's'}`, opens: group } : { id, group, title, note: empty }
}

/** The deck you land on. */
export const CARDS: Card[] = [
  { id: 'ideas', group: 'about', title: 'I make ideas stick', note: 'Turn it over' },
  series('glitch', 'mind-glitch', 'Mind Glitch', 'Being remade'),
  series('poub', 'originals', 'Pigeons of U Block', 'Coming soon', 'episode', 'Original, '),
  { id: 'naveen', group: 'about', title: 'Naveen Jose', note: 'Turn it over' },
  { id: 'hello', group: 'about', title: 'Say hello', note: 'Turn it over' }
]

/** The cards dealt for a choice in the menu, or for an opened series. */
export const cardsFor = (id: 'all' | Group) => (id === 'all' ? CARDS : id === 'about' ? CARDS.filter((c) => c.group === id) : films.filter((c) => c.group === id))

const MENU: Array<{ id: 'all' | Group; label: string }> = [
  { id: 'all', label: 'All' },
  { id: 'originals', label: 'Originals' },
  { id: 'mind-glitch', label: 'Mind Glitch' },
  { id: 'about', label: 'About' }
]
/** A kind of film joins the menu with its first film. No films, no menu. */
export const FILTERS = films.length ? MENU.filter((m) => m.id === 'all' || m.id === 'about' || films.some((c) => c.group === m.id)) : []

/** Cards are 8:5. */
export const RATIO = 0.625

/** Card size and the top of the front card, for a window. */
export function measure(vw: number, vh: number) {
  const top = vh < 560 ? 58 : 84
  const foot = (vh < 560 ? 96 : 130) - (FILTERS.length ? 0 : 50)
  const room = vh - top - foot
  // The stack behind the front card is as tall as 1.12 cards.
  const w = Math.min(vw * 0.88, 680, room / 2.12 / RATIO)
  const h = w * RATIO
  const spare = Math.max(0, room - h * 2.12)
  return { w, h, x: (vw - w) / 2, y: top + h * 1.12 + spare * 0.55 }
}
