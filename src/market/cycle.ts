import { and, asc, eq, inArray, sql } from "drizzle-orm";

import { db } from "@/db";
import { ensureSchema } from "@/db/migrate";
import { getGameState } from "@/db/seed";
import {
  assets,
  gameState,
  holdings,
  marketDays,
  orders,
  portfolioHistory,
  priceHistory,
  scheduledEvents,
  users,
  type EventKind,
  type EventScope,
} from "@/db/schema";
import { toCents, toDollars } from "@/lib/money";

import { type ActiveEvent, type AssetParams, eventLabel, stepMarket } from "./engine";

export interface LeaderboardRow {
  rank: number;
  prevRank: number | null;
  userId: string;
  username: string;
  instagramHandle: string | null;
  totalCents: number;
  cashCents: number;
  holdingsCents: number;
  dayChangePct: number;
  allTimeChangePct: number;
  topHolding: { ticker: string; valueCents: number } | null;
}

export interface AssetSnapshot {
  id: string;
  ticker: string;
  name: string;
  flavor: string;
  priceCents: number;
  prevPriceCents: number;
  changePct: number;
  eventDriven: boolean;
}

export interface DaySnapshot {
  day: number;
  isoDate: string;
  marketReturnPct: number;
  event: { kind: EventKind; scope: EventScope; label: string; ticker: string | null; note: string | null } | null;
  assets: AssetSnapshot[];
  leaderboard: LeaderboardRow[];
  ordersFilled: number;
  ordersRejected: number;
  fills: Array<{
    username: string;
    side: string;
    quantity: number;
    ticker: string;
    priceCents: number;
    status: string;
    reason: string | null;
  }>;
  /** Portfolio value over time for the top players, for the animated race. */
  series: Array<{ username: string; points: Array<{ day: number; totalCents: number }> }>;
}

/** Runs one market day: advance prices, resolve orders, re-rank everyone. */
export async function runDailyCycle(
  options: { seriesDays?: number } = {},
): Promise<DaySnapshot> {
  await ensureSchema();
  const state = await getGameState();
  const day = state.currentDay + 1;
  const now = Date.now();

  const alreadyRun = await db
    .select({ day: marketDays.day })
    .from(marketDays)
    .where(eq(marketDays.day, day))
    .limit(1);
  if (alreadyRun.length > 0) {
    throw new Error(
      `Day ${day} has already been run. The market is at day ${state.currentDay}.`,
    );
  }

  // --- 1. Pick up a scripted event, if one is queued for this day ---------
  const queued = await db
    .select()
    .from(scheduledEvents)
    .where(
      and(
        eq(scheduledEvents.status, "pending"),
        sql`(${scheduledEvents.targetDay} IS NULL OR ${scheduledEvents.targetDay} = ${day})`,
      ),
    )
    .orderBy(asc(scheduledEvents.createdAt))
    .limit(1);

  const queuedEvent = queued[0] ?? null;
  const activeEvent: ActiveEvent | null = queuedEvent
    ? {
        kind: queuedEvent.kind,
        scope: queuedEvent.scope,
        assetId: queuedEvent.assetId,
        magnitude: queuedEvent.magnitude,
        note: queuedEvent.note,
      }
    : null;

  // --- 2. Advance every asset --------------------------------------------
  const assetRows = await db.select().from(assets).orderBy(asc(assets.sortOrder));
  const params: AssetParams[] = assetRows.map((a) => ({
    id: a.id,
    ticker: a.ticker,
    price: toDollars(a.priceCents),
    anchor: toDollars(a.anchorCents),
    drift: a.drift,
    volatility: a.volatility,
    beta: a.beta,
    jumpChance: a.jumpChance,
    jumpScale: a.jumpScale,
    meanReversion: a.meanReversion,
    maxDailyMove: a.maxDailyMove,
    floor: toDollars(a.floorCents),
    ceil: toDollars(a.ceilCents),
  }));

  const step = stepMarket(params, day, state.seed, activeEvent);
  const priceByAsset = new Map<string, number>();
  const assetSnapshots: AssetSnapshot[] = [];

  for (const assetStep of step.assets) {
    const row = assetRows.find((a) => a.id === assetStep.id)!;
    const priceCents = toCents(assetStep.price);
    priceByAsset.set(assetStep.id, priceCents);

    await db
      .update(assets)
      .set({
        prevPriceCents: row.priceCents,
        priceCents,
        anchorCents: toCents(assetStep.anchor),
      })
      .where(eq(assets.id, assetStep.id));

    await db
      .insert(priceHistory)
      .values({ assetId: assetStep.id, day, priceCents, changePct: assetStep.changePct })
      .onConflictDoNothing();

    assetSnapshots.push({
      id: row.id,
      ticker: row.ticker,
      name: row.name,
      flavor: row.flavor,
      priceCents,
      prevPriceCents: row.priceCents,
      changePct: assetStep.changePct,
      eventDriven: assetStep.eventDriven,
    });
  }

  // --- 3. Resolve pending orders at the new prices ------------------------
  const pending = await db
    .select()
    .from(orders)
    .where(eq(orders.status, "pending"))
    .orderBy(asc(orders.createdAt));

  const userIds = [...new Set(pending.map((o) => o.userId))];
  const cashByUser = new Map<string, number>();
  const holdingKey = (userId: string, assetId: string) => `${userId}:${assetId}`;
  const holdingState = new Map<string, { quantity: number; costBasisCents: number }>();

  if (userIds.length > 0) {
    const rows = await db
      .select({ id: users.id, cashCents: users.cashCents })
      .from(users)
      .where(inArray(users.id, userIds));
    for (const row of rows) cashByUser.set(row.id, row.cashCents);

    const held = await db
      .select()
      .from(holdings)
      .where(inArray(holdings.userId, userIds));
    for (const row of held) {
      holdingState.set(holdingKey(row.userId, row.assetId), {
        quantity: row.quantity,
        costBasisCents: row.costBasisCents,
      });
    }
  }

  const usernameById = new Map<string, string>();
  if (userIds.length > 0) {
    const rows = await db
      .select({ id: users.id, username: users.username })
      .from(users)
      .where(inArray(users.id, userIds));
    for (const row of rows) usernameById.set(row.id, row.username);
  }

  let filled = 0;
  let rejected = 0;
  const fills: DaySnapshot["fills"] = [];

  for (const order of pending) {
    const priceCents = priceByAsset.get(order.assetId);
    const asset = assetRows.find((a) => a.id === order.assetId);
    if (priceCents === undefined || !asset) continue;

    const cash = cashByUser.get(order.userId) ?? 0;
    const key = holdingKey(order.userId, order.assetId);
    const position = holdingState.get(key) ?? { quantity: 0, costBasisCents: 0 };

    let status: "filled" | "rejected" = "filled";
    let reason: string | null = null;

    if (order.side === "buy") {
      const cost = priceCents * order.quantity;
      if (cost > cash) {
        status = "rejected";
        reason = `Price moved to $${(priceCents / 100).toFixed(2)}, so the order needed $${(
          cost / 100
        ).toFixed(2)} and you had $${(cash / 100).toFixed(2)}.`;
      } else {
        cashByUser.set(order.userId, cash - cost);
        holdingState.set(key, {
          quantity: position.quantity + order.quantity,
          costBasisCents: position.costBasisCents + cost,
        });
      }
    } else {
      if (position.quantity < order.quantity) {
        status = "rejected";
        reason = `You held ${position.quantity} share${
          position.quantity === 1 ? "" : "s"
        } when the order resolved, not ${order.quantity}.`;
      } else {
        const proceeds = priceCents * order.quantity;
        // Cost basis is reduced proportionally so the remaining average holds.
        const basisRemoved = Math.round(
          (position.costBasisCents * order.quantity) / position.quantity,
        );
        cashByUser.set(order.userId, cash + proceeds);
        holdingState.set(key, {
          quantity: position.quantity - order.quantity,
          costBasisCents: position.costBasisCents - basisRemoved,
        });
      }
    }

    if (status === "filled") filled += 1;
    else rejected += 1;

    await db
      .update(orders)
      .set({
        status,
        reason,
        resolvedDay: day,
        filledPriceCents: status === "filled" ? priceCents : null,
      })
      .where(eq(orders.id, order.id));

    fills.push({
      username: usernameById.get(order.userId) ?? "unknown",
      side: order.side,
      quantity: order.quantity,
      ticker: asset.ticker,
      priceCents,
      status,
      reason,
    });
  }

  // Persist the mutated cash and holdings.
  for (const [userId, cashCents] of cashByUser) {
    await db.update(users).set({ cashCents }).where(eq(users.id, userId));
  }
  for (const [key, position] of holdingState) {
    const [userId, assetId] = key.split(":");
    await db
      .insert(holdings)
      .values({
        userId,
        assetId,
        quantity: position.quantity,
        costBasisCents: position.costBasisCents,
      })
      .onConflictDoUpdate({
        target: [holdings.userId, holdings.assetId],
        set: { quantity: position.quantity, costBasisCents: position.costBasisCents },
      });
  }

  // --- 4. Revalue every portfolio and rank --------------------------------
  const allUsers = await db.select().from(users);
  const allHoldings = await db.select().from(holdings);
  const holdingsByUser = new Map<string, typeof allHoldings>();
  for (const row of allHoldings) {
    const list = holdingsByUser.get(row.userId) ?? [];
    list.push(row);
    holdingsByUser.set(row.userId, list);
  }

  const previous = await db
    .select()
    .from(portfolioHistory)
    .where(eq(portfolioHistory.day, day - 1));
  const prevByUser = new Map(previous.map((row) => [row.userId, row]));

  interface Scored {
    user: (typeof allUsers)[number];
    totalCents: number;
    cashCents: number;
    holdingsCents: number;
    dayChangePct: number;
    allTimeChangePct: number;
    topHolding: { ticker: string; valueCents: number } | null;
  }

  const scored: Scored[] = allUsers.map((user) => {
    const owned = holdingsByUser.get(user.id) ?? [];
    let holdingsCents = 0;
    let topHolding: { ticker: string; valueCents: number } | null = null;

    for (const row of owned) {
      if (row.quantity <= 0) continue;
      const priceCents = priceByAsset.get(row.assetId) ?? 0;
      const valueCents = priceCents * row.quantity;
      holdingsCents += valueCents;
      if (!topHolding || valueCents > topHolding.valueCents) {
        const asset = assetRows.find((a) => a.id === row.assetId);
        if (asset) topHolding = { ticker: asset.ticker, valueCents };
      }
    }

    const totalCents = user.cashCents + holdingsCents;
    const prev = prevByUser.get(user.id);
    // A player's first scored day has no prior value to compare against.
    const base = prev?.totalCents ?? user.startingCents;
    const dayChangePct = base > 0 ? ((totalCents - base) / base) * 100 : 0;
    const allTimeChangePct =
      user.startingCents > 0
        ? ((totalCents - user.startingCents) / user.startingCents) * 100
        : 0;

    return {
      user,
      totalCents,
      cashCents: user.cashCents,
      holdingsCents,
      dayChangePct,
      allTimeChangePct,
      topHolding,
    };
  });

  scored.sort((a, b) => b.totalCents - a.totalCents || a.user.username.localeCompare(b.user.username));

  const leaderboard: LeaderboardRow[] = [];
  for (const [index, entry] of scored.entries()) {
    const rank = index + 1;
    const prev = prevByUser.get(entry.user.id);

    await db
      .insert(portfolioHistory)
      .values({
        userId: entry.user.id,
        day,
        totalCents: entry.totalCents,
        cashCents: entry.cashCents,
        holdingsCents: entry.holdingsCents,
        dayChangePct: entry.dayChangePct,
        allTimeChangePct: entry.allTimeChangePct,
        rank,
      })
      .onConflictDoNothing();

    leaderboard.push({
      rank,
      prevRank: prev?.rank ?? null,
      userId: entry.user.id,
      username: entry.user.username,
      instagramHandle: entry.user.instagramHandle,
      totalCents: entry.totalCents,
      cashCents: entry.cashCents,
      holdingsCents: entry.holdingsCents,
      dayChangePct: entry.dayChangePct,
      allTimeChangePct: entry.allTimeChangePct,
      topHolding: entry.topHolding,
    });
  }

  // --- 5. Record the day and advance the clock ----------------------------
  const isoDate = new Date(now).toISOString().slice(0, 10);
  await db.insert(marketDays).values({
    day,
    isoDate,
    marketReturn: step.marketReturn,
    eventKind: activeEvent?.kind ?? null,
    eventScope: activeEvent?.scope ?? null,
    eventAssetId: activeEvent?.assetId ?? null,
    note: activeEvent?.note ?? null,
    ordersFilled: filled,
    ordersRejected: rejected,
    createdAt: now,
  });

  if (queuedEvent) {
    await db
      .update(scheduledEvents)
      .set({ status: "applied" })
      .where(eq(scheduledEvents.id, queuedEvent.id));
  }

  await db
    .update(gameState)
    .set({ currentDay: day, lastCycleAt: now })
    .where(eq(gameState.id, 1));

  // --- 6. Series for the animated race ------------------------------------
  const seriesDays = options.seriesDays ?? 14;
  const fromDay = Math.max(0, day - seriesDays);
  const topIds = leaderboard.slice(0, 10).map((row) => row.userId);
  const series: DaySnapshot["series"] = [];

  if (topIds.length > 0) {
    const points = await db
      .select()
      .from(portfolioHistory)
      .where(
        and(
          inArray(portfolioHistory.userId, topIds),
          sql`${portfolioHistory.day} >= ${fromDay}`,
        ),
      )
      .orderBy(asc(portfolioHistory.day));

    for (const id of topIds) {
      const row = leaderboard.find((r) => r.userId === id)!;
      series.push({
        username: row.username,
        points: points
          .filter((p) => p.userId === id)
          .map((p) => ({ day: p.day, totalCents: p.totalCents })),
      });
    }
  }

  const eventTicker = activeEvent?.assetId
    ? (assetRows.find((a) => a.id === activeEvent.assetId)?.ticker ?? null)
    : null;

  return {
    day,
    isoDate,
    marketReturnPct: (Math.exp(step.marketReturn) - 1) * 100,
    event: activeEvent
      ? {
          kind: activeEvent.kind,
          scope: activeEvent.scope,
          label: eventLabel(activeEvent.kind),
          ticker: eventTicker,
          note: activeEvent.note ?? null,
        }
      : null,
    assets: assetSnapshots,
    leaderboard,
    ordersFilled: filled,
    ordersRejected: rejected,
    fills,
    series,
  };
}
