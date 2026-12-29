export type VideoLang = 'en' | 'hi'
export type ElevateSeriesId = 'originals' | 'mind-glitch'

export interface VideoTrack {
  label: string
  nativeLabel: string
  video: string
  vtt?: string
  duration: string
}

export interface ElevateVideo {
  slug: string
  series: ElevateSeriesId
  seriesLabel: string
  title: string
  dek: string
  poster: string
  /** Width over height, when the film is not 16:9. */
  shape?: number
  chapters?: { time: number; label: string }[]
  tracks: {
    en: VideoTrack
    hi?: VideoTrack
  }
}

/**
 * Films on the site, newest first. Adding one here gives it a card, a page, a
 * share preview and a place in the menu. It also needs artwork in
 * `components/ed/CardArt.vue` and a line in `public/sitemap.xml`; if it reuses
 * an old address, take that address out of `RESTING_FILMS` in `nuxt.config.ts`.
 */
export const ELEVATE_VIDEOS: ElevateVideo[] = [
  {
    slug: 'mind-glitch-sunk-cost-fallacy',
    series: 'mind-glitch',
    seriesLabel: 'Mind Glitch',
    title: 'The Sunk Cost Fallacy',
    dek: 'A crow waits in the rain for a bus that never comes, and every minute makes it harder to leave. See why your mind holds on to what is already gone, and the one question that sets you free.',
    poster: '/videos/elevate/sunk-cost-poster.jpg',
    shape: 4 / 3,
    tracks: {
      en: { label: 'English', nativeLabel: 'English', video: '/videos/elevate/sunk-cost-en.mp4', vtt: '/videos/elevate/sunk-cost-en.vtt', duration: '2:30' },
      hi: { label: 'Hindi', nativeLabel: 'हिन्दी', video: '/videos/elevate/sunk-cost-hi.mp4', vtt: '/videos/elevate/sunk-cost-hi.vtt', duration: '2:30' }
    }
  }
]

export function getElevateVideo(slug?: string): ElevateVideo | undefined {
  return ELEVATE_VIDEOS.find((v) => v.slug === slug)
}
