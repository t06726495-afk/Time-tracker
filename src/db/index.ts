import { createClient } from "@libsql/client";
import { drizzle } from "drizzle-orm/libsql";
import { mkdirSync } from "node:fs";
import { dirname, resolve } from "node:path";

import { schema } from "./schema";

const url = process.env.DATABASE_URL ?? "file:./data/market.db";
const authToken = process.env.DATABASE_AUTH_TOKEN;

// A local `file:` database needs its directory to exist before libsql opens it.
if (url.startsWith("file:")) {
  mkdirSync(dirname(resolve(url.slice("file:".length))), { recursive: true });
}

const client = createClient({ url, authToken });

export const db = drizzle(client, { schema });
export { client };
export * from "./schema";
