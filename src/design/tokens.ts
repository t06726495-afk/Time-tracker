/**
 * One palette, shared by the website and the Instagram renderers, so a posted
 * graphic and the site it points at are visibly the same product.
 *
 * Colour roles, and the rules they follow:
 *
 *   accent   Citron. UI chrome only: buttons, focus rings, the brand mark, the
 *            single-series portfolio line. It never encodes gain or loss.
 *   up/down  A status pair for polarity. Under deuteranopia these two sit close
 *            together, which is true of every green/red finance palette, so
 *            they are never allowed to carry meaning alone: every value that
 *            uses them also prints an explicit +/- sign and a caret glyph.
 */
export const DARK = {
  bg: "#0B0B0C",
  surface: "#131316",
  surfaceRaised: "#1A1A1F",
  line: "rgba(255,255,255,0.10)",
  lineStrong: "rgba(255,255,255,0.18)",
  text: "#F5F5F4",
  textMuted: "#A3A3A0",
  textFaint: "#6F6F6D",
  accent: "#D6F94F",
  accentInk: "#0B0B0C",
  accentDim: "rgba(214,249,79,0.16)",
  up: "#2FC46B",
  down: "#F0574F",
  grid: "rgba(255,255,255,0.07)",
} as const;

export const LIGHT = {
  bg: "#FBFBF9",
  surface: "#FFFFFF",
  surfaceRaised: "#F3F3EF",
  line: "rgba(11,11,12,0.12)",
  lineStrong: "rgba(11,11,12,0.22)",
  text: "#111112",
  textMuted: "#55554F",
  textFaint: "#83837C",
  accent: "#5A7A00",
  accentInk: "#FBFBF9",
  accentDim: "rgba(90,122,0,0.12)",
  up: "#0F8A3C",
  down: "#C9342B",
  grid: "rgba(11,11,12,0.08)",
} as const;

/** Corner radii. One documented scale, applied everywhere. */
export const RADIUS = {
  bar: 4, // rounded data-ends on chart marks
  control: 10, // inputs and buttons
  panel: 14, // cards and panels
  pill: 999,
} as const;

export const CARET_UP = "▲";
export const CARET_DOWN = "▼";

/** Instagram output sizes. */
export const POST_SIZE = { width: 1080, height: 1350 } as const;
export const REEL_SIZE = { width: 1080, height: 1920 } as const;
