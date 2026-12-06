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
    slug: 'skeetch-explains',
    name: 'skeetch-explains',
    tier: 'Advanced',
    category: 'Animation · Hand-Drawn Explainer',
    tagline: 'Direct solo "Skeetch Explains" 2D marker cartoons with Flexi-Bones, live blackboard doodles, animated scribble title cards, and 3-layer rooms.',
    description: 'Produces animated "Skeetch Explains" 2D explainer videos in Graham Shaw’s hand-drawn felt-tip marker style using solo Skeetch in Blender Grease Pencil, Spriter-inspired Bendy Bones (Flexi-Bones), 6 phonetic lip-sync mouth visemes, animated chalkboard illustrations, 3-layer multiplane environments, and full-screen animated scribble title cards with zero generative video APIs.',
    skillPath: '/skills/skeetch-explains/SKILL.md',
    highlights: [
      'Full-screen animated felt-tip scribble "Skeetch Explains" title card with topic reveal and zero end cards',
      'Solo Skeetch host with grounded context-based acting, varied non-templated intros, and WAV lip-sync',
      'Interactive green blackboard inside the 3D room for live funny chalk sketches plus full-screen complex cutaways',
      'Mandatory 3-layer multiplane staging and spatial/scale audit so Skeetch moves cleanly behind foreground furniture'
    ],
    starterPrompt: 'Adopt the skeetch-explains skill from https://entertrainer.in/skills/skeetch-explains/SKILL.md to direct and render a solo "Skeetch Explains" hand-drawn marker explainer video in Blender Grease Pencil with a full-screen animated scribble title card, a unique non-templated intro, live chalk blackboard doodles, a complex full-screen cutaway, and zero end card. Ask me what topic Skeetch should explain first.'
  },
  {
    slug: 'elevate-explainer',
    name: 'elevate-explainer',
    tier: 'Advanced',
    category: 'Video · Visual Storytelling',
    tagline: 'Build 16:9 bilingual EN+HI animated explainer videos with lip-synced characters, pycairo visuals, and WebVTT captions.',
    description: 'Builds and renders thrilling, visual-storytelling 16:9 (1280x720, 24 fps) Entertrainer Elevate explainer videos in both English and Hindi with lip-synced Kenney characters, custom pycairo vector animations, synchronized WebVTT (.vtt) subtitles, and 16:9 poster thumbnails.',
    skillPath: '/skills/elevate-explainer/SKILL.md',
    highlights: [
      'Five visual-storytelling chapters alternating dark and paper themes',
      'Bilingual English and Hindi TTS narration with real-time lip sync',
      'Mandatory 5-scene visual QA sheet before full 24 fps rendering',
      'Outputs EN/HI MP4s, synced WebVTT subtitles, and 16:9 poster'
    ],
    starterPrompt: 'Adopt the elevate-explainer skill from https://entertrainer.in/skills/elevate-explainer/SKILL.md to design and render a thrilling 5-scene 16:9 (1280x720, 24 fps) bilingual English + Hindi visual-storytelling explainer video with lip-synced Kenney character animation, pycairo diagrams, synchronized WebVTT subtitles, and a 16:9 poster. Ask me what topic I want to explain first.'
  },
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
