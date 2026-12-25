# Entertrainer

Kinetic cognitive science labs, bilingual *Mind Glitch* psychology shorts, Articulate Storyline 360 GSAP blueprints, portable AI skills, and one-minute perception games. Built with [Nuxt 3](https://nuxt.com/), Three.js, and GSAP.

## Quick start

```bash
npm ci
NUXT_TELEMETRY_DISABLED=1 npm run dev
```

Open `http://localhost:3000`. Health check: `GET /api/ping` returns `{"ok":true}`.

## Scripts

| Command | Purpose |
| --- | --- |
| `npm run dev` | Local development server |
| `npm run build` | Production build (same as CI) |
| `npm run check` | Paper Signal compliance check |
| `npm run smoke:routes` | Playwright route and responsive smoke check |

## Brand & architecture

- Brand tokens, coiled snake mark, and route map: [`DESIGN.md`](DESIGN.md)
- Canonical logo vector and colors: [`utils/brandMark.ts`](utils/brandMark.ts)
- Contributor rules: [`AGENTS.md`](AGENTS.md) and [`CONTRIBUTING.md`](CONTRIBUTING.md)
