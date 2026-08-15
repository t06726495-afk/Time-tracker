import { redirect } from "next/navigation";

import { signUp } from "@/app/actions";
import { AuthForm } from "@/components/AuthForm";
import { Nav } from "@/components/Nav";
import { getCurrentUser } from "@/lib/session";

export const dynamic = "force-dynamic";

export default async function SignupPage() {
  if (await getCurrentUser()) redirect("/dashboard");

  return (
    <>
      <Nav user={null} />
      <main className="mx-auto flex max-w-md flex-col justify-center px-4 py-14 sm:px-6 sm:py-20">
        <h1 className="text-3xl font-bold tracking-[-0.03em]">Join the game</h1>
        <p className="mt-3 mb-8 text-sm leading-relaxed text-muted">
          You get $10,000 in play money and can place your first order straight away.
          It settles at the next market update.
        </p>
        <AuthForm mode="signup" action={signUp} />
      </main>
    </>
  );
}
