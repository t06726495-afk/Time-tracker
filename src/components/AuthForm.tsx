"use client";

import Link from "next/link";
import { useActionState } from "react";
import { useFormStatus } from "react-dom";

import type { FormState } from "@/app/actions";

function SubmitButton({ label, pendingLabel }: { label: string; pendingLabel: string }) {
  const { pending } = useFormStatus();
  return (
    <button
      type="submit"
      disabled={pending}
      className="w-full rounded-[var(--radius-control)] bg-accent px-4 py-3 text-sm font-medium text-accent-ink transition-transform active:translate-y-px disabled:opacity-60"
    >
      {pending ? pendingLabel : label}
    </button>
  );
}

export function AuthForm({
  mode,
  action,
}: {
  mode: "signup" | "login";
  action: (prev: FormState, formData: FormData) => Promise<FormState>;
}) {
  const [state, formAction] = useActionState<FormState, FormData>(action, {});
  const isSignup = mode === "signup";

  return (
    <form action={formAction} className="space-y-5">
      <div className="space-y-2">
        <label htmlFor="username" className="block text-sm font-medium">
          Username
        </label>
        <input
          id="username"
          name="username"
          required
          autoComplete="username"
          autoCapitalize="none"
          spellCheck={false}
          className="w-full rounded-[var(--radius-control)] border border-line bg-panel px-3.5 py-2.5 text-base text-ink placeholder:text-faint focus:border-accent focus:outline-none"
        />
        {isSignup && (
          <p className="text-xs text-muted">
            This is the name shown on the leaderboard. 3 to 20 characters.
          </p>
        )}
      </div>

      {isSignup && (
        <div className="space-y-2">
          <label htmlFor="instagram" className="block text-sm font-medium">
            Instagram handle{" "}
            <span className="font-normal text-faint">(optional)</span>
          </label>
          <input
            id="instagram"
            name="instagram"
            autoComplete="off"
            autoCapitalize="none"
            spellCheck={false}
            className="w-full rounded-[var(--radius-control)] border border-line bg-panel px-3.5 py-2.5 text-base text-ink placeholder:text-faint focus:border-accent focus:outline-none"
          />
          <p className="text-xs text-muted">So you can be tagged if you make the post.</p>
        </div>
      )}

      <div className="space-y-2">
        <label htmlFor="password" className="block text-sm font-medium">
          Password
        </label>
        <input
          id="password"
          name="password"
          type="password"
          required
          autoComplete={isSignup ? "new-password" : "current-password"}
          className="w-full rounded-[var(--radius-control)] border border-line bg-panel px-3.5 py-2.5 text-base text-ink placeholder:text-faint focus:border-accent focus:outline-none"
        />
        {isSignup && <p className="text-xs text-muted">At least 8 characters.</p>}
      </div>

      {state.error && (
        <p
          role="alert"
          className="rounded-[var(--radius-control)] border border-down/40 bg-down/10 px-3.5 py-2.5 text-sm text-down"
        >
          {state.error}
        </p>
      )}

      <SubmitButton
        label={isSignup ? "Start with $10,000" : "Log in"}
        pendingLabel={isSignup ? "Setting you up" : "Checking"}
      />

      <p className="text-center text-sm text-muted">
        {isSignup ? (
          <>
            Already playing?{" "}
            <Link href="/login" className="text-ink underline underline-offset-4">
              Log in
            </Link>
          </>
        ) : (
          <>
            New here?{" "}
            <Link href="/signup" className="text-ink underline underline-offset-4">
              Create an account
            </Link>
          </>
        )}
      </p>
    </form>
  );
}
