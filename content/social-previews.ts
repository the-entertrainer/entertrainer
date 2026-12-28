import { ELEVATE_VIDEOS } from './elevate-videos'

export const SITE_URL = 'https://www.entertrainer.in'

export type SocialPreview = {
  key: string
  label: string
  title: string
  description: string
  image?: string
  imageAlt?: string
  type?: 'article' | 'website'
}

const episodeEntries: Record<string, SocialPreview> = Object.fromEntries(
  ELEVATE_VIDEOS.map((ep) => [
    `/elevate/${ep.slug}`,
    {
      key: ep.slug,
      label: `${ep.seriesLabel} · Entertrainer`,
      title: `${ep.title} · Entertrainer`,
      description: ep.dek,
      image: `${SITE_URL}${ep.poster}`,
      imageAlt: ep.title,
      type: 'article' as const
    }
  ])
)

export const SOCIAL_PREVIEWS: Record<string, SocialPreview> = {
  '/': {
    key: 'home',
    label: 'Entertrainer',
    title: 'Entertrainer · Videos',
    description: 'Short psychology films, explainers, and animated shorts by Naveen Jose.',
    image: `${SITE_URL}/og-card-cream.png`,
    imageAlt: 'Entertrainer: I make ideas stick. An illustration of Naveen Jose.'
  },
  ...episodeEntries
}

export function getSocialPreview(path: string): SocialPreview {
  const normalized = path.length > 1 ? path.replace(/\/+$/, '') : path
  const hit = SOCIAL_PREVIEWS[normalized]
  if (hit) return hit
  return SOCIAL_PREVIEWS['/']!
}

export function getSocialPreviewByKey(key: string): SocialPreview {
  const hit = Object.values(SOCIAL_PREVIEWS).find((entry) => entry.key === key)
  return hit ?? SOCIAL_PREVIEWS['/']!
}

export function getSocialImage(preview: SocialPreview): string {
  return preview.image || `${SITE_URL}/api/social-card/${encodeURIComponent(preview.key)}.png`
}
