export type VideoLang = 'en' | 'hi'
export type ElevateSeriesId = 'originals' | 'mind-glitch' | 'about'

export interface VideoTrack {
  label: string
  nativeLabel: string
  video: string
  vtt?: string
  /** Language of the subtitles, when it is not the language you hear. They start switched on. */
  subtitles?: VideoLang
  duration: string
}

export interface ElevateVideo {
  slug: string
  series: ElevateSeriesId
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
 * Films on the site, in the order they are dealt within a series. Adding one here gives it a card, a page, a
 * share preview and a place in the menu. It also needs artwork in
 * `components/ed/CardArt.vue` and a line in `public/sitemap.xml`; if it reuses
 * an old address, take that address out of `RESTING_FILMS` in `nuxt.config.ts`.
 * `studio/stitch` puts the opening card on the film and writes the files.
 */
export const ELEVATE_VIDEOS: ElevateVideo[] = [
  {
    slug: 'pigeons-of-u-block-1',
    series: 'originals',
    seriesLabel: 'Pigeons of U Block',
    title: 'The New Roommate',
    episode: 1,
    dek: 'A village rat moves to the city with one bag and a room to share. On his first night he looks down from the balcony, and the pigeon who owns the block looks back up.',
    poster: '/videos/elevate/pigeons-of-u-block-1-poster.jpg',
    shape: 4 / 3,
    adult: 'Violence, drug use, smoking and crime.',
    opening: 17,
    tracks: {
      hi: { label: 'English', nativeLabel: 'हिन्दी', video: '/videos/elevate/pigeons-of-u-block-1.mp4', vtt: '/videos/elevate/pigeons-of-u-block-1-en.vtt', subtitles: 'en', duration: '4:06' }
    }
  },
  {
    slug: 'pigeons-of-u-block-2',
    series: 'originals',
    seriesLabel: 'Pigeons of U Block',
    title: 'Sunday, 6 AM',
    episode: 2,
    dek: 'It is Sunday, it is six in the morning, and your roommate has just fallen off the balcony into a moving garbage truck. So you run.',
    poster: '/videos/elevate/pigeons-of-u-block-2-poster.jpg',
    shape: 4 / 3,
    adult: 'Violence, drug use, smoking and crime.',
    opening: 17,
    tracks: {
      hi: { label: 'English', nativeLabel: 'हिन्दी', video: '/videos/elevate/pigeons-of-u-block-2.mp4', vtt: '/videos/elevate/pigeons-of-u-block-2-en.vtt', subtitles: 'en', duration: '4:37' }
    }
  },
  {
    slug: 'mind-glitch-sunk-cost-fallacy',
    series: 'mind-glitch',
    seriesLabel: 'Mind Glitch',
    title: 'The Sunk Cost Fallacy',
    episode: 1,
    dek: 'A crow waits in the rain for a bus that never comes, and every minute makes it harder to leave. See why your mind holds on to what is already gone, and the one question that sets you free.',
    poster: '/videos/elevate/sunk-cost-poster.jpg',
    shape: 4 / 3,
    opening: 6,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/elevate/sunk-cost-en.mp4', vtt: '/videos/elevate/sunk-cost-en.vtt', duration: '2:36' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/elevate/sunk-cost-hi.mp4', vtt: '/videos/elevate/sunk-cost-hi.vtt', duration: '2:36' }
    }
  },
  // Naveen himself. Made by studio/about, and it opens from his own card with a note under it.
  {
    slug: 'naveen',
    series: 'about',
    seriesLabel: 'About',
    title: 'Naveen Jose',
    opening: 0,
    dek: 'I started out cleaning hotel rooms. Now I design learning and tell stories. A minute and a half about me, and the difference between learning a thing and knowing it.',
    poster: '/videos/elevate/naveen-poster.jpg',
    shape: 4 / 3,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/elevate/naveen.mp4', vtt: '/videos/elevate/naveen-en.vtt', duration: '1:32' }
    }
  }
]

export function getElevateVideo(slug?: string): ElevateVideo | undefined {
  return ELEVATE_VIDEOS.find((v) => v.slug === slug)
}
