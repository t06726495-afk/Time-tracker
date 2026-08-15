import Link from "next/link";
import { redirect } from "next/navigation";

import { Delta } from "@/components/Delta";
import { Nav } from "@/components/Nav";
import { formatMoney, formatPrice } from "@/lib/money";
import { getLeaderboard, getMarket } from "@/lib/portfolio";
import { getCurrentUser } from "@/lib/session";

export const dynamic = "force-dynamic";

export default async function HomePage() {
  const user = await getCurrentUser();
  if (user) redirect("/dashboard");

  const [market, board] = await Promise.all([getMarket(), getLeaderboard(null, 5)]);

  return (
    <>
      <Nav user={null} />

      <main className="mx-auto max-w-6xl px-4 sm:px-6">
        {/* Hero: left-aligned copy, live market board on the right. The board is
            real data from the running game, not a mock product shot. */}
        <section className="grid items-center gap-10 py-14 lg:grid-cols-[minmax(0,1fr)_minmax(0,420px)] lg:gap-16 lg:py-24">
          <div>
            <h1 className="text-5xl font-bold leading-[1.02] tracking-[-0.04em] sm:text-6xl lg:text-7xl">
              Fake money.
              <br />
              Real leaderboard.
            </h1>
            <p className="mt-5 max-w-[46ch] text-base leading-relaxed text-muted sm:text-lg">
              Nine invented companies, $10,000 in play money, and a new ranking every day.
            </p>
            <div className="mt-8 flex flex-wrap items-center gap-3">
              <Link
                href="/signup"
                className="rounded-[var(--radius-control)] bg-accent px-5 py-3 text-sm font-medium text-accent-ink transition-transform active:translate-y-px"
              >
                Play with $10,000
              </Link>
              <Link
                href="/leaderboard"
                className="rounded-[var(--radius-control)] border border-line px-5 py-3 text-sm font-medium text-ink transition-colors hover:border-line-strong"
              >
                See today&rsquo;s board
              </Link>
            </div>
          </div>

          <div className="rounded-[var(--radius-panel)] border border-line bg-panel p-5">
            <div className="mb-4 flex items-baseline justify-between">
              <h2 className="text-sm font-medium text-ink">The market, right now</h2>
              <span className="font-mono text-xs text-faint">Day {market.day}</span>
            </div>
            <ul className="divide-y divide-line">
              {market.assets.map((asset) => (
                <li key={asset.id} className="flex items-center gap-3 py-2.5">
                  <span className="w-14 font-mono text-sm font-medium">{asset.ticker}</span>
                  <span className="min-w-0 flex-1 truncate text-sm text-muted">
                    {asset.name}
                  </span>
                  <span className="tnum font-mono text-sm">{formatPrice(asset.priceCents)}</span>
                  <span className="w-20 text-right text-xs">
                    <Delta value={asset.dayChangePct} />
                  </span>
                </li>
              ))}
            </ul>
          </div>
        </section>

        {/* Rules. Deliberately not three equal cards: an asymmetric two-column
            split with the timing rule given its own emphasis. */}
        <section className="border-t border-line py-14 lg:py-20">
          <h2 className="text-2xl font-semibold tracking-[-0.02em] sm:text-3xl">
            How it works
          </h2>
          <div className="mt-8 grid gap-8 lg:grid-cols-[minmax(0,1.15fr)_minmax(0,1fr)] lg:gap-16">
            <div className="rounded-[var(--radius-panel)] border border-line bg-accent-dim p-6 sm:p-8">
              <p className="text-xl font-medium leading-snug tracking-[-0.02em] sm:text-2xl">
                Orders do not fill instantly. Everything you place today settles at
                tomorrow&rsquo;s price.
              </p>
              <p className="mt-4 text-sm leading-relaxed text-muted">
                You are committing to a price you cannot see yet. That is the whole game,
                and it is why the board moves so much overnight.
              </p>
            </div>

            <dl className="space-y-6">
              <div>
                <dt className="text-base font-medium">Everyone starts level</dt>
                <dd className="mt-1.5 text-sm leading-relaxed text-muted">
                  {formatMoney(1_000_000)} in play money, no deposits, nothing to buy.
                </dd>
              </div>
              <div>
                <dt className="text-base font-medium">Nine assets, four temperaments</dt>
                <dd className="mt-1.5 text-sm leading-relaxed text-muted">
                  Utilities that barely move, biotech that lives on trial results, and a
                  coin backed by nothing at all.
                </dd>
              </div>
              <div>
                <dt className="text-base font-medium">The board is the point</dt>
                <dd className="mt-1.5 text-sm leading-relaxed text-muted">
                  Rankings are recalculated after every market day and posted to Instagram.
                </dd>
              </div>
            </dl>
          </div>
        </section>

        {board.entries.length > 0 && (
          <section className="border-t border-line py-14 lg:py-20">
            <div className="flex items-baseline justify-between gap-4">
              <h2 className="text-2xl font-semibold tracking-[-0.02em] sm:text-3xl">
                Leading after day {board.day}
              </h2>
              <Link href="/leaderboard" className="text-sm text-muted hover:text-ink">
                Full board
              </Link>
            </div>

            <ol className="mt-8">
              {board.entries.map((entry) => (
                <li
                  key={entry.username}
                  className="flex items-center gap-4 border-t border-line py-4"
                >
                  <span className="tnum w-8 font-mono text-sm text-faint">
                    {String(entry.rank).padStart(2, "0")}
                  </span>
                  <span className="min-w-0 flex-1 truncate font-medium">{entry.username}</span>
                  <span className="tnum font-mono text-sm sm:text-base">
                    {formatMoney(entry.totalCents)}
                  </span>
                  <span className="w-24 text-right text-sm">
                    <Delta value={entry.allTimeChangePct} />
                  </span>
                </li>
              ))}
            </ol>
          </section>
        )}
      </main>

      <footer className="border-t border-line py-8">
        <div className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-3 px-4 text-sm text-faint sm:px-6">
          <span>Paper Street is a game. The companies and the money are invented.</span>
          <Link href="/signup" className="text-muted hover:text-ink">
            Play with $10,000
          </Link>
        </div>
      </footer>
    </>
  );
}
