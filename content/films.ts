/** The name of the series about your mind. Its logo is in `utils/braincurd.ts`. */
export const MIND_SERIES = 'Braincurd'

export type VideoLang = 'en' | 'hi'
export type FilmSeries = 'originals' | 'mind' | 'about'

export interface VideoTrack {
  label: string
  nativeLabel: string
  video: string
  vtt?: string
  /** Language of the subtitles, when it is not the language you hear. They start switched on. */
  subtitles?: VideoLang
  duration: string
}

export interface Film {
  slug: string
  /** When its video last changed, in UTC, like `2027-01-02T17:13Z`. The newest card is dealt in front, so change this with every new cut. */
  updated: string
  series: FilmSeries
  seriesLabel: string
  title: string
  /** Its number in the series, printed on the card with its name. Naveen's own film has none. */
  episode?: number
  dek: string
  poster: string
  /** Width over height, when the film is not 16:9. */
  shape?: number
  chapters?: { time: number; label: string }[]
  /** What is in it. The film asks if you are 18 before it plays. */
  adult?: string
  /** How long its opening cards run, in seconds. A button on the player skips them. */
  opening: number
  /** By the language you hear. */
  tracks: Partial<Record<VideoLang, VideoTrack>>
}

/**
 * Films on the site, in story order, which `Up next` follows. Cards are dealt newest first, by `updated`. Adding one here gives it a card, a page, a
 * share preview and a place in the menu. It also needs artwork in
 * `components/ed/CardArt.vue` and a line in `public/sitemap.xml`; if it reuses
 * an old address, take that address out of `RESTING_FILMS` in `nuxt.config.ts`.
 * `studio/stitch` puts the opening card on the film and writes the files.
 */
export const FILMS: Film[] = [
  {
    slug: 'pigeons-of-u-block-1',
    updated: '2026-12-30T12:32Z',
    series: 'originals',
    seriesLabel: 'Pigeons of U Block',
    title: 'The New Roommate',
    episode: 1,
    dek: 'A village rat moves to the city with one bag and a room to share. On his first night he looks down from the balcony, and the pigeon who owns the block looks back up.',
    poster: '/videos/pigeons-of-u-block-1-poster.jpg',
    shape: 4 / 3,
    adult: 'Violence, drug use, smoking and crime.',
    opening: 17,
    tracks: {
      hi: { label: 'English', nativeLabel: 'हिन्दी', video: '/videos/pigeons-of-u-block-1.mp4', vtt: '/videos/pigeons-of-u-block-1-en.vtt', subtitles: 'en', duration: '4:03' }
    }
  },
  {
    slug: 'pigeons-of-u-block-2',
    updated: '2026-12-31T09:35Z',
    series: 'originals',
    seriesLabel: 'Pigeons of U Block',
    title: 'Sunday, 6 AM',
    episode: 2,
    dek: 'It is Sunday, it is six in the morning, and your roommate has just fallen off the balcony into a moving garbage truck. So you run.',
    poster: '/videos/pigeons-of-u-block-2-poster.jpg',
    shape: 4 / 3,
    adult: 'Violence, drug use, smoking and crime.',
    opening: 17,
    tracks: {
      hi: { label: 'English', nativeLabel: 'हिन्दी', video: '/videos/pigeons-of-u-block-2.mp4', vtt: '/videos/pigeons-of-u-block-2-en.vtt', subtitles: 'en', duration: '6:47' }
    }
  },
  {
    slug: 'pigeons-of-u-block-3',
    updated: '2027-01-02T13:18Z',
    series: 'originals',
    seriesLabel: 'Pigeons of U Block',
    title: 'Can You Say It?',
    episode: 3,
    dek: 'You have one hour to walk into a police station and say one name out loud. First there is a market to cross, and you have just run straight into the last person you should shout at.',
    poster: '/videos/pigeons-of-u-block-3-poster.jpg',
    shape: 4 / 3,
    adult: 'Violence, drug use, smoking and crime.',
    opening: 17,
    tracks: {
      hi: { label: 'English', nativeLabel: 'हिन्दी', video: '/videos/pigeons-of-u-block-3.mp4', vtt: '/videos/pigeons-of-u-block-3-en.vtt', subtitles: 'en', duration: '6:20' }
    }
  },
  {
    slug: 'sunk-cost-fallacy',
    updated: '2027-01-02T11:59Z',
    series: 'mind',
    seriesLabel: MIND_SERIES,
    title: 'The Sunk Cost Fallacy',
    episode: 1,
    dek: 'A crow waits in the rain for a bus that never comes, and every minute makes it harder to leave. See why your mind holds on to what is already gone, and the one question that sets you free.',
    poster: '/videos/sunk-cost-poster.jpg',
    shape: 4 / 3,
    opening: 11.6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/sunk-cost-en.mp4', vtt: '/videos/sunk-cost-en.vtt', duration: '2:42' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/sunk-cost-hi.mp4', vtt: '/videos/sunk-cost-hi.vtt', duration: '2:42' }
    }
  },
  {
    slug: 'spotlight-effect',
    updated: '2027-01-02T11:59Z',
    series: 'mind',
    seriesLabel: MIND_SERIES,
    title: 'The Spotlight Effect',
    episode: 2,
    dek: 'A pigeon gets a slice of bread stuck round his neck, and he still has to walk past everyone. See why it feels like the whole street is watching you, and who is really holding the lamp.',
    poster: '/videos/spotlight-poster.jpg',
    shape: 4 / 3,
    opening: 11.6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/spotlight-en.mp4', vtt: '/videos/spotlight-en.vtt', duration: '1:56' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/spotlight-hi.mp4', vtt: '/videos/spotlight-hi.vtt', duration: '1:56' }
    }
  },
  {
    slug: 'dunning-kruger-effect',
    updated: '2027-01-02T11:59Z',
    series: 'mind',
    seriesLabel: MIND_SERIES,
    title: 'The Dunning-Kruger Effect',
    episode: 3,
    dek: 'His shelf is perfectly straight. He checked it himself, with the ruler he used to build it. See why your mistakes can be so hard to spot, and why a borrowed ruler helps.',
    poster: '/videos/dunning-kruger-poster.jpg',
    shape: 4 / 3,
    opening: 11.6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/dunning-kruger-en.mp4', vtt: '/videos/dunning-kruger-en.vtt', duration: '2:14' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/dunning-kruger-hi.mp4', vtt: '/videos/dunning-kruger-hi.vtt', duration: '2:14' }
    }
  },
  {
    slug: 'zeigarnik-effect',
    updated: '2027-01-02T11:59Z',
    series: 'mind',
    seriesLabel: MIND_SERIES,
    title: 'The Zeigarnik Effect',
    episode: 4,
    dek: 'It is two in the morning and a letter you never finished is flying round the light. See why unfinished things keep you awake, and the one line that lets you sleep.',
    poster: '/videos/zeigarnik-poster.jpg',
    shape: 4 / 3,
    opening: 11.6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/zeigarnik-en.mp4', vtt: '/videos/zeigarnik-en.vtt', duration: '2:08' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/zeigarnik-hi.mp4', vtt: '/videos/zeigarnik-hi.vtt', duration: '2:08' }
    }
  },
  {
    slug: 'bamboo-principle',
    updated: '2027-01-02T11:59Z',
    series: 'mind',
    seriesLabel: MIND_SERIES,
    title: 'The Bamboo Tree Principle',
    episode: 5,
    dek: 'He waters bare earth for four years, and then one morning it is taller than the house. It is a beautiful story, and only half true. The other half is underground.',
    poster: '/videos/bamboo-poster.jpg',
    shape: 4 / 3,
    opening: 11.6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/bamboo-en.mp4', vtt: '/videos/bamboo-en.vtt', duration: '2:04' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/bamboo-hi.mp4', vtt: '/videos/bamboo-hi.vtt', duration: '2:04' }
    }
  },
  {
    slug: 'curse-of-knowledge',
    updated: '2027-01-02T12:22Z',
    series: 'mind',
    seriesLabel: MIND_SERIES,
    title: 'The Curse of Knowledge',
    episode: 6,
    dek: 'A crow taps out a song everyone knows, and the rat next door hears only knocking. See why the things you know best are the hardest to explain, and the one question that helps.',
    poster: '/videos/curse-of-knowledge-poster.jpg',
    shape: 4 / 3,
    opening: 11.6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/curse-of-knowledge-en.mp4', vtt: '/videos/curse-of-knowledge-en.vtt', duration: '2:09' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/curse-of-knowledge-hi.mp4', vtt: '/videos/curse-of-knowledge-hi.vtt', duration: '2:28' }
    }
  },
  {
    slug: 'people-pleasing',
    updated: '2027-01-02T12:59Z',
    series: 'mind',
    seriesLabel: MIND_SERIES,
    title: 'People-Pleasing',
    episode: 7,
    dek: 'A bird gives away her feathers, one small yes at a time, until winter comes. See why saying no feels so much louder than it is, and one question that buys you time.',
    poster: '/videos/people-pleasing-poster.jpg',
    shape: 4 / 3,
    opening: 11.6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/people-pleasing-en.mp4', vtt: '/videos/people-pleasing-en.vtt', duration: '2:12' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/people-pleasing-hi.mp4', vtt: '/videos/people-pleasing-hi.vtt', duration: '2:22' }
    }
  },
  {
    slug: 'inattentional-blindness',
    updated: '2027-01-02T13:13Z',
    series: 'mind',
    seriesLabel: MIND_SERIES,
    title: 'Inattentional Blindness',
    episode: 8,
    dek: 'Two rats in white are passing a samosa. Count the passes. It is easy, and that is the trap. See what your eyes do with everything you were not told to look at.',
    poster: '/videos/inattentional-blindness-poster.jpg',
    shape: 4 / 3,
    opening: 11.6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/inattentional-blindness-en.mp4', vtt: '/videos/inattentional-blindness-en.vtt', duration: '2:11' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/inattentional-blindness-hi.mp4', vtt: '/videos/inattentional-blindness-hi.vtt', duration: '2:21' }
    }
  },
  {
    slug: 'survivorship-bias',
    updated: '2027-01-02T13:20Z',
    series: 'mind',
    seriesLabel: MIND_SERIES,
    title: 'Survivorship Bias',
    episode: 9,
    dek: 'Every evening the pigeons come home with holes in their wings. So where should the armour go? See why the answer is hiding in the ones who never came back.',
    poster: '/videos/survivorship-bias-poster.jpg',
    shape: 4 / 3,
    opening: 11.6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/survivorship-bias-en.mp4', vtt: '/videos/survivorship-bias-en.vtt', duration: '1:54' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/survivorship-bias-hi.mp4', vtt: '/videos/survivorship-bias-hi.vtt', duration: '2:02' }
    }
  },
  {
    slug: 'peak-end-rule',
    updated: '2027-01-02T17:13Z',
    series: 'mind',
    seriesLabel: MIND_SERIES,
    title: 'The Peak-End Rule',
    episode: 10,
    dek: 'Seven lovely days by the sea, and three hours in the wrong queue. Guess which one he remembers. Meet the small editor in your head, and learn how to hand him a better ending.',
    poster: '/videos/peak-end-rule-poster.jpg',
    shape: 4 / 3,
    opening: 11.6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/peak-end-rule-en.mp4', vtt: '/videos/peak-end-rule-en.vtt', duration: '1:53' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/peak-end-rule-hi.mp4', vtt: '/videos/peak-end-rule-hi.vtt', duration: '2:04' }
    }
  },
  {
    slug: 'pluralistic-ignorance',
    updated: '2027-01-02T17:13Z',
    series: 'mind',
    seriesLabel: MIND_SERIES,
    title: 'Pluralistic Ignorance',
    episode: 11,
    dek: 'Any questions? Nobody moves, so everybody must have understood. Everybody but you. Now open the heads and look inside.',
    poster: '/videos/pluralistic-ignorance-poster.jpg',
    shape: 4 / 3,
    opening: 11.6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/pluralistic-ignorance-en.mp4', vtt: '/videos/pluralistic-ignorance-en.vtt', duration: '1:35' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/pluralistic-ignorance-hi.mp4', vtt: '/videos/pluralistic-ignorance-hi.vtt', duration: '1:38' }
    }
  },
  {
    slug: 'planning-fallacy',
    updated: '2027-01-02T17:13Z',
    series: 'mind',
    seriesLabel: MIND_SERIES,
    title: 'The Planning Fallacy',
    episode: 12,
    dek: 'Five minutes, he says. He is still in bed. See why every plan looks small while it is folded, and the one question that gets you there on time.',
    poster: '/videos/planning-fallacy-poster.jpg',
    shape: 4 / 3,
    opening: 11.6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/planning-fallacy-en.mp4', vtt: '/videos/planning-fallacy-en.vtt', duration: '1:39' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/planning-fallacy-hi.mp4', vtt: '/videos/planning-fallacy-hi.vtt', duration: '1:45' }
    }
  },
  {
    slug: 'frequency-illusion',
    updated: '2027-01-02T17:13Z',
    series: 'mind',
    seriesLabel: MIND_SERIES,
    title: 'The Frequency Illusion',
    episode: 13,
    dek: 'On Monday she decides to buy a red scooter. On Tuesday the city is full of them. Count them with her, and see what really changed overnight.',
    poster: '/videos/frequency-illusion-poster.jpg',
    shape: 4 / 3,
    opening: 11.6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/frequency-illusion-en.mp4', vtt: '/videos/frequency-illusion-en.vtt', duration: '1:38' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/frequency-illusion-hi.mp4', vtt: '/videos/frequency-illusion-hi.vtt', duration: '1:46' }
    }
  },
  {
    slug: 'goal-gradient',
    updated: '2027-01-02T17:13Z',
    series: 'mind',
    seriesLabel: MIND_SERIES,
    title: 'The Goal Gradient',
    episode: 14,
    dek: 'Two tea cards, and both need eight more cups. So why do you want the one with two free stamps? See how a small push gets you running, and how to use it on yourself.',
    poster: '/videos/goal-gradient-poster.jpg',
    shape: 4 / 3,
    opening: 11.6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/goal-gradient-en.mp4', vtt: '/videos/goal-gradient-en.vtt', duration: '1:37' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/goal-gradient-hi.mp4', vtt: '/videos/goal-gradient-hi.vtt', duration: '1:43' }
    }
  },
  {
    slug: 'perfectionism',
    updated: '2027-01-02T17:13Z',
    series: 'mind',
    seriesLabel: MIND_SERIES,
    title: 'Perfectionism',
    episode: 15,
    dek: 'One thread in her web is off, so she cuts it. Then the next one is loose. See why fixing can make the hole bigger, and what a web with eleven mistakes caught for dinner.',
    poster: '/videos/perfectionism-poster.jpg',
    shape: 4 / 3,
    opening: 11.6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/perfectionism-en.mp4', vtt: '/videos/perfectionism-en.vtt', duration: '1:41' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/perfectionism-hi.mp4', vtt: '/videos/perfectionism-hi.vtt', duration: '1:51' }
    }
  },
  {
    slug: 'social-comparison',
    updated: '2027-01-02T17:13Z',
    series: 'mind',
    seriesLabel: MIND_SERIES,
    title: 'Social Comparison',
    episode: 16,
    dek: 'He has a hot, very good roti. Then he looks at the next plate, and his roti shrinks. See what your mind measures a good life with, and why bronze can look happier than silver.',
    poster: '/videos/social-comparison-poster.jpg',
    shape: 4 / 3,
    opening: 11.6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/social-comparison-en.mp4', vtt: '/videos/social-comparison-en.vtt', duration: '1:30' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/social-comparison-hi.mp4', vtt: '/videos/social-comparison-hi.vtt', duration: '1:43' }
    }
  },
  // Naveen himself. Made by studio/about, and it opens from his own card with a note under it.
  {
    slug: 'naveen',
    updated: '2026-12-29T23:57Z',
    series: 'about',
    seriesLabel: 'About',
    title: 'Naveen',
    opening: 0,
    dek: 'I started out cleaning hotel rooms. Now I design learning and tell stories. A minute and a half about me, and the difference between learning a thing and knowing it.',
    poster: '/videos/naveen-poster.jpg',
    shape: 4 / 3,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/naveen.mp4', vtt: '/videos/naveen-en.vtt', duration: '1:32' }
    }
  }
]

export function getFilm(slug?: string): Film | undefined {
  return FILMS.find((v) => v.slug === slug)
}
