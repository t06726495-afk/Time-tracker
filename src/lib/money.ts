/** Money is integer cents everywhere. These are the only conversions allowed. */

export const toCents = (dollars: number): number => Math.round(dollars * 100);
export const toDollars = (cents: number): number => cents / 100;

export function formatMoney(cents: number, options: { compact?: boolean } = {}): string {
  const dollars = cents / 100;
  if (options.compact && Math.abs(dollars) >= 1000) {
    if (Math.abs(dollars) >= 1_000_000) {
      return `$${(dollars / 1_000_000).toFixed(2)}M`;
    }
    return `$${(dollars / 1000).toFixed(1)}k`;
  }
  return dollars.toLocaleString("en-US", {
    style: "currency",
    currency: "USD",
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  });
}

/**
 * Percentages always carry an explicit sign. Gain/loss colour is a status
 * encoding, so the sign has to survive on its own for anyone who cannot
 * separate the two hues.
 */
export function formatPct(pct: number, digits = 2): string {
  const sign = pct > 0 ? "+" : pct < 0 ? "-" : "";
  return `${sign}${Math.abs(pct).toFixed(digits)}%`;
}

export function formatPrice(cents: number): string {
  return `$${(cents / 100).toFixed(2)}`;
}

export type Direction = "up" | "down" | "flat";

export function directionOf(value: number): Direction {
  if (value > 0.0001) return "up";
  if (value < -0.0001) return "down";
  return "flat";
}
