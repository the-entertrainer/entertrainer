/**
 * The site index for the command palette (Ctrl/Cmd+K or "/").
 * Built strictly from the content visible on the live site:
 * Mind Glitch shorts (Elevate), AI skills (Empower), and games (Engage).
 */
import { MIND_GLITCH_VIDEOS } from '~/content/elevate-videos'
import { LLM_SKILLS } from '~/content/skills'

export type IndexKind = 'Page' | 'Video' | 'Skill' | 'Game'

export interface IndexEntry {
  id: string
  kind: IndexKind
  title: string
  hint: string
  href: string
  /** Extra words that should match, never shown. */
  keywords?: string
}

const PAGES: IndexEntry[] = [
  { id: 'p-home', kind: 'Page', title: 'Home', hint: 'Mind Glitch shorts, AI skills, and daily games', href: '/' },
  { id: 'p-elevate', kind: 'Page', title: 'Elevate', hint: `Mind Glitch · ${MIND_GLITCH_VIDEOS.length} Shorts · EN / हिन्दी`, href: '/elevate', keywords: 'videos shorts psychology mind glitch hindi english' },
  { id: 'p-empower', kind: 'Page', title: 'Empower', hint: `${LLM_SKILLS.length} AI Skills for Claude, ChatGPT & Gemini`, href: '/empower', keywords: 'ai skills prompts claude chatgpt gemini tools' },
  { id: 'p-engage', kind: 'Page', title: 'Engage', hint: 'Play a one-minute game, right here', href: '/engage', keywords: 'games play puzzle arcade' }
]

const GAMES: IndexEntry[] = [
  { id: 'g-stack', kind: 'Game', title: 'Stack', hint: 'Tap to drop each block. Stack as high as you can.', href: '/engage/stack', keywords: '3d arcade tower blocks' },
  { id: 'g-wotd', kind: 'Game', title: 'Word of the Day', hint: 'Put the letters in order to make today’s word.', href: '/engage/word-of-the-day', keywords: 'daily puzzle scramble vocabulary word' },
  { id: 'g-afterimage', kind: 'Game', title: 'Afterimage', hint: 'Stare at the red dot. See colours that are not there.', href: '/engage/afterimage', keywords: 'optical illusion colour eye trick voice dot' },
  { id: 'g-mind-reader', kind: 'Game', title: 'Mind Reader', hint: 'Think of a number from 10 to 99. We will know your picture.', href: '/engage/read-my-mind', keywords: 'number trick magic symbol game' }
]

export function siteIndex(): IndexEntry[] {
  const videos: IndexEntry[] = MIND_GLITCH_VIDEOS.map((v, idx) => ({
    id: `v-${v.slug}`,
    kind: 'Video',
    title: v.title,
    hint: `Mind Glitch · EP ${String(idx + 1).padStart(2, '0')} · ${v.tracks.en.duration}`,
    href: `/elevate/${v.slug}`,
    keywords: `${v.dek} mind glitch video short hindi english`
  }))
  const skills: IndexEntry[] = LLM_SKILLS.map((s) => ({
    id: `s-${s.slug}`,
    kind: 'Skill',
    title: s.name,
    hint: s.tagline,
    href: `/empower/${s.slug}`,
    keywords: `ai skill prompt claude chatgpt gemini ${s.name}`
  }))
  return [...PAGES, ...videos, ...skills, ...GAMES]
}

/** Small fuzzy score: whole-word and prefix hits beat scattered letters. */
export function scoreEntry(e: IndexEntry, q: string): number {
  const query = q.trim().toLowerCase()
  if (!query) return 1
  const title = e.title.toLowerCase()
  const rest = `${e.hint} ${e.keywords || ''} ${e.kind}`.toLowerCase()
  let score = 0
  for (const word of query.split(/\s+/)) {
    if (title.startsWith(word)) score += 10
    else if (new RegExp(`\\b${word.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}`).test(title)) score += 7
    else if (title.includes(word)) score += 5
    else if (rest.includes(word)) score += 2
    else return 0
  }
  return score
}
