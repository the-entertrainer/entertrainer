import { ELEVATE_VIDEOS } from '~/content/elevate-videos'

export type IndexKind = 'Page' | 'Video'

export interface IndexEntry {
  id: string
  kind: IndexKind
  title: string
  hint: string
  href: string
  keywords?: string
}

export function siteIndex(): IndexEntry[] {
  const home: IndexEntry = {
    id: 'p-home',
    kind: 'Page',
    title: 'Videos',
    hint: `${ELEVATE_VIDEOS.length} films and explainers`,
    href: '/',
    keywords: 'home videos films shorts mind glitch explainers'
  }
  const videos: IndexEntry[] = ELEVATE_VIDEOS.map((v, idx) => ({
    id: `v-${v.slug}`,
    kind: 'Video',
    title: v.title,
    hint: `${v.seriesLabel} · ${String(idx + 1).padStart(2, '0')} · ${v.tracks.en.duration}${v.tracks.hi ? ' · EN / हिन्दी' : ''}`,
    href: `/elevate/${v.slug}`,
    keywords: `${v.dek} ${v.seriesLabel} video short film ${v.tracks.hi ? 'hindi english' : 'english'}`
  }))
  return [home, ...videos]
}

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
