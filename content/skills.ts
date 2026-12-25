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
    slug: 'storyline-architect',
    name: 'storyline-architect',
    tagline: 'Cognitive-science Articulate Storyline 360 blueprints and GSAP triggers.',
    skillPath: '/skills/storyline-architect/SKILL.md',
    starterPrompt: 'Adopt the storyline-architect skill from https://www.entertrainer.in/skills/storyline-architect/SKILL.md to turn a learning objective into an Articulate Storyline 360 slide blueprint grounded in cognitive psychology, complete with variable maps, accessible triggers, and copy-paste GSAP + GetPlayer() JavaScript. First ask me the four quick context questions.',
    preview: {
      kind: 'diff',
      thumbGif: '/skills/storyline-architect/thumb.svg',
      beforeText: 'Slide 12: Read 6 bullet points on Cognitive Load Theory, then click Next to take a 3-question multiple-choice quiz.',
      afterText: 'Interactive Chunk Dial: Adjust items from 1 to 9, feel working memory overload in real time, then compare your prediction vs score with GSAP.'
    }
  },
  {
    slug: 'skeetch-explains',
    name: 'skeetch-explains',
    tagline: 'Hand-drawn 2D marker explainer videos, any pipeline.',
    skillPath: '/skills/skeetch-explains/SKILL.md',
    starterPrompt: 'Adopt the skeetch-explains skill from https://www.entertrainer.in/skills/skeetch-explains/SKILL.md to direct a solo "Skeetch Explains" hand-drawn marker explainer video with an animated scribble opening title, a unique non-templated entrance, live chalkboard doodles, one full-screen cutaway, and no end card. Ask me what topic Skeetch should explain first.',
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
    tagline: 'Widescreen 2.39:1 animated short films in Blender.',
    skillPath: '/skills/mythos-director/SKILL.md',
    starterPrompt: 'Adopt the mythos-director skill from https://www.entertrainer.in/skills/mythos-director/SKILL.md to direct a Full HD 2.39:1 widescreen (1920x804, 12 fps-on-2s) animated short film in Blender EEVEE and Grease Pencil with multi-plane 2D+3D parallax, volumetric lighting, a sculpted movie title card, slow-motion climax choreography, 3D LUT grading, and -14 LUFS audio. Ask me what story or idea I want to turn into a film first.',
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
    tagline: 'Bilingual EN and HI animated explainers with synced captions.',
    skillPath: '/skills/elevate-explainer/SKILL.md',
    starterPrompt: 'Adopt the elevate-explainer skill from https://www.entertrainer.in/skills/elevate-explainer/SKILL.md to plan and build a five-chapter 16:9 (1280x720, 24 fps) bilingual English and Hindi explainer video with clear animated diagrams, an expressive host, external WebVTT subtitles, and -14 LUFS audio. Ask me what topic I want to explain first.',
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
    starterPrompt: 'Adopt the master-chief editorial skill from https://www.entertrainer.in/skills/master-chief/SKILL.md (Microsoft Writing Style Guide: warm human voice, active mood, sentence-style capitalization, Oxford comma, bias-free global English, preserve original structure and design). First ask me my four editorial preferences (editing depth, tone dial, audience and locale, and layout handling), then wait for my text or document.',
    preview: {
      kind: 'diff',
      thumbGif: '/skills/master-chief/thumb.gif',
      beforeText: 'In order to ensure that the new employee is onboarded properly, the registration form is to be filled out and the ID must be verified by HR.',
      afterText: 'Ask new teammates to fill out the registration form, then verify their ID.'
    }
  }
]

export function getLlmSkill(slug?: string): LlmSkill | undefined {
  return LLM_SKILLS.find((s) => s.slug === slug)
}
