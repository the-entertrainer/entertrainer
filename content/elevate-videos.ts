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
    slug: 'learn-better-prompting-in-60-seconds',
    title: 'Learn better prompting under 60 seconds',
    dek: 'Four peer-reviewed prompting techniques from Stanford, OpenAI, Meta AI, and CMU that double AI output quality in under a minute.',
    poster: '/videos/elevate/prompting-60s-poster.jpg',
    chapters: [
      { time: 0, label: 'The Search-Bar Trap' },
      { time: 6, label: 'Edges Beat Middle' },
      { time: 18, label: 'Contrastive Anchors' },
      { time: 28, label: 'Verify First' },
      { time: 38, label: 'Self-Refine Loop' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/prompting-60s-en.mp4',
        vtt: '/videos/elevate/prompting-60s-en.vtt',
        duration: '0:48'
      },
      hi: {
        label: 'Hindi',
        nativeLabel: 'हिन्दी',
        video: '/videos/elevate/prompting-60s-hi.mp4',
        vtt: '/videos/elevate/prompting-60s-hi.vtt',
        duration: '0:55'
      }
    }
  },
  {
    slug: 'how-claude-and-chatgpt-work',
    title: 'You know what Claude or ChatGPT is, but how do they work?',
    dek: 'Follow one real question — "Why is the sky blue?" — step by step through tokenization, embeddings, attention, and next-word prediction until the final reply appears.',
    poster: '/videos/elevate/how-llms-work-poster.jpg',
    chapters: [
      { time: 0, label: 'The Question' },
      { time: 17, label: 'Tokenization' },
      { time: 32, label: 'Embeddings' },
      { time: 48, label: 'Attention' },
      { time: 65, label: 'Building the Reply' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/how-llms-work-en.mp4',
        vtt: '/videos/elevate/how-llms-work-en.vtt',
        duration: '1:30'
      },
      hi: {
        label: 'Hindi',
        nativeLabel: 'हिन्दी',
        video: '/videos/elevate/how-llms-work-hi.mp4',
        vtt: '/videos/elevate/how-llms-work-hi.vtt',
        duration: '1:18'
      }
    }
  }
]

export function getElevateVideo(slug?: string): ElevateVideo {
  return ELEVATE_VIDEOS.find((v) => v.slug === slug) ?? ELEVATE_VIDEOS[0]!
}
