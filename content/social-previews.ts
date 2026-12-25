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
    imageAlt: 'Entertrainer social preview card.'
  },
  '/elevate': {
    key: 'elevate',
    label: 'Elevate · Mind Glitch',
    title: 'Elevate · Mind Glitch · Entertrainer',
    description: 'Bilingual 3D psychology shorts in English and Hindi on how attention, memory, and judgment work.',
    image: `${SITE_URL}${ELEVATE_VIDEOS[0]!.poster}`,
    imageAlt: 'Mind Glitch shorts on Entertrainer Elevate'
  },
  ...episodeEntries,
  '/empower': {
    key: 'empower',
    label: 'Empower',
    title: 'Empower · Entertrainer',
    description: 'Portable AI skills for Claude, ChatGPT, and Gemini.',
    image: `${SITE_URL}/og-card-2026d.png`,
    imageAlt: 'Entertrainer Empower: AI skills'
  },
  ...skillEntries,
  '/engage': {
    key: 'engage',
    label: 'Engage',
    title: 'Engage · Entertrainer',
    description: 'Pick a game to play. Stack blocks, find today’s word, try an eye trick, or let us read your mind.',
    image: `${SITE_URL}/og-card-2026d.png`,
    imageAlt: 'Entertrainer Engage.'
  },
  '/engage/stack': {
    key: 'stack',
    label: 'Stack · Engage',
    title: 'Stack · Engage · Entertrainer',
    description: 'Tap to drop each block. Only the part that lands on the tower stays. Stack as high as you can.',
    image: `${SITE_URL}/og-card-2026d.png`,
    imageAlt: 'Stack, a block stacking game on Entertrainer.'
  },
  '/engage/word-of-the-day': {
    key: 'word-of-the-day',
    label: 'Word of the Day · Engage',
    title: 'Word of the Day · Entertrainer',
    description: 'Put the letters in the right order to make today’s word. Use the clue to help you.',
    image: `${SITE_URL}/og-card-2026d.png`,
    imageAlt: 'Word of the Day on Entertrainer.'
  },
  '/engage/afterimage': {
    key: 'afterimage',
    label: 'Afterimage · Engage',
    title: 'Afterimage · Engage · Entertrainer',
    description: 'Stare at the red dot for one minute. Then you will see colours that are not really there.',
    image: `${SITE_URL}/og-card-2026d.png`,
    imageAlt: 'Afterimage, an eye trick with colour on Entertrainer.'
  },
  '/engage/read-my-mind': {
    key: 'read-my-mind',
    label: 'Mind Reader · Engage',
    title: 'Mind Reader · Engage · Entertrainer',
    description: 'Think of a number from 10 to 99. We will show you the picture you are looking at.',
    image: `${SITE_URL}/og-card-2026d.png`,
    imageAlt: 'Mind Reader, a number trick on Entertrainer.'
  }
}

export function getSocialPreview(path: string): SocialPreview {
  const normalized = path.length > 1 ? path.replace(/\/+$/, '') : path
  const hit = SOCIAL_PREVIEWS[normalized]
  if (hit) return hit
  const slug = normalized.split('/').filter(Boolean).pop() ?? ''
  const name = slug.replace(/-/g, ' ').replace(/\b\w/g, (c) => c.toUpperCase())
  return {
    key: slug || 'home',
    label: 'Entertrainer',
    title: name ? `${name} · Entertrainer` : 'Entertrainer',
    description: 'Mind Glitch shorts, AI skills, and daily games.',
    image: `${SITE_URL}/og-card-2026d.png`,
    imageAlt: 'Entertrainer social preview card.'
  }
}

export function getSocialPreviewByKey(key: string): SocialPreview {
  const hit = Object.values(SOCIAL_PREVIEWS).find((entry) => entry.key === key)
  return hit ?? SOCIAL_PREVIEWS['/']!
}

export function getSocialImage(preview: SocialPreview): string {
  return preview.image || `${SITE_URL}/api/social-card/${encodeURIComponent(preview.key)}.png`
}
