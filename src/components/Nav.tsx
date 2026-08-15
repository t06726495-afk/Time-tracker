import Link from "next/link";

import { logOut } from "@/app/actions";
import type { CurrentUser } from "@/lib/session";

const LINKS = [
  { href: "/dashboard", label: "Dashboard" },
  { href: "/trade", label: "Trade" },
  { href: "/leaderboard", label: "Leaderboard" },
];

export function Nav({ user, current }: { user: CurrentUser | null; current?: string }) {
  return (
    <header className="border-b border-line">
      <nav className="mx-auto flex h-16 max-w-6xl items-center gap-6 px-4 sm:px-6">
        <Link
          href={user ? "/dashboard" : "/"}
          className="font-mono text-sm font-semibold uppercase tracking-[0.2em] text-accent"
        >
          Paper Street
        </Link>

        {user && (
          <ul className="flex items-center gap-1 sm:gap-2">
            {LINKS.map((link) => (
              <li key={link.href}>
                <Link
                  href={link.href}
                  aria-current={current === link.href ? "page" : undefined}
                  className={`rounded-[var(--radius-control)] px-2.5 py-1.5 text-sm transition-colors sm:px-3 ${
                    current === link.href
                      ? "bg-raised text-ink"
                      : "text-muted hover:text-ink"
                  }`}
                >
                  {link.label}
                </Link>
              </li>
            ))}
          </ul>
        )}

        <div className="ml-auto flex items-center gap-3">
          {user ? (
            <form action={logOut}>
              <button
                type="submit"
                className="text-sm text-muted transition-colors hover:text-ink"
              >
                Sign out
              </button>
            </form>
          ) : (
            <>
              <Link href="/login" className="text-sm text-muted transition-colors hover:text-ink">
                Log in
              </Link>
              <Link
                href="/signup"
                className="rounded-[var(--radius-control)] bg-accent px-3.5 py-1.5 text-sm font-medium text-accent-ink transition-transform active:scale-[0.98]"
              >
                Play
              </Link>
            </>
          )}
        </div>
      </nav>
    </header>
  );
}
