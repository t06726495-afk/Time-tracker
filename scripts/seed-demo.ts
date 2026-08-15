/**
 * Fills the game with believable demo players and random daily trading, so the
 * leaderboard and renderers can be exercised before anyone real signs up.
 *
 *   npm run seed:demo -- --players 14 --days 21
 */
import { and, eq } from "drizzle-orm";

import { db } from "@/db";
import { assets, holdings, orders, users } from "@/db/schema";
import { getGameState, seedMarket, STARTING_CASH_CENTS } from "@/db/seed";
import { hashPassword } from "@/lib/auth";
import { runDailyCycle } from "@/market/cycle";
import { createRng } from "@/market/rng";

const HANDLES = [
  "mira.k", "tomasz_w", "adaeze.o", "renner", "yuki.mtn", "bo_delacroix",
  "sanne", "priya.rk", "leif.h", "carmen_vs", "otis.b", "nadia.zr",
  "kwame.a", "ingrid_ln", "rafa.moreno", "june.tanaka", "hollis", "zeynep.d",
];

function argValue(flag: string, fallback: number): number {
  const index = process.argv.indexOf(flag);
  return index >= 0 ? Number(process.argv[index + 1]) : fallback;
}

async function main(): Promise<void> {
  await seedMarket();

  const playerCount = Math.min(argValue("--players", 14), HANDLES.length);
  const days = argValue("--days", 21);
  const rng = createRng(90210);

  const state = await getGameState();
  const assetRows = await db.select().from(assets);
  const passwordHash = await hashPassword("demo1234");

  for (let i = 0; i < playerCount; i += 1) {
    const username = HANDLES[i];
    const existing = await db
      .select({ id: users.id })
      .from(users)
      .where(eq(users.usernameLower, username.toLowerCase()))
      .limit(1);
    if (existing.length > 0) continue;

    await db.insert(users).values({
      id: `demo-${username}`,
      username,
      usernameLower: username.toLowerCase(),
      instagramHandle: `@${username.replace(/[._]/g, "")}`,
      passwordHash,
      cashCents: STARTING_CASH_CENTS,
      startingCents: STARTING_CASH_CENTS,
      joinedDay: state.currentDay,
      isAdmin: false,
      createdAt: Date.now(),
    });
  }

  const players = await db.select().from(users);
  console.log(`${players.length} players in the game. Running ${days} days.`);

  for (let d = 0; d < days; d += 1) {
    // Each player trades on roughly two days in three, with a personality:
    // low-index players lean steady, high-index players chase the wildcards.
    for (const [index, player] of players.entries()) {
      if (rng.next() > 0.66) continue;

      const appetite = index / Math.max(1, players.length - 1);
      const pool = assetRows.filter((a) => {
        if (appetite < 0.35) return a.flavor === "steady" || a.flavor === "growth";
        if (appetite < 0.7) return a.flavor !== "meme" || rng.next() < 0.4;
        return true;
      });
      const asset = rng.pick(pool.length > 0 ? pool : assetRows);

      const held = await db
        .select()
        .from(holdings)
        .where(and(eq(holdings.userId, player.id), eq(holdings.assetId, asset.id)))
        .limit(1);
      const owned = held[0]?.quantity ?? 0;

      const fresh = await db
        .select({ cashCents: users.cashCents })
        .from(users)
        .where(eq(users.id, player.id))
        .limit(1);
      const cash = fresh[0]?.cashCents ?? 0;

      const wantsSell = owned > 0 && rng.next() < 0.38;

      if (wantsSell) {
        const quantity = Math.max(1, Math.floor(owned * rng.range(0.25, 1)));
        await db.insert(orders).values({
          id: `demo-${player.id}-${d}-${asset.id}-s`,
          userId: player.id,
          assetId: asset.id,
          side: "sell",
          quantity,
          status: "pending",
          quotedPriceCents: asset.priceCents,
          createdDay: state.currentDay + d,
          createdAt: Date.now() + d * 1000 + index,
        });
      } else {
        const budget = cash * rng.range(0.1, 0.45);
        const quantity = Math.floor(budget / asset.priceCents);
        if (quantity < 1) continue;
        await db.insert(orders).values({
          id: `demo-${player.id}-${d}-${asset.id}-b`,
          userId: player.id,
          assetId: asset.id,
          side: "buy",
          quantity,
          status: "pending",
          quotedPriceCents: asset.priceCents,
          createdDay: state.currentDay + d,
          createdAt: Date.now() + d * 1000 + index,
        });
      }
    }

    const snapshot = await runDailyCycle();
    const leader = snapshot.leaderboard[0];
    console.log(
      `  day ${String(snapshot.day).padStart(3)} | market ${snapshot.marketReturnPct >= 0 ? "+" : ""}${snapshot.marketReturnPct.toFixed(2)}% | ` +
        `${snapshot.ordersFilled} filled, ${snapshot.ordersRejected} rejected | ` +
        `leader ${leader?.username ?? "-"} $${((leader?.totalCents ?? 0) / 100).toFixed(0)}`,
    );

    // Re-read prices for the next round of orders.
    const refreshed = await db.select().from(assets);
    assetRows.splice(0, assetRows.length, ...refreshed);
  }

  console.log("\nDemo data ready. Every demo account's password is: demo1234");
  process.exit(0);
}

main();
