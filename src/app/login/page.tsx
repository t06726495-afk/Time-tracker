import { redirect } from "next/navigation";

import { logIn } from "@/app/actions";
import { AuthForm } from "@/components/AuthForm";
import { Nav } from "@/components/Nav";
import { getCurrentUser } from "@/lib/session";

export const dynamic = "force-dynamic";

export default async function LoginPage() {
  if (await getCurrentUser()) redirect("/dashboard");

  return (
    <>
      <Nav user={null} />
      <main className="mx-auto flex max-w-md flex-col justify-center px-4 py-14 sm:px-6 sm:py-20">
        <h1 className="text-3xl font-bold tracking-[-0.03em]">Welcome back</h1>
        <p className="mt-3 mb-8 text-sm leading-relaxed text-muted">
          Pick up where you left off.
        </p>
        <AuthForm mode="login" action={logIn} />
      </main>
    </>
  );
}
