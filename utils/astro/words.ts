/** What the tradition says, said plainly. These are old readings, not measurements. */
import type { Graha } from './engine'

export const TARA_LINES = [
  ['Your own star is back.', 'Go gently with the big stuff. Good for looking after you.'],
  ['Wealth star.', 'Ask, pitch, send, invoice. The old books like money moves today.'],
  ['Trip-wire star.', 'Read it twice before you sign it.'],
  ['Comfort star.', 'Steady wins. Finish the thing you started.'],
  ['Friction star.', 'Things may push back. Keep your cool and a spare plan.'],
  ['Get-it-done star.', 'The traditional pick for the task you keep postponing.'],
  ['Rough-edge star.', 'Skip the drama. Small, careful steps.'],
  ['Friendly star.', 'Call someone. Good day for teamwork and favours.'],
  ['Best-friend star.', 'The warmest of the nine. Say yes to people.']
] as const

export const HOUSE_LINES = [
  'Moon on your own sign: you feel everything a notch louder.',
  'Second from your Moon: watch the wallet and your words.',
  'Third: nerve is up. Start something.',
  'Fourth: home is calling. Slow is fine.',
  'Fifth: the head is busy. Play, but do not overthink it.',
  'Sixth: you can beat a backlog today.',
  'Seventh: partners and good company.',
  'Eighth: Chandrashtama. Traditionally a day to keep it low-key.',
  'Ninth: a little wobbly. Ask someone wiser.',
  'Tenth: work gets noticed.',
  'Eleventh: the lucky seat. Gains and friends.',
  'Twelfth: spends and sleep. Rest without guilt.'
]

export const DASHA_LINES: Record<Graha, string> = {
  Sun: 'standing up, being seen, owning it',
  Moon: 'feelings, home, the people who hold you',
  Mars: 'drive, heat, getting things built',
  Mercury: 'learning, talking, trading, making',
  Jupiter: 'teachers, growth, the bigger picture',
  Venus: 'love, beauty, comfort, art',
  Saturn: 'patience, duty, slow solid work',
  Rahu: 'hunger for the new and the unusual',
  Ketu: 'letting go, going inward'
}

/** By how many of the five checks lean your way. */
export const VERDICTS = [
  ['Quiet one.', 'Not a single check is cheering. Your choices still get the last word.'],
  ['Go soft.', 'Mostly headwind. Small good things still count, maybe double.'],
  ['Mixed bag.', 'Some yes, some not yet. Pick your moment.'],
  ['Leaning yes.', 'More with you than against you.'],
  ['Big yes.', 'The old checks are nearly all on your side.'],
  ['Green lights.', 'All five. Go and deserve it.']
] as const

export const COLORS: Record<Graha, string> = { Sun: '#FF4A1C', Moon: '#FDFBF5', Mars: '#C2331A', Mercury: '#4E9A72', Jupiter: '#FFCF33', Venus: '#C8B8FF', Saturn: '#2257F5', Rahu: '#6D6A63', Ketu: '#A9A49A' }
export const SHORT: Record<Graha, string> = { Sun: 'Su', Moon: 'Mo', Mars: 'Ma', Mercury: 'Me', Jupiter: 'Ju', Venus: 'Ve', Saturn: 'Sa', Rahu: 'Ra', Ketu: 'Ke' }
