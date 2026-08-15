import Link from "next/link";
import { redirect } from "next/navigation";

import { cancelOrder } from "@/app/actions";
import { Delta } from "@/components/Delta";
import { FlavorBadge } from "@/components/AssetMeta";
import { Nav } from "@/components/Nav";
import { PortfolioChart } from "@/components/PortfolioChart";
import { formatMoney, formatPrice } from "@/lib/money";
import { getPendingOrders, getPortfolio, getRecentOrders } from "@/lib/portfolio";
import { getCurrentUser } from "@/lib/session";

export const dynamic = "force-dynamic";

export default async function DashboardPage() {
  const user = await getCurrentUser();
  if (!user) redirect("/login");

  const [portfolio, pending, recent] = await Promise.all([
    getPortfolio(user.id),
    getPendingOrders(user.id),
    getRecentOrders(user.id),
  ]);

  return (
    <>
      <Nav user={user} current="/dashboard" />

      <main className="mx-auto max-w-6xl px-4 py-8 sm:px-6 sm:py-10">
        <div className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <h1 className="text-2xl font-semibold tracking-[-0.02em] sm:text-3xl">
              {user.username}
            </h1>
            <p className="mt-1 text-sm text-muted">
              {portfolio.rank
                ? `Ranked ${portfolio.rank} of ${portfolio.playerCount}`
                : "Your first ranking lands at the next market update"}
            </p>
          </div>
          <Link
            href="/trade"
            className="rounded-[var(--radius-control)] bg-accent px-4 py-2.5 text-sm font-medium text-accent-ink transition-transform active:translate-y-px"
          >
            Place an order
          </Link>
        </div>

        {/* Hero figure plus its supporting numbers. No card boxes: the numbers
            breathe and a hairline separates them. */}
        <section className="mt-8 border-t border-line pt-6">
          <h2 className="text-sm font-medium text-muted">Portfolio value</h2>
          <div className="mt-2 flex flex-wrap items-baseline gap-x-4 gap-y-1">
            <p className="tnum font-mono text-4xl font-semibold tracking-[-0.03em] sm:text-5xl">
              {formatMoney(portfolio.totalCents)}
            </p>
            <Delta value={portfolio.allTimeChangePct} className="text-base sm:text-lg" />
            <span className="text-sm text-faint">all time</span>
          </div>

          <dl className="mt-6 grid grid-cols-2 gap-x-6 gap-y-5 sm:grid-cols-4">
            <div>
              <dt className="text-xs text-muted">Cash</dt>
              <dd className="tnum mt-1 font-mono text-lg">{formatMoney(portfolio.cashCents)}</dd>
            </div>
            <div>
              <dt className="text-xs text-muted">In holdings</dt>
              <dd className="tnum mt-1 font-mono text-lg">
                {formatMoney(portfolio.holdingsCents)}
              </dd>
            </div>
            <div>
              <dt className="text-xs text-muted">Since last update</dt>
              <dd className="mt-1 font-mono text-lg">
                <Delta value={portfolio.dayChangePct} />
              </dd>
            </div>
            <div>
              <dt className="text-xs text-muted">Started with</dt>
              <dd className="tnum mt-1 font-mono text-lg text-muted">
                {formatMoney(portfolio.startingCents)}
              </dd>
            </div>
          </dl>
        </section>

        <section className="mt-10 rounded-[var(--radius-panel)] border border-line bg-panel p-4 sm:p-6">
          <h2 className="mb-4 text-sm font-medium">Portfolio value over time</h2>
          <PortfolioChart points={portfolio.history} startingCents={portfolio.startingCents} />
        </section>

        <div className="mt-10 grid gap-10 lg:grid-cols-[minmax(0,1.4fr)_minmax(0,1fr)]">
          <section>
            <h2 className="text-lg font-semibold tracking-[-0.01em]">Holdings</h2>

            {portfolio.positions.length === 0 ? (
              <div className="mt-4 rounded-[var(--radius-panel)] border border-dashed border-line px-5 py-10 text-center">
                <p className="text-sm font-medium">You are all in cash.</p>
                <p className="mx-auto mt-1.5 max-w-[38ch] text-sm text-muted">
                  Nothing is invested yet, so the market cannot move your ranking.
                </p>
                <Link
                  href="/trade"
                  className="mt-5 inline-block rounded-[var(--radius-control)] border border-line px-4 py-2 text-sm font-medium hover:border-line-strong"
                >
                  Browse the market
                </Link>
              </div>
            ) : (
              <ul className="mt-4">
                {portfolio.positions.map((position) => (
                  <li key={position.assetId} className="border-t border-line py-4">
                    <div className="flex items-center gap-3">
                      <span className="font-mono text-sm font-semibold">{position.ticker}</span>
                      <FlavorBadge flavor={position.flavor} />
                      <span className="tnum ml-auto font-mono text-base">
                        {formatMoney(position.valueCents)}
                      </span>
                    </div>
                    <div className="mt-1.5 flex items-center gap-3 text-sm text-muted">
                      <span className="tnum font-mono">
                        {position.quantity} @ {formatPrice(position.priceCents)}
                      </span>
                      <span className="ml-auto flex items-center gap-3">
                        <span className="text-xs text-faint">today</span>
                        <Delta value={position.dayChangePct} />
                        <span className="text-xs text-faint">position</span>
                        <Delta value={position.gainPct} />
                      </span>
                    </div>
                  </li>
                ))}
              </ul>
            )}
          </section>

          <div className="space-y-10">
            <section>
              <h2 className="text-lg font-semibold tracking-[-0.01em]">Waiting to fill</h2>
              {pending.length === 0 ? (
                <p className="mt-4 border-t border-line pt-4 text-sm text-muted">
                  No orders queued. Anything you place now fills at the next update.
                </p>
              ) : (
                <ul className="mt-4">
                  {pending.map((order) => (
                    <li
                      key={order.id}
                      className="flex items-center gap-3 border-t border-line py-3"
                    >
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
              )}
            </section>

            <section>
              <h2 className="text-lg font-semibold tracking-[-0.01em]">Recent orders</h2>
              {recent.length === 0 ? (
                <p className="mt-4 border-t border-line pt-4 text-sm text-muted">
                  Nothing has settled yet.
                </p>
              ) : (
                <ul className="mt-4">
                  {recent.map((order) => (
                    <li key={order.id} className="border-t border-line py-3">
                      <div className="flex items-center gap-3 text-sm">
                        <span className="tnum font-mono">
                          {order.side} {order.quantity} {order.ticker}
                        </span>
                        <span
                          className={`ml-auto font-mono text-xs uppercase tracking-[0.08em] ${
                            order.status === "filled" ? "text-muted" : "text-down"
                          }`}
                        >
                          {order.status}
                        </span>
                        {order.filledPriceCents && (
                          <span className="tnum font-mono text-xs text-faint">
                            {formatPrice(order.filledPriceCents)}
                          </span>
                        )}
                      </div>
                      {order.reason && (
                        <p className="mt-1 text-xs leading-relaxed text-muted">{order.reason}</p>
                      )}
                    </li>
                  ))}
                </ul>
              )}
            </section>
          </div>
        </div>
      </main>
    </>
  );
}
