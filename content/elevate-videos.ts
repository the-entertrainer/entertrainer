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
    slug: 'what-is-google-willow',
    title: 'Get to know what is Google Willow!',
    dek: 'How Google’s 105-qubit quantum chip solved a 10-septillion-year problem in under 5 minutes and broke quantum computing’s 30-year error curse.',
    poster: '/videos/elevate/google-willow-poster.jpg',
    chapters: [
      { time: 0, label: '5 Mins vs. 10 Septillion Yrs' },
      { time: 12, label: 'Bits vs. Qubits' },
      { time: 25, label: 'The 30-Year Curse' },
      { time: 37, label: 'Willow’s Breakthrough' },
      { time: 51, label: 'The Road Ahead' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/google-willow-en.mp4',
        vtt: '/videos/elevate/google-willow-en.vtt',
        duration: '1:04'
      },
      hi: {
        label: 'Hindi',
        nativeLabel: 'हिन्दी',
        video: '/videos/elevate/google-willow-hi.mp4',
        vtt: '/videos/elevate/google-willow-hi.vtt',
        duration: '0:53'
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
