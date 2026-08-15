"use client";

import { useActionState, useState } from "react";
import { useFormStatus } from "react-dom";

import { placeOrder, type FormState } from "@/app/actions";
import { Delta } from "@/components/Delta";
import { FlavorBadge } from "@/components/AssetMeta";
import { formatMoney, formatPrice } from "@/lib/money";

export interface TradeAsset {
  id: string;
  ticker: string;
  name: string;
  flavor: string;
  blurb: string;
  priceCents: number;
  dayChangePct: number;
  owned: number;
}

function SubmitButton({ side }: { side: "buy" | "sell" }) {
  const { pending } = useFormStatus();
  return (
    <button
      type="submit"
      name="side"
      value={side}
      disabled={pending}
      className={`flex-1 rounded-[var(--radius-control)] px-4 py-2.5 text-sm font-medium transition-transform active:translate-y-px disabled:opacity-60 ${
        side === "buy"
          ? "bg-accent text-accent-ink"
          : "border border-line text-ink hover:border-line-strong"
      }`}
    >
      {pending ? "Queueing" : side === "buy" ? "Buy" : "Sell"}
    </button>
  );
}

export function TradeCard({ asset, cashCents }: { asset: TradeAsset; cashCents: number }) {
  const [state, formAction] = useActionState<FormState, FormData>(placeOrder, {});
  const [quantity, setQuantity] = useState(1);

  const estimate = asset.priceCents * (Number.isFinite(quantity) ? quantity : 0);
  const affordable = Math.floor(cashCents / asset.priceCents);

  return (
    <li className="rounded-[var(--radius-panel)] border border-line bg-panel p-4 sm:p-5">
      <div className="flex flex-wrap items-baseline gap-x-3 gap-y-1">
        <span className="font-mono text-base font-semibold">{asset.ticker}</span>
        <FlavorBadge flavor={asset.flavor} />
        <span className="tnum ml-auto font-mono text-lg">{formatPrice(asset.priceCents)}</span>
        <Delta value={asset.dayChangePct} className="text-sm" />
      </div>

      <p className="mt-1 text-sm font-medium">{asset.name}</p>
      <p className="mt-1 text-sm leading-relaxed text-muted">{asset.blurb}</p>

      <p className="mt-3 font-mono text-xs text-faint">
        You hold {asset.owned}
        {asset.owned > 0 && ` (${formatMoney(asset.owned * asset.priceCents)})`}
        {" · "}
        {affordable} affordable
      </p>

      <form action={formAction} className="mt-4">
        <input type="hidden" name="assetId" value={asset.id} />

        <label
          htmlFor={`qty-${asset.id}`}
          className="block text-xs font-medium text-muted"
        >
          Shares
        </label>
        <div className="mt-1.5 flex items-center gap-2">
          <input
            id={`qty-${asset.id}`}
            name="quantity"
            type="number"
            min={1}
            step={1}
            inputMode="numeric"
            value={Number.isFinite(quantity) ? quantity : ""}
            onChange={(event) => setQuantity(event.target.valueAsNumber)}
            className="tnum w-24 rounded-[var(--radius-control)] border border-line bg-raised px-3 py-2 font-mono text-base text-ink focus:border-accent focus:outline-none"
          />
          <span className="tnum font-mono text-sm text-muted">
            ~{formatMoney(estimate)}
          </span>
        </div>

        <div className="mt-3 flex gap-2">
          <SubmitButton side="buy" />
          <SubmitButton side="sell" />
        </div>

        {state.error && (
          <p
            role="alert"
            className="mt-3 rounded-[var(--radius-control)] border border-down/40 bg-down/10 px-3 py-2 text-xs leading-relaxed text-down"
          >
            {state.error}
          </p>
        )}
        {state.message && (
          <p
            role="status"
            className="mt-3 rounded-[var(--radius-control)] border border-line bg-accent-dim px-3 py-2 text-xs leading-relaxed text-ink"
          >
            {state.message}
          </p>
        )}
      </form>
    </li>
  );
}
