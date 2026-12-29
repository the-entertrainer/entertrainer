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
export const ELEVATE_VIDEOS: ElevateVideo[] = []

export function getElevateVideo(slug?: string): ElevateVideo | undefined {
  return ELEVATE_VIDEOS.find((v) => v.slug === slug)
}
