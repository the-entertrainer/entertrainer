export interface SkillRunStep {
  phase: string
  detail: string
  status: string
}

export interface SkillPreview {
  kind: 'video' | 'diff'
  thumbGif: string
  badge: string
  caption: string
  promptSample: string
  videoSrc?: string
  posterSrc?: string
  aspect?: '16/9' | '21/9'
  beforeLabel?: string
  beforeText?: string
  afterLabel?: string
  afterText?: string
  metrics?: string[]
  runSteps: SkillRunStep[]
}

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
  preview: SkillPreview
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
    starterPrompt: 'Adopt the skeetch-explains skill from https://entertrainer.in/skills/skeetch-explains/SKILL.md to direct and render a solo "Skeetch Explains" hand-drawn marker explainer video in Blender Grease Pencil with a full-screen animated scribble title card, a unique non-templated intro, live chalk blackboard doodles, a complex full-screen cutaway, and zero end card. Ask me what topic Skeetch should explain first.',
    preview: {
      kind: 'video',
      badge: '16:9 · BLENDER GP + FLEXI-BONES · LIVE BLACKBOARD',
      caption: 'Real output: Why Sharks Are Older Than Trees — animated scribble title card, walk-in behind 3-layer furniture, live blackboard chalk doodles & deep-time cutaway.',
      promptSample: 'Create a solo Skeetch Explains episode on why sharks are older than trees and Saturn’s rings...',
      thumbGif: '/skills/skeetch-explains/thumb.gif',
      videoSrc: '/videos/elevate/skeetch-sharks-older-than-trees.mp4',
      posterSrc: '/videos/elevate/skeetch-sharks-older-than-trees-poster.jpg',
      aspect: '16/9',
      runSteps: [
        { phase: '01 · Scribble Title & Solo VO', detail: 'Animates felt-tip "Skeetch Explains" + topic scribble card and generates solo narration with zero intro tag', status: 'Audio -14 LUFS' },
        { phase: '02 · 3-Layer Room & Blackboard', detail: 'Stages empty room BG, progressive chalk doodles on the green blackboard, solo Skeetch & depth-writing FG table', status: 'Spatial QA passed' },
        { phase: '03 · Grounded Acting & Cutaway', detail: 'Animates unique walk-in/pullback intro, purposeful chalk pointing, WAV lip-sync & 24 fps complex cutaway', status: 'Zero end card' },
        { phase: '04 · H.264 Master & WebVTT Pack', detail: 'Encodes universal 1280x720 MP4, synced .vtt subtitles & 16:9 scribble poster thumbnail', status: 'Series ready' }
      ]
    }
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
    starterPrompt: 'Adopt the mythos-director skill from https://entertrainer.in/skills/mythos-director/SKILL.md to direct and render a Full HD 2.39:1 IMAX widescreen (1920x804, 12 fps-on-2s) animated short film in Blender EEVEE and Grease Pencil with multi-plane 2D+3D parallax, volumetric lighting, a bespoke sculpted movie title card, slo-mo elevation choreography, 3D Hollywood LUT grading, and -14 LUFS audio. Ask me what story or idea I want to turn into a film first.',
    preview: {
      kind: 'video',
      badge: '2.39:1 IMAX · 12 FPS · BLENDER EEVEE',
      caption: 'Real output: Abhimanyu in the Chakravyuh — multi-plane parallax, engraved title sweep, volumetric lighting & Kodak 2383 LUT.',
      promptSample: 'Direct a 60s Hindi IMAX animated elevation film of Abhimanyu entering the Chakravyuh...',
      thumbGif: '/skills/mythos-director/thumb.gif',
      videoSrc: '/skills/mythos-director/preview.mp4',
      posterSrc: '/skills/mythos-director/poster.jpg',
      aspect: '21/9',
      runSteps: [
        { phase: '01 · Visual Bible & 21:9 Depth Layers', detail: 'Generates style-locked hero cels, character-free sky plates & bespoke engraved title', status: '8 layers keyed' },
        { phase: '02 · Blender EEVEE Multi-Plane World', detail: 'Stages foreground, hero, smoke & horde across 3D Y-depth with volumetric sun + GTAO', status: '678 frames @ 12fps' },
        { phase: '03 · 2D GP Impact FX & Slo-Mo Crane', detail: 'Syncs radial speed-lines, shockwave ring & Kong-style slow-motion orbital sweep', status: 'QA grid verified' },
        { phase: '04 · Hollywood 2383 LUT & -14 LUFS Mix', detail: 'Applies 33x33x33 print-film .cube LUT, baritone DSP voice & 3-stem dynamic score', status: '1920x804 MP4 ready' }
      ]
    }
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
    starterPrompt: 'Adopt the elevate-explainer skill from https://entertrainer.in/skills/elevate-explainer/SKILL.md to design and render a thrilling 5-scene 16:9 (1280x720, 24 fps) bilingual English + Hindi visual-storytelling explainer video with lip-synced Kenney character animation, pycairo diagrams, synchronized WebVTT subtitles, and a 16:9 poster. Ask me what topic I want to explain first.',
    preview: {
      kind: 'video',
      badge: '16:9 · EN + HI · PYCAIRO + LIP-SYNC',
      caption: 'Real output: Google Willow Quantum Chip — 5-chapter visual storytelling with animated diagrams and lip-synced narration.',
      promptSample: 'Create a bilingual EN + HI Elevate explainer on how Google Willow reduces quantum errors...',
      thumbGif: '/skills/elevate-explainer/thumb.gif',
      videoSrc: '/videos/elevate/google-willow-en.mp4',
      posterSrc: '/videos/elevate/google-willow-poster.jpg',
      aspect: '16/9',
      runSteps: [
        { phase: '01 · 5-Chapter Bilingual Script', detail: 'Writes tight curiosity-hook narration in both English and natural spoken Hindi', status: 'EN + HI locked' },
        { phase: '02 · Kenney Rig & pycairo Motion', detail: 'Renders crisp vector diagrams, animated gauges & phoneme-synced character mouths', status: '24 fps frames' },
        { phase: '03 · 5-Scene Visual QA Sheet', detail: 'Audits typography contrast, safe margins & diagram legibility before final encode', status: '5/5 scenes passed' },
        { phase: '04 · Bilingual MP4 + WebVTT Pack', detail: 'Exports EN & HI 1280x720 MP4s, synchronized .vtt captions & 16:9 poster thumbnail', status: 'Delivery ready' }
      ]
    }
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
    starterPrompt: 'Adopt the master-chief editorial skill from https://entertrainer.in/skills/master-chief/SKILL.md (latest Microsoft Writing Style Guide: warm human voice, active mood, sentence-style capitalization, Oxford comma, bias-free global English, preserve original document structure and design). First ask me my 4 editorial preferences (editing depth, tone dial, audience/locale, and layout handling), then wait for my text or document.',
    preview: {
      kind: 'diff',
      badge: 'MICROSOFT STYLE · BEFORE → AFTER',
      caption: 'Real polish: transforms stiff, passive corporate prose into warm, scannable, bias-free copy while keeping structure intact.',
      promptSample: 'Polish this onboarding SOP to Microsoft Writing Style Guide standards—keep all headings...',
      thumbGif: '/skills/master-chief/thumb.gif',
      beforeLabel: 'Before · Raw draft',
      beforeText: 'In order to ensure that the new employee is onboarded properly, the registration form is to be filled out and the ID must be verified by the HR associate, after which the badge will be provisioned as appropriate.',
      afterLabel: 'After · master-chief',
      afterText: 'To onboard a new teammate, have them complete the registration form. Next, verify their ID and issue their access badge.',
      metrics: ['-46% words', 'Active voice', 'Bias-free', 'Structure intact'],
      runSteps: [
        { phase: '01 · Capture 4 Editorial Preferences', detail: 'Locks editing depth, tone dial, target audience/locale & layout preservation rules', status: '4/4 confirmed' },
        { phase: '02 · Active Voice & Clarity Pass', detail: 'Eliminates passive chains, filler phrases & jargon while keeping human warmth', status: 'Readability +38' },
        { phase: '03 · Microsoft Style Compliance', detail: 'Enforces sentence-style capitalization, Oxford commas & bias-free global English', status: '0 style flags' },
        { phase: '04 · Structure-Safe Delivery', detail: 'Returns clean ready-to-paste copy with every heading, table & template preserved', status: 'Ready to ship' }
      ]
    }
  }
]

export function getLlmSkill(slug?: string): LlmSkill | undefined {
  return LLM_SKILLS.find((s) => s.slug === slug)
}
