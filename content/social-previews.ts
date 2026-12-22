import { ELEVATE_VIDEOS } from './elevate-videos'
import { LLM_SKILLS } from './skills'
import { FAMILY } from './family'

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

const familyEntries: Record<string, SocialPreview> = Object.fromEntries(
  FAMILY.map((m) => [
    m.href,
    {
      key: m.id,
      label: `${m.name} · ${m.kind === 'app' ? 'Empower' : 'Engage'}`,
      title: `${m.name} · Entertrainer`,
      description: m.line,
      image: `${SITE_URL}/og-card-2026d.png`,
      imageAlt: `${m.name} on Entertrainer.`,
      type: 'website' as const
    }
  ])
)

const extraEntries: Record<string, SocialPreview> = {
  '/engage/word-of-the-day': { key: 'word-of-the-day', label: 'Word of the Day · Engage', title: 'Word of the Day · Entertrainer', description: 'Put the letters in the right order to make today’s word. Use the clue to help you.', image: `${SITE_URL}/og-card-2026d.png`, imageAlt: 'Word of the Day on Entertrainer.' },
  '/lessons': { key: 'lessons', label: 'Lessons', title: 'Lessons · Entertrainer', description: 'Short lessons on learning, training and attention.', image: `${SITE_URL}/og-card-2026d.png`, imageAlt: 'Lessons on Entertrainer.' },
  '/courses/ai-atlas': { key: 'ai-atlas', label: 'Course', title: 'From No AI to Know AI · Entertrainer', description: 'Where AI came from and how prediction works.', image: `${SITE_URL}/og-card-2026d.png`, imageAlt: 'AI Atlas course on Entertrainer.' },
  '/instructional-design': { key: 'instructional-design', label: 'Course', title: 'How to make instructions people can actually follow', description: 'Instructional design, in four minutes.', image: `${SITE_URL}/og-card-2026d.png`, imageAlt: 'Instructional design course on Entertrainer.' },
  '/my-work/strong': { key: 'strong', label: 'My Work', title: 'Strong · Entertrainer', description: 'A ten-minute module on password strength.', image: `${SITE_URL}/og-card-2026d.png`, imageAlt: 'Strong module on Entertrainer.' },
  '/my-work/sewa-chronicles': { key: 'sewa-chronicles', label: 'My Work', title: 'The SEWA Chronicles · Entertrainer', description: 'Sixteen true stories from the resort floor, as comics.', image: `${SITE_URL}/og-card-2026d.png`, imageAlt: 'The SEWA Chronicles on Entertrainer.' },
  '/tools/better-emails': { key: 'better-emails', label: 'Tool', title: 'Better Emails · Entertrainer', description: 'Write clearer work emails.', image: `${SITE_URL}/og-card-2026d.png`, imageAlt: 'Better Emails tool on Entertrainer.' },
  '/tools/cadence': { key: 'cadence', label: 'Tool', title: 'Cadence · Entertrainer', description: 'Plan training with rhythm.', image: `${SITE_URL}/og-card-2026d.png`, imageAlt: 'Cadence tool on Entertrainer.' },
  '/tools/easymcq': { key: 'easymcq', label: 'Tool', title: 'EasyMCQ · Entertrainer', description: 'Build multiple-choice questions fast.', image: `${SITE_URL}/og-card-2026d.png`, imageAlt: 'EasyMCQ tool on Entertrainer.' },
  '/tools/storygen': { key: 'storygen', label: 'Tool', title: 'StoryGen · Entertrainer', description: 'Generate training stories.', image: `${SITE_URL}/og-card-2026d.png`, imageAlt: 'StoryGen tool on Entertrainer.' }
}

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
  '/engage/afterimage': {
    key: 'afterimage',
    label: 'Afterimage · Engage',
    title: 'Afterimage · Engage · Entertrainer',
    description: 'Stare at the red dot for one minute. Then you will see colours that are not really there.',
    image: `${SITE_URL}/og-card-2026d.png`,
    imageAlt: 'Afterimage, an eye trick with colour on Entertrainer.'
  },
  ...familyEntries,
  ...extraEntries,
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
    imageAlt: 'Entertrainer card: a yellow sun on cream paper.'
  }
}

export function getSocialPreviewByKey(key: string): SocialPreview | undefined {
  return Object.values(SOCIAL_PREVIEWS).find((preview) => preview.key === key)
}

export function getSocialImage(preview: SocialPreview): string {
  return preview.image ?? `${SITE_URL}/og-card-2026d.png`
}
