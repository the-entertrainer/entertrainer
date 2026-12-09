export type VideoLang = 'en' | 'hi'
export type ElevateSeriesId = 'mind-glitch' | 'skeetch-explains' | 'elevate-originals'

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
    hi?: VideoTrack
  }
}

export const ELEVATE_VIDEOS: ElevateVideo[] = [
  {
    slug: 'mind-glitch-zeigarnik-effect',
    series: 'mind-glitch',
    title: 'The Zeigarnik Effect',
    dek: 'Why one unfinished task hijacks your mind at 2 AM while ten completed ones vanish — and the one-line trick that closes the open mental tab.',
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
      }
    }
  },
  {
    slug: 'mind-glitch-bamboo-principle',
    series: 'mind-glitch',
    title: 'The Bamboo Tree Principle',
    dek: 'For four straight years a Chinese bamboo seed shows nothing above ground while building an invisible root network — then shoots up 90 feet in six weeks.',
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
      }
    }
  },
  {
    slug: 'mind-glitch-dunning-kruger',
    series: 'mind-glitch',
    title: 'The Dunning-Kruger Effect',
    dek: 'Why learning a little makes you feel like an expert on a tiny hill of confidence — until you step over the ridge and see the real mountain ahead.',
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
      }
    }
  },
  {
    slug: 'skeetch-sharks-older-than-trees',
    series: 'skeetch-explains',
    title: 'Why Sharks Are Older Than Trees!',
    dek: 'Fossil shark scales date back 450 million years — 100 million years before the first trees sprouted on land, and long before Saturn even got its rings.',
    poster: '/videos/elevate/skeetch-sharks-older-than-trees-poster.jpg',
    chapters: [
      { time: 0, label: 'Skeetch Explains' },
      { time: 4, label: 'Older Than Trees?' },
      { time: 12, label: '450M vs. 350M Years' },
      { time: 26, label: 'Saturn’s Rings & Extinctions' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/skeetch-sharks-older-than-trees.mp4',
        vtt: '/videos/elevate/skeetch-sharks-older-than-trees.vtt',
        duration: '0:47'
      }
    }
  },
  {
    slug: 'skeetch-bananas-radioactive',
    series: 'skeetch-explains',
    title: 'Why Bananas Are Radioactive!',
    dek: 'Every banana contains natural radioactive potassium-40 — earning its own unit of radiation called the Banana Equivalent Dose.',
    poster: '/videos/elevate/skeetch-bananas-radioactive-poster.jpg',
    chapters: [
      { time: 0, label: 'Skeetch Explains' },
      { time: 4, label: 'Radioactive Fruit?' },
      { time: 11, label: 'Potassium-40 & 0.1 µSv' },
      { time: 26, label: '10 Million Bananas' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/skeetch-bananas-radioactive.mp4',
        vtt: '/videos/elevate/skeetch-bananas-radioactive.vtt',
        duration: '0:41'
      }
    }
  },
  {
    slug: 'skeetch-venus-day-year',
    series: 'skeetch-explains',
    title: 'Why a Day on Venus Beats Its Year!',
    dek: 'Venus zips around the Sun in 225 Earth days, but takes 243 Earth days to spin backwards once — so your birthday arrives before tomorrow begins.',
    poster: '/videos/elevate/skeetch-venus-day-year-poster.jpg',
    chapters: [
      { time: 0, label: 'Skeetch Explains' },
      { time: 4, label: 'Day > Year' },
      { time: 12, label: '225-Day Orbit vs. 243-Day Spin' },
      { time: 27, label: 'Backwards Sunrise' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/skeetch-venus-day-year.mp4',
        vtt: '/videos/elevate/skeetch-venus-day-year.vtt',
        duration: '0:47'
      }
    }
  },
  {
    slug: 'skeetch-octopus-brains',
    series: 'skeetch-explains',
    title: 'Why Octopuses Have 3 Hearts & 9 Brains!',
    dek: 'Two hearts pump copper-rich blue blood through the gills, a third stops beating when it swims, and eight arm mini-brains let every tentacle think on its own.',
    poster: '/videos/elevate/skeetch-octopus-brains-poster.jpg',
    chapters: [
      { time: 0, label: 'Skeetch Explains' },
      { time: 4, label: '3 Hearts & 9 Brains' },
      { time: 11, label: 'Blue Blood & Heart #3' },
      { time: 27, label: '8 Thinking Arms' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/skeetch-octopus-brains.mp4',
        vtt: '/videos/elevate/skeetch-octopus-brains.vtt',
        duration: '0:48'
      }
    }
  },
  {
    slug: 'skeetch-oxford-aztecs',
    series: 'skeetch-explains',
    title: 'Oxford Is Older Than the Aztec Empire!',
    dek: 'Lectures were already underway at Oxford in 1096 CE — 332 years before the Aztec Triple Alliance was founded in 1428.',
    poster: '/videos/elevate/skeetch-oxford-aztecs-poster.jpg',
    chapters: [
      { time: 0, label: 'Skeetch Explains' },
      { time: 4, label: 'Oxford vs. Aztecs' },
      { time: 12, label: '1428 vs. 1096 CE' },
      { time: 27, label: '332 Years of Essays' }
    ],
    tracks: {
      en: {
        label: 'English',
        nativeLabel: 'EN',
        video: '/videos/elevate/skeetch-oxford-aztecs.mp4',
        vtt: '/videos/elevate/skeetch-oxford-aztecs.vtt',
        duration: '0:48'
      }
    }
  },
  {
    slug: 'what-is-google-willow',
    series: 'elevate-originals',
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
    series: 'elevate-originals',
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
    series: 'elevate-originals',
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
    series: 'elevate-originals',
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
    series: 'elevate-originals',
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

export const MIND_GLITCH_VIDEOS = ELEVATE_VIDEOS.filter((v) => v.series === 'mind-glitch')
export const SKEETCH_EXPLAINS_VIDEOS = ELEVATE_VIDEOS.filter((v) => v.series === 'skeetch-explains')
export const ELEVATE_ORIGINALS_VIDEOS = ELEVATE_VIDEOS.filter((v) => v.series === 'elevate-originals')

export function getElevateVideo(slug?: string): ElevateVideo {
  return ELEVATE_VIDEOS.find((v) => v.slug === slug) ?? ELEVATE_VIDEOS[0]!
}
