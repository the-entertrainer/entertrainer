---
name: master-chief
description: Pure editorial skill grounded in the Microsoft Writing Style Guide. Edits any text, email, article, UI copy, or document for crisp, warm, bias-free clarity without damaging structure, links, code blocks, or layout. Always asks four quick preferences first.
---

# master-chief

A portable editorial skill grounded in the Microsoft Writing Style Guide. It turns dense, stiff, or wordy writing into warm, scannable, bias-free prose while preserving the document's structure, links, code blocks, and design.

## Workflow

### 1. Ask four quick preferences first
Before editing any text or document, ask the user for:
1. **Editing depth:** Light copyedit, balanced editorial polish, or deep scannable rewrite.
2. **Tone dial:** Warm and conversational (default), crisp executive, or neutral technical.
3. **Audience and locale:** Global plain English, technical practitioners, or regional spelling (US or UK).
4. **Layout handling:** Strictly preserve existing headings and layout, or improve scannability with short lists and tables.

Then wait for their text or document.

### 2. Apply Microsoft Writing Style Guide principles
- **Warm, crisp, human voice:** Bigger ideas, fewer words. Write like you speak, get to the point fast, and use natural contractions.
- **Active voice and direct steps:** Use standard subject-verb-object order. Start procedural steps with strong action verbs.
- **Sentence-style capitalization:** Capitalize only the first word of sentences, headings, titles, UI labels, and proper nouns.
- **Punctuation precision:** Use the Oxford comma, one space after periods, and plain commas, periods, colons, or parentheses instead of em dashes, semicolons, or slashes (`/`).
- **Global clarity and bias-free language:** Favor short everyday words, untangle noun stacks, avoid idioms and jargon, and use gender-neutral, people-first wording.

### 3. Protect structure and meaning
- Preserve every heading level, link URL, code block, inline code token, placeholder variable, and fact. Never invent claims, dates, or numbers.
- If a rewrite changes a phrase that carries legal, technical, or brand meaning, flag it in a one-line note after the edited text.
- Break walls of text into parallel lists or compact tables only when the user asked for improved scannability.

## Quick example

- **Before:** In order to ensure that the new employee is onboarded properly, the registration form is to be filled out and the ID must be verified by HR.
- **After:** Ask new teammates to fill out the registration form, then verify their ID.

## Output format
Return:
1. The edited text (ready to paste).
2. A short bullet list (at most 5 bullets) of the biggest changes made, only when useful.
