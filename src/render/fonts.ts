import { existsSync, readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";

/**
 * Geist is inlined into the rendered HTML as base64. The renderer runs against
 * a headless browser that has almost no system fonts, so anything not embedded
 * silently falls back and the graphic changes shape between machines.
 */
const FACES = [
  { file: "geist-sans/Geist-Regular.woff2", family: "Geist", weight: 400 },
  { file: "geist-sans/Geist-Medium.woff2", family: "Geist", weight: 500 },
  { file: "geist-sans/Geist-SemiBold.woff2", family: "Geist", weight: 600 },
  { file: "geist-sans/Geist-Bold.woff2", family: "Geist", weight: 700 },
  { file: "geist-mono/GeistMono-Regular.woff2", family: "Geist Mono", weight: 400 },
  { file: "geist-mono/GeistMono-Medium.woff2", family: "Geist Mono", weight: 500 },
  { file: "geist-mono/GeistMono-SemiBold.woff2", family: "Geist Mono", weight: 600 },
];

let cached: string | null = null;

/**
 * `geist` does not export its package.json, so the font directory is found by
 * walking up from the working directory rather than through module resolution.
 */
function findFontsDir(): string {
  let dir = resolve(process.cwd());
  for (;;) {
    const candidate = join(dir, "node_modules", "geist", "dist", "fonts");
    if (existsSync(candidate)) return candidate;
    const parent = dirname(dir);
    if (parent === dir) break;
    dir = parent;
  }
  throw new Error("Could not find the geist font files. Run `npm install` first.");
}

export function fontFaceCss(): string {
  if (cached) return cached;

  const fontsDir = findFontsDir();

  cached = FACES.map(({ file, family, weight }) => {
    const data = readFileSync(join(fontsDir, file)).toString("base64");
    return `@font-face{font-family:"${family}";font-style:normal;font-weight:${weight};font-display:block;src:url(data:font/woff2;base64,${data}) format("woff2");}`;
  }).join("\n");

  return cached;
}
