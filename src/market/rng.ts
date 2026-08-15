/**
 * Small deterministic RNG. Every price move in the game is a pure function of
 * (seed, day, asset), so a cycle can be replayed or audited exactly.
 */
export interface Rng {
  next(): number;
  normal(): number;
  range(min: number, max: number): number;
  pick<T>(items: readonly T[]): T;
}

/** mulberry32 - short period but ample for a daily game, and fast. */
export function createRng(seed: number): Rng {
  let a = seed >>> 0;

  const next = (): number => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };

  // Box-Muller. The second variate is cached so pairs are not thrown away.
  let spare: number | null = null;
  const normal = (): number => {
    if (spare !== null) {
      const value = spare;
      spare = null;
      return value;
    }
    let u = 0;
    let v = 0;
    // Guard against log(0).
    while (u === 0) u = next();
    while (v === 0) v = next();
    const mag = Math.sqrt(-2 * Math.log(u));
    spare = mag * Math.sin(2 * Math.PI * v);
    return mag * Math.cos(2 * Math.PI * v);
  };

  return {
    next,
    normal,
    range: (min, max) => min + next() * (max - min),
    pick: (items) => items[Math.floor(next() * items.length) % items.length],
  };
}

/**
 * Derives a stable per-day, per-stream seed from the game seed. Using a hash
 * rather than `seed + day` stops adjacent days from producing correlated
 * streams, which is what makes naive seeded sims look mechanical.
 */
export function deriveSeed(baseSeed: number, day: number, stream: string): number {
  let h = (baseSeed ^ 0x9e3779b9) >>> 0;
  const material = `${day}:${stream}`;
  for (let i = 0; i < material.length; i += 1) {
    h ^= material.charCodeAt(i);
    h = Math.imul(h, 0x01000193) >>> 0;
  }
  return h >>> 0;
}
