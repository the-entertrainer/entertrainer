export type VideoLang = 'en' | 'hi'
export type ElevateSeriesId = 'mind-glitch'

export interface VideoTrack {
  label: string
  nativeLabel: string
  video: string
  vtt: string
  duration: string
}

export interface ElevateVideo {
  slug: string
  series: ElevateSeriesId
  title: string
  dek: string
  poster: string
  chapters: { time: number; label: string }[]
  tracks: {
    en: VideoTrack
    hi: VideoTrack
  }
}

export const ELEVATE_VIDEOS: ElevateVideo[] = [
  {
    slug: 'mind-glitch-zeigarnik-effect',
    series: 'mind-glitch',
    title: 'The Zeigarnik Effect',
    dek: 'Unfinished tasks stay active in working memory. One quick line on paper lets your brain let go.',
    poster: '/videos/elevate/mind-glitch-zeigarnik-effect-poster.jpg',
    chapters: [
      { time: 0, label: 'Open Mental Tabs' },
      { time: 6, label: 'The Zeigarnik Effect' },
      { time: 14, label: 'Closing the Loop' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/mind-glitch-zeigarnik-effect.mp4',
        vtt: '/videos/elevate/mind-glitch-zeigarnik-effect.vtt',
        duration: '0:25'
      },
      hi: {
        label: 'Hindi',
        nativeLabel: 'हिन्दी',
        video: '/videos/elevate/mind-glitch-zeigarnik-effect-hi.mp4',
        vtt: '/videos/elevate/mind-glitch-zeigarnik-effect-hi.vtt',
        duration: '0:25'
      }
    }
  },
  {
    slug: 'mind-glitch-bamboo-principle',
    series: 'mind-glitch',
    title: 'The Bamboo Tree Principle',
    dek: 'Four quiet years of roots underground, then ninety feet of growth in six weeks.',
    poster: '/videos/elevate/mind-glitch-bamboo-principle-poster.jpg',
    chapters: [
      { time: 0, label: 'Four Silent Years' },
      { time: 8, label: 'Invisible Roots' },
      { time: 17, label: 'The 90-Foot Surge' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/mind-glitch-bamboo-principle.mp4',
        vtt: '/videos/elevate/mind-glitch-bamboo-principle.vtt',
        duration: '0:29'
      },
      hi: {
        label: 'Hindi',
        nativeLabel: 'हिन्दी',
        video: '/videos/elevate/mind-glitch-bamboo-principle-hi.mp4',
        vtt: '/videos/elevate/mind-glitch-bamboo-principle-hi.vtt',
        duration: '0:29'
      }
    }
  },
  {
    slug: 'mind-glitch-dunning-kruger',
    series: 'mind-glitch',
    title: 'The Dunning-Kruger Effect',
    dek: 'A little practice feels like mastery until you see how wide the field really is.',
    poster: '/videos/elevate/mind-glitch-dunning-kruger-poster.jpg',
    chapters: [
      { time: 0, label: 'The Instant Expert' },
      { time: 7, label: 'Hill of Confidence' },
      { time: 15, label: 'The Real Mountain' },
      { time: 22, label: 'Where Growth Begins' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/mind-glitch-dunning-kruger.mp4',
        vtt: '/videos/elevate/mind-glitch-dunning-kruger.vtt',
        duration: '0:32'
      },
      hi: {
        label: 'Hindi',
        nativeLabel: 'हिन्दी',
        video: '/videos/elevate/mind-glitch-dunning-kruger-hi.mp4',
        vtt: '/videos/elevate/mind-glitch-dunning-kruger-hi.vtt',
        duration: '0:32'
      }
    }
  },
  {
    slug: 'mind-glitch-spotlight-effect',
    series: 'mind-glitch',
    title: 'The Spotlight Effect',
    dek: 'You overestimate how closely people notice your slip. Most of them are watching their own.',
    poster: '/videos/elevate/mind-glitch-spotlight-effect-poster.jpg',
    chapters: [
      { time: 0, label: 'Under the Beam' },
      { time: 8, label: 'The Spotlight Effect' },
      { time: 16, label: 'Everyone’s Own Spotlight' },
      { time: 23, label: 'Free to Live' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/mind-glitch-spotlight-effect.mp4',
        vtt: '/videos/elevate/mind-glitch-spotlight-effect.vtt',
        duration: '0:33'
      },
      hi: {
        label: 'Hindi',
        nativeLabel: 'हिन्दी',
        video: '/videos/elevate/mind-glitch-spotlight-effect-hi.mp4',
        vtt: '/videos/elevate/mind-glitch-spotlight-effect-hi.vtt',
        duration: '0:33'
      }
    }
  },
  {
    slug: 'mind-glitch-sunk-cost-fallacy',
    series: 'mind-glitch',
    title: 'The Sunk Cost Fallacy',
    dek: 'Time you already spent pulls you to stay with a poor choice. Look at what comes next instead.',
    poster: '/videos/elevate/mind-glitch-sunk-cost-fallacy-poster.jpg',
    chapters: [
      { time: 0, label: 'Waiting in Vain' },
      { time: 7, label: 'The Sunk Cost Trap' },
      { time: 14, label: 'Chained to Past Effort' },
      { time: 20, label: 'The Better Road' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/mind-glitch-sunk-cost-fallacy.mp4',
        vtt: '/videos/elevate/mind-glitch-sunk-cost-fallacy.vtt',
        duration: '0:30'
      },
      hi: {
        label: 'Hindi',
        nativeLabel: 'हिन्दी',
        video: '/videos/elevate/mind-glitch-sunk-cost-fallacy-hi.mp4',
        vtt: '/videos/elevate/mind-glitch-sunk-cost-fallacy-hi.vtt',
        duration: '0:30'
      }
    }
  }
]

export const MIND_GLITCH_VIDEOS = ELEVATE_VIDEOS

export function getElevateVideo(slug?: string): ElevateVideo | undefined {
  return ELEVATE_VIDEOS.find((v) => v.slug === slug)
}
