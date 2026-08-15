import { Delta } from "@/components/Delta";
import { Nav } from "@/components/Nav";
import { formatMoney } from "@/lib/money";
import { getLeaderboard } from "@/lib/portfolio";
import { getCurrentUser } from "@/lib/session";

export const dynamic = "force-dynamic";

export default async function LeaderboardPage() {
  const user = await getCurrentUser();
  const board = await getLeaderboard(user?.id ?? null, 100);

  return (
    <>
      <Nav user={user} current="/leaderboard" />

      <main className="mx-auto max-w-4xl px-4 py-8 sm:px-6 sm:py-10">
        <h1 className="text-2xl font-semibold tracking-[-0.02em] sm:text-3xl">Leaderboard</h1>
        <p className="mt-1 text-sm text-muted">
          {board.entries.length > 0
            ? `Standing after day ${board.day}. Ranked by portfolio value.`
            : "The board fills in after the first market update."}
        </p>

        {board.entries.length === 0 ? (
          <div className="mt-8 rounded-[var(--radius-panel)] border border-dashed border-line px-5 py-12 text-center">
            <p className="text-sm font-medium">No rankings yet.</p>
            <p className="mx-auto mt-1.5 max-w-[42ch] text-sm text-muted">
              Everyone is still on their starting capital. The first board is published
              once the market advances a day.
            </p>
          </div>
        ) : (
          <ol className="mt-8">
            {board.entries.map((entry) => (
              <li
                key={entry.username}
                className={`flex items-center gap-3 border-t border-line py-4 sm:gap-4 ${
                  entry.isSelf ? "bg-accent-dim px-3 -mx-3" : ""
                }`}
              >
                <span className="tnum w-8 font-mono text-sm text-faint">
                  {String(entry.rank).padStart(2, "0")}
                </span>

                <div className="min-w-0 flex-1">
                  <p className="truncate font-medium">
                    {entry.username}
                    {entry.isSelf && (
                      <span className="ml-2 font-mono text-xs text-accent">you</span>
                    )}
                  </p>
                  {entry.instagramHandle && (
                    <p className="truncate font-mono text-xs text-faint">
                      {entry.instagramHandle}
                    </p>
                  )}
                </div>

                <div className="text-right">
                  <p className="tnum font-mono text-sm sm:text-base">
                    {formatMoney(entry.totalCents)}
                  </p>
                  <p className="text-xs">
                    <Delta value={entry.dayChangePct} />
                    <span className="ml-1 text-faint">today</span>
                  </p>
                </div>

                <div className="w-24 text-right sm:w-28">
                  <Delta value={entry.allTimeChangePct} className="text-sm" />
                  <p className="text-xs text-faint">all time</p>
                </div>
              </li>
            ))}
          </ol>
        )}
      </main>
    </>
  );
}
