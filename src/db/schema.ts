import {
  index,
  integer,
  primaryKey,
  real,
  sqliteTable,
  text,
  uniqueIndex,
} from "drizzle-orm/sqlite-core";

/**
 * All money is stored as integer cents. Share quantities are whole integers.
 * Nothing in this schema stores a float that represents money, so no rounding
 * drift can accumulate across hundreds of daily cycles.
 */

export const gameState = sqliteTable("game_state", {
  id: integer("id").primaryKey(), // always 1
  currentDay: integer("current_day").notNull().default(0),
  startingCashCents: integer("starting_cash_cents").notNull().default(1_000_000),
  seed: integer("seed").notNull().default(20260815),
  startedAt: integer("started_at").notNull(),
  lastCycleAt: integer("last_cycle_at"),
});

export const users = sqliteTable(
  "users",
  {
    id: text("id").primaryKey(),
    username: text("username").notNull(),
    usernameLower: text("username_lower").notNull(),
    instagramHandle: text("instagram_handle"),
    passwordHash: text("password_hash").notNull(),
    cashCents: integer("cash_cents").notNull(),
    startingCents: integer("starting_cents").notNull(),
    joinedDay: integer("joined_day").notNull(),
    isAdmin: integer("is_admin", { mode: "boolean" }).notNull().default(false),
    createdAt: integer("created_at").notNull(),
  },
  (t) => [uniqueIndex("users_username_lower_idx").on(t.usernameLower)],
);

export const sessions = sqliteTable(
  "sessions",
  {
    id: text("id").primaryKey(),
    userId: text("user_id")
      .notNull()
      .references(() => users.id, { onDelete: "cascade" }),
    expiresAt: integer("expires_at").notNull(),
  },
  (t) => [index("sessions_user_idx").on(t.userId)],
);

/** Broad behavioural family. Drives copy and grouping, not the maths. */
export type AssetFlavor = "steady" | "growth" | "volatile" | "meme";

export const assets = sqliteTable(
  "assets",
  {
    id: text("id").primaryKey(),
    ticker: text("ticker").notNull(),
    name: text("name").notNull(),
    flavor: text("flavor").$type<AssetFlavor>().notNull(),
    blurb: text("blurb").notNull(),
    sortOrder: integer("sort_order").notNull().default(0),

    priceCents: integer("price_cents").notNull(),
    prevPriceCents: integer("prev_price_cents").notNull(),
    /** Slow-moving trend line the price is pulled back toward. */
    anchorCents: integer("anchor_cents").notNull(),

    /** Mean daily log-return. 0.0004 is roughly +10%/year. */
    drift: real("drift").notNull(),
    /** Standard deviation of the asset's own daily log-return. */
    volatility: real("volatility").notNull(),
    /** Sensitivity to the shared market factor. Negative = hedge. */
    beta: real("beta").notNull(),
    /** Probability per day of a larger one-off swing. */
    jumpChance: real("jump_chance").notNull(),
    /** Scale of that swing, in log-return terms. */
    jumpScale: real("jump_scale").notNull(),
    /** How hard the price is pulled back to the anchor. 0 = never. */
    meanReversion: real("mean_reversion").notNull(),
    /** Hard cap on a normal day's move, as a fraction (0.08 = 8%). */
    maxDailyMove: real("max_daily_move").notNull(),

    floorCents: integer("floor_cents").notNull(),
    ceilCents: integer("ceil_cents").notNull(),
  },
  (t) => [uniqueIndex("assets_ticker_idx").on(t.ticker)],
);

export const holdings = sqliteTable(
  "holdings",
  {
    userId: text("user_id")
      .notNull()
      .references(() => users.id, { onDelete: "cascade" }),
    assetId: text("asset_id")
      .notNull()
      .references(() => assets.id, { onDelete: "cascade" }),
    quantity: integer("quantity").notNull().default(0),
    /** Total cents ever paid in, used for per-position average cost. */
    costBasisCents: integer("cost_basis_cents").notNull().default(0),
  },
  (t) => [primaryKey({ columns: [t.userId, t.assetId] })],
);

export const priceHistory = sqliteTable(
  "price_history",
  {
    id: integer("id").primaryKey({ autoIncrement: true }),
    assetId: text("asset_id")
      .notNull()
      .references(() => assets.id, { onDelete: "cascade" }),
    day: integer("day").notNull(),
    priceCents: integer("price_cents").notNull(),
    changePct: real("change_pct").notNull(),
  },
  (t) => [uniqueIndex("price_history_asset_day_idx").on(t.assetId, t.day)],
);

export const portfolioHistory = sqliteTable(
  "portfolio_history",
  {
    id: integer("id").primaryKey({ autoIncrement: true }),
    userId: text("user_id")
      .notNull()
      .references(() => users.id, { onDelete: "cascade" }),
    day: integer("day").notNull(),
    totalCents: integer("total_cents").notNull(),
    cashCents: integer("cash_cents").notNull(),
    holdingsCents: integer("holdings_cents").notNull(),
    dayChangePct: real("day_change_pct").notNull(),
    allTimeChangePct: real("all_time_change_pct").notNull(),
    rank: integer("rank").notNull(),
  },
  (t) => [
    uniqueIndex("portfolio_history_user_day_idx").on(t.userId, t.day),
    index("portfolio_history_day_idx").on(t.day),
  ],
);

export type OrderSide = "buy" | "sell";
export type OrderStatus = "pending" | "filled" | "rejected" | "cancelled";

export const orders = sqliteTable(
  "orders",
  {
    id: text("id").primaryKey(),
    userId: text("user_id")
      .notNull()
      .references(() => users.id, { onDelete: "cascade" }),
    assetId: text("asset_id")
      .notNull()
      .references(() => assets.id, { onDelete: "cascade" }),
    side: text("side").$type<OrderSide>().notNull(),
    quantity: integer("quantity").notNull(),
    status: text("status").$type<OrderStatus>().notNull().default("pending"),
    /** Why a rejected order failed, shown back to the user. */
    reason: text("reason"),
    /** Price shown on the trade screen when the order was placed. */
    quotedPriceCents: integer("quoted_price_cents").notNull(),
    filledPriceCents: integer("filled_price_cents"),
    createdDay: integer("created_day").notNull(),
    resolvedDay: integer("resolved_day"),
    createdAt: integer("created_at").notNull(),
  },
  (t) => [
    index("orders_user_status_idx").on(t.userId, t.status),
    index("orders_status_idx").on(t.status),
  ],
);

export type EventKind =
  | "crash"
  | "rally"
  | "flash_crash"
  | "melt_up"
  | "pump"
  | "dump"
  | "squeeze";
export type EventScope = "market" | "asset";

/**
 * Manually scheduled market drama. A pending event is consumed by the next
 * daily cycle (or the cycle for `targetDay`, when one is set).
 */
export const scheduledEvents = sqliteTable(
  "scheduled_events",
  {
    id: text("id").primaryKey(),
    kind: text("kind").$type<EventKind>().notNull(),
    scope: text("scope").$type<EventScope>().notNull(),
    assetId: text("asset_id").references(() => assets.id, { onDelete: "cascade" }),
    /** Multiplier on the event's base size. 1 = as scripted. */
    magnitude: real("magnitude").notNull().default(1),
    targetDay: integer("target_day"),
    status: text("status").$type<"pending" | "applied">().notNull().default("pending"),
    note: text("note"),
    createdAt: integer("created_at").notNull(),
  },
  (t) => [index("scheduled_events_status_idx").on(t.status)],
);

export const marketDays = sqliteTable("market_days", {
  day: integer("day").primaryKey(),
  isoDate: text("iso_date").notNull(),
  /** The shared market factor's realised return that day. */
  marketReturn: real("market_return").notNull(),
  eventKind: text("event_kind").$type<EventKind>(),
  eventScope: text("event_scope").$type<EventScope>(),
  eventAssetId: text("event_asset_id"),
  note: text("note"),
  ordersFilled: integer("orders_filled").notNull().default(0),
  ordersRejected: integer("orders_rejected").notNull().default(0),
  createdAt: integer("created_at").notNull(),
});

export const schema = {
  gameState,
  users,
  sessions,
  assets,
  holdings,
  priceHistory,
  portfolioHistory,
  orders,
  scheduledEvents,
  marketDays,
};
