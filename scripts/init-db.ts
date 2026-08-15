import { seedMarket } from "@/db/seed";

const result = await seedMarket();
console.log(
  result.created
    ? "Database created and seeded with 9 assets at day 0."
    : "Database already initialised, left untouched.",
);
process.exit(0);
