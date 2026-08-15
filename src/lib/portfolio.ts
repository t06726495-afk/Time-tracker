import { and, asc, desc, eq, inArray } from "drizzle-orm";

import { db } from "@/db";
import { ensureSchema } from "@/db/migrate";
import { getGameState } from "@/db/seed";
import { assets, holdings, orders, portfolioHistory, users } from "@/db/schema";

export interface PositionView {
  assetId: string;
  ticker: string;
  name: string;
  flavor: string;
  quantity: number;
  priceCents: number;
  prevPriceCents: number;
  valueCents: number;
  costBasisCents: number;
  gainCents: number;
  gainPct: number;
  dayChangePct: number;
}

export interface PortfolioView {
  cashCents: number;
  holdingsCents: number;
  totalCents: number;
  startingCents: number;
  allTimeChangePct: number;
  dayChangePct: number;
  rank: number | null;
  playerCount: number;
  positions: PositionView[];
  history: Array<{ day: number; totalCents: number }>;
}

const pctChange = (from: number, to: number): number =>
  from === 0 ? 0 : ((to - from) / from) * 100;

export async function getPortfolio(userId: string): Promise<PortfolioView> {
  await ensureSchema();

  const [user] = await db.select().from(users).where(eq(users.id, userId)).limit(1);
  const owned = await db.select().from(holdings).where(eq(holdings.userId, userId));
  const assetRows = await db.select().from(assets).orderBy(asc(assets.sortOrder));
  const assetById = new Map(assetRows.map((a) => [a.id, a]));

  const positions: PositionView[] = owned
    .filter((row) => row.quantity > 0)
    .map((row) => {
      const asset = assetById.get(row.assetId)!;
      const valueCents = asset.priceCents * row.quantity;
      const gainCents = valueCents - row.costBasisCents;
      return {
        assetId: row.assetId,
        ticker: asset.ticker,
        name: asset.name,
        flavor: asset.flavor,
        quantity: row.quantity,
        priceCents: asset.priceCents,
        prevPriceCents: asset.prevPriceCents,
        valueCents,
        costBasisCents: row.costBasisCents,
        gainCents,
        gainPct: pctChange(row.costBasisCents, valueCents),
        dayChangePct: pctChange(asset.prevPriceCents, asset.priceCents),
      };
    })
    .sort((a, b) => b.valueCents - a.valueCents);

  const holdingsCents = positions.reduce((sum, p) => sum + p.valueCents, 0);
  const totalCents = user.cashCents + holdingsCents;

  const history = await db
    .select({ day: portfolioHistory.day, totalCents: portfolioHistory.totalCents })
    .from(portfolioHistory)
    .where(eq(portfolioHistory.userId, userId))
    .orderBy(asc(portfolioHistory.day));

  const [latest] = await db
    .select()
    .from(portfolioHistory)
    .where(eq(portfolioHistory.userId, userId))
    .orderBy(desc(portfolioHistory.day))
    .limit(1);

  const playerCount = (await db.select({ id: users.id }).from(users)).length;

  // The live total moves whenever prices do, so the day change is measured
  // against the last settled snapshot rather than the stored figure.
  const previousSettled = history.length >= 2 ? history[history.length - 2].totalCents : null;

  return {
    cashCents: user.cashCents,
    holdingsCents,
    totalCents,
    startingCents: user.startingCents,
    allTimeChangePct: pctChange(user.startingCents, totalCents),
    dayChangePct: pctChange(previousSettled ?? user.startingCents, totalCents),
    rank: latest?.rank ?? null,
    playerCount,
    positions,
    history:
      history.length > 0
        ? history
        : [{ day: user.joinedDay, totalCents: user.startingCents }],
  };
}

export interface PendingOrderView {
  id: string;
  ticker: string;
  name: string;
  side: string;
  quantity: number;
  quotedPriceCents: number;
  estimatedCents: number;
}

export async function getPendingOrders(userId: string): Promise<PendingOrderView[]> {
  const rows = await db
    .select({ order: orders, asset: assets })
    .from(orders)
    .innerJoin(assets, eq(assets.id, orders.assetId))
    .where(and(eq(orders.userId, userId), eq(orders.status, "pending")))
    .orderBy(asc(orders.createdAt));

  return rows.map(({ order, asset }) => ({
    id: order.id,
    ticker: asset.ticker,
    name: asset.name,
    side: order.side,
    quantity: order.quantity,
    quotedPriceCents: order.quotedPriceCents,
    estimatedCents: asset.priceCents * order.quantity,
  }));
}

export interface ResolvedOrderView {
  id: string;
  ticker: string;
  side: string;
  quantity: number;
  status: string;
  reason: string | null;
  filledPriceCents: number | null;
  resolvedDay: number | null;
}

export async function getRecentOrders(
  userId: string,
  limit = 8,
): Promise<ResolvedOrderView[]> {
  const rows = await db
    .select({ order: orders, asset: assets })
    .from(orders)
    .innerJoin(assets, eq(assets.id, orders.assetId))
    .where(
      and(eq(orders.userId, userId), inArray(orders.status, ["filled", "rejected", "cancelled"])),
    )
    .orderBy(desc(orders.createdAt))
    .limit(limit);

  return rows.map(({ order, asset }) => ({
    id: order.id,
    ticker: asset.ticker,
    side: order.side,
    quantity: order.quantity,
    status: order.status,
    reason: order.reason,
    filledPriceCents: order.filledPriceCents,
    resolvedDay: order.resolvedDay,
  }));
}

export async function getMarket() {
  await ensureSchema();
  const state = await getGameState();
  const rows = await db.select().from(assets).orderBy(asc(assets.sortOrder));
  return {
    day: state.currentDay,
    assets: rows.map((asset) => ({
      ...asset,
      dayChangePct: pctChange(asset.prevPriceCents, asset.priceCents),
    })),
  };
}

export interface LeaderboardEntry {
  rank: number;
  username: string;
  instagramHandle: string | null;
  totalCents: number;
  dayChangePct: number;
  allTimeChangePct: number;
  isSelf: boolean;
}

export async function getLeaderboard(
  viewerId: string | null,
  limit = 25,
): Promise<{ day: number; entries: LeaderboardEntry[] }> {
  await ensureSchema();
  const state = await getGameState();

  const rows = await db
    .select({ history: portfolioHistory, user: users })
    .from(portfolioHistory)
    .innerJoin(users, eq(users.id, portfolioHistory.userId))
    .where(eq(portfolioHistory.day, state.currentDay))
    .orderBy(asc(portfolioHistory.rank))
    .limit(limit);

  return {
    day: state.currentDay,
    entries: rows.map(({ history, user }) => ({
      rank: history.rank,
      username: user.username,
      instagramHandle: user.instagramHandle,
      totalCents: history.totalCents,
      dayChangePct: history.dayChangePct,
      allTimeChangePct: history.allTimeChangePct,
      isSelf: user.id === viewerId,
    })),
  };
}
