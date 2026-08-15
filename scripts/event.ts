/**
 * Queues scripted market drama for the next daily cycle.
 *
 *   npm run event -- crash
 *   npm run event -- pump GRVL
 *   npm run event -- dump BOGW --magnitude 1.4 --note "Founder sells everything"
 *   npm run event -- --list
 *   npm run event -- --clear
 */
import { eq } from "drizzle-orm";

import { db } from "@/db";
import { assets, scheduledEvents, type EventKind } from "@/db/schema";
import { getGameState, seedMarket } from "@/db/seed";
import { EVENT_KINDS, eventLabel, eventScopeFor } from "@/market/engine";

function argValue(flag: string): string | undefined {
  const index = process.argv.indexOf(flag);
  return index >= 0 ? process.argv[index + 1] : undefined;
}

function usage(): void {
  console.log("\nUsage: npm run event -- <kind> [TICKER] [options]\n");
  console.log("Market-wide kinds:");
  for (const kind of EVENT_KINDS.filter((k) => eventScopeFor(k) === "market")) {
    console.log(`  ${kind.padEnd(14)} ${eventLabel(kind)}`);
  }
  console.log("\nSingle-asset kinds (require a ticker):");
  for (const kind of EVENT_KINDS.filter((k) => eventScopeFor(k) === "asset")) {
    console.log(`  ${kind.padEnd(14)} ${eventLabel(kind)}`);
  }
  console.log("\nOptions:");
  console.log("  --magnitude <n>   Scale the event, 1 = as scripted (default 1)");
  console.log("  --day <n>         Fire on a specific day instead of the next one");
  console.log("  --note <text>     Caption stored with the day, handy for captions");
  console.log("  --list            Show queued events");
  console.log("  --clear           Remove all queued events\n");
}

async function main(): Promise<void> {
  await seedMarket();
  const args = process.argv.slice(2);

  if (args.includes("--list")) {
    const queued = await db
      .select()
      .from(scheduledEvents)
      .where(eq(scheduledEvents.status, "pending"));
    if (queued.length === 0) {
      console.log("\nNo events queued. The next day will be an ordinary one.\n");
    } else {
      console.log("\nQueued events:");
      for (const event of queued) {
        console.log(
          `  ${eventLabel(event.kind)}${event.assetId ? ` on ${event.assetId.toUpperCase()}` : ""}` +
            ` x${event.magnitude}${event.targetDay ? ` (day ${event.targetDay})` : " (next day)"}`,
        );
      }
      console.log();
    }
    process.exit(0);
  }

  if (args.includes("--clear")) {
    await db.delete(scheduledEvents).where(eq(scheduledEvents.status, "pending"));
    console.log("\nCleared all queued events.\n");
    process.exit(0);
  }

  const kind = args[0] as EventKind;
  if (!kind || !EVENT_KINDS.includes(kind)) {
    usage();
    process.exit(1);
  }

  const scope = eventScopeFor(kind);
  let assetId: string | null = null;

  if (scope === "asset") {
    const ticker = args[1]?.toUpperCase();
    if (!ticker || ticker.startsWith("--")) {
      console.error(`\n"${kind}" targets one asset, so it needs a ticker.\n`);
      const all = await db.select({ ticker: assets.ticker }).from(assets);
      console.error(`Available: ${all.map((a) => a.ticker).join(", ")}\n`);
      process.exit(1);
    }
    const found = await db.select().from(assets).where(eq(assets.ticker, ticker)).limit(1);
    if (found.length === 0) {
      console.error(`\nNo asset with ticker ${ticker}.\n`);
      process.exit(1);
    }
    assetId = found[0].id;
  }

  const magnitude = Number(argValue("--magnitude") ?? 1);
  const targetDayRaw = argValue("--day");
  const note = argValue("--note") ?? null;
  const state = await getGameState();

  await db.insert(scheduledEvents).values({
    id: `evt-${Date.now()}-${Math.random().toString(36).slice(2, 8)}`,
    kind,
    scope,
    assetId,
    magnitude,
    targetDay: targetDayRaw ? Number(targetDayRaw) : null,
    status: "pending",
    note,
    createdAt: Date.now(),
  });

  const when = targetDayRaw ? `day ${targetDayRaw}` : `day ${state.currentDay + 1}`;
  console.log(
    `\nQueued: ${eventLabel(kind)}${assetId ? ` on ${args[1]?.toUpperCase()}` : " across the market"}` +
      ` at x${magnitude}, firing on ${when}.\n` +
      `Run \`npm run day\` to play it out.\n`,
  );
  process.exit(0);
}

main().catch((error) => {
  console.error(error);
  process.exit(1);
});
