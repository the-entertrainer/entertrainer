# Entertrainer Brand Guide

One immersive site, one story, told with as little as possible.

## The story
Kundalini, the serpent, sleeps in three and a half coils at the foot of a pillar. You wake it and climb together. There are eight centres, root to crown, and one film at each. Past the crown it is first light, and the serpent closes into a circle around Naveen's portrait.

The timeless being is only ever hinted at. Never draw a human body, organs or bones. The pillar is 33 stones in the measure of a spine (4, 5, 5, 12, 7) on its four natural curves (`utils/pillar.ts`).

## Restraint
- One subject, one colour of air, one light. If something can go, it goes.
- The serpent has one side of the screen to itself and the film the other.
- One ring of light opens at the centre you have reached (chakra means wheel). Lamps between the stones light once the serpent has passed.
- Films are muted to the mist until you point at them. Touch screens keep some colour.
- Words: a title and a play button. The description lives on the film page.

## Colour
| Use | Value |
|---|---|
| Mist, high to low | `#7D909D` to `#B4C1C9` |
| First light | `#EBE0CA` |
| Ink | `#17181B` |
| Lamp | warm white, only as light |

The logo palette lives in [`utils/brandMark.ts`](utils/brandMark.ts).

## The serpent (`utils/serpentModel.ts`)
- One rigid skull on a chain of 180 vertebrae. Links never stretch, no joint passes its limit, and the head can never deform.
- The body follows the path of its own head, belly to the surface. Only the last 30 joints pose, to lift and turn the head.
- 25 rows of scales, a single row of belly plates, crown shields, seven lip plates a side, round pupils, no eyelids, forked tongue. The hood opens only from the brow upward.
- Polished steel.

## Motion
- One thing leads at a time. Every move starts and ends at rest (two damped springs in a row).
- The horizon never tilts. One gesture is one step. Long jumps dissolve instead of racing.
- With OS `prefers-reduced-motion`, stops cross-fade, films do not play by themselves and nothing drifts.
- Keyboard users get a pause button that appears on focus.

## Type
- Display: `Fraunces`, weight 400, `opsz` 144, `SOFT` 40, `WONK` 0.
- Interface: `Archivo`. Devanagari: `Noto Sans Devanagari`.

## Mark and preloader
The coiled snake `e` in [`utils/brandMark.ts`](utils/brandMark.ts). The preloader draws it once per tab session on the same mist, then dissolves into the sleeping serpent. Run `node scripts/refresh-brand-icons.mjs` after changing it.

## Routes
| Route | What it is |
|---|---|
| `/` | The climb, ending at the portrait and LinkedIn link |
| `/elevate/[slug]` | A film with sound, subtitles and Hindi, over the same world |
| anything else | A real 404 over the sleeping serpent |

Canonical origin: `https://www.entertrainer.in`. Workbox precaches the app shell, fonts and brand marks, never videos.
