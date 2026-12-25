# Entertrainer · Brand guide

Updated Dec 2026 to match the live site.

## The idea
"Entertrainer is not a typo. It's a manifesto. If it doesn't hold attention, it can't transfer knowledge."

One calm home screen: a burning 3D sun carrying a rotating Vedic verse above three drawers:
- **Elevate** (`/elevate`) — *Mind Glitch* bilingual 3D psychology shorts (EN / हिन्दी)
- **Empower** (`/empower`) — portable AI skills for Claude, ChatGPT, and Gemini
- **Engage** (`/engage`) — instant one-minute browser games (*Stack*, *Word of the Day*, *Afterimage*, *Mind Reader*)

## Opening ritual & wordmark
- **Preloader** (`components/ed/Preloader.vue`): the original gold ouroboros snake coiling into a lowercase `e` on `#161618`, with a red forked tongue flick (`#E8542A`). Inline SVG, home `/` only, once per tab session, reduced-motion safe.
- **Wordmark** (`components/ed/Wordmark.vue`): the snake-`e` mark paired with lowercase `entertrainer` in Archivo 800 (`-0.055em`). In dark mode the snake turns `#FFD43B` with ink scales and eye.
- **Family marks** (`components/brand/Mark.vue`): 48×48 sun disc, 3px round ink strokes (`stack`, `afterimage`, `mind-reader`, and snake-`e` fallback).

## Palette
| Token | Hex | Use |
|---|---|---|
| `--paper` / `--br-paper` | `#FFFFFF` | Light ground (`#0B0B0C` in dark mode) |
| `--ink` / `--br-ink` | `#161618` | Type, rules, dark stages (drawers, Elevate, Engage cards) |
| `--accent` / `--br-sun` | `#FFD43B` | The sun, active state, primary action fill (never text on light) |
| `--accent-text` / `--br-sun-deep` | `#8A6500` | Yellow-family text on light ground (AA) |
| `--br-ember` | `#C23E1B` | Errors, snake tongue accent (`#E8542A` inside marks) |

## Type
- **Display**: Fraunces (`opsz` 144, tight tracking) — Vedic verse, hub headings
- **Interface**: Archivo — wordmark, navigation, cards, controls
- **Meta**: IBM Plex Mono 11px, uppercase, `+0.12em` (`.br-meta`)
- **Devanagari**: Noto Sans Devanagari — Hindi titles/captions

## Motion
- Hero sun (`components/brand/Sun.vue`): Three.js GLSL photosphere + corona + embers, paused offscreen, when tab is hidden, or under reduced motion.
- Rotating verse (`components/brand/SunQuote.vue`): 56 verses cycling with a heat-haze dissolve on desktop and blur/rise on phones; pause button included.
- Site motion respects OS `prefers-reduced-motion` and Settings → Motion (`Full / Calm / Off`).

## Live routes
| Section | Routes |
|---|---|
| Home | `/` |
| Elevate | `/elevate`, `/elevate/[slug]` (5 *Mind Glitch* shorts, EN / HI) |
| Empower | `/empower`, `/empower/[slug]` (`skeetch-explains`, `mythos-director`, `elevate-explainer`, `master-chief`) |
| Engage | `/engage`, `/engage/stack`, `/engage/word-of-the-day`, `/engage/afterimage`, `/engage/read-my-mind` |

All hidden/retired routes have been removed from the active tree (preserved in git history); legacy URLs redirect cleanly in `nuxt.config.ts` and `vercel.json`.

## Social & PWA
- Canonical origin: `https://www.entertrainer.in`
- App icons are rasterised on demand from the snake-`e` vector via `server/routes/brand/[file].ts`.
- Workbox precaches only the app shell, fonts, and brand SVGs — never videos or large media.
