# Entertrainer

The site of Naveen: one endless deck of cards that films grow out of. Built with [Nuxt 3](https://nuxt.com/), plain DOM and CSS transforms.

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
| `npm run check` | No emoji or stray images in the interface, and AstroClock's sky against Swiss Ephemeris |

## Brand & architecture

- Brand tokens, coiled snake mark, and route map: [`DESIGN.md`](DESIGN.md)
- Canonical logo vector and colors: [`utils/brandMark.ts`](utils/brandMark.ts)
- Contributor rules: [`AGENTS.md`](AGENTS.md) and [`CONTRIBUTING.md`](CONTRIBUTING.md)
