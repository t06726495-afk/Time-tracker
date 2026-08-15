/**
 * The daily cycle. Advances the market one day, resolves every pending order,
 * revalues all portfolios, and writes the day's leaderboard to disk.
 *
 *   npm run day
 *   npm run day -- --out out
 */
import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

import { runDailyCycle, type DaySnapshot } from "@/market/cycle";

function argValue(flag: string, fallback: string): string {
  const index = process.argv.indexOf(flag);
  return index >= 0 ? (process.argv[index + 1] ?? fallback) : fallback;
}

function toCsv(snapshot: DaySnapshot): string {
  const header = [
    "rank",
    "prev_rank",
    "username",
    "instagram_handle",
    "portfolio_value",
    "cash",
    "holdings_value",
    "day_change_pct",
    "all_time_change_pct",
    "top_holding",
  ].join(",");

  const escape = (value: string) =>
    /[",\n]/.test(value) ? `"${value.replace(/"/g, '""')}"` : value;

  const rows = snapshot.leaderboard.map((row) =>
    [
      row.rank,
      row.prevRank ?? "",
      escape(row.username),
      escape(row.instagramHandle ?? ""),
      (row.totalCents / 100).toFixed(2),
      (row.cashCents / 100).toFixed(2),
      (row.holdingsCents / 100).toFixed(2),
      row.dayChangePct.toFixed(2),
      row.allTimeChangePct.toFixed(2),
      escape(row.topHolding?.ticker ?? ""),
    ].join(","),
  );

  return [header, ...rows].join("\n");
}

async function main(): Promise<void> {
  const outRoot = argValue("--out", "out");
  const snapshot = await runDailyCycle();

  const dir = join(outRoot, `day-${String(snapshot.day).padStart(3, "0")}`);
  mkdirSync(dir, { recursive: true });

  writeFileSync(join(dir, "leaderboard.json"), JSON.stringify(snapshot, null, 2));
  writeFileSync(join(dir, "leaderboard.csv"), toCsv(snapshot));
  // A stable path the renderers default to, so `npm run post` needs no wiring.
  writeFileSync(join(outRoot, "latest.json"), JSON.stringify(snapshot, null, 2));

  const arrow = (pct: number) => (pct >= 0 ? "+" : "-");
  console.log(`\nDay ${snapshot.day} (${snapshot.isoDate})`);
  if (snapshot.event) {
    console.log(
      `  EVENT: ${snapshot.event.label}${snapshot.event.ticker ? ` on ${snapshot.event.ticker}` : " across the market"}`,
    );
  }
  console.log(
    `  Market ${arrow(snapshot.marketReturnPct)}${Math.abs(snapshot.marketReturnPct).toFixed(2)}% | ` +
      `${snapshot.ordersFilled} orders filled, ${snapshot.ordersRejected} rejected`,
  );

  const movers = [...snapshot.assets].sort((a, b) => b.changePct - a.changePct);
  console.log("\n  Assets");
  for (const asset of movers) {
    const pct = `${arrow(asset.changePct)}${Math.abs(asset.changePct).toFixed(2)}%`;
    console.log(
      `    ${asset.ticker.padEnd(6)} $${(asset.priceCents / 100).toFixed(2).padStart(9)}  ${pct.padStart(8)}${asset.eventDriven ? "  <- event" : ""}`,
    );
  }

  console.log("\n  Leaderboard");
  for (const row of snapshot.leaderboard.slice(0, 10)) {
    const move =
      row.prevRank === null ? "new" : row.prevRank === row.rank ? "-" : `${row.prevRank}->${row.rank}`;
    console.log(
      `    ${String(row.rank).padStart(2)}. ${row.username.padEnd(16)} ` +
        `$${(row.totalCents / 100).toFixed(2).padStart(11)}  ` +
        `day ${arrow(row.dayChangePct)}${Math.abs(row.dayChangePct).toFixed(2)}%`.padEnd(16) +
        `all-time ${arrow(row.allTimeChangePct)}${Math.abs(row.allTimeChangePct).toFixed(2)}%`.padEnd(22) +
        move,
    );
  }

  console.log(`\n  Wrote ${dir}/leaderboard.json and .csv`);
  console.log(`  Wrote ${outRoot}/latest.json\n`);
  process.exit(0);
}

main().catch((error) => {
  console.error(`\nDaily cycle failed: ${error instanceof Error ? error.message : error}\n`);
  process.exit(1);
});
