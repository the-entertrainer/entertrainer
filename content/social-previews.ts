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
      label: 'Mind Glitch · Elevate',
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
      label: 'Empower · AI Skill',
      title: `${sk.name} · Entertrainer`,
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
    title: 'Entertrainer',
    description: 'Mind Glitch shorts, AI skills, and daily games.',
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
    label: 'Elevate · Mind Glitch',
    title: ELEVATE_VIDEOS[0]!.title,
    description: ELEVATE_VIDEOS[0]!.dek,
    image: `${SITE_URL}${ELEVATE_VIDEOS[0]!.poster}`,
    imageAlt: ELEVATE_VIDEOS[0]!.title
  },
  ...episodeEntries,
  '/empower': {
    key: 'empower',
    label: 'Empower',
    title: 'Empower · Entertrainer',
    description: 'Portable AI skills for Claude, ChatGPT, and Gemini.',
    image: `${SITE_URL}/og-card-2026d.png`,
    imageAlt: 'Entertrainer Empower — AI Skills.'
  },
  ...skillEntries,
  '/engage': {
    key: 'engage',
    label: 'Engage',
    title: 'Engage · Entertrainer',
    description: 'Play Stack, Word of the Day and Afterimage.',
    image: `${SITE_URL}/og-card-2026d.png`,
    imageAlt: 'Entertrainer Engage.'
  },
  '/engage/stack': {
    key: 'stack',
    label: 'Stack · Engage',
    title: 'Stack · Engage · Entertrainer',
    description: 'Tap to drop. Only the overlap stays.',
    image: `${SITE_URL}/og-card-2026d.png`,
    imageAlt: 'Stack 3D arcade game on Entertrainer.'
  },
  '/engage/afterimage': {
    key: 'afterimage',
    label: 'Afterimage · Engage',
    title: 'Afterimage · Engage · Entertrainer',
    description: 'Stare at the dot. See colours that are not there.',
    image: `${SITE_URL}/og-card-2026d.png`,
    imageAlt: 'Afterimage optical illusion on Entertrainer.'
  },
  '/colophon': {
    key: 'colophon',
    label: 'Colophon',
    title: 'Colophon · How this site is built',
    description: 'How Entertrainer is put together.',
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
