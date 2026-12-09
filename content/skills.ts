export interface SkillPreview {
  kind: 'video' | 'diff'
  thumbGif: string
  videoSrc?: string
  posterSrc?: string
  aspect?: '16/9' | '21/9'
  beforeText?: string
  afterText?: string
}

export interface LlmSkill {
  slug: string
  name: string
  tagline: string
  skillPath: string
  starterPrompt: string
  preview: SkillPreview
}

export const LLM_SKILLS: LlmSkill[] = [
  {
    slug: 'skeetch-explains',
    name: 'skeetch-explains',
    tagline: 'Hand-drawn 2D marker explainer videos in Blender.',
    skillPath: '/skills/skeetch-explains/SKILL.md',
    starterPrompt: 'Adopt the skeetch-explains skill from https://entertrainer.in/skills/skeetch-explains/SKILL.md to direct and render a solo "Skeetch Explains" hand-drawn marker explainer video in Blender Grease Pencil with a full-screen animated scribble title card, a unique non-templated intro, live chalk blackboard doodles, a complex full-screen cutaway, and zero end card. Ask me what topic Skeetch should explain first.',
    preview: {
      kind: 'video',
      thumbGif: '/skills/skeetch-explains/thumb.gif',
      videoSrc: '/videos/elevate/skeetch-sharks-older-than-trees.mp4',
      posterSrc: '/videos/elevate/skeetch-sharks-older-than-trees-poster.jpg',
      aspect: '16/9'
    }
  },
  {
    slug: 'mythos-director',
    name: 'mythos-director',
    tagline: 'Widescreen 2.39:1 IMAX animated short films in Blender.',
    skillPath: '/skills/mythos-director/SKILL.md',
    starterPrompt: 'Adopt the mythos-director skill from https://entertrainer.in/skills/mythos-director/SKILL.md to direct and render a Full HD 2.39:1 IMAX widescreen (1920x804, 12 fps-on-2s) animated short film in Blender EEVEE and Grease Pencil with multi-plane 2D+3D parallax, volumetric lighting, a bespoke sculpted movie title card, slo-mo elevation choreography, 3D Hollywood LUT grading, and -14 LUFS audio. Ask me what story or idea I want to turn into a film first.',
    preview: {
      kind: 'video',
      thumbGif: '/skills/mythos-director/thumb.gif',
      videoSrc: '/skills/mythos-director/preview.mp4',
      posterSrc: '/skills/mythos-director/poster.jpg',
      aspect: '21/9'
    }
  },
  {
    slug: 'elevate-explainer',
    name: 'elevate-explainer',
    tagline: 'Bilingual EN + HI animated explainers with synced captions.',
    skillPath: '/skills/elevate-explainer/SKILL.md',
    starterPrompt: 'Adopt the elevate-explainer skill from https://entertrainer.in/skills/elevate-explainer/SKILL.md to design and render a thrilling 5-scene 16:9 (1280x720, 24 fps) bilingual English + Hindi visual-storytelling explainer video with lip-synced Kenney character animation, pycairo diagrams, synchronized WebVTT subtitles, and a 16:9 poster. Ask me what topic I want to explain first.',
    preview: {
      kind: 'video',
      thumbGif: '/skills/elevate-explainer/thumb.gif',
      videoSrc: '/videos/elevate/google-willow-en.mp4',
      posterSrc: '/videos/elevate/google-willow-poster.jpg',
      aspect: '16/9'
    }
  },
  {
    slug: 'master-chief',
    name: 'master-chief',
    tagline: 'Microsoft Style Guide editor that preserves layout.',
    skillPath: '/skills/master-chief/SKILL.md',
    starterPrompt: 'Adopt the master-chief editorial skill from https://entertrainer.in/skills/master-chief/SKILL.md (latest Microsoft Writing Style Guide: warm human voice, active mood, sentence-style capitalization, Oxford comma, bias-free global English, preserve original document structure and design). First ask me my 4 editorial preferences (editing depth, tone dial, audience/locale, and layout handling), then wait for my text or document.',
    preview: {
      kind: 'diff',
      thumbGif: '/skills/master-chief/thumb.gif',
      beforeText: 'In order to ensure that the new employee is onboarded properly, the registration form is to be filled out and the ID must be verified by HR.',
      afterText: 'Have new teammates complete the registration form, then verify their ID.'
    }
  }
]

export function getLlmSkill(slug?: string): LlmSkill | undefined {
  return LLM_SKILLS.find((s) => s.slug === slug)
}
