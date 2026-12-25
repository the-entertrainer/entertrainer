# Contributing to Entertrainer

## Requirements

- **Node.js** 22.x (matches [CI](.github/workflows/ci.yml); `engines` in `package.json` allows 20.19+).
- **npm** with lockfile installs only: `npm ci`.

## Local development

```bash
npm ci
NUXT_TELEMETRY_DISABLED=1 npm run dev -- --host 0.0.0.0 --port 3000
```

`NUXT_TELEMETRY_DISABLED=1` avoids Nuxt’s interactive telemetry prompt.

## Checks before pushing

```bash
npm run check
NUXT_TELEMETRY_DISABLED=1 npm run build
```

CI runs both on every push to `main` and on pull requests.

## Project layout

| Area | Location |
| --- | --- |
| Routes | `pages/` |
| Shared UI & Interactive Labs | `components/ed/`, `components/brand/` |
| Content & Storyline Blueprints | `content/` |
| Canonical Snake Mark & Palette | `utils/brandMark.ts` |
| Portable Visitor Skills | `public/skills/` |
| Server Icon & Social Card APIs | `server/` |
| Static Assets | `public/` |
