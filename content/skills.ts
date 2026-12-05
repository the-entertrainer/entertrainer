export interface LlmSkill {
  slug: string
  name: string
  tier: 'Basic' | 'Intermediate' | 'Advanced'
  category: string
  tagline: string
  description: string
  skillPath: string
  highlights: string[]
  starterPrompt: string
}

export const LLM_SKILLS: LlmSkill[] = [
  {
    slug: 'master-chief',
    name: 'master-chief',
    tier: 'Intermediate',
    category: 'Editorial · Microsoft Style Guide',
    tagline: 'Edit any text or document to the latest Microsoft Writing Style Guide without breaking structure or design.',
    description: 'A pure editorial skill grounded in the latest Microsoft Writing Style Guide. Polishes emails, articles, docs, and UX copy for warm, crisp, bias-free clarity and visual scannability while strictly preserving your original layout. Always asks your editorial preferences first.',
    skillPath: '/skills/master-chief/SKILL.md',
    highlights: [
      'Asks editing depth, tone, audience, and layout preferences first',
      'Sentence-style capitalization, active voice, and Oxford comma precision',
      'Bias-free global English without losing your personal voice',
      'Preserves headings, tables, templates, and document structure'
    ],
    starterPrompt: 'Adopt the master-chief editorial skill from https://entertrainer.in/skills/master-chief/SKILL.md (latest Microsoft Writing Style Guide: warm human voice, active mood, sentence-style capitalization, Oxford comma, bias-free global English, preserve original document structure and design). First ask me my 4 editorial preferences (editing depth, tone dial, audience/locale, and layout handling), then wait for my text or document.'
  }
]

export function getLlmSkill(slug?: string): LlmSkill | undefined {
  return LLM_SKILLS.find((s) => s.slug === slug)
}
