/**
 * The deck: every card on the site, in the order they are stacked, and where a
 * card stands at each depth. Shared by the deck itself and by the film page,
 * which grows out of the front card and folds back into it.
 */
import { FILMS, MIND_SERIES, type Film } from '~/content/films'

/** `originals` is a kind of series, and holds their cards. `pigeons` is one opened: its episodes. */
export type Group = 'originals' | 'pigeons' | 'mind' | 'about'
/** `page` is a card that grows into something other than a film. */
export interface Card { id: string; group: Group | 'astroclock'; title: string; note: string; film?: Film; opens?: Group; page?: boolean; updated: string }

/** The hand a film is dealt in. */
export const handOf = (v: Film): Group => (v.series === 'originals' ? 'pigeons' : v.series)

/** The latest in front. Films that went up together keep the later episode in front. */
const newestFirst = (a: Card, b: Card) => Date.parse(b.updated) - Date.parse(a.updated) || (b.film?.episode ?? 0) - (a.film?.episode ?? 0)

const films: Card[] = FILMS.map((v) => ({ id: v.slug, updated: v.updated, group: handOf(v), title: v.title, note: (v.tracks.en ?? v.tracks.hi)!.duration, film: v })).sort(newestFirst)

/** For cards with nothing new to show: they stay at the back. */
const LONG_AGO = '2000-01-01T00:00Z'

/** The card of a series. With films it opens onto them, one card each, and is as new as its newest. Without, it turns over. */
function series(id: string, group: Group, opens: Group, title: string, empty: string, unit = 'film', lead = ''): Card {
  const inside = films.filter((c) => c.group === opens), n = inside.length
  return n ? { id, group, title, note: `${lead}${n} ${unit}${n === 1 ? '' : 's'}`, opens, updated: inside[0]!.updated } : { id, group, title, note: empty, updated: LONG_AGO }
}

/** The deck you land on, newest first. Change AstroClock's `updated` when it gets something new. */
const DECK: Card[] = [
  series('poub', 'originals', 'pigeons', 'Pigeons of U Block', 'Coming soon', 'episode', 'Original, '),
  series('mind', 'mind', 'mind', MIND_SERIES, 'Being remade'),
  { id: 'astroclock', group: 'astroclock', title: 'AstroClock', note: 'Your day in the sky', page: true, updated: '2026-12-31T08:54Z' },
  films.find((c) => c.id === 'naveen')!,
  { id: 'hello', group: 'about', title: 'Say hello', note: 'Turn it over', updated: LONG_AGO }
]
export const CARDS: Card[] = DECK.sort(newestFirst)

/** The cards dealt for a choice in the menu, or for an opened series. */
export const cardsFor = (id: 'all' | Group) => (id === 'all' ? CARDS : id === 'about' || id === 'originals' ? CARDS.filter((c) => c.group === id) : films.filter((c) => c.group === id))

const MENU: Array<{ id: 'all' | Group; label: string }> = [
  { id: 'all', label: 'All' },
  { id: 'originals', label: 'Originals' },
  { id: 'mind', label: MIND_SERIES },
  { id: 'about', label: 'About' }
]
/** A kind of film joins the menu with its first film. No films, no menu. */
export const FILTERS = films.length ? MENU.filter((m) => m.id === 'all' || CARDS.some((c) => c.group === m.id && (c.opens || m.id === 'about'))) : []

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
