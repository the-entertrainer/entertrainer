export type VideoLang = 'en' | 'hi'

export interface VideoTrack {
  label: string
  nativeLabel: string
  video: string
  vtt: string
  duration: string
}

export interface ElevateVideo {
  slug: string
  title: string
  dek: string
  poster: string
  chapters: { time: number; label: string }[]
  tracks: Record<VideoLang, VideoTrack>
}

export const ELEVATE_VIDEOS: ElevateVideo[] = [
  {
    slug: 'how-claude-and-chatgpt-work',
    title: 'You know what Claude or ChatGPT is, but how do they work?',
    dek: 'Tokens, vector space, attention spotlights, and next-word prediction — animated inside the machine, with real-time captions in English and Hindi.',
    poster: '/videos/elevate/how-llms-work-poster.jpg',
    chapters: [
      { time: 0, label: 'The Illusion' },
      { time: 17, label: 'Tokenization' },
      { time: 34, label: 'Vector Space' },
      { time: 52, label: 'Attention' },
      { time: 68, label: 'Next-Token Wheel' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/how-llms-work-en.mp4',
        vtt: '/videos/elevate/how-llms-work-en.vtt',
        duration: '1:28'
      },
      hi: {
        label: 'Hindi',
        nativeLabel: 'हिन्दी',
        video: '/videos/elevate/how-llms-work-hi.mp4',
        vtt: '/videos/elevate/how-llms-work-hi.vtt',
        duration: '1:24'
      }
    }
  }
]

export function getElevateVideo(slug?: string): ElevateVideo {
  return ELEVATE_VIDEOS.find((v) => v.slug === slug) ?? ELEVATE_VIDEOS[0]!
}
