/** The little ones who explain your day. Each says who they are before what they see. */
import type { Graha } from './engine'

export type BuddyKind = 'star' | 'moon' | 'dawn' | 'pair' | 'half' | 'coil' | 'planet'

/** One colour per character, on its body and on the panel it speaks from. */
export const BODY_FILL: Record<BuddyKind, string> = { star: '#FFCF33', moon: '#C8B8FF', dawn: '#FF9A3D', pair: '#8FCBA8', half: '#FDFBF5', coil: '#FF4A1C', planet: '#FDFBF5' }

/** In the order of the five checks in reading.ts. */
export const CREW: ReadonlyArray<{ kind: BuddyKind; name: string; job: string }> = [
  { kind: 'star', name: 'Tara', job: "I count from your birth star to today's, to see how luck sits with you." },
  { kind: 'moon', name: 'Chandra', job: 'I am the Moon. I watch where I am today against where I was when you arrived.' },
  { kind: 'dawn', name: 'Tithi', job: 'I am the lunar day. I know which days suit a fresh start.' },
  { kind: 'pair', name: 'Yoga', job: 'I add the Sun to the Moon to see how smoothly things may go.' },
  { kind: 'half', name: 'Karana', job: 'I am half a lunar day. I mind the next few hours.' }
]

export const GRAHA_SAYS: Record<Graha, string> = {
  Sun: 'I stand for your confidence and the way you like to be seen.',
  Moon: 'I stand for your feelings and what makes you feel at home.',
  Mars: 'I stand for your drive, your courage and your temper.',
  Mercury: 'I stand for how you think, talk and trade.',
  Jupiter: 'I stand for growth, teachers and good sense.',
  Venus: 'I stand for love, comfort and your eye for beautiful things.',
  Saturn: 'I stand for patience, duty and lessons that take their time.',
  Rahu: 'I am a point where the paths of Sun and Moon cross. I stand for cravings and new roads.',
  Ketu: 'I sit right opposite Rahu. I stand for letting go.'
}
