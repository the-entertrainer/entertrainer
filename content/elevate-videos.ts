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
    slug: 'how-spacex-catches-starship',
    title: 'How SpaceX Catches a 20-Story Rocket Mid-Air!',
    dek: 'Watch how Starship’s Super Heavy booster steers through supersonic air with titanium grid fins, slams on its Raptor brakes, and gets snagged by Mechazilla’s steel chopsticks.',
    poster: '/videos/elevate/starship-catch-poster.jpg',
    chapters: [
      { time: 0, label: '20-Story Fall' },
      { time: 9, label: 'Grid-Fin Steering' },
      { time: 19, label: 'Raptor Hover-Slam' },
      { time: 29, label: 'Mechazilla Catch' },
      { time: 38, label: 'Why It Changes Space' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/starship-catch-en.mp4',
        vtt: '/videos/elevate/starship-catch-en.vtt',
        duration: '0:48'
      },
      hi: {
        label: 'Hindi',
        nativeLabel: 'हिन्दी',
        video: '/videos/elevate/starship-catch-hi.mp4',
        vtt: '/videos/elevate/starship-catch-hi.vtt',
        duration: '0:46'
      }
    }
  },
  {
    slug: 'how-gps-finds-you',
    title: 'How Does GPS Know Exactly Where You Are?',
    dek: 'Every time you open a map on your phone, 24 orbiting satellites—and Albert Einstein’s theory of relativity—keep your location from drifting 11 kilometers off target every day.',
    poster: '/videos/elevate/how-gps-works-poster.jpg',
    chapters: [
      { time: 0, label: '20,000 km Above' },
      { time: 9, label: 'Time = Distance' },
      { time: 19, label: 'Trilateration' },
      { time: 31, label: 'Einstein’s Hidden Twist' },
      { time: 42, label: '11 km Drift' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/how-gps-works-en.mp4',
        vtt: '/videos/elevate/how-gps-works-en.vtt',
        duration: '0:51'
      },
      hi: {
        label: 'Hindi',
        nativeLabel: 'हिन्दी',
        video: '/videos/elevate/how-gps-works-hi.mp4',
        vtt: '/videos/elevate/how-gps-works-hi.vtt',
        duration: '0:48'
      }
    }
  },
  {
    slug: 'how-nuclear-fusion-works',
    title: 'Why Aren’t We Using Nuclear Fusion Yet?',
    dek: 'How scientists heat hydrogen to 150 million degrees inside magnetic donut cages to recreate star power on Earth—and why one glass of seawater could match a barrel of oil.',
    poster: '/videos/elevate/nuclear-fusion-poster.jpg',
    chapters: [
      { time: 0, label: 'Fission vs. Fusion' },
      { time: 14, label: '150 Million °C' },
      { time: 27, label: 'The Magnetic Cage' },
      { time: 42, label: 'Net Energy Gain' },
      { time: 56, label: 'Power From Seawater' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/nuclear-fusion-en.mp4',
        vtt: '/videos/elevate/nuclear-fusion-en.vtt',
        duration: '1:09'
      },
      hi: {
        label: 'Hindi',
        nativeLabel: 'हिन्दी',
        video: '/videos/elevate/nuclear-fusion-hi.mp4',
        vtt: '/videos/elevate/nuclear-fusion-hi.vtt',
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
