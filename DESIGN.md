# Entertrainer Brand Guide

Unified Dec 2026 identity for **Entertrainer**, a kinetic cognitive science and instructional design studio.

## Manifesto
"Entertrainer is not a typo. It's a manifesto. If it doesn't hold attention, it can't transfer knowledge."

## Coiled snake mark and wordmark
Single source of truth: [`utils/brandMark.ts`](utils/brandMark.ts).
- **Mark**: The coiled ouroboros snake forming a lowercase `e` with diamond dorsal scales and a Signal Ember (`#FF4D2A`) forked tongue.
- **Wordmark** (`components/ed/Wordmark.vue`): Coiled snake mark paired with lowercase `entertrainer` in `Archivo` 800 (`-0.055em` tracking). In dark mode the snake turns `#FFD43B` with `#111114` scales and eye.
- **Preloader** (`components/ed/Preloader.vue`): Procedural Canvas2D coiled snake animation on `#09090B` (home `/` only, once per tab session, static SVG fallback for reduced motion).
- **Family marks** (`components/brand/Mark.vue`): 48×48 sun disc with 3px strokes for games (`stack`, `afterimage`, `mind-reader`, and snake-`e` fallback).

## Palette
| Token | Light | Dark | Use |
|---|---|---|---|
| `--paper` | `#FAF9F5` | `#09090B` | Primary ground (Gallery Chalk / Studio Obsidian) |
| `--surface-elevated` | `#FFFFFF` | `#17171C` | Cards and interactive stages |
| `--ink` | `#111114` | `#F5F2EA` | Primary type and structural rules |
| `--accent` | `#FFD43B` | `#FFD43B` | Solar Gold fill and active state (never text on light) |
| `--accent-text` | `#855E00` | `#FFD43B` | Accessible yellow-family text |
| `--cobalt` | `#2E5BFF` | `#759BFF` | Storyline 360 and instructional design blueprint callouts |
| `--ember` | `#FF4D2A` | `#FF6347` | Snake tongue, overload states, and live markers |

## Typography
- **Display**: `Fraunces` (variable `opsz` 144, `SOFT`, `WONK`) for Vedic verses and headlines
- **Interface & Wordmark**: `Archivo` (variable `100–900`) for wordmark, UI copy, and kinetic motion
- **Meta & Code**: `IBM Plex Mono` (`400`, `500`, `600`) for `.br-meta` tags and Storyline 360 JavaScript snippets
- **Devanagari**: `Noto Sans Devanagari` for Hindi titles and subtitles

## Motion
- Hero sun (`components/brand/Sun.vue`): Three.js GLSL photosphere, corona, and embers, paused offscreen, when tab is hidden, or under reduced motion.
- Rotating verse (`components/brand/SunQuote.vue`): 56 Vedic verses cycling with heat-haze dissolve on desktop and blur/rise on phones; pause button included.
- Kinetic showcase (`pages/index.vue`, `components/ed/CogSciPlayground.vue`, `components/ed/StorylineStudio.vue`): GSAP + ScrollTrigger reveals and interactive cognitive science labs, respecting OS `prefers-reduced-motion` and Settings -> Motion (`Full / Calm / Off`).

## Live routes
| Section | Routes |
|---|---|
| Home | `/` (Sun hero + interactive CogSci playground + 3 studio showcases) |
| Elevate | `/elevate`, `/elevate/[slug]` (5 *Mind Glitch* shorts EN / HI + ID playbooks) |
| Empower | `/empower`, `/empower/[slug]` (Storyline 360 Studio + 5 portable `SKILL.md` guides) |
| Engage | `/engage`, `/engage/stack`, `/engage/word-of-the-day`, `/engage/afterimage`, `/engage/read-my-mind` |

## Social & PWA
- Canonical origin: `https://www.entertrainer.in`
- App icons are rasterized from `utils/brandMark.ts` via `server/routes/brand/[file].ts` and `scripts/refresh-brand-icons.mjs`.
- Workbox precaches only the app shell, fonts, and `favicon.svg`, never videos or large media.
