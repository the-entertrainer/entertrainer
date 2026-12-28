# Entertrainer contributor and agent guide

Read [`DESIGN.md`](DESIGN.md) for the unified Dec 2026 brand system, palette, coiled snake mark, and route map.

## Ground rules
- Keep the site focused on the live architecture: `/` (Hero sun, kinetic CogSci playground, and 3 studio showcases), **Elevate** (*Mind Glitch* shorts + ID playbooks), **Empower** (Storyline 360 Studio + portable AI skills), and **Engage** (*Stack*, *Word of the Day*, *Afterimage*, *Mind Reader*).
- Canonical origin: `https://www.entertrainer.in` (keep `nuxt.config.ts`, `vercel.json`, `public/sitemap.xml`, `public/robots.txt`, `content/skills.ts`, and `content/social-previews.ts` in sync).
- Keep unknown slugs returning real 404s (`createError({ statusCode: 404, fatal: true })`); never silently fall back to item 0.
- Single source of truth for the coiled snake logo and brand colors: [`utils/brandMark.ts`](utils/brandMark.ts). Run `node scripts/refresh-brand-icons.mjs` if the mark changes.
- Use one icon drawing style (`EdSignalIcon`), plain second-person copy with no em dashes, and the illustrated palette from the About portrait: `#E8E1CF` cream paper (`#17181B` dark), `#17181B` ink, dusty blue `#9DB8C6` / `#7C9AB2` as paint, warm brown `#704C36` for small labels.
- Respect both OS `prefers-reduced-motion` and Settings -> Motion (`data-reduce-motion="on"`).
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
