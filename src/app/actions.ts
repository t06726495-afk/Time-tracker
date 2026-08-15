"use server";

import { randomBytes } from "node:crypto";

import { and, eq } from "drizzle-orm";
import { revalidatePath } from "next/cache";
import { redirect } from "next/navigation";

import { db } from "@/db";
import { ensureSchema } from "@/db/migrate";
import { getGameState, seedMarket, STARTING_CASH_CENTS } from "@/db/seed";
import { assets, holdings, orders, users } from "@/db/schema";
import {
  hashPassword,
  normaliseHandle,
  validatePassword,
  validateUsername,
  verifyPassword,
} from "@/lib/auth";
import { formatMoney } from "@/lib/money";
import { createSession, destroySession, getCurrentUser } from "@/lib/session";

export interface FormState {
  error?: string;
  message?: string;
}

export async function signUp(_prev: FormState, formData: FormData): Promise<FormState> {
  await seedMarket();

  const username = String(formData.get("username") ?? "").trim();
  const password = String(formData.get("password") ?? "");
  const handleRaw = String(formData.get("instagram") ?? "").trim();

  const usernameError = validateUsername(username);
  if (usernameError) return { error: usernameError };

  const passwordError = validatePassword(password);
  if (passwordError) return { error: passwordError };

  let instagramHandle: string | null = null;
  if (handleRaw.length > 0) {
    instagramHandle = normaliseHandle(handleRaw);
    if (!instagramHandle) {
      return { error: "That does not look like an Instagram handle." };
    }
  }

  const taken = await db
    .select({ id: users.id })
    .from(users)
    .where(eq(users.usernameLower, username.toLowerCase()))
    .limit(1);
  if (taken.length > 0) return { error: "That username is already playing." };

  const state = await getGameState();
  const id = randomBytes(16).toString("hex");

  await db.insert(users).values({
    id,
    username,
    usernameLower: username.toLowerCase(),
    instagramHandle,
    passwordHash: await hashPassword(password),
    cashCents: STARTING_CASH_CENTS,
    startingCents: STARTING_CASH_CENTS,
    joinedDay: state.currentDay,
    isAdmin: false,
    createdAt: Date.now(),
  });

  await createSession(id);
  redirect("/dashboard");
}

export async function logIn(_prev: FormState, formData: FormData): Promise<FormState> {
  await ensureSchema();

  const username = String(formData.get("username") ?? "").trim();
  const password = String(formData.get("password") ?? "");
  if (!username || !password) return { error: "Enter your username and password." };

  const rows = await db
    .select()
    .from(users)
    .where(eq(users.usernameLower, username.toLowerCase()))
    .limit(1);

  const user = rows[0];
  // Same message either way, so this cannot be used to enumerate usernames.
  const invalid = { error: "That username and password do not match." };
  if (!user) return invalid;
  if (!(await verifyPassword(password, user.passwordHash))) return invalid;

  await createSession(user.id);
  redirect("/dashboard");
}

export async function logOut(): Promise<void> {
  await destroySession();
  redirect("/");
}

export async function placeOrder(_prev: FormState, formData: FormData): Promise<FormState> {
  const user = await getCurrentUser();
  if (!user) return { error: "Log in to place an order." };

  const assetId = String(formData.get("assetId") ?? "");
  const side = String(formData.get("side") ?? "");
  const quantity = Number(formData.get("quantity") ?? 0);

  if (side !== "buy" && side !== "sell") return { error: "Choose buy or sell." };
  if (!Number.isInteger(quantity) || quantity < 1) {
    return { error: "Enter a whole number of shares, at least 1." };
  }

  const [asset] = await db.select().from(assets).where(eq(assets.id, assetId)).limit(1);
  if (!asset) return { error: "That asset does not exist." };

  // Orders already queued for the same asset count against the balance, so a
  // player cannot queue three separate orders they can only afford one of.
  const queued = await db
    .select()
    .from(orders)
    .where(and(eq(orders.userId, user.id), eq(orders.status, "pending")));

  if (side === "buy") {
    const committed = queued
      .filter((o) => o.side === "buy")
      .reduce((sum, o) => sum + o.quotedPriceCents * o.quantity, 0);
    const cost = asset.priceCents * quantity;
    if (cost + committed > user.cashCents) {
      return {
        error:
          committed > 0
            ? `Your queued orders already commit ${formatMoney(committed)}, leaving ${formatMoney(user.cashCents - committed)}.`
            : `That costs ${formatMoney(cost)} and you have ${formatMoney(user.cashCents)}.`,
      };
    }
  } else {
    const [position] = await db
      .select()
      .from(holdings)
      .where(and(eq(holdings.userId, user.id), eq(holdings.assetId, assetId)))
      .limit(1);
    const owned = position?.quantity ?? 0;
    const committed = queued
      .filter((o) => o.side === "sell" && o.assetId === assetId)
      .reduce((sum, o) => sum + o.quantity, 0);
    if (quantity + committed > owned) {
      return {
        error:
          committed > 0
            ? `You hold ${owned} and have already queued ${committed} to sell.`
            : `You hold ${owned} share${owned === 1 ? "" : "s"} of ${asset.ticker}.`,
      };
    }
  }

  const state = await getGameState();
  await db.insert(orders).values({
    id: randomBytes(12).toString("hex"),
    userId: user.id,
    assetId,
    side,
    quantity,
    status: "pending",
    quotedPriceCents: asset.priceCents,
    createdDay: state.currentDay,
    createdAt: Date.now(),
  });

  revalidatePath("/trade");
  revalidatePath("/dashboard");

  return {
    message: `Queued: ${side} ${quantity} ${asset.ticker}. It fills at tomorrow's price.`,
  };
}

export async function cancelOrder(formData: FormData): Promise<void> {
  const user = await getCurrentUser();
  if (!user) return;

  const orderId = String(formData.get("orderId") ?? "");
  await db
    .update(orders)
    .set({ status: "cancelled", reason: "Cancelled before the market moved." })
    .where(
      and(eq(orders.id, orderId), eq(orders.userId, user.id), eq(orders.status, "pending")),
    );

  revalidatePath("/trade");
  revalidatePath("/dashboard");
}
