import { randomBytes } from "node:crypto";

import { eq, lt } from "drizzle-orm";
import { cookies } from "next/headers";

import { db } from "@/db";
import { ensureSchema } from "@/db/migrate";
import { sessions, users } from "@/db/schema";

const COOKIE_NAME = "ps_session";
const MAX_AGE_SECONDS = 60 * 60 * 24 * 30;

export async function createSession(userId: string): Promise<void> {
  // 256 bits of entropy, so the cookie value needs no separate signature.
  const id = randomBytes(32).toString("hex");
  const expiresAt = Date.now() + MAX_AGE_SECONDS * 1000;

  await db.insert(sessions).values({ id, userId, expiresAt });

  const store = await cookies();
  store.set(COOKIE_NAME, id, {
    httpOnly: true,
    sameSite: "lax",
    secure: process.env.NODE_ENV === "production",
    path: "/",
    maxAge: MAX_AGE_SECONDS,
  });

  // Opportunistic cleanup, cheap enough to run on login.
  await db.delete(sessions).where(lt(sessions.expiresAt, Date.now()));
}

export async function destroySession(): Promise<void> {
  const store = await cookies();
  const id = store.get(COOKIE_NAME)?.value;
  if (id) await db.delete(sessions).where(eq(sessions.id, id));
  store.delete(COOKIE_NAME);
}

export type CurrentUser = typeof users.$inferSelect;

export async function getCurrentUser(): Promise<CurrentUser | null> {
  await ensureSchema();

  const store = await cookies();
  const id = store.get(COOKIE_NAME)?.value;
  if (!id) return null;

  const rows = await db
    .select({ session: sessions, user: users })
    .from(sessions)
    .innerJoin(users, eq(users.id, sessions.userId))
    .where(eq(sessions.id, id))
    .limit(1);

  const row = rows[0];
  if (!row) return null;
  if (row.session.expiresAt < Date.now()) {
    await db.delete(sessions).where(eq(sessions.id, id));
    return null;
  }

  return row.user;
}
