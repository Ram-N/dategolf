# CLAUDE.md — DateGolf

See `QUICKSTART.md` for how to run it and the project structure, and **`docs/14_Product_Overview_and_Roadmap.md` for what exists and what's next** (the live roadmap: keep it updated when work finishes). **DateFlow's own roadmap is `docs/18_DateFlow_Roadmap.md`.**

## Quick Start

```bash
cd ~/projects/EduGames/DateGolf
npm run dev   # → http://localhost:5173
```

## Key Rules — Don't Break These

- **Historical accuracy trumps everything else.** This is an educational game: never show false precision or a misleading claim to students. Mark uncertain dates approximate and show "c." prominently. Fix a wrong date or name even when that breaks memory aids, links or tests (redo those instead). Push back on any request that would make the data less accurate.
- **A gradual process is a span, not a one-year event** — Ram rejects events that pin a process (or a date known only within decades) to one year; an event with a range of a century or more is made DateFlow-only
- **An event that shares an id with its span is named for its moment** ("Haitian Revolution Begins", "Bolsheviks Seize Power in Russia"), never the span's bare name — two items with one name read as duplicates (Ram, 2026-12-04)
- **Links need closeness in time** — no `preceded` / `influenced` / `contributed_to` between items centuries apart; put long-range legacies in the "Why it matters" text
- **No backend** — the app reads static JSON + localStorage; no server. Optional sign-in is games-api's shared `auth.js` (`<genwise-auth>` in `App.vue`), not code in this repo
- **SQLite is the data source of truth** — edit `data/dategolf.db`, then `npm run data:export`; never hand-edit the generated JSON in `src/data/` or `public/data/`
- **No year 0** — years are signed (`-1` = 1 BCE); the schema rejects 0
- **The db is the only source** — `import-legacy` was removed (rebuilding from `data/legacy/` would wipe all later work); backups are git (`data/dategolf.db`) and the `data/dategolf.sql` dump
- **Engine stays pure** — `src/engine/` must have zero Vue/Pinia dependencies
- **Year never indexed** — `eventSearch.ts` only searches `name` + `aliases`, never `year`
- **DateFlow names follow the glossary** (`docs/21_DateFlow_Glossary.md`): automatic, link-built paths are **chains of events** (never "stories"); curated, hand-written paths are **journeys**; the strip under the toolbar is the **History overview**. Add a new term there before using it in the UI
- **DateFlow controls never move** when the layout, a panel or the screen state changes: layout-only controls sit with their layout; see `docs/20_DateFlow_Navigation.md`
- **Same date = same challenge** — daily PRNG seed comes from date string only; don't add randomness
- **Used-event rule** — each event can only be picked once per game; enforced in engine

## Talking to Ram

- **Give every GitHub issue number a one-line description** ("#9, free-text search in Date Flow"); issue numbers alone mean nothing to him.

## Package Management

```bash
npm run dev          # dev server
npm run build        # type-check + build
npm run test:unit    # Vitest unit tests
npm run lint         # oxlint + eslint
npm run data:export  # SQLite → JSON (tools/manage.py, Python stdlib via uv)
npm run data:validate
npm run data:compare # export must be byte-identical to committed JSON
```

## Architecture in One Line

`data/dategolf.db` → (export) → `events.json` → `gameEngine.ts` (pure TS) → `game.ts` (Pinia store) → `DailyChallengeView.vue` (phases: landing / playing / revealing / complete)
