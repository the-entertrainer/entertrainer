# Entertrainer contributor and agent guide

Read [`DESIGN.md`](DESIGN.md) for the unified Dec 2026 brand system, palette, coiled snake mark, and route map.

## Ground rules
- The whole site is one deck of cards (`components/ed/CardDeck.vue`, mounted in `app.vue`): a receding, endless stack where a series card (Braincurd) opens onto its own cards, one per film, film cards grow into `/[slug]`, and the others turn over. Cards and layout maths live in `utils/deck.ts`, artwork in `components/ed/CardArt.vue`. The mark above and the one menu below are the only controls: no other bars, footers, search or settings.
- Canonical origin: `https://www.entertrainer.in` (keep `nuxt.config.ts`, `vercel.json`, `public/sitemap.xml`, `public/robots.txt`, and `content/social-previews.ts` in sync).
- Content is films (`content/films.ts`), About cards and AstroClock (`/astroclock`), which Naveen asked back. Every film goes through `studio/stitch`, which puts the opening card on it, except Naveen's own (`studio/about`), which opens on him. It plays from his card with a handwritten note under it (`components/ed/NaveenNote.vue`). Pigeons of U Block is Hindi with English subtitles, for adults, and always asks your age first. Skills, other tools and games were dropped; do not bring them back. Nothing about an unreleased film (name, characters, stills) goes on the site or a preview until Naveen says so.
- AstroClock (`utils/astro`, `components/ed/astro`) keeps birth details in the browser and calls no outside service. `npm run check` holds its positions against Swiss Ephemeris; if you change `engine.ts`, it must still pass. Once set up, its card turns over to today at a glance (`Widget.vue`). Forecasts are plain conversational English under General, Love, Career, Money and Health (`utils/astro/words.ts`), with no jargon in the sentences. Readings are always worded as tradition, never as fact or as advice on health, money or law, and the truth page stays.
- Cards are dealt newest first, by `updated` (films in `content/films.ts`, AstroClock in `utils/deck.ts`). Set it whenever you publish or recut something. `Up next` on a film page stays in episode order.
- In the menu, Originals holds one card per series, never the episodes. A film card prints its number and name along its foot (`episode` in `content/films.ts`). `opening` is how long a film's opening cards run, and must match `studio/stitch/films.mjs`: the player's skip button jumps there.
- Braincurd (once Mind Glitch; the name is `MIND_SERIES` in `content/films.ts`) is drawn by `studio/risocut`: flat cut paper that flows from scene to scene, where the picture teaches the idea. Its script, voice and timing come from `studio/poub`, and do not change. Its logo (`utils/braincurd.ts`) draws both the series card and the intro on every film; the line under the name is (dimag ka dahi). Its narrators are fixed (Naveen chose them): in the first five films English is the Qwen3-TTS voice in `studio/poub/voice/narrator_en.flac` and Hindi is Sarvam Bulbul v3, speaker shubh. Film six keeps that English voice and has the ElevenLabs voice Niraj in Hindi. From film seven on Niraj reads both. Record only with `studio/poub/voice.py`, or cut an ElevenLabs reading with `studio/poub/takes.py`. Both check every line against the script; listen to the lines it lists. Never swap either voice unless Naveen asks.
- Keep unknown slugs returning real 404s (`createError({ statusCode: 404, fatal: true })`); never silently fall back to item 0.
- Single source of truth for the coiled snake logo and brand colors: [`utils/brandMark.ts`](utils/brandMark.ts). Run `node scripts/refresh-brand-icons.mjs` if the mark changes.
- Use one icon drawing style (`EdSignalIcon`), plain second-person copy with no em dashes, and the palette in `DESIGN.md`: one quiet ground `#EBE7DC`, ink `#17181B`, and strong flat colour only on the cards.
- Respect OS `prefers-reduced-motion`. Keyboard users get a pause button that appears on focus.
- Never precache videos or large media in Workbox.

## Development
```bash
npm ci
NUXT_TELEMETRY_DISABLED=1 npm run dev
```

## Start from main, every time
Several sessions work on this site at once, and `main` is the truth. Nobody's newer edit may be lost.
- Before you start each piece of work, run `git fetch origin main` and begin from `origin/main`, not from an older copy or from memory.
- Look at the open pull requests that touch the same files, and keep out of the lines they change where you can.
- Fetch again before you push and before you merge. If `main` has moved, bring it in, keep both sides of any conflict, and run the checks again.
- Never force-push over, revert or overwrite work you did not make.

## Before merge
CI runs both on every push and PR:
```bash
npm run check
npm run build
```
