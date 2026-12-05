import { ELEVATE_VIDEOS } from './elevate-videos'
import { LLM_SKILLS } from './skills'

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
      label: 'Elevate · Animated Explainer',
      title: ep.title,
      description: ep.dek,
      image: `${SITE_URL}${ep.poster}`,
      imageAlt: ep.title,
      type: 'article' as const
    }
  ])
)

const skillEntries: Record<string, SocialPreview> = Object.fromEntries(
  LLM_SKILLS.map((sk) => [
    `/empower/${sk.slug}`,
    {
      key: sk.slug,
      label: `Empower · ${sk.tier}`,
      title: `${sk.name} · Any LLM Skill`,
      description: sk.tagline,
      image: `${SITE_URL}/og-card-2026d.png`,
      imageAlt: `${sk.name} skill on Entertrainer`,
      type: 'website' as const
    }
  ])
)

export const SOCIAL_PREVIEWS: Record<string, SocialPreview> = {
  '/': {
    key: 'home',
    label: 'Entertrainer',
    title: 'Learning people actually remember',
    description: 'If it doesn’t hold attention, it can’t transfer knowledge. Animated explainers, universal LLM skills, and Stack by Naveen Jose.',
    image: `${SITE_URL}/og-card-2026d.png`,
    imageAlt: 'Entertrainer card: a yellow sun on cream paper.'
  },
  '/about': {
    key: 'about',
    label: 'About Me',
    title: 'About Me · Naveen Jose',
    description: 'Naveen Jose on growing up in Kerala, Club Mahindra, The SEWA Chronicles, and building Entertrainer.',
    image: `${SITE_URL}/about/naveen-portrait.jpg`,
    imageAlt: 'Portrait of Naveen Jose on cream paper.'
  },
  '/elevate': {
    key: 'elevate',
    label: 'Elevate',
    title: ELEVATE_VIDEOS[0]!.title,
    description: ELEVATE_VIDEOS[0]!.dek,
    image: `${SITE_URL}${ELEVATE_VIDEOS[0]!.poster}`,
    imageAlt: ELEVATE_VIDEOS[0]!.title
  },
  ...episodeEntries,
  '/empower': {
    key: 'empower',
    label: 'Empower',
    title: 'Skills for any LLM · Entertrainer',
    description: 'Portable skills for Claude, ChatGPT, Gemini, and Perplexity — launch any skill in one tap.',
    image: `${SITE_URL}/og-card-2026d.png`,
    imageAlt: 'Entertrainer Empower — Any LLM Skills.'
  },
  ...skillEntries,
  '/engage': {
    key: 'engage',
    label: 'Engage',
    title: 'Stack · Engage · Entertrainer',
    description: 'Tap to drop each sliding block. Only the overlap stays. A 3D WebGL arcade on Entertrainer.',
    image: `${SITE_URL}/og-card-2026d.png`,
    imageAlt: 'Entertrainer Engage — Stack.'
  },
  '/engage/stack': {
    key: 'stack',
    label: 'Stack · Engage',
    title: 'Stack · Engage · Entertrainer',
    description: 'Tap to drop. Only the overlap stays. A 3D stacking arcade on Entertrainer.',
    image: `${SITE_URL}/og-card-2026d.png`,
    imageAlt: 'Stack 3D arcade game on Entertrainer.'
  },
  '/colophon': {
    key: 'colophon',
    label: 'Colophon',
    title: 'Colophon · How this site is built',
    description: 'How Entertrainer is put together: Nuxt, Dawn Press design system, and open-source typefaces.',
    image: `${SITE_URL}/og-card-2026d.png`
  }
}

export function getSocialPreview(path: string): SocialPreview {
  const normalized = path.length > 1 ? path.replace(/\/+$/, '') : path
  return SOCIAL_PREVIEWS[normalized] ?? SOCIAL_PREVIEWS['/']!
}

export function getSocialPreviewByKey(key: string): SocialPreview | undefined {
  return Object.values(SOCIAL_PREVIEWS).find((preview) => preview.key === key)
}

export function getSocialImage(preview: SocialPreview): string {
  return preview.image ?? `${SITE_URL}/og-card-2026d.png`
}
