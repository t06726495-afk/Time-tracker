/**
 * Standalone engine test. Runs the market for N days with no database and no
 * players, then prints per-asset statistics and a sparkline so the price paths
 * can be eyeballed for realism.
 *
 *   npm run sim
 *   npm run sim -- --days 90 --seed 7
 *   npm run sim -- --days 30 --event 12:crash --event 20:pump:GRVL
 */
import { ASSET_SEEDS } from "../src/market/assets";
import {
  type ActiveEvent,
  type AssetParams,
  eventScopeFor,
  stepMarket,
} from "../src/market/engine";
import type { EventKind } from "../src/db/schema";

interface Args {
  days: number;
  seed: number;
  events: Map<number, ActiveEvent>;
}

function parseArgs(argv: string[]): Args {
  const days = Number(valueOf(argv, "--days") ?? 30);
  const seed = Number(valueOf(argv, "--seed") ?? 20260815);
  const events = new Map<number, ActiveEvent>();

  for (let i = 0; i < argv.length; i += 1) {
    if (argv[i] !== "--event") continue;
    const spec = argv[i + 1];
    if (!spec) continue;
    // day:kind[:TICKER]
    const [dayRaw, kindRaw, tickerRaw] = spec.split(":");
    const kind = kindRaw as EventKind;
    const asset = tickerRaw
      ? ASSET_SEEDS.find((a) => a.ticker === tickerRaw.toUpperCase())
      : undefined;
    events.set(Number(dayRaw), {
      kind,
      scope: eventScopeFor(kind),
      assetId: asset?.id ?? null,
      magnitude: 1,
    });
  }

  return { days, seed, events };
}

function valueOf(argv: string[], flag: string): string | undefined {
  const index = argv.indexOf(flag);
  return index >= 0 ? argv[index + 1] : undefined;
}

const SPARK = "▁▂▃▄▅▆▇█";

function sparkline(values: number[], width = 48): string {
  const sampled: number[] = [];
  for (let i = 0; i < width; i += 1) {
    sampled.push(values[Math.floor((i / width) * values.length)]);
  }
  const min = Math.min(...sampled);
  const max = Math.max(...sampled);
  const span = max - min || 1;
  return sampled
    .map((v) => SPARK[Math.min(SPARK.length - 1, Math.floor(((v - min) / span) * SPARK.length))])
    .join("");
}

function stdev(values: number[]): number {
  if (values.length < 2) return 0;
  const mean = values.reduce((a, b) => a + b, 0) / values.length;
  const variance =
    values.reduce((acc, v) => acc + (v - mean) ** 2, 0) / (values.length - 1);
  return Math.sqrt(variance);
}

function maxDrawdown(values: number[]): number {
  let peak = values[0];
  let worst = 0;
  for (const value of values) {
    if (value > peak) peak = value;
    worst = Math.min(worst, (value - peak) / peak);
  }
  return worst * 100;
}

function pad(text: string, width: number): string {
  return text.length >= width ? text : text + " ".repeat(width - text.length);
}

function padStart(text: string, width: number): string {
  return text.length >= width ? text : " ".repeat(width - text.length) + text;
}

function main(): void {
  const { days, seed, events } = parseArgs(process.argv.slice(2));

  const assets: AssetParams[] = ASSET_SEEDS.map((seedAsset) => ({
    id: seedAsset.id,
    ticker: seedAsset.ticker,
    price: seedAsset.startPrice,
    anchor: seedAsset.startPrice,
    drift: seedAsset.drift,
    volatility: seedAsset.volatility,
    beta: seedAsset.beta,
    jumpChance: seedAsset.jumpChance,
    jumpScale: seedAsset.jumpScale,
    meanReversion: seedAsset.meanReversion,
    maxDailyMove: seedAsset.maxDailyMove,
    floor: seedAsset.floor,
    ceil: seedAsset.ceil,
  }));

  const paths = new Map<string, number[]>(assets.map((a) => [a.id, [a.price]]));
  const dailyReturns = new Map<string, number[]>(assets.map((a) => [a.id, []]));
  const marketReturns: number[] = [];

  console.log(`\nSimulating ${days} days, seed ${seed}, ${assets.length} assets.`);
  if (events.size > 0) {
    console.log(
      `Scripted events: ${[...events.entries()]
        .map(([day, e]) => `day ${day} ${e.kind}${e.assetId ? ` (${e.assetId})` : ""}`)
        .join(", ")}`,
    );
  }

  for (let day = 1; day <= days; day += 1) {
    const event = events.get(day) ?? null;
    const step = stepMarket(assets, day, seed, event);
    marketReturns.push(step.marketReturn);

    for (const assetStep of step.assets) {
      const asset = assets.find((a) => a.id === assetStep.id)!;
      asset.price = assetStep.price;
      asset.anchor = assetStep.anchor;
      paths.get(asset.id)!.push(assetStep.price);
      dailyReturns.get(asset.id)!.push(assetStep.changePct);
    }
  }

  console.log(
    `\n${pad("TICKER", 7)}${pad("FLAVOR", 10)}${padStart("START", 9)}${padStart("END", 9)}` +
      `${padStart("TOTAL", 9)}${padStart("DAILY σ", 9)}${padStart("BEST", 8)}${padStart("WORST", 8)}` +
      `${padStart("MAXDD", 8)}  PATH`,
  );
  console.log("-".repeat(125));

  for (const seedAsset of ASSET_SEEDS) {
    const path = paths.get(seedAsset.id)!;
    const returns = dailyReturns.get(seedAsset.id)!;
    const total = ((path[path.length - 1] - path[0]) / path[0]) * 100;

    console.log(
      pad(seedAsset.ticker, 7) +
        pad(seedAsset.flavor, 10) +
        padStart(path[0].toFixed(2), 9) +
        padStart(path[path.length - 1].toFixed(2), 9) +
        padStart(`${total >= 0 ? "+" : ""}${total.toFixed(1)}%`, 9) +
        padStart(`${stdev(returns).toFixed(2)}%`, 9) +
        padStart(`${Math.max(...returns).toFixed(1)}%`, 8) +
        padStart(`${Math.min(...returns).toFixed(1)}%`, 8) +
        padStart(`${maxDrawdown(path).toFixed(1)}%`, 8) +
        "  " +
        sparkline(path),
    );
  }

  const avgMarket = marketReturns.reduce((a, b) => a + b, 0) / marketReturns.length;
  console.log(
    `\nMarket factor: mean ${(avgMarket * 100).toFixed(3)}%/day, ` +
      `σ ${(stdev(marketReturns) * 100).toFixed(2)}%, ` +
      `best ${(Math.max(...marketReturns) * 100).toFixed(1)}%, ` +
      `worst ${(Math.min(...marketReturns) * 100).toFixed(1)}%`,
  );

  // Sanity gates. These are the properties that make the game playable at all.
  const problems: string[] = [];
  for (const seedAsset of ASSET_SEEDS) {
    const path = paths.get(seedAsset.id)!;
    const returns = dailyReturns.get(seedAsset.id)!;
    const last = path[path.length - 1];

    if (last <= 0) problems.push(`${seedAsset.ticker} reached a non-positive price`);
    if (last < seedAsset.floor - 0.01)
      problems.push(`${seedAsset.ticker} broke its floor (${last} < ${seedAsset.floor})`);
    if (last > seedAsset.ceil + 0.01)
      problems.push(`${seedAsset.ticker} broke its ceiling (${last} > ${seedAsset.ceil})`);

    const cap = seedAsset.maxDailyMove * 100;
    const worstMove = Math.max(...returns.map(Math.abs));
    // Event days are allowed past the normal cap, so only check unscripted runs.
    if (events.size === 0 && worstMove > cap + 0.5) {
      problems.push(
        `${seedAsset.ticker} moved ${worstMove.toFixed(1)}% in a day, above its ${cap}% cap`,
      );
    }
    if (stdev(returns) < 0.05) {
      problems.push(`${seedAsset.ticker} is effectively flat (σ ${stdev(returns).toFixed(3)}%)`);
    }
  }

  if (problems.length > 0) {
    console.log(`\n${problems.length} problem(s):`);
    for (const problem of problems) console.log(`  - ${problem}`);
    process.exitCode = 1;
  } else {
    console.log("\nAll bounds and variance checks passed.\n");
  }
}

main();
