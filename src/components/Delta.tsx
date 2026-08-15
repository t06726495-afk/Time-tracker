import { CARET_DOWN, CARET_UP } from "@/design/tokens";
import { directionOf, formatPct } from "@/lib/money";

const TONE = {
  up: "text-up",
  down: "text-down",
  flat: "text-faint",
} as const;

/**
 * A signed percentage. The caret and the sign both survive without colour,
 * which is what keeps gain and loss distinguishable for viewers who cannot
 * separate the two hues.
 */
export function Delta({
  value,
  digits = 2,
  className = "",
}: {
  value: number;
  digits?: number;
  className?: string;
}) {
  const direction = directionOf(value);
  const caret = direction === "up" ? CARET_UP : direction === "down" ? CARET_DOWN : "";

  return (
    <span className={`tnum font-mono ${TONE[direction]} ${className}`}>
      {caret && <span aria-hidden="true">{caret} </span>}
      {formatPct(value, digits)}
    </span>
  );
}
