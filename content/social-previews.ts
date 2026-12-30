import { FILMS } from './films'

export const SITE_URL = 'https://www.entertrainer.in'

/** Drawn by scripts/build-share-art.mjs from the same art as the cards. */
const share = (name: string) => `${SITE_URL}/share/${name}.jpg`

export type SocialPreview = {
  key: string
  label: string
  title: string
  description: string
  image: string
  imageAlt: string
  type?: 'article' | 'website'
}

const episodeEntries: Record<string, SocialPreview> = Object.fromEntries(
  FILMS.map((ep) => [
    `/${ep.slug}`,
    {
      key: ep.slug,
      label: `${ep.seriesLabel} · Entertrainer`,
      title: `${ep.title} · Entertrainer`,
      description: ep.dek,
      image: share(ep.slug),
      imageAlt: ep.title,
      type: 'article' as const
    }
  ])
)

export const SOCIAL_PREVIEWS: Record<string, SocialPreview> = {
  '/': {
    key: 'home',
    label: 'Entertrainer',
    title: 'Entertrainer',
    description: 'Celebrating the complex human mind, through short films, learning design and a little philosophy.',
    image: share('home'),
    imageAlt: 'Entertrainer: a stack of bright cards, one for each film.'
  },
  '/astroclock': {
    key: 'astroclock',
    label: 'AstroClock · Entertrainer',
    title: 'AstroClock · Entertrainer',
    description: 'Your day by Vedic astrology, with the sky worked out properly and the honest truth about what it can tell you.',
    image: share('astroclock'),
    imageAlt: 'AstroClock'
  },
  ...episodeEntries
}

export function getSocialPreview(path: string): SocialPreview {
  const normalized = path.length > 1 ? path.replace(/\/+$/, '') : path
  const hit = SOCIAL_PREVIEWS[normalized]
  if (hit) return hit
  return SOCIAL_PREVIEWS['/']!
}
