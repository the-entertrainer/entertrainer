# Entertrainer Brand Guide

One serpent, too large to see whole. The site is what you see as you travel along it.

## The idea
You are in the hollow of the serpent's coils. Its body fills the screen, slides, breathes and lifts its scales under your hand. Eight films hang beside it, and each one is truly mirrored in the scales around it. The journey ends at the eye: the pupil opens and Naveen's portrait looks out.

- Never show the whole snake. Parts only.
- The steel has no colour of its own. Colour comes from the films, the portrait and the amber eye.
- Light falls dark where the words sit. Never put words on bright scales.

## The body (`utils/colossus.ts`)
- Every scale is its own domed plate: 27 staggered rows, one row of wide belly plates, free edges to the tail, each lying over the next. Dark saddles run down the back.
- The studio it mirrors is drawn in the shader: bright sky, hard horizon, dark floor, a few softboxes. That contrast is what reads as polished metal.
- The scales part around the eye, and the body closes into a snout beyond it.
- Phones get lighter geometry and the same shading. Slow devices lose sharpness before smoothness.

## Motion
- Next or previous: you sweep in close and look along the skin as it runs by, then settle.
- Long jumps: the scales close over the screen and open somewhere else.
- Opening a film: it flies from its place on the serpent into the page's own player, and back when you close it.
- Your pointer lifts the scales it is over. A tap sends a ring through them.
- Every move starts and ends at rest. One gesture is one step.
- With OS `prefers-reduced-motion`, stops cross-fade, films do not play by themselves and nothing drifts.
- Keyboard users get a pause button that appears on focus.

## Navigation
Scroll, swipe, arrow keys, Home and End. At the foot: back, ten small scales (each names its place when you point at it), next.

## Colour
| Use | Value |
|---|---|
| Ink (ground) | `#0A0F14` |
| Words | `#F0EADB`, quieter `#C6CBCC` |
| Steel | reflection only |
| Eye | amber, once, at the end |

The logo palette lives in [`utils/brandMark.ts`](utils/brandMark.ts).

## Type
- Display: `Fraunces`, weight 400, `opsz` 144, `SOFT` 40, `WONK` 0.
- Interface: `Archivo`. Devanagari: `Noto Sans Devanagari`.

## Mark and preloader
The coiled snake `e` in [`utils/brandMark.ts`](utils/brandMark.ts). The preloader draws it in steel once per tab session, then light finds the scales. Run `node scripts/refresh-brand-icons.mjs` after changing it.

## Routes
| Route | What it is |
|---|---|
| `/` | The journey along the serpent, ending at the eye |
| `/elevate/[slug]` | A film with sound, subtitles and Hindi, over the dimmed serpent |
| anything else | A real 404 over the scales |

Canonical origin: `https://www.entertrainer.in`. Workbox precaches the app shell, fonts and brand marks, never videos.
