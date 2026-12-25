/**
 * Pure, self-contained HTML+CSS+JS template generator for Articulate Rise 360 Code Blocks.
 * Every exported snippet is scoped cleanly with a unique class prefix so it never clashes
 * with Rise's own player CSS, requires zero external dependencies, and works offline in SCORM/xAPI.
 */

export type RiseTemplateId =
  | 'callout'
  | 'accordion'
  | 'compare'
  | 'steps'
  | 'flipcards'
  | 'confidence'
  | 'stat'
  | 'quiz'

export interface RiseStyle {
  bg: string
  cardBg: string
  ink: string
  muted: string
  accent: string
  accentInk: string
  radius: number
  padding: number
  maxWidth: number
  fontSize: number
  border: boolean
  shadow: boolean
  topStripe: boolean
}

export interface RiseItem {
  id: string
  title: string
  body: string
  extra?: string
}

export interface RiseBlockState {
  template: RiseTemplateId
  badge: string
  heading: string
  subheading: string
  body: string
  primaryLabel: string
  secondaryLabel: string
  statValue: string
  statLabel: string
  stat2Value: string
  stat2Label: string
  correctIndex: number
  items: RiseItem[]
  style: RiseStyle
}

export interface RisePresetPalette {
  id: string
  name: string
  swatches: [string, string, string]
  style: Partial<RiseStyle>
}

export const RISE_PALETTES: RisePresetPalette[] = [
  {
    id: 'cream',
    name: 'Warm Cream',
    swatches: ['#FFF8F3', '#F67499', '#1F1D2B'],
    style: { bg: '#FFF8F3', cardBg: '#FFFFFF', ink: '#1F1D2B', muted: '#5C5570', accent: '#F67499', accentInk: '#1F1D2B' }
  },
  {
    id: 'sky',
    name: 'Sky Fresh',
    swatches: ['#F0F8FF', '#3B82F6', '#0F172A'],
    style: { bg: '#F0F8FF', cardBg: '#FFFFFF', ink: '#0F172A', muted: '#475569', accent: '#8FCAF0', accentInk: '#0F172A' }
  },
  {
    id: 'mint',
    name: 'Mint Calm',
    swatches: ['#F0FDF9', '#34D1BF', '#102A27'],
    style: { bg: '#F0FDF9', cardBg: '#FFFFFF', ink: '#102A27', muted: '#3D5C58', accent: '#34D1BF', accentInk: '#102A27' }
  },
  {
    id: 'solar',
    name: 'Solar Pop',
    swatches: ['#FFFCF0', '#FFD43B', '#161618'],
    style: { bg: '#FFFCF0', cardBg: '#FFFFFF', ink: '#161618', muted: '#52525B', accent: '#FFD43B', accentInk: '#161618' }
  },
  {
    id: 'navy',
    name: 'Corporate Navy',
    swatches: ['#F8FAFC', '#1E3A8A', '#0F172A'],
    style: { bg: '#F8FAFC', cardBg: '#FFFFFF', ink: '#0F172A', muted: '#475569', accent: '#1E3A8A', accentInk: '#FFFFFF' }
  },
  {
    id: 'slate',
    name: 'Dark Studio',
    swatches: ['#11131A', '#FFD43B', '#F8FAFC'],
    style: { bg: '#11131A', cardBg: '#1B1F2A', ink: '#F8FAFC', muted: '#B6C0D2', accent: '#FFD43B', accentInk: '#11131A' }
  }
]

export interface RiseTemplateMeta {
  id: RiseTemplateId
  name: string
  category: string
  desc: string
  accent: string
  defaults: () => Partial<RiseBlockState>
}

const uid = () => Math.random().toString(36).slice(2, 8)

export const DEFAULT_STYLE: RiseStyle = {
  bg: '#FFF8F3',
  cardBg: '#FFFFFF',
  ink: '#1F1D2B',
  muted: '#5C5570',
  accent: '#F67499',
  accentInk: '#1F1D2B',
  radius: 18,
  padding: 28,
  maxWidth: 780,
  fontSize: 16,
  border: true,
  shadow: true,
  topStripe: true
}

export const RISE_TEMPLATES: RiseTemplateMeta[] = [
  {
    id: 'callout',
    name: 'Key Takeaway',
    category: 'Highlight',
    desc: 'Stand-out summary box with badge, note, and quick bullets.',
    accent: '#F67499',
    defaults: () => ({
      badge: 'KEY TAKEAWAY',
      heading: 'Remember these three essentials before you move on',
      body: 'Short, focused summaries help learners lock in the core idea without overwhelming working memory.',
      items: [
        { id: uid(), title: 'Pause and confirm', body: 'Check the requirement before starting the task.' },
        { id: uid(), title: 'Document clearly', body: 'Write one crisp sentence anyone on your team can scan.' },
        { id: uid(), title: 'Escalate early', body: 'Flag risks within 24 hours instead of waiting for review.' }
      ]
    })
  },
  {
    id: 'accordion',
    name: 'FAQ Accordion',
    category: 'Interactive',
    desc: 'Click-to-expand Q&A drawer learners can open at their own pace.',
    accent: '#8FCAF0',
    defaults: () => ({
      badge: 'QUICK ANSWERS',
      heading: 'Common questions from the team',
      body: 'Select any question below to reveal the guidance.',
      items: [
        { id: uid(), title: 'When should I use this process?', body: 'Use this workflow whenever a request involves customer data, pricing changes, or external vendors.' },
        { id: uid(), title: 'Who approves exceptions?', body: 'Your regional lead reviews exceptions within one business day after you submit the short intake note.' },
        { id: uid(), title: 'Where can I find the latest checklist?', body: 'Open the Resources tab in your team workspace for the current version.' }
      ]
    })
  },
  {
    id: 'compare',
    name: 'Do vs Avoid',
    category: 'Comparison',
    desc: 'Clean side-by-side comparison cards for coaching and compliance.',
    accent: '#34D1BF',
    defaults: () => ({
      badge: 'GOOD VS BETTER',
      heading: 'Spot the difference in seconds',
      body: 'Compare the unhelpful habit against the recommended response.',
      primaryLabel: 'AVOID THIS',
      secondaryLabel: 'DO THIS INSTEAD',
      items: [
        { id: uid(), title: 'Vague reply', body: '“Thanks for reaching out. Someone will look into your issue soon.”' },
        { id: uid(), title: 'Clear ownership', body: '“I have assigned ticket #402 to Billing. You will get an update by 4 PM Tuesday.”' }
      ]
    })
  },
  {
    id: 'steps',
    name: 'Process Steps',
    category: 'Visual Flow',
    desc: 'Numbered horizontal or stacked steps with crisp descriptions.',
    accent: '#FFD43B',
    defaults: () => ({
      badge: '4-STEP WORKFLOW',
      heading: 'How to handle an escalation smoothly',
      body: 'Follow these steps in order from first contact to close.',
      items: [
        { id: uid(), title: 'Listen', body: 'Acknowledge the customer concern without interrupting.' },
        { id: uid(), title: 'Clarify', body: 'Repeat the core problem back in one plain sentence.' },
        { id: uid(), title: 'Act', body: 'Apply the approved fix or assign the right specialist.' },
        { id: uid(), title: 'Confirm', body: 'Follow up with a clear timeline and summary.' }
      ]
    })
  },
  {
    id: 'flipcards',
    name: 'Flip Flashcards',
    category: 'Interactive',
    desc: 'Tap-to-flip study cards with front prompts and back answers.',
    accent: '#EF99B1',
    defaults: () => ({
      badge: 'TAP TO FLIP',
      heading: 'Test your recall before checking the answer',
      body: 'Click or press Enter on any card to flip it over.',
      items: [
        { id: uid(), title: 'Working memory limit', body: 'Most learners comfortably hold around 4 new chunks at a time before overload starts.' },
        { id: uid(), title: 'Dual coding', body: 'Pairing a clean visual diagram with brief narration beats dense paragraphs on screen.' },
        { id: uid(), title: 'Spaced retrieval', body: 'Short review prompts across days produce far stronger recall than one-off cramming.' }
      ]
    })
  },
  {
    id: 'confidence',
    name: 'Confidence Poll',
    category: 'Interactive',
    desc: 'Learners rate confidence 1 to 5 and receive instant tailored advice.',
    accent: '#8FCAF0',
    defaults: () => ({
      badge: 'SELF CHECK',
      heading: 'How confident are you applying this tomorrow?',
      body: 'Pick the number that matches how ready you feel right now.',
      items: [
        { id: uid(), title: '1', body: 'Start with the quick-reference checklist before your next real case.' },
        { id: uid(), title: '2', body: 'Pair up with a teammate to walk through one practice scenario.' },
        { id: uid(), title: '3', body: 'Solid start! Revisit the Do vs Avoid card before your next meeting.' },
        { id: uid(), title: '4', body: 'Strong grip. Try mentoring one colleague on step 2 this week.' },
        { id: uid(), title: '5', body: 'Ready to lead. Share your favorite shortcut in the team channel.' }
      ]
    })
  },
  {
    id: 'stat',
    name: 'Metric Spotlight',
    category: 'Highlight',
    desc: 'Bold KPI callout banner with one or two headline numbers.',
    accent: '#FFD43B',
    defaults: () => ({
      badge: 'WHY IT MATTERS',
      heading: 'Small clarity upgrades drive measurable impact',
      body: 'Based on quarterly team review results after simplifying our onboarding checklist.',
      statValue: '84%',
      statLabel: 'Faster first-week task completion',
      stat2Value: '3 min',
      stat2Label: 'Average review time per module',
      items: []
    })
  },
  {
    id: 'quiz',
    name: 'Quick Scenario Quiz',
    category: 'Assessment',
    desc: 'One-question interactive choice block with instant feedback.',
    accent: '#34D1BF',
    defaults: () => ({
      badge: 'SCENARIO CHECK',
      heading: 'A client sends an urgent request outside your team scope. What do you do first?',
      body: 'Choose the best immediate action.',
      correctIndex: 1,
      items: [
        { id: uid(), title: 'Ignore it until next week', body: 'Leaving an urgent message unanswered erodes trust quickly.' },
        { id: uid(), title: 'Acknowledge it and route to the right owner', body: 'Spot on! Fast ownership with a clear handoff solves the client problem safely.' },
        { id: uid(), title: 'Attempt an unapproved workaround', body: 'Improvising outside your scope creates compliance and quality risks.' }
      ]
    })
  }
]

export function createInitialRiseState(templateId: RiseTemplateId = 'callout'): RiseBlockState {
  const meta = RISE_TEMPLATES.find((t) => t.id === templateId) ?? RISE_TEMPLATES[0]!
  const d = meta.defaults()
  return {
    template: templateId,
    badge: d.badge ?? 'KEY NOTE',
    heading: d.heading ?? 'Headline',
    subheading: d.subheading ?? '',
    body: d.body ?? '',
    primaryLabel: d.primaryLabel ?? 'AVOID THIS',
    secondaryLabel: d.secondaryLabel ?? 'DO THIS INSTEAD',
    statValue: d.statValue ?? '84%',
    statLabel: d.statLabel ?? 'Key metric',
    stat2Value: d.stat2Value ?? '3 min',
    stat2Label: d.stat2Label ?? 'Secondary metric',
    correctIndex: d.correctIndex ?? 1,
    items: (d.items ?? []).map((it) => ({ ...it })),
    style: { ...DEFAULT_STYLE, accent: meta.accent }
  }
}

function esc(str: string): string {
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;')
}

/** Generate a 100% self-contained, Rise-safe HTML + CSS + JS code block. */
export function buildRiseExportCode(state: RiseBlockState): string {
  const s = state.style
  const scope = `etrb-${state.template}`
  const borderRule = s.border ? `2px solid ${s.ink}` : `1px solid rgba(0,0,0,0.08)`
  const shadowRule = s.shadow ? `0 6px 0 ${s.ink}` : 'none'
  const stripeRule = s.topStripe ? `border-top: 6px solid ${s.accent};` : ''

  let innerHtml = ''
  let scriptBlock = ''

  if (state.template === 'callout') {
    const listHtml = state.items
      .map(
        (it) =>
          `<li class="${scope}__li"><span class="${scope}__dot" aria-hidden="true"></span><div><strong>${esc(it.title)}</strong><p>${esc(it.body)}</p></div></li>`
      )
      .join('\n      ')
    innerHtml = `
    <div class="${scope}__card">
      ${state.badge ? `<span class="${scope}__badge">${esc(state.badge)}</span>` : ''}
      <h2 class="${scope}__h2">${esc(state.heading)}</h2>
      ${state.body ? `<p class="${scope}__p">${esc(state.body)}</p>` : ''}
      ${state.items.length ? `<ul class="${scope}__ul">\n      ${listHtml}\n    </ul>` : ''}
    </div>`
  } else if (state.template === 'accordion') {
    const itemsHtml = state.items
      .map(
        (it, i) => `
      <details class="${scope}__acc"${i === 0 ? ' open' : ''}>
        <summary>${esc(it.title)}</summary>
        <div class="${scope}__acc-body">${esc(it.body)}</div>
      </details>`
      )
      .join('')
    innerHtml = `
    <div class="${scope}__card">
      ${state.badge ? `<span class="${scope}__badge">${esc(state.badge)}</span>` : ''}
      <h2 class="${scope}__h2">${esc(state.heading)}</h2>
      ${state.body ? `<p class="${scope}__p">${esc(state.body)}</p>` : ''}
      <div class="${scope}__accs">${itemsHtml}</div>
    </div>`
  } else if (state.template === 'compare') {
    const a = state.items[0] ?? { title: 'Before', body: '' }
    const b = state.items[1] ?? { title: 'After', body: '' }
    innerHtml = `
    <div class="${scope}__card">
      ${state.badge ? `<span class="${scope}__badge">${esc(state.badge)}</span>` : ''}
      <h2 class="${scope}__h2">${esc(state.heading)}</h2>
      ${state.body ? `<p class="${scope}__p">${esc(state.body)}</p>` : ''}
      <div class="${scope}__cmp">
        <div class="${scope}__col ${scope}__col--bad">
          <span class="${scope}__tag">${esc(state.primaryLabel)}</span>
          <h3>${esc(a.title)}</h3>
          <p>${esc(a.body)}</p>
        </div>
        <div class="${scope}__col ${scope}__col--good">
          <span class="${scope}__tag">${esc(state.secondaryLabel)}</span>
          <h3>${esc(b.title)}</h3>
          <p>${esc(b.body)}</p>
        </div>
      </div>
    </div>`
  } else if (state.template === 'steps') {
    const stepsHtml = state.items
      .map(
        (it, i) => `
      <div class="${scope}__step">
        <span class="${scope}__num">${String(i + 1).padStart(2, '0')}</span>
        <h3>${esc(it.title)}</h3>
        <p>${esc(it.body)}</p>
      </div>`
      )
      .join('')
    innerHtml = `
    <div class="${scope}__card">
      ${state.badge ? `<span class="${scope}__badge">${esc(state.badge)}</span>` : ''}
      <h2 class="${scope}__h2">${esc(state.heading)}</h2>
      ${state.body ? `<p class="${scope}__p">${esc(state.body)}</p>` : ''}
      <div class="${scope}__steps">${stepsHtml}</div>
    </div>`
  } else if (state.template === 'flipcards') {
    const cardsHtml = state.items
      .map(
        (it) => `
      <button type="button" class="${scope}__flip" aria-pressed="false" data-flip>
        <span class="${scope}__flip-in">
          <span class="${scope}__face ${scope}__front"><small>FRONT · TAP TO FLIP</small><strong>${esc(it.title)}</strong></span>
          <span class="${scope}__face ${scope}__back"><small>ANSWER</small><p>${esc(it.body)}</p></span>
        </span>
      </button>`
      )
      .join('')
    innerHtml = `
    <div class="${scope}__card">
      ${state.badge ? `<span class="${scope}__badge">${esc(state.badge)}</span>` : ''}
      <h2 class="${scope}__h2">${esc(state.heading)}</h2>
      ${state.body ? `<p class="${scope}__p">${esc(state.body)}</p>` : ''}
      <div class="${scope}__flips">${cardsHtml}</div>
    </div>`
    scriptBlock = `<script>
(function(){
  document.querySelectorAll('.${scope} [data-flip]').forEach(function(btn){
    btn.addEventListener('click', function(){
      var on = btn.classList.toggle('is-flipped');
      btn.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
  });
})();
<\/script>`
  } else if (state.template === 'confidence') {
    const btnsHtml = state.items
      .map(
        (it, i) =>
          `<button type="button" class="${scope}__rate" data-fb="${esc(it.body)}" data-idx="${i}">${esc(it.title)}</button>`
      )
      .join('')
    innerHtml = `
    <div class="${scope}__card">
      ${state.badge ? `<span class="${scope}__badge">${esc(state.badge)}</span>` : ''}
      <h2 class="${scope}__h2">${esc(state.heading)}</h2>
      ${state.body ? `<p class="${scope}__p">${esc(state.body)}</p>` : ''}
      <div class="${scope}__rates" role="group" aria-label="Confidence scale">${btnsHtml}</div>
      <div class="${scope}__fb" data-out aria-live="polite">Select a rating above to see your tailored next step.</div>
    </div>`
    scriptBlock = `<script>
(function(){
  var root = document.querySelector('.${scope}');
  if(!root) return;
  var out = root.querySelector('[data-out]');
  var btns = root.querySelectorAll('[data-fb]');
  btns.forEach(function(b){
    b.addEventListener('click', function(){
      btns.forEach(function(x){ x.classList.remove('is-on'); });
      b.classList.add('is-on');
      out.textContent = b.getAttribute('data-fb') || '';
    });
  });
})();
<\/script>`
  } else if (state.template === 'stat') {
    innerHtml = `
    <div class="${scope}__card">
      ${state.badge ? `<span class="${scope}__badge">${esc(state.badge)}</span>` : ''}
      <h2 class="${scope}__h2">${esc(state.heading)}</h2>
      <div class="${scope}__stats">
        <div class="${scope}__stat">
          <strong>${esc(state.statValue)}</strong>
          <span>${esc(state.statLabel)}</span>
        </div>
        ${state.stat2Value ? `<div class="${scope}__stat"><strong>${esc(state.stat2Value)}</strong><span>${esc(state.stat2Label)}</span></div>` : ''}
      </div>
      ${state.body ? `<p class="${scope}__p">${esc(state.body)}</p>` : ''}
    </div>`
  } else if (state.template === 'quiz') {
    const optsHtml = state.items
      .map(
        (it, i) =>
          `<button type="button" class="${scope}__opt" data-ok="${i === state.correctIndex ? '1' : '0'}" data-msg="${esc(it.body)}">${esc(it.title)}</button>`
      )
      .join('')
    innerHtml = `
    <div class="${scope}__card">
      ${state.badge ? `<span class="${scope}__badge">${esc(state.badge)}</span>` : ''}
      <h2 class="${scope}__h2">${esc(state.heading)}</h2>
      ${state.body ? `<p class="${scope}__p">${esc(state.body)}</p>` : ''}
      <div class="${scope}__opts">${optsHtml}</div>
      <div class="${scope}__fb" data-qout aria-live="polite">Choose an option to check your answer.</div>
    </div>`
    scriptBlock = `<script>
(function(){
  var root = document.querySelector('.${scope}');
  if(!root) return;
  var out = root.querySelector('[data-qout]');
  var opts = root.querySelectorAll('[data-ok]');
  opts.forEach(function(b){
    b.addEventListener('click', function(){
      opts.forEach(function(x){ x.classList.remove('is-ok','is-no'); });
      var ok = b.getAttribute('data-ok') === '1';
      b.classList.add(ok ? 'is-ok' : 'is-no');
      out.textContent = b.getAttribute('data-msg') || '';
    });
  });
})();
<\/script>`
  }

  return `<!-- Articulate Rise 360 Code Block · Generated by Entertrainer (entertrainer.in) -->
<style>
  .${scope} {
    box-sizing: border-box;
    font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    background: ${s.bg};
    color: ${s.ink};
    padding: 20px 16px;
    font-size: ${s.fontSize}px;
    line-height: 1.5;
  }
  .${scope} *, .${scope} *::before, .${scope} *::after { box-sizing: border-box; }
  .${scope}__card {
    max-width: ${s.maxWidth}px;
    margin: 0 auto;
    background: ${s.cardBg};
    border: ${borderRule};
    ${stripeRule}
    border-radius: ${s.radius}px;
    box-shadow: ${shadowRule};
    padding: ${s.padding}px;
    display: grid;
    gap: 14px;
  }
  .${scope}__badge {
    justify-self: start;
    display: inline-flex;
    padding: 5px 12px;
    border-radius: 999px;
    background: ${s.accent};
    color: ${s.accentInk};
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
  }
  .${scope}__h2 { margin: 0; font-size: clamp(20px, 3.2vw, 28px); line-height: 1.18; font-weight: 800; color: ${s.ink}; }
  .${scope}__p { margin: 0; color: ${s.muted}; font-size: 0.96em; }
  .${scope}__ul { list-style: none; padding: 0; margin: 4px 0 0; display: grid; gap: 10px; }
  .${scope}__li { display: grid; grid-template-columns: 12px 1fr; gap: 12px; align-items: start; }
  .${scope}__dot { width: 10px; height: 10px; border-radius: 50%; background: ${s.accent}; margin-top: 7px; }
  .${scope}__li strong { display: block; font-size: 0.98em; color: ${s.ink}; }
  .${scope}__li p { margin: 2px 0 0; font-size: 0.9em; color: ${s.muted}; }
  .${scope}__accs { display: grid; gap: 8px; }
  .${scope}__acc { border: 1.5px solid rgba(128,128,128,0.28); border-radius: ${Math.max(8, s.radius - 6)}px; overflow: hidden; background: ${s.bg}; }
  .${scope}__acc summary { cursor: pointer; padding: 14px 16px; font-weight: 700; color: ${s.ink}; list-style: none; }
  .${scope}__acc summary::after { content: '+'; float: right; font-weight: 700; }
  .${scope}__acc[open] summary::after { content: '−'; }
  .${scope}__acc-body { padding: 0 16px 14px; color: ${s.muted}; font-size: 0.94em; }
  .${scope}__cmp { display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 12px; }
  .${scope}__col { border-radius: ${Math.max(8, s.radius - 6)}px; padding: 16px; border: 1.5px solid rgba(128,128,128,0.25); display: grid; gap: 6px; }
  .${scope}__col--bad { background: rgba(232,53,46,0.08); border-color: rgba(232,53,46,0.45); }
  .${scope}__col--good { background: rgba(21,153,87,0.1); border-color: rgba(21,153,87,0.5); }
  .${scope}__col h3 { margin: 0; font-size: 1.05em; }
  .${scope}__col p { margin: 0; color: ${s.muted}; font-size: 0.92em; }
  .${scope}__tag { font-size: 10px; font-weight: 800; letter-spacing: 0.08em; }
  .${scope}__steps { display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px; }
  .${scope}__step { background: ${s.bg}; border: 1.5px solid rgba(128,128,128,0.22); border-radius: ${Math.max(8, s.radius - 6)}px; padding: 14px; display: grid; gap: 6px; }
  .${scope}__num { display: inline-grid; place-items: center; width: 32px; height: 32px; border-radius: 50%; background: ${s.accent}; color: ${s.accentInk}; font-size: 12px; font-weight: 800; }
  .${scope}__step h3 { margin: 0; font-size: 1em; }
  .${scope}__step p { margin: 0; font-size: 0.88em; color: ${s.muted}; }
  .${scope}__flips { display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 12px; }
  .${scope}__flip { border: 0; background: transparent; padding: 0; cursor: pointer; perspective: 900px; min-height: 150px; text-align: left; }
  .${scope}__flip-in { position: relative; display: block; width: 100%; height: 100%; min-height: 150px; transform-style: preserve-3d; transition: transform 0.5s cubic-bezier(.34,1.56,.64,1); }
  .${scope}__flip.is-flipped .${scope}__flip-in { transform: rotateY(180deg); }
  .${scope}__face { position: absolute; inset: 0; backface-visibility: hidden; border-radius: ${Math.max(8, s.radius - 6)}px; border: 2px solid ${s.ink}; padding: 14px; display: flex; flex-direction: column; justify-content: center; gap: 6px; }
  .${scope}__front { background: ${s.bg}; color: ${s.ink}; }
  .${scope}__back { background: ${s.accent}; color: ${s.accentInk}; transform: rotateY(180deg); }
  .${scope}__face small { font-size: 10px; font-weight: 700; letter-spacing: 0.08em; opacity: 0.72; }
  .${scope}__face strong { font-size: 1em; line-height: 1.25; }
  .${scope}__face p { margin: 0; font-size: 0.88em; line-height: 1.4; }
  .${scope}__rates { display: flex; flex-wrap: wrap; gap: 8px; }
  .${scope}__rate { flex: 1 1 48px; min-height: 48px; border-radius: 12px; border: 2px solid ${s.ink}; background: ${s.bg}; color: ${s.ink}; font-weight: 800; font-size: 16px; cursor: pointer; transition: transform 0.14s ease, background-color 0.14s ease; }
  .${scope}__rate:hover { transform: translateY(-2px); }
  .${scope}__rate.is-on { background: ${s.accent}; color: ${s.accentInk}; }
  .${scope}__opts { display: grid; gap: 8px; }
  .${scope}__opt { text-align: left; min-height: 46px; padding: 11px 14px; border-radius: 12px; border: 2px solid rgba(128,128,128,0.35); background: ${s.bg}; color: ${s.ink}; font-weight: 600; font-size: 0.94em; cursor: pointer; }
  .${scope}__opt.is-ok { background: rgba(21,153,87,0.16); border-color: #159957; }
  .${scope}__opt.is-no { background: rgba(232,53,46,0.14); border-color: #e8352e; }
  .${scope}__fb { padding: 12px 14px; border-radius: 12px; background: ${s.bg}; border: 1.5px dashed rgba(128,128,128,0.35); color: ${s.ink}; font-size: 0.92em; font-weight: 600; }
  .${scope}__stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 14px; }
  .${scope}__stat { background: ${s.bg}; border: 2px solid ${s.ink}; border-radius: ${Math.max(8, s.radius - 6)}px; padding: 18px; display: grid; gap: 4px; }
  .${scope}__stat strong { font-size: clamp(32px, 6vw, 48px); line-height: 1; font-weight: 900; color: ${s.ink}; }
  .${scope}__stat span { font-size: 0.9em; color: ${s.muted}; font-weight: 600; }
</style>
<div class="${scope}">${innerHtml}
</div>
${scriptBlock}`
}

export function buildRisePreviewSrcDoc(state: RiseBlockState): string {
  const snippet = buildRiseExportCode(state)
  return `<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0;padding:12px;background:${state.style.bg};min-height:100vh;display:flex;align-items:center;justify-content:center;}body>div{width:100%;}</style></head><body>${snippet}</body></html>`
}
