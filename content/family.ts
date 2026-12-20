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
    name: 'master-chief',
    line: 'Microsoft Writing Style Guide editorial skill for any LLM.',
    dek: 'Clear prompting, everyday workflows, and advanced reusable LLM skills.',
    href: '/empower',
    kind: 'app',
    steps: ['Pick your level', 'Copy or install the skill', 'Use in any LLM'],
    meta: 'Any LLM · Skills'
  }
]

export const GAMES: FamilyMember[] = [
  {
    id: 'steps',
    name: 'Stack',
    line: 'Tap to drop. Only the overlap stays.',
    dek: 'A real-time 3D WebGL stacking arcade built for rhythm, timing, and focus.',
    href: '/engage/stack',
    kind: 'game',
    steps: ['Watch the block slide', 'Tap to drop dead-center', 'Build the highest tower'],
    meta: '3D Arcade'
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
  }
]

export const FAMILY = [...APPS, ...GAMES]
