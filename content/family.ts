export interface FamilyMember {
  id: string
  name: string
  line: string
  dek: string
  href: string
  kind: 'app' | 'game'
  steps: [string, string, string]
  meta: string
}

export const APPS: FamilyMember[] = [
  {
    id: 'aim',
    name: 'Aim',
    line: 'Write a learning objective you can actually measure.',
    dek: 'Write a learning objective you can measure.',
    href: '/empower/aim',
    kind: 'app',
    steps: ['Pick a Bloom level', 'Choose the verb', 'Copy the objective'],
    meta: 'Objectives · Bloom'
  },
  {
    id: 'plain',
    name: 'Plain',
    line: 'Paste an instruction. See where people will trip.',
    dek: 'See where an instruction will trip people.',
    href: '/empower/plain',
    kind: 'app',
    steps: ['Paste the instruction', 'Read the trip points', 'Rewrite it plain'],
    meta: 'Clarity · Readability'
  },
  {
    id: 'cue',
    name: 'Cue',
    line: 'Plan a training session minute by minute.',
    dek: 'Plan a session minute by minute.',
    href: '/empower/cue',
    kind: 'app',
    steps: ['Add your segments', 'Set the timings', 'Run the session'],
    meta: 'Session Plan · Timing'
  }
]

export const GAMES: FamilyMember[] = [
  {
    id: 'ladder',
    name: 'Ladder',
    line: "Put each verb on the right rung of Bloom's ladder.",
    dek: "Put each verb on the right rung of Bloom's ladder.",
    href: '/engage/ladder',
    kind: 'game',
    steps: ['Read the verb', 'Pick its rung', 'Beat the clock'],
    meta: 'Bloom · Verbs'
  },
  {
    id: 'pairs',
    name: 'Pairs',
    line: 'A memory game where the cards are ideas.',
    dek: 'A memory game where the cards are ideas.',
    href: '/engage/pairs',
    kind: 'game',
    steps: ['Flip a card', 'Find its pair', 'Clear the board'],
    meta: 'Memory · Learning Science'
  },
  {
    id: 'steps',
    name: 'Steps',
    line: 'Shuffled steps. Put them back in order.',
    dek: 'Shuffled steps. Put them back in order.',
    href: '/engage/steps',
    kind: 'game',
    steps: ['Read the steps', 'Drag them in order', 'Check the sequence'],
    meta: 'Sequence · Procedure'
  },
  {
    id: 'afterimage',
    name: 'Afterimage',
    line: 'Stare at the dot. See colours that are not there.',
    dek: 'A voice-guided colour-afterimage illusion. One minute, no sign-up.',
    href: '/engage/afterimage',
    kind: 'game',
    steps: ['Stare at the red dot', 'Hold still through the countdown', 'See colour in a grey print'],
    meta: 'Optical Illusion · Voice Guided'
  },
  {
    id: 'mind-reader',
    name: 'Mind Reader',
    line: 'Think of a number. We will know your mark.',
    dek: 'A parlour trick in four moves. Think of a number, find your mark.',
    href: '/engage/read-my-mind',
    kind: 'game',
    steps: ['Hold a two-digit number', 'Add, then subtract', 'Find your mark'],
    meta: 'Parlour Trick · Number Game'
  }
]

export const FAMILY: FamilyMember[] = [...APPS, ...GAMES]
