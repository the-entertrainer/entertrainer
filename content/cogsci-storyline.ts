export interface ElevateIdInsight {
  slug: string
  mechanism: string
  designRule: string
  storylineRecipe: string
}

export interface StorylineVariable {
  name: string
  type: 'Number' | 'Text' | 'True/False'
  initial: string
}

export interface StorylineRecipe {
  id: string
  title: string
  cogPrinciple: string
  summary: string
  accessibilityNote: string
  variables: StorylineVariable[]
  triggerSetup: string
  jsCode: string
}

export const ELEVATE_ID_INSIGHTS: Record<string, ElevateIdInsight> = {
  'mind-glitch-zeigarnik-effect': {
    slug: 'mind-glitch-zeigarnik-effect',
    mechanism: 'Unfinished goals keep heightened activation in working memory until the brain records a concrete closure plan.',
    designRule: 'Never end a lesson module on an abrupt summary wall. Close with a single open question or a one-line action commitment.',
    storylineRecipe: 'Add a TextEntry variable (NextStepNote) on your exit slide and reveal a clean "Loop Closed" state only after the learner types one short action.'
  },
  'mind-glitch-bamboo-principle': {
    slug: 'mind-glitch-bamboo-principle',
    mechanism: 'Early retrieval practice builds neural scaffolding invisibly before visible transfer speed jumps suddenly.',
    designRule: 'Space low-stakes recall checks across modules instead of expecting fluent performance after one passive lecture.',
    storylineRecipe: 'Track RecallStreak across scenes with a Number variable and unlock an optional challenge layer once learners pass three spaced checks.'
  },
  'mind-glitch-dunning-kruger': {
    slug: 'mind-glitch-dunning-kruger',
    mechanism: 'Surface familiarity tricks novices into overestimating mastery because they lack the mental map to spot gaps.',
    designRule: 'Let learners predict or rate their confidence before giving them a realistic scenario test.',
    storylineRecipe: 'Store ConfidencePre (1 to 5 slider) and compare it side-by-side against ScenarioScore on the feedback layer using GSAP bar growth.'
  },
  'mind-glitch-spotlight-effect': {
    slug: 'mind-glitch-spotlight-effect',
    mechanism: 'Egocentric bias makes learners feel watched during mistakes, suppressing active experimentation and roleplay.',
    designRule: 'Normalize early errors in branching scenarios with private, low-friction retries before scored checkpoints.',
    storylineRecipe: 'Use a RetryCount variable that keeps feedback calm and non-punitive on attempts 1 and 2, swapping to a guided hint state on attempt 3.'
  },
  'mind-glitch-sunk-cost-fallacy': {
    slug: 'mind-glitch-sunk-cost-fallacy',
    mechanism: 'Prior effort distorts current judgment, pushing people to stick with broken strategies rather than pivot.',
    designRule: 'In decision simulations, reward learners for recognizing a bad path early and changing course rather than penalizing pivots.',
    storylineRecipe: 'Add a "Pivot Strategy" button whose visibility is gated by a True/False SunkTrapTriggered variable, rewarding early course correction.'
  }
}

export const STORYLINE_RECIPES: StorylineRecipe[] = [
  {
    id: 'cog-load-meter',
    title: 'Progressive Chunk & Load Meter',
    cogPrinciple: 'Cognitive Load Theory (Sweller)',
    summary: 'Animate a live progress or complexity bar smoothly using Storyline’s built-in GSAP engine when learners reveal chunks.',
    accessibilityNote: 'Always update an off-slide or visible Storyline text reference (%CogLoad%) so screen readers announce the new value even if JS animations are skipped.',
    variables: [
      { name: 'CogLoad', type: 'Number', initial: '25' },
      { name: 'ChunksOpen', type: 'Number', initial: '1' }
    ],
    triggerSetup: 'Execute JavaScript when variable CogLoad changes (or on each layer button click). Name your rectangle accessibility alt text loadFill.',
    jsCode: `const player = GetPlayer();
const load = Math.max(0, Math.min(100, Number(player.GetVar("CogLoad")) || 0));
const fill = document.querySelector("[data-acc-text='loadFill']");
if (fill && window.gsap) {
  gsap.to(fill, {
    scaleX: load / 100,
    transformOrigin: "0% 50%",
    duration: 0.45,
    ease: "power3.out"
  });
}`
  },
  {
    id: 'confidence-calibration',
    title: 'Pre-Test Confidence Calibration',
    cogPrinciple: 'Metacognition & Dunning-Kruger',
    summary: 'Compare a learner’s predicted confidence against actual scenario performance with smooth elastic motion.',
    accessibilityNote: 'Keep the numeric comparison visible in Storyline text boxes so keyboard and assistive tech users get identical feedback.',
    variables: [
      { name: 'ConfidencePre', type: 'Number', initial: '80' },
      { name: 'ActualScore', type: 'Number', initial: '45' }
    ],
    triggerSetup: 'Run on timeline start of the Calibration Feedback layer. Give your two bars alt text barPredict and barActual.',
    jsCode: `const player = GetPlayer();
const pre = (Number(player.GetVar("ConfidencePre")) || 0) / 100;
const act = (Number(player.GetVar("ActualScore")) || 0) / 100;
const bPre = document.querySelector("[data-acc-text='barPredict']");
const bAct = document.querySelector("[data-acc-text='barActual']");
if (window.gsap && bPre && bAct) {
  gsap.fromTo(bPre, { scaleX: 0 }, { scaleX: pre, transformOrigin: "0% 50%", duration: 0.6, ease: "power2.out" });
  gsap.fromTo(bAct, { scaleX: 0 }, { scaleX: act, transformOrigin: "0% 50%", duration: 0.75, delay: 0.18, ease: "expo.out" });
}`
  },
  {
    id: 'kinetic-choice-cards',
    title: 'Tactile Branching Choice Cards',
    cogPrinciple: 'Active Retrieval & Germane Effort',
    summary: 'Replace flat radio lists with spring-settled choice cards that highlight the active decision and dim distractors.',
    accessibilityNote: 'Attach triggers to native Storyline buttons or shapes in the focus order so Tab and Enter work cleanly.',
    variables: [
      { name: 'SelectedOption', type: 'Number', initial: '0' }
    ],
    triggerSetup: 'Run when SelectedOption changes. Set alt text choiceCard1, choiceCard2, choiceCard3 on the three cards.',
    jsCode: `const player = GetPlayer();
const chosen = Number(player.GetVar("SelectedOption"));
[1, 2, 3].forEach((idx) => {
  const el = document.querySelector(\`[data-acc-text='choiceCard\${idx}']\`);
  if (!el || !window.gsap) return;
  const active = idx === chosen;
  gsap.to(el, {
    y: active ? -6 : 0,
    scale: active ? 1.03 : 0.97,
    opacity: chosen === 0 || active ? 1 : 0.55,
    duration: 0.35,
    ease: "back.out(1.6)"
  });
});`
  },
  {
    id: 'zeigarnik-closure',
    title: 'Zeigarnik Open-Loop Commitment',
    cogPrinciple: 'Zeigarnik Effect (Goal Closure)',
    summary: 'Let learners close an open mental loop at the end of a module by saving a concrete next-step commitment.',
    accessibilityNote: 'Bind the input to a native Storyline Text Entry field and use a native button to toggle LoopClosed for full keyboard access.',
    variables: [
      { name: 'NextStepNote', type: 'Text', initial: '' },
      { name: 'LoopClosed', type: 'True/False', initial: 'false' }
    ],
    triggerSetup: 'Run when the learner clicks "Commit & Close Loop". Stamp alt text closureStamp on your confirmation badge.',
    jsCode: `const player = GetPlayer();
const note = String(player.GetVar("NextStepNote") || "").trim();
const badge = document.querySelector("[data-acc-text='closureStamp']");
if (note.length > 2) {
  player.SetVar("LoopClosed", true);
  if (badge && window.gsap) {
    gsap.fromTo(badge, { scale: 1.25, rotation: -6, autoAlpha: 0 }, { scale: 1, rotation: -2, autoAlpha: 1, duration: 0.45, ease: "back.out(2)" });
  }
}`
  }
]

export const ENGAGE_ID_BLUEPRINTS: Record<string, { cogPrinciple: string; storylineTip: string }> = {
  stack: {
    cogPrinciple: 'Motor Timing & Procedural Automaticity: tight visual feedback trains rhythmic precision without verbal clutter.',
    storylineTip: 'Use a timeline-looped trigger + GetVar("Streak") combo counter to reward fast timing streaks in compliance drills.'
  },
  afterimage: {
    cogPrinciple: 'Opponent-Process Color Adaptation: staring fatigues red cones so white walls trigger cyan afterimages.',
    storylineTip: 'Great hook for perception courses: use a 30-second fixation slide before revealing a blank slide layer to prove sensory bias.'
  },
  'mind-reader': {
    cogPrinciple: 'Algebraic Invariance & Attentional Misdirection: multiples of 9 always land on the same diagonal symbol.',
    storylineTip: 'Randomize non-target symbols with JavaScript on timeline start while binding multiples of 9 to one dynamically chosen icon.'
  },
  'word-of-the-day': {
    cogPrinciple: 'Retrieval Effort & Generation Effect: scrambling letters forces active lexical recall instead of passive recognition.',
    storylineTip: 'Build an unscrambled word check with letter-tile states and an explicit HintCount counter before revealing the definition.'
  }
}
