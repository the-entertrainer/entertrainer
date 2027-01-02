# Entertrainer Brand Guide

One deck of cards on a quiet ground. All the colour is on the cards.

## The deck (`components/ed/CardDeck.vue`)
- Cards recede up the page. The front one falls toward you to show the next, and is already waiting at the back as it leaves, so the stack never changes height and nothing pops in or out. Under your hand a card moves with it.
- The card of a series opens onto its films: it turns round, and one card for each film fans out behind it. Escape, the mark or All goes back. Until a series has a film, its card turns over instead.
- A film card grows into its page and folds back into the same card (`utils/grow.ts`). The other cards turn over.
- Scroll, drag, arrow keys, or tap a card behind to bring it forward. The menu deals only one kind of card (Originals holds one card per series, not its episodes), and only appears once there are films.
- The front card leans toward the pointer and catches the light. Nothing else reacts.
- The newest card is always in front: in the deck you land on, and inside every series. A series is as new as its newest film. Order, sizes and depth live in `utils/deck.ts`; a film's `updated` time is in `content/films.ts`.

## Artwork (`components/ed/CardArt.vue`)
- One idea per card, in two or three flat colours, readable at thumbnail size. If the joke needs explaining, redraw it.
- Drawn as vectors, so it stays sharp and can move. It only moves at the front of the deck, one small movement each.
- Keep facts in the picture true.
- The Pigeons of U Block series card carries the show's own title in white (`utils/poubTitle.ts`, traced from the episodes). Never retype it in another font.
- Every film and episode gets its own drawing in this style, never a frame of the film and never an AI image. The same drawing is its poster, and its link preview (`node scripts/build-share-art.mjs` draws `public/share/` from the running site; run it after changing art or adding a film).
- Neighbouring cards never share a ground colour.

## AstroClock
Its card grows into its page like a film. Inside it is one screen tall, like a native app: a bottom bar for Clock, Crew, Reading, My sky and Truth, swipeable, and nothing that needs scrolling on an ordinary phone. The visuals are the controls. The day clock (`components/ed/astro/Dial.vue`) has noon at the top, blue daylight on ink night, the Sun at the time it is, the Moon in its true shape, Abhijit as a yellow band and Rahu as an orange one marked with the coiled snake; drag round it to move through the day, and the birth wheel answers a finger the same way. The crew (`Buddy.vue`, `Stage.vue`, `Crew.vue`, words in `utils/astro/cast.ts`) are small shapes with faces, one for each of the five checks and a sly one for Rahu. Nothing is set out in a grid: the crew, the reading topics and your chapter's planets hang on a balanced mobile (`Mobile.vue`): arched arms on one cord that tip under the weight of whoever is picked, with threads that always meet the shape. Whatever is speaking gives its colour to the one panel below (`Say.vue`). Outlines are 2.5px ink throughout. A character appears only once on a screen, and keeps one look and colour everywhere. They seem to watch you (`utils/astro/alive.ts`): eyes and heads follow your finger, scroll and typing, they turn to whoever is speaking, squish when poked, and blink, wink and look about on their own, all still under reduced motion. Their faces must stay clear of anything drawn across them. They speak only when asked, in the first person and in plain words. Chandra helps you set up one question at a time, and each planet speaks in My sky. Add to a drawing or give it to a character before adding a panel. The card is the same clock. Positions are astronomy-engine with the Lahiri ayanamsha (`utils/astro/engine.ts`). Places come from GeoNames, built by `scripts/build-cities.py` into `public/astro/places.json`.

## Naveen's film (`studio/about`)
- It opens on Naveen talking, who splits into other styles of art until they fill a room, then a drawn Naveen in the card style. The paintings were made on Sogni, and the voiceover is the one he supplied (`studio/about/README.md`). Every scene is timed to one piano performance, and something in each picture always becomes the next, so nothing is simply cut. The opening shot is AI video he made from his own photo and supplied himself. Every other version of him must read as artwork at first glance. Never make a new realistic picture of him. Its sounds are all CC0 recordings (`studio/about/sfx/SOURCES.md`), never synthesized.
- He is drawn over the photograph: blue suit, black shirt, cream buttons, moustache, short beard, his own skin tone (`#8A4B2C`). Keep every style true to that tone.

## Opening card on films
Every film but Naveen's own starts with cards from the same deck: `studio/stitch` draws them and joins them to the shots. Every Braincurd film opens on the animated logo first (`utils/braincurd.ts`, five and a half seconds), then its card. Braincurd says it is a made-up story about a real habit. Pigeons of U Block says it is for adults, that it is fiction, and that it is inspired by HBO's *Animals.*

## Colour
| Use | Value |
|---|---|
| Ground | `#EBE7DC` |
| Sheet | `#FDFBF5` |
| Ink | `#17181B`, quieter `#55534D` |
| Card colours in use | orange `#FF4A1C`, blue `#2257F5`, yellow `#FFCF33`, lilac `#C8B8FF` |

The logo palette lives in [`utils/brandMark.ts`](utils/brandMark.ts).

## Motion
- Springs with a trace of weight. Frames only run while something moves.
- With OS `prefers-reduced-motion`, cards change place at once, pages fade, and artwork is still.
- Keyboard users get a pause button that appears on focus.

## Type
- Display: `Fraunces`, weight 400, `opsz` 144, `SOFT` 40, `WONK` 0.
- Naveen's own hand, only in his note and his film: `Kalam`.
- Interface: `Archivo`. Devanagari: `Noto Sans Devanagari`.

## Mark and preloader
The coiled snake `e` in [`utils/brandMark.ts`](utils/brandMark.ts). The preloader draws it tail to head once per tab session. It flicks its tongue, then travels to its exact place above the deck while the cards come up as one pack and fan out. A tap hurries it along. Run `node scripts/refresh-brand-icons.mjs` after changing it.

## Routes
| Route | What it is |
|---|---|
| `/` | The deck |
| `/[slug]` | A film with sound and subtitles. Adult films ask your age first |
| `/astroclock` | AstroClock. Asks for your birth details once, then opens on your day. Sky wheel, and the honest page about astrology |
| `/elevate/...` | Old links. They redirect to the same film |
| anything else | A real 404 with a gap in the deck |

Canonical origin: `https://www.entertrainer.in`. Workbox precaches the app shell, fonts and brand marks, never videos.
