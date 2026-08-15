import { client } from "./index";

/**
 * The schema is small and append-only, so it is applied with plain idempotent
 * DDL rather than a migration folder. `npm run db:init` calls this, and so does
 * the app on first request, which keeps a fresh Vercel deploy self-healing.
 */
const STATEMENTS = [
  `CREATE TABLE IF NOT EXISTS game_state (
    id INTEGER PRIMARY KEY,
    current_day INTEGER NOT NULL DEFAULT 0,
    starting_cash_cents INTEGER NOT NULL DEFAULT 1000000,
    seed INTEGER NOT NULL DEFAULT 20260815,
    started_at INTEGER NOT NULL,
    last_cycle_at INTEGER
  )`,

  `CREATE TABLE IF NOT EXISTS users (
    id TEXT PRIMARY KEY,
    username TEXT NOT NULL,
    username_lower TEXT NOT NULL,
    instagram_handle TEXT,
    password_hash TEXT NOT NULL,
    cash_cents INTEGER NOT NULL,
    starting_cents INTEGER NOT NULL,
    joined_day INTEGER NOT NULL,
    is_admin INTEGER NOT NULL DEFAULT 0,
    created_at INTEGER NOT NULL
  )`,
  `CREATE UNIQUE INDEX IF NOT EXISTS users_username_lower_idx ON users (username_lower)`,

  `CREATE TABLE IF NOT EXISTS sessions (
    id TEXT PRIMARY KEY,
    user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    expires_at INTEGER NOT NULL
  )`,
  `CREATE INDEX IF NOT EXISTS sessions_user_idx ON sessions (user_id)`,

  `CREATE TABLE IF NOT EXISTS assets (
    id TEXT PRIMARY KEY,
    ticker TEXT NOT NULL,
    name TEXT NOT NULL,
    flavor TEXT NOT NULL,
    blurb TEXT NOT NULL,
    sort_order INTEGER NOT NULL DEFAULT 0,
    price_cents INTEGER NOT NULL,
    prev_price_cents INTEGER NOT NULL,
    anchor_cents INTEGER NOT NULL,
    drift REAL NOT NULL,
    volatility REAL NOT NULL,
    beta REAL NOT NULL,
    jump_chance REAL NOT NULL,
    jump_scale REAL NOT NULL,
    mean_reversion REAL NOT NULL,
    max_daily_move REAL NOT NULL,
    floor_cents INTEGER NOT NULL,
    ceil_cents INTEGER NOT NULL
  )`,
  `CREATE UNIQUE INDEX IF NOT EXISTS assets_ticker_idx ON assets (ticker)`,

  `CREATE TABLE IF NOT EXISTS holdings (
    user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    asset_id TEXT NOT NULL REFERENCES assets(id) ON DELETE CASCADE,
    quantity INTEGER NOT NULL DEFAULT 0,
    cost_basis_cents INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (user_id, asset_id)
  )`,

  `CREATE TABLE IF NOT EXISTS price_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    asset_id TEXT NOT NULL REFERENCES assets(id) ON DELETE CASCADE,
    day INTEGER NOT NULL,
    price_cents INTEGER NOT NULL,
    change_pct REAL NOT NULL
  )`,
  `CREATE UNIQUE INDEX IF NOT EXISTS price_history_asset_day_idx ON price_history (asset_id, day)`,

  `CREATE TABLE IF NOT EXISTS portfolio_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    day INTEGER NOT NULL,
    total_cents INTEGER NOT NULL,
    cash_cents INTEGER NOT NULL,
    holdings_cents INTEGER NOT NULL,
    day_change_pct REAL NOT NULL,
    all_time_change_pct REAL NOT NULL,
    rank INTEGER NOT NULL
  )`,
  `CREATE UNIQUE INDEX IF NOT EXISTS portfolio_history_user_day_idx ON portfolio_history (user_id, day)`,
  `CREATE INDEX IF NOT EXISTS portfolio_history_day_idx ON portfolio_history (day)`,

  `CREATE TABLE IF NOT EXISTS orders (
    id TEXT PRIMARY KEY,
    user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    asset_id TEXT NOT NULL REFERENCES assets(id) ON DELETE CASCADE,
    side TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending',
    reason TEXT,
    quoted_price_cents INTEGER NOT NULL,
    filled_price_cents INTEGER,
    created_day INTEGER NOT NULL,
    resolved_day INTEGER,
    created_at INTEGER NOT NULL
  )`,
  `CREATE INDEX IF NOT EXISTS orders_user_status_idx ON orders (user_id, status)`,
  `CREATE INDEX IF NOT EXISTS orders_status_idx ON orders (status)`,

  `CREATE TABLE IF NOT EXISTS scheduled_events (
    id TEXT PRIMARY KEY,
    kind TEXT NOT NULL,
    scope TEXT NOT NULL,
    asset_id TEXT REFERENCES assets(id) ON DELETE CASCADE,
    magnitude REAL NOT NULL DEFAULT 1,
    target_day INTEGER,
    status TEXT NOT NULL DEFAULT 'pending',
    note TEXT,
    created_at INTEGER NOT NULL
  )`,
  `CREATE INDEX IF NOT EXISTS scheduled_events_status_idx ON scheduled_events (status)`,

  `CREATE TABLE IF NOT EXISTS market_days (
    day INTEGER PRIMARY KEY,
    iso_date TEXT NOT NULL,
    market_return REAL NOT NULL,
    event_kind TEXT,
    event_scope TEXT,
    event_asset_id TEXT,
    note TEXT,
    orders_filled INTEGER NOT NULL DEFAULT 0,
    orders_rejected INTEGER NOT NULL DEFAULT 0,
    created_at INTEGER NOT NULL
  )`,
];

let applied: Promise<void> | null = null;

export async function ensureSchema(): Promise<void> {
  applied ??= (async () => {
    for (const statement of STATEMENTS) {
      await client.execute(statement);
    }
  })();
  return applied;
}
