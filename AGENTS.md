# Entertrainer contributor and agent guide

Read [`DESIGN.md`](DESIGN.md) for the unified Dec 2026 brand system, palette, coiled snake mark, and route map.

## Ground rules
- The whole site is one immersive story (`components/ed/SnakeWorld.vue`, mounted in `app.vue`): the kundalini serpent wakes at the foot of a stone pillar and climbs past eight films to Naveen's portrait. Films (`/elevate/[slug]`) and the 404 open over it. Never depict the timeless being as a human body. Keep one subject, one colour of air and one light. No navigation bars, footers, filters, search or settings.
- Canonical origin: `https://www.entertrainer.in` (keep `nuxt.config.ts`, `vercel.json`, `public/sitemap.xml`, `public/robots.txt`, `content/skills.ts`, and `content/social-previews.ts` in sync).
- Keep unknown slugs returning real 404s (`createError({ statusCode: 404, fatal: true })`); never silently fall back to item 0.
- Single source of truth for the coiled snake logo and brand colors: [`utils/brandMark.ts`](utils/brandMark.ts). Run `node scripts/refresh-brand-icons.mjs` if the mark changes.
- Use one icon drawing style (`EdSignalIcon`), plain second-person copy with no em dashes, and the illustrated palette from the About portrait: `#E8E1CF` cream paper (`#17181B` dark), `#17181B` ink, dusty blue `#9DB8C6` / `#7C9AB2` as paint, warm brown `#704C36` for small labels.
- Respect OS `prefers-reduced-motion`. Keyboard users get a pause button that appears on focus.
- Never precache videos or large media in Workbox.

## Development
```bash
npm ci
NUXT_TELEMETRY_DISABLED=1 npm run dev
```

## Before merge
CI runs both on every push and PR:
```bash
npm run check
npm run build
```
