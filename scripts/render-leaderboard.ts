/**
 * Renders the day's leaderboard as a 1080x1350 PNG, sized for an Instagram
 * portrait post.
 *
 *   npm run render
 *   npm run render -- --input out/day-022/leaderboard.json --out out/day-022/leaderboard.png
 */
import { readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { mkdirSync } from "node:fs";

import { POST_SIZE } from "@/design/tokens";
import type { DaySnapshot } from "@/market/cycle";
import { withPage } from "@/render/browser";
import { renderLeaderboardHtml } from "@/render/leaderboard-template";

function argValue(flag: string): string | undefined {
  const index = process.argv.indexOf(flag);
  return index >= 0 ? process.argv[index + 1] : undefined;
}

async function main(): Promise<void> {
  const input = argValue("--input") ?? "out/latest.json";
  const snapshot = JSON.parse(readFileSync(input, "utf8")) as DaySnapshot;

  const output =
    argValue("--out") ??
    join(
      input === "out/latest.json"
        ? join("out", `day-${String(snapshot.day).padStart(3, "0")}`)
        : dirname(input),
      "leaderboard.png",
    );
  mkdirSync(dirname(output), { recursive: true });

  const html = renderLeaderboardHtml(snapshot, { top: Number(argValue("--top") ?? 10) });

  await withPage(POST_SIZE, html, async (page) => {
    await page.screenshot({ path: output, type: "png" });
  });

  console.log(
    `\nWrote ${output} (${POST_SIZE.width}x${POST_SIZE.height}) for day ${snapshot.day}.\n`,
  );
  process.exit(0);
}

main().catch((error) => {
  console.error(`\nRender failed: ${error instanceof Error ? error.message : error}\n`);
  process.exit(1);
});
