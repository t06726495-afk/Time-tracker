import { spawnSync } from "node:child_process";
import { existsSync, readdirSync } from "node:fs";
import { join } from "node:path";

import { chromium, type Browser, type Page } from "playwright";

/**
 * Uses a Chromium already present in PLAYWRIGHT_BROWSERS_PATH when its build
 * number does not match what this Playwright version would download. Without
 * this, a preinstalled browser is ignored and the render fails asking for
 * `npx playwright install`.
 */
function findChromium(): string | undefined {
  if (process.env.CHROMIUM_PATH && existsSync(process.env.CHROMIUM_PATH)) {
    return process.env.CHROMIUM_PATH;
  }

  const root = process.env.PLAYWRIGHT_BROWSERS_PATH;
  if (!root || !existsSync(root)) return undefined;

  for (const entry of readdirSync(root)) {
    if (!entry.startsWith("chromium-")) continue;
    for (const relative of ["chrome-linux/chrome", "chrome-mac/Chromium.app/Contents/MacOS/Chromium", "chrome-win/chrome.exe"]) {
      const candidate = join(root, entry, relative);
      if (existsSync(candidate)) return candidate;
    }
  }
  return undefined;
}

export async function withPage<T>(
  size: { width: number; height: number },
  html: string,
  fn: (page: Page) => Promise<T>,
): Promise<T> {
  const browser: Browser = await chromium.launch({
    executablePath: findChromium(),
    args: ["--font-render-hinting=none", "--force-color-profile=srgb"],
  });
  try {
    const page = await browser.newPage({
      viewport: size,
      deviceScaleFactor: 1, // output must be exactly the requested pixel size
    });
    await page.setContent(html, { waitUntil: "load" });
    await page.evaluate(() => document.fonts.ready);
    return await fn(page);
  } finally {
    await browser.close();
  }
}

function ffmpegCandidates(): string[] {
  const candidates: string[] = [];

  if (process.env.FFMPEG_PATH && existsSync(process.env.FFMPEG_PATH)) {
    candidates.push(process.env.FFMPEG_PATH);
  }

  // A system ffmpeg is preferred: Playwright's bundled build is stripped down
  // to VP8/WebM and cannot produce the H.264 MP4 that Instagram wants.
  for (const candidate of [
    "/usr/bin/ffmpeg",
    "/usr/local/bin/ffmpeg",
    "/opt/homebrew/bin/ffmpeg",
  ]) {
    if (existsSync(candidate)) candidates.push(candidate);
  }

  const root = process.env.PLAYWRIGHT_BROWSERS_PATH;
  if (root && existsSync(root)) {
    for (const entry of readdirSync(root)) {
      if (!entry.startsWith("ffmpeg")) continue;
      for (const name of ["ffmpeg-linux", "ffmpeg-mac", "ffmpeg-win64.exe", "ffmpeg"]) {
        const candidate = join(root, entry, name);
        if (existsSync(candidate)) candidates.push(candidate);
      }
    }
  }

  return candidates;
}

export interface FfmpegChoice {
  path: string;
  /** False when only the stripped Playwright build is available. */
  h264: boolean;
}

/** Picks an ffmpeg, preferring one that can encode H.264. */
export function findFfmpeg(): FfmpegChoice | null {
  const candidates = ffmpegCandidates();
  if (candidates.length === 0) return null;

  for (const path of candidates) {
    const probe = spawnSync(path, ["-hide_banner", "-encoders"], { encoding: "utf8" });
    if (probe.status === 0 && probe.stdout?.includes("libx264")) {
      return { path, h264: true };
    }
  }
  return { path: candidates[0], h264: false };
}
