# Entertrainer — Contributor & agent guide

Read [`DESIGN.md`](DESIGN.md) for the live Dec 2026 brand system and route map.

## Ground rules
- Only keep what is visible on the live site: `/` (hero sun + 3 drawers), **Elevate** (*Mind Glitch* shorts), **Empower** (AI skills), and **Engage** (*Stack*, *Word of the Day*, *Afterimage*, *Mind Reader*).
- Canonical origin: `https://www.entertrainer.in` (keep `nuxt.config.ts`, `vercel.json`, `public/sitemap.xml`, `public/robots.txt`, and `content/social-previews.ts` in sync).
- Keep unknown slugs returning real 404s (`createError({ statusCode: 404, fatal: true })`) — never silently fall back to item 0.
- Use one icon drawing style, plain second-person copy, `#FFFFFF` light paper (`#0B0B0C` dark), `#161618` ink, and `#FFD43B` strictly as a fill (never yellow text on light backgrounds).
- Respect both OS `prefers-reduced-motion` and Settings → Motion (`data-reduce-motion="on"`).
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
