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
  },
  {
    slug: 'mythos-director',
    name: 'mythos-director',
    tier: 'Advanced',
    category: 'Cinema · 2D+3D Blender IMAX',
    tagline: 'Direct and render Full HD 2.39:1 IMAX 12 fps animated short films from any story in Blender EEVEE and Grease Pencil.',
    description: 'Turns any story, genre, or concept into a theatrical Full HD 2.39:1 IMAX (1920x804, 12 fps-on-2s) animated short film in Blender EEVEE and Grease Pencil. Dynamically sources visual style, bespoke sculpted movie title cards, multi-plane 2D+3D parallax worlds, real volumetric lighting/AO/shadows, slo-mo elevation choreography, 2D Grease Pencil impact FX, Hollywood 3D LUT grading, and -14 LUFS audio.',
    skillPath: '/skills/mythos-director/SKILL.md',
    highlights: [
      'Adapts art style, title design, LUT, and audio to any genre or story',
      'True multi-plane 2D+3D Blender EEVEE worlds with real volumetrics and AO',
      'Hollywood 3D camera moves, slo-mo speed-ramps, and 2D GP impact FX',
      'Strict no-shortcut, no-rubber-warp, and mandatory visual QA retry rules'
    ],
    starterPrompt: 'Adopt the mythos-director skill from https://entertrainer.in/skills/mythos-director/SKILL.md to direct and render a Full HD 2.39:1 IMAX widescreen (1920x804, 12 fps-on-2s) animated short film in Blender EEVEE and Grease Pencil with multi-plane 2D+3D parallax, volumetric lighting, a bespoke sculpted movie title card, slo-mo elevation choreography, 3D Hollywood LUT grading, and -14 LUFS audio. Ask me what story or idea I want to turn into a film first.'
  }
]

export function getLlmSkill(slug?: string): LlmSkill | undefined {
  return LLM_SKILLS.find((s) => s.slug === slug)
}
