# Paper Street

A fantasy stock market for an Instagram following. Followers sign up, get
$10,000 in play money, trade nine fictional assets once a day, and a leaderboard
graphic gets rendered every morning for posting.

Trades do not fill instantly. Anything placed today settles at tomorrow's price,
which is what makes the overnight leaderboard worth watching.

---

## Quick start

```bash
npm install
cp .env.example .env
npm run db:init          # creates the database and the nine assets at day 0
npm run dev              # http://localhost:3000
```

To see it with a full board straight away:

```bash
npm run seed:demo        # 14 demo players, 21 days of trading
```

Every demo account's password is `demo1234`.

---

## The daily routine

This is the loop you run once a day to get a post out.

```bash
npm run day              # advance the market, settle orders, write the snapshot
npm run render           # 1080x1350 PNG for a portrait post
npm run render:race      # 1080x1920 MP4 for a Reel or Story
```

Or all three at once:

```bash
npm run post
```

Output lands in `out/day-XXX/`:

| File | What it is |
|---|---|
| `leaderboard.json` | Full snapshot: prices, rankings, fills, per-player history |
| `leaderboard.csv` | Ranked table, opens in any spreadsheet |
| `leaderboard.png` | 1080x1350 graphic, ready to post |
| `race.mp4` | 1080x1920 animated bar chart race |

`out/latest.json` always points at the most recent day, which is what the
renderers read by default.

### Scripting drama

Events override normal price drift for one day, for when the board needs a
story.

```bash
npm run event -- crash                 # the whole market falls
npm run event -- rally                 # the whole market rises
npm run event -- pump GRVL             # one asset rips
npm run event -- dump BOGW             # one asset collapses
npm run event -- squeeze LARK --magnitude 1.5
npm run event -- crash --day 30 --note "Rates decision lands badly"
npm run event -- --list                # what is queued
npm run event -- --clear               # cancel queued events
```

Queue the event, then run `npm run day` to play it out. The `--note` text is
printed on the leaderboard graphic, so it doubles as your caption.

Available kinds: `crash`, `flash_crash`, `rally`, `melt_up` (market-wide) and
`pump`, `dump`, `squeeze` (single asset).

---

## How the market works

Each asset moves on a daily log-return assembled from five parts:

```
drift              long-run direction
beta * market      the shared market factor, so days feel correlated
volatility         the asset's own noise
jump               occasional larger swing
meanReversion      pull back toward a drifting anchor price
```

The result is capped by the asset's `maxDailyMove` and bounded by a hard floor
and ceiling, so a price can never go negative or run away. Mean reversion toward
an anchor that drifts with the asset's trend is what stops long runs from either
collapsing to zero or exploding, which is the usual failure of a naive random
walk.

Everything is seeded, so a given day is reproducible from `(seed, day, assetId)`.

### The assets

| Ticker | Name | Family | Character |
|---|---|---|---|
| `HALB` | Halberd Utilities | Steady | Barely moves |
| `BRND` | Brindle Foods | Steady | Defensive, lowest volatility |
| `KSTL` | Kestrel Freight | Steady | Tracks the market closely |
| `TSRA` | Tessera Grid | Growth | Priced for perfection |
| `NVFX` | Novaflux Robotics | Growth | High beta, big swings |
| `LARK` | Larkspur Biotech | Volatile | Binary trial-result jumps |
| `CNDR` | Cindershale Energy | Volatile | Negative beta, rises in a crash |
| `BOGW` | Bogwater Labs | Wildcard | Meme stock, squeeze-prone |
| `GRVL` | Gravel Coin | Wildcard | Extreme volatility |

`CNDR`'s negative beta matters: it means a cautious contrarian can win a week
where everyone else is down, which keeps the leaderboard from being a single
bet on the market.

### Testing the engine on its own

```bash
npm run sim                                   # 30 days, no database
npm run sim -- --days 90 --seed 4242
npm run sim -- --days 30 --event 10:crash --event 18:pump:GRVL
```

Prints per-asset start and end price, daily volatility, best and worst day,
maximum drawdown and a sparkline, then checks that no asset broke its bounds,
exceeded its daily cap or went flat.

---

## Deploying to Vercel

The website deploys to Vercel. The daily cycle and the renderers stay on your
machine, because rendering needs a real browser.

### 1. A database Vercel can reach

Local development uses a SQLite file, which a serverless deployment cannot use.
Create a [Turso](https://docs.turso.tech) database, which speaks the same
protocol:

```bash
turso db create paper-street
turso db show paper-street --url        # -> DATABASE_URL
turso db tokens create paper-street     # -> DATABASE_AUTH_TOKEN
```

### 2. Environment variables

Set these in the Vercel project settings:

| Variable | Value |
|---|---|
| `DATABASE_URL` | `libsql://paper-street-you.turso.io` |
| `DATABASE_AUTH_TOKEN` | The token from above |
| `ADMIN_TOKEN` | Any long random string, `openssl rand -hex 32` |

The schema and the nine assets are created automatically on the first request,
so there is no migration step to run.

### 3. Point your local scripts at the same database

Put the same `DATABASE_URL` and `DATABASE_AUTH_TOKEN` in your local `.env`. Now
`npm run post` advances the live game and renders the graphics from it.

### Advancing the day without a laptop

`POST /api/admin/run-day` runs the cycle server-side:

```bash
curl -X POST https://your-app.vercel.app/api/admin/run-day \
  -H "Authorization: Bearer $ADMIN_TOKEN"
```

It returns the snapshot as JSON but renders no graphics. Use one or the other,
not both on the same day: the cycle refuses to run a day twice, so if you
trigger it here you will need to pull the snapshot down before rendering.

---

## Rendering requirements

The renderers drive headless Chromium and encode with ffmpeg.

```bash
npx playwright install chromium
# macOS
brew install ffmpeg
# Debian or Ubuntu
sudo apt install ffmpeg
```

Instagram wants H.264 MP4. If only a VP8-capable ffmpeg is found the renderer
writes a `.webm` instead and says so, which is a signal to install a full
ffmpeg before posting.

Useful flags:

```bash
npm run render -- --top 8
npm run render:race -- --seconds 15 --fps 30 --hold 2
npm run render -- --input out/day-014/leaderboard.json
```

---

## Project layout

```
src/
  db/          schema, connection, idempotent DDL, seeding
  market/      rng, price engine, scripted events, the daily cycle
  render/      HTML templates and the browser and ffmpeg plumbing
  design/      the colour and radius tokens shared by site and graphics
  lib/         money, auth, sessions, portfolio queries
  app/         Next.js App Router pages and server actions
  components/  chart, nav, trade card, forms
scripts/       simulate, init-db, seed-demo, daily-cycle, event, renderers
out/           generated snapshots and graphics
```

### A note on money

Every monetary value is an integer number of cents, and share quantities are
whole integers. No float ever represents money, so hundreds of daily cycles
cannot accumulate rounding drift. `src/lib/money.ts` holds the only conversions.

### A note on colour

Gains and losses use a green and red pair, which sit close together under
deuteranopia the way every finance palette does. They are therefore never
allowed to carry meaning alone: every percentage prints an explicit `+` or `-`
sign and an up or down caret, so the direction survives without colour. The
citron brand accent is used only for interface chrome and never encodes a
direction.
