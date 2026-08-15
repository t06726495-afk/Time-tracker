import { sql } from "drizzle-orm";

import { ASSET_SEEDS } from "@/market/assets";
import { toCents } from "@/lib/money";

import { db } from "./index";
import { assets, gameState, priceHistory } from "./schema";
import { ensureSchema } from "./migrate";

export const DEFAULT_SEED = 20260815;
export const STARTING_CASH_CENTS = 1_000_000; // $10,000.00

/**
 * Creates the tables, the nine assets, and day 0 of price history. Safe to run
 * repeatedly: existing assets and game state are left alone so a re-run never
 * resets a live game.
 */
export async function seedMarket(): Promise<{ created: boolean }> {
  await ensureSchema();

  const existing = await db.select().from(gameState).limit(1);
  if (existing.length > 0) return { created: false };

  const now = Date.now();

  await db.insert(gameState).values({
    id: 1,
    currentDay: 0,
    startingCashCents: STARTING_CASH_CENTS,
    seed: DEFAULT_SEED,
    startedAt: now,
  });

  for (const [index, seed] of ASSET_SEEDS.entries()) {
    const priceCents = toCents(seed.startPrice);
    await db
      .insert(assets)
      .values({
        id: seed.id,
        ticker: seed.ticker,
        name: seed.name,
        flavor: seed.flavor,
        blurb: seed.blurb,
        sortOrder: index,
        priceCents,
        prevPriceCents: priceCents,
        anchorCents: priceCents,
        drift: seed.drift,
        volatility: seed.volatility,
        beta: seed.beta,
        jumpChance: seed.jumpChance,
        jumpScale: seed.jumpScale,
        meanReversion: seed.meanReversion,
        maxDailyMove: seed.maxDailyMove,
        floorCents: toCents(seed.floor),
        ceilCents: toCents(seed.ceil),
      })
      .onConflictDoNothing();

    await db
      .insert(priceHistory)
      .values({ assetId: seed.id, day: 0, priceCents, changePct: 0 })
      .onConflictDoNothing();
  }

  return { created: true };
}

/** Current day number, creating the game on first call. */
export async function getGameState() {
  const rows = await db.select().from(gameState).where(sql`id = 1`).limit(1);
  if (rows.length === 0) {
    await seedMarket();
    const retry = await db.select().from(gameState).where(sql`id = 1`).limit(1);
    return retry[0];
  }
  return rows[0];
}
