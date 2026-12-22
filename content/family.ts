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
    line: 'Put each word in the group where it belongs.',
    dek: 'Put each word in the group where it belongs. You get a word, and you pick its group.', 
    href: '/engage/ladder',
    kind: 'game',
    steps: ['Read the word', 'Pick the group it belongs in', 'Finish before the time runs out'],
    meta: 'Word groups'
  },
  {
    id: 'pairs',
    name: 'Pairs',
    line: 'Turn over two cards at a time and find the pairs that match.',
    dek: 'Turn over two cards at a time and find the pairs that match.',
    href: '/engage/pairs',
    kind: 'game',
    steps: ['Turn over a card', 'Find the card that matches it', 'Match every pair to finish'],
    meta: 'Memory game'
  },
  {
    id: 'steps',
    name: 'Steps',
    line: 'The steps are mixed up. Put them back in the right order.',
    dek: 'The steps are mixed up. Put them back in the right order.',
    href: '/engage/steps',
    kind: 'game',
    steps: ['Read all the steps', 'Drag them into the right order', 'Check if you got it right'],
    meta: 'Put things in order'
  },
  {
    id: 'afterimage',
    name: 'Afterimage',
    line: 'See colours that are not really there.',
    dek: 'Stare at the red dot for one minute. A voice tells you what to do, and then you see colours that are not really there.',
    href: '/engage/afterimage',
    kind: 'game',
    steps: ['Stare at the red dot in the middle', 'Keep looking until the voice says stop', 'See colours in a black and white picture'],
    meta: 'An eye trick with colour'
  },
  {
    id: 'mind-reader',
    name: 'Mind Reader',
    line: 'Think of a number from 10 to 99. We will show you the picture you are looking at.',
    dek: 'Think of a number from 10 to 99, do two easy sums, and we will show you the picture you picked.',
    href: '/engage/read-my-mind',
    kind: 'game',
    steps: ['Pick a number from 10 to 99', 'Add its two digits, then take that away', 'Find your answer and look at its picture'],
    meta: 'A number trick'
  }
]

export const FAMILY: FamilyMember[] = [...APPS, ...GAMES]
