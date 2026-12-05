export interface ElevateVideo {
  slug: string
  title: string
  dek: string
  category: 'Mind' | 'Universe'
  duration: string
  durationSec: number
  video: string
  poster: string
}

export const ELEVATE_VIDEOS: ElevateVideo[] = [
  {
    slug: "you-are-not-lazy-you-are-helping-the-universe-extend-its-life",
    title: "Why hot tea goes cold",
    dek: "You pour tea, answer one message, and the tea is cold. The heat left the cup and spread into the room, where it no longer warms the drink.",
    category: "Universe",
    duration: "0:41",
    durationSec: 41,
    video: "/videos/elevate/you-are-not-lazy-you-are-helping-the-universe-extend-its-life.mp4",
    poster: "/videos/elevate/you-are-not-lazy-you-are-helping-the-universe-extend-its-life-poster.jpg"
  },
  {
    slug: "why-isnt-the-moon-moonly",
    title: "Why isn\u2019t the Moon moonly?",
    dek: "Friend becomes friendly, and love becomes lovely. Moon does not become moonly, because English took the adjective from Latin.",
    category: "Mind",
    duration: "0:46",
    durationSec: 46,
    video: "/videos/elevate/why-isnt-the-moon-moonly.mp4",
    poster: "/videos/elevate/why-isnt-the-moon-moonly-poster.jpg"
  },
  {
    slug: "jamais-vu-why-words-stop-meaning-anything",
    title: "When a word stops being a word",
    dek: "If you look at a familiar word for long enough, the letters stay on the page and the meaning drops out.",
    category: "Mind",
    duration: "0:41",
    durationSec: 41,
    video: "/videos/elevate/jamais-vu-why-words-stop-meaning-anything.mp4",
    poster: "/videos/elevate/jamais-vu-why-words-stop-meaning-anything-poster.jpg"
  },
  {
    slug: "the-midpoint-of-your-life-isnt-40-its-18",
    title: "The middle of your life is not 40",
    dek: "One clock puts the middle of a life at 40. An old print puts it at 50. An 1877 rule puts the felt middle near 18.",
    category: "Mind",
    duration: "0:40",
    durationSec: 40,
    video: "/videos/elevate/the-midpoint-of-your-life-isnt-40-its-18.mp4",
    poster: "/videos/elevate/the-midpoint-of-your-life-isnt-40-its-18-poster.jpg"
  },
  {
    slug: "you-only-find-out-when-you-have-to-explain-it",
    title: "You find out when you have to explain it",
    dek: "You can use a zip in the dark. When you try to explain how the zip works, the explanation usually stops early.",
    category: "Mind",
    duration: "0:34",
    durationSec: 34,
    video: "/videos/elevate/you-only-find-out-when-you-have-to-explain-it.mp4",
    poster: "/videos/elevate/you-only-find-out-when-you-have-to-explain-it-poster.jpg"
  },
  {
    slug: "tajjalan",
    title: "The cup stays. The tea does not.",
    dek: "A clay cup stays where you set it. The tea arrives, stays, and leaves. One word in the Chandogya Upanishad names that kind of watching.",
    category: "Mind",
    duration: "0:42",
    durationSec: 42,
    video: "/videos/elevate/tajjalan.mp4",
    poster: "/videos/elevate/tajjalan-poster.jpg"
  },
  {
    slug: "your-mouth-can-be-sure-for-reasons-your-eyes-never-had",
    title: "One half explained what it did not see",
    dek: "Surgeons cut the bridge between the two halves of a brain to stop seizures. One half then saw a picture the speaking half had not seen.",
    category: "Mind",
    duration: "0:37",
    durationSec: 37,
    video: "/videos/elevate/your-mouth-can-be-sure-for-reasons-your-eyes-never-had.mp4",
    poster: "/videos/elevate/your-mouth-can-be-sure-for-reasons-your-eyes-never-had-poster.jpg"
  },
  {
    slug: "what-each-sacred-frequency-is-for",
    title: "What each sacred frequency is for",
    dek: "Nine tones, from 174 hertz to 963 hertz, each with a use people claim for it. The list records those claims. It is not a test result.",
    category: "Mind",
    duration: "0:44",
    durationSec: 44,
    video: "/videos/elevate/what-each-sacred-frequency-is-for.mp4",
    poster: "/videos/elevate/what-each-sacred-frequency-is-for-poster.jpg"
  },
  {
    slug: "one-equals-two-lets-break-maths",
    title: "How a school proof gets 2 equals 1",
    dek: "A school proof starts from a equals b and, after a hidden division by zero, concludes that 2 equals 1.",
    category: "Universe",
    duration: "0:45",
    durationSec: 45,
    video: "/videos/elevate/one-equals-two-lets-break-maths.mp4",
    poster: "/videos/elevate/one-equals-two-lets-break-maths-poster.jpg"
  },
  {
    slug: "you-are-absolutely-right",
    title: "You are absolutely right",
    dek: "You send an unfinished plan from a bus stop. The chat agrees before you have checked the weak step.",
    category: "Mind",
    duration: "0:38",
    durationSec: 38,
    video: "/videos/elevate/you-are-absolutely-right.mp4",
    poster: "/videos/elevate/you-are-absolutely-right-poster.jpg"
  },
]

export function getElevateVideo(slug: string): ElevateVideo | undefined {
  return ELEVATE_VIDEOS.find((v) => v.slug === slug)
}
