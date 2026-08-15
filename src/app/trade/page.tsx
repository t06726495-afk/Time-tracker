import { eq } from "drizzle-orm";
import { redirect } from "next/navigation";

import { cancelOrder } from "@/app/actions";
import { Nav } from "@/components/Nav";
import { TradeCard, type TradeAsset } from "@/components/TradeCard";
import { db } from "@/db";
import { holdings } from "@/db/schema";
import { formatMoney } from "@/lib/money";
import { getMarket, getPendingOrders } from "@/lib/portfolio";
import { getCurrentUser } from "@/lib/session";

export const dynamic = "force-dynamic";

export default async function TradePage() {
  const user = await getCurrentUser();
  if (!user) redirect("/login");

  const [market, pending, owned] = await Promise.all([
    getMarket(),
    getPendingOrders(user.id),
    db.select().from(holdings).where(eq(holdings.userId, user.id)),
  ]);

  const ownedByAsset = new Map(owned.map((row) => [row.assetId, row.quantity]));

  const tradeAssets: TradeAsset[] = market.assets.map((asset) => ({
    id: asset.id,
    ticker: asset.ticker,
    name: asset.name,
    flavor: asset.flavor,
    blurb: asset.blurb,
    priceCents: asset.priceCents,
    dayChangePct: asset.dayChangePct,
    owned: ownedByAsset.get(asset.id) ?? 0,
  }));

  return (
    <>
      <Nav user={user} current="/trade" />

      <main className="mx-auto max-w-6xl px-4 py-8 sm:px-6 sm:py-10">
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <h1 className="text-2xl font-semibold tracking-[-0.02em] sm:text-3xl">Market</h1>
            <p className="mt-1 text-sm text-muted">
              Day {market.day}. Prices shown are today&rsquo;s close.
            </p>
          </div>
          <p className="tnum font-mono text-sm">
            <span className="text-muted">Cash </span>
            {formatMoney(user.cashCents)}
          </p>
        </div>

        <p className="mt-6 rounded-[var(--radius-panel)] border border-line bg-accent-dim px-4 py-3 text-sm leading-relaxed">
          Orders are queued, not filled. Everything below settles at the next market
          update, at whatever the price is then.
        </p>

        {pending.length > 0 && (
          <section className="mt-8">
            <h2 className="text-lg font-semibold tracking-[-0.01em]">
              Queued for the next update
            </h2>
            <ul className="mt-3">
              {pending.map((order) => (
                <li key={order.id} className="flex items-center gap-3 border-t border-line py-3">
                  <span
                    className={`font-mono text-xs uppercase tracking-[0.08em] ${
                      order.side === "buy" ? "text-up" : "text-down"
                    }`}
                  >
                    {order.side}
                  </span>
                  <span className="tnum font-mono text-sm">
                    {order.quantity} {order.ticker}
                  </span>
                  <span className="tnum ml-auto font-mono text-xs text-faint">
                    ~{formatMoney(order.estimatedCents)}
                  </span>
                  <form action={cancelOrder}>
                    <input type="hidden" name="orderId" value={order.id} />
                    <button
                      type="submit"
                      className="text-xs text-muted underline underline-offset-4 hover:text-ink"
                    >
                      Cancel
                    </button>
                  </form>
                </li>
              ))}
            </ul>
          </section>
        )}

        <ul className="mt-8 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {tradeAssets.map((asset) => (
            <TradeCard key={asset.id} asset={asset} cashCents={user.cashCents} />
          ))}
        </ul>
      </main>
    </>
  );
}
