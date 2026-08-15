import type { AssetFlavor } from "@/db/schema";
import { FLAVOR_LABEL } from "@/market/assets";

/**
 * The flavour badge is the only thing telling a player that Gravel Coin is not
 * a utility company, so it stays close to the ticker everywhere it appears.
 */
export function FlavorBadge({ flavor }: { flavor: AssetFlavor | string }) {
  return (
    <span className="rounded-full border border-line px-2 py-0.5 font-mono text-[10px] uppercase tracking-[0.12em] text-faint">
      {FLAVOR_LABEL[flavor as AssetFlavor] ?? flavor}
    </span>
  );
}
