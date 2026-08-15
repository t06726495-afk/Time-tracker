import type { EventKind, EventScope } from "@/db/schema";

import { createRng, deriveSeed, type Rng } from "./rng";

export interface AssetParams {
  id: string;
  ticker: string;
  price: number; // dollars
  anchor: number; // dollars
  drift: number;
  volatility: number;
  beta: number;
  jumpChance: number;
  jumpScale: number;
  meanReversion: number;
  maxDailyMove: number;
  floor: number;
  ceil: number;
}

export interface ActiveEvent {
  kind: EventKind;
  scope: EventScope;
  assetId?: string | null;
  magnitude: number;
  note?: string | null;
}

export interface AssetStep {
  id: string;
  ticker: string;
  prevPrice: number;
  price: number;
  anchor: number;
  changePct: number;
  /** True when a scripted event contributed to this move. */
  eventDriven: boolean;
}

export interface MarketStep {
  day: number;
  marketReturn: number;
  assets: AssetStep[];
  event: ActiveEvent | null;
}

/**
 * Scripted events. `market` is the log-return applied to the shared market
 * factor; `asset` is an extra log-return applied to one named asset. `spread`
 * adds per-asset randomness so an event never moves everything in lockstep.
 * `moveMultiplier` relaxes each asset's normal daily cap, otherwise a crash
 * would be clipped back to a boring day for the low-volatility names.
 */
const EVENT_SPECS: Record<
  EventKind,
  {
    scope: EventScope;
    market: number;
    asset: number;
    spread: number;
    moveMultiplier: number;
    label: string;
  }
> = {
  crash: {
    scope: "market",
    market: -0.14,
    asset: 0,
    spread: 0.05,
    moveMultiplier: 3,
    label: "Market crash",
  },
  flash_crash: {
    scope: "market",
    market: -0.2,
    asset: 0,
    spread: 0.11,
    moveMultiplier: 4,
    label: "Flash crash",
  },
  rally: {
    scope: "market",
    market: 0.09,
    asset: 0,
    spread: 0.035,
    moveMultiplier: 3,
    label: "Broad rally",
  },
  melt_up: {
    scope: "market",
    market: 0.16,
    asset: 0,
    spread: 0.07,
    moveMultiplier: 4,
    label: "Melt-up",
  },
  pump: {
    scope: "asset",
    market: 0.005,
    asset: 0.5,
    spread: 0.12,
    moveMultiplier: 4,
    label: "Meme pump",
  },
  squeeze: {
    scope: "asset",
    market: 0.01,
    asset: 0.75,
    spread: 0.18,
    moveMultiplier: 5,
    label: "Short squeeze",
  },
  dump: {
    scope: "asset",
    market: -0.005,
    asset: -0.55,
    spread: 0.1,
    moveMultiplier: 4,
    label: "Rug pull",
  },
};

export function eventLabel(kind: EventKind): string {
  return EVENT_SPECS[kind].label;
}

export const EVENT_KINDS = Object.keys(EVENT_SPECS) as EventKind[];

export function eventScopeFor(kind: EventKind): EventScope {
  return EVENT_SPECS[kind].scope;
}

const clamp = (value: number, min: number, max: number) =>
  Math.min(max, Math.max(min, value));

/** Baseline behaviour of the shared market factor on an ordinary day. */
const MARKET_DRIFT = 0.0004;
const MARKET_SIGMA = 0.011;
/** Chance of an unscripted market-wide wobble, so not every event is authored. */
const MARKET_SHOCK_CHANCE = 0.04;
const MARKET_SHOCK_SCALE = 0.035;

function rollMarketReturn(rng: Rng, event: ActiveEvent | null): number {
  if (event) {
    const spec = EVENT_SPECS[event.kind];
    if (spec.scope === "market") {
      // A scripted market move replaces the day's drift entirely, but keeps a
      // little noise so repeated crashes are not identical.
      return spec.market * event.magnitude + rng.normal() * MARKET_SIGMA * 0.5;
    }
    return spec.market * event.magnitude + MARKET_DRIFT + rng.normal() * MARKET_SIGMA;
  }

  let value = MARKET_DRIFT + rng.normal() * MARKET_SIGMA;
  if (rng.next() < MARKET_SHOCK_CHANCE) {
    value += rng.normal() * MARKET_SHOCK_SCALE;
  }
  return value;
}

/**
 * Advances one asset by one day. Pure: same inputs always give same outputs.
 *
 * The move is assembled in log-return space from five parts, then capped and
 * bounded so a price can never go negative or run away:
 *
 *   drift            long-run direction
 *   beta * market    the shared factor, so days feel correlated
 *   volatility       the asset's own noise
 *   jump             occasional larger swing
 *   meanReversion    pull back toward the drifting anchor
 */
export function stepAsset(
  asset: AssetParams,
  marketReturn: number,
  rng: Rng,
  event: ActiveEvent | null,
): AssetStep {
  const spec = event ? EVENT_SPECS[event.kind] : null;
  const eventHitsThisAsset =
    !!spec &&
    (spec.scope === "market" || (spec.scope === "asset" && event!.assetId === asset.id));

  // The anchor drifts with the asset's long-run trend, so mean reversion pulls
  // toward a moving trend line rather than a fixed price forever.
  const anchor = clamp(asset.anchor * Math.exp(asset.drift), asset.floor, asset.ceil);

  let logReturn = asset.drift + asset.beta * marketReturn;
  logReturn += rng.normal() * asset.volatility;

  if (rng.next() < asset.jumpChance) {
    logReturn += rng.normal() * asset.jumpScale;
  }

  // Pull toward the anchor. Positive when the price sits below trend.
  logReturn += asset.meanReversion * Math.log(anchor / asset.price);

  if (eventHitsThisAsset && spec) {
    if (spec.scope === "asset") {
      logReturn += spec.asset * event!.magnitude;
    }
    logReturn += rng.normal() * spec.spread;
  }

  const capFraction =
    asset.maxDailyMove * (eventHitsThisAsset && spec ? spec.moveMultiplier : 1);
  // Cap in log space against the equivalent up/down fractional move.
  const cap = Math.log(1 + capFraction);
  logReturn = clamp(logReturn, -cap, cap);

  const rawPrice = asset.price * Math.exp(logReturn);
  const price = Math.round(clamp(rawPrice, asset.floor, asset.ceil) * 100) / 100;
  const changePct = ((price - asset.price) / asset.price) * 100;

  return {
    id: asset.id,
    ticker: asset.ticker,
    prevPrice: asset.price,
    price,
    anchor: Math.round(anchor * 100) / 100,
    changePct,
    eventDriven: eventHitsThisAsset,
  };
}

/** Advances the whole market by one day. */
export function stepMarket(
  assets: AssetParams[],
  day: number,
  seed: number,
  event: ActiveEvent | null,
): MarketStep {
  const marketRng = createRng(deriveSeed(seed, day, "market"));
  const marketReturn = rollMarketReturn(marketRng, event);

  const steps = assets.map((asset) => {
    const rng = createRng(deriveSeed(seed, day, `asset:${asset.id}`));
    return stepAsset(asset, marketReturn, rng, event);
  });

  return { day, marketReturn, assets: steps, event };
}
