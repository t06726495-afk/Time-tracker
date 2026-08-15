/**
 * Renders the leaderboard as an animated bar-chart race, 1080x1920 MP4, sized
 * for a Reel or a Story.
 *
 *   npm run render:race
 *   npm run render:race -- --seconds 12 --fps 30 --input out/latest.json
 */
import { spawnSync } from "node:child_process";
import { mkdirSync, mkdtempSync, readFileSync, rmSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join } from "node:path";

import { REEL_SIZE } from "@/design/tokens";
import type { DaySnapshot } from "@/market/cycle";
import { findFfmpeg, withPage } from "@/render/browser";
import { renderRaceHtml } from "@/render/race-template";

function argValue(flag: string): string | undefined {
  const index = process.argv.indexOf(flag);
  return index >= 0 ? process.argv[index + 1] : undefined;
}

async function main(): Promise<void> {
  const input = argValue("--input") ?? "out/latest.json";
  const snapshot = JSON.parse(readFileSync(input, "utf8")) as DaySnapshot;

  if (snapshot.series.length === 0) {
    throw new Error("This snapshot has no portfolio history to animate yet.");
  }

  const seconds = Number(argValue("--seconds") ?? 12);
  const fps = Number(argValue("--fps") ?? 30);
  const holdSeconds = Number(argValue("--hold") ?? 1.5);

  const ffmpeg = findFfmpeg();
  if (!ffmpeg) {
    throw new Error(
      "No ffmpeg binary found. Install ffmpeg, or set FFMPEG_PATH to point at one.",
    );
  }

  if (!ffmpeg.h264) {
    console.warn(
      "\nOnly a VP8-capable ffmpeg was found, so this will write a .webm.\n" +
        "Instagram wants H.264 MP4, so install a full ffmpeg before posting:\n" +
        "  macOS: brew install ffmpeg     Debian/Ubuntu: sudo apt install ffmpeg\n",
    );
  }

  const extension = ffmpeg.h264 ? "mp4" : "webm";
  const output =
    argValue("--out") ??
    join(
      input === "out/latest.json"
        ? join("out", `day-${String(snapshot.day).padStart(3, "0")}`)
        : dirname(input),
      `race.${extension}`,
    );
  mkdirSync(dirname(output), { recursive: true });

  const html = renderRaceHtml(snapshot, { top: Number(argValue("--top") ?? 10) });
  const frameDir = mkdtempSync(join(tmpdir(), "paper-street-race-"));
  const moveFrames = Math.round(seconds * fps);
  const holdFrames = Math.round(holdSeconds * fps);
  const totalFrames = moveFrames + holdFrames;

  console.log(
    `\nRendering ${totalFrames} frames at ${fps}fps (${(totalFrames / fps).toFixed(1)}s)...`,
  );

  await withPage(REEL_SIZE, html, async (page) => {
    for (let frame = 0; frame < totalFrames; frame += 1) {
      // Frames past `moveFrames` hold the final standings so the post lands.
      const t = Math.min(1, frame / Math.max(1, moveFrames - 1));
      await page.evaluate((value) => {
        (window as unknown as { seekTo: (t: number) => void }).seekTo(value);
      }, t);
      await page.screenshot({
        path: join(frameDir, `frame-${String(frame).padStart(5, "0")}.png`),
        type: "png",
      });
      if (frame % 60 === 0 && frame > 0) {
        console.log(`  ${frame}/${totalFrames}`);
      }
    }
  });

  console.log("Encoding...");
  const codecArgs = ffmpeg.h264
    ? [
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "18",
        // Instagram needs 4:2:0 chroma to play back everywhere.
        "-pix_fmt", "yuv420p",
        "-movflags", "+faststart",
      ]
    : ["-c:v", "libvpx", "-b:v", "4M", "-pix_fmt", "yuv420p"];

  const result = spawnSync(
    ffmpeg.path,
    [
      "-y",
      "-framerate", String(fps),
      "-i", join(frameDir, "frame-%05d.png"),
      ...codecArgs,
      output,
    ],
    { encoding: "utf8" },
  );

  rmSync(frameDir, { recursive: true, force: true });

  if (result.status !== 0) {
    throw new Error(`ffmpeg failed:\n${result.stderr?.slice(-1500) ?? "no output"}`);
  }

  console.log(
    `\nWrote ${output} (${REEL_SIZE.width}x${REEL_SIZE.height}, ${(totalFrames / fps).toFixed(1)}s).\n`,
  );
  process.exit(0);
}

main().catch((error) => {
  console.error(`\nRace render failed: ${error instanceof Error ? error.message : error}\n`);
  process.exit(1);
});
