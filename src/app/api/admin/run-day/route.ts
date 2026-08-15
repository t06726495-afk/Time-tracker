import { timingSafeEqual } from "node:crypto";

import { NextResponse } from "next/server";

import { runDailyCycle } from "@/market/cycle";

export const dynamic = "force-dynamic";
export const maxDuration = 60;

function tokenMatches(provided: string, expected: string): boolean {
  const a = Buffer.from(provided);
  const b = Buffer.from(expected);
  if (a.length !== b.length) return false;
  return timingSafeEqual(a, b);
}

/**
 * Advances the market from a deployed environment, for when you want to run the
 * day without a laptop. It returns the snapshot JSON but renders no graphics:
 * the renderers need a browser, so those stay on your machine via `npm run
 * render`.
 */
export async function POST(request: Request): Promise<NextResponse> {
  const expected = process.env.ADMIN_TOKEN;
  if (!expected) {
    return NextResponse.json(
      { error: "ADMIN_TOKEN is not set, so this endpoint is disabled." },
      { status: 503 },
    );
  }

  const provided =
    request.headers.get("authorization")?.replace(/^Bearer\s+/i, "") ??
    request.headers.get("x-admin-token") ??
    "";

  if (!provided || !tokenMatches(provided, expected)) {
    return NextResponse.json({ error: "Not authorised." }, { status: 401 });
  }

  try {
    const snapshot = await runDailyCycle();
    return NextResponse.json({
      day: snapshot.day,
      marketReturnPct: snapshot.marketReturnPct,
      event: snapshot.event,
      ordersFilled: snapshot.ordersFilled,
      ordersRejected: snapshot.ordersRejected,
      leaderboard: snapshot.leaderboard.slice(0, 10),
    });
  } catch (error) {
    return NextResponse.json(
      { error: error instanceof Error ? error.message : "The cycle failed." },
      { status: 409 },
    );
  }
}
