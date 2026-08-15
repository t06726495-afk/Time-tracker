import type { AssetFlavor } from "@/db/schema";

export interface AssetSeed {
  id: string;
  ticker: string;
  name: string;
  flavor: AssetFlavor;
  blurb: string;
  startPrice: number; // dollars
  drift: number;
  volatility: number;
  beta: number;
  jumpChance: number;
  jumpScale: number;
  meanReversion: number;
  maxDailyMove: number;
  floor: number; // dollars
  ceil: number; // dollars
}

/**
 * Nine fictional assets across four behavioural families. The spread matters
 * more than any single asset: a leaderboard is only interesting if a cautious
 * player and a degenerate can both plausibly win on a given week.
 *
 * `drift` is a daily log-return, so 0.0005 compounds to roughly +13% a year.
 * `volatility` is the daily standard deviation of that return.
 */
export const ASSET_SEEDS: AssetSeed[] = [
  {
    id: "halb",
    ticker: "HALB",
    name: "Halberd Utilities",
    flavor: "steady",
    blurb: "Regional power and water. Moves like a glacier, pays like one too.",
    startPrice: 84.5,
    drift: 0.0004,
    volatility: 0.009,
    beta: 0.45,
    jumpChance: 0.01,
    jumpScale: 0.03,
    meanReversion: 0.05,
    maxDailyMove: 0.06,
    floor: 22,
    ceil: 420,
  },
  {
    id: "brnd",
    ticker: "BRND",
    name: "Brindle Foods",
    flavor: "steady",
    blurb: "Tinned soup and shelf-stable custard. Recession's best friend.",
    startPrice: 41.2,
    drift: 0.00028,
    volatility: 0.008,
    beta: 0.3,
    jumpChance: 0.008,
    jumpScale: 0.025,
    meanReversion: 0.06,
    maxDailyMove: 0.05,
    floor: 12,
    ceil: 200,
  },
  {
    id: "kstl",
    ticker: "KSTL",
    name: "Kestrel Freight",
    flavor: "steady",
    blurb: "Container haulage. Tracks the wider market more than it admits.",
    startPrice: 63.75,
    drift: 0.00045,
    volatility: 0.013,
    beta: 0.95,
    jumpChance: 0.015,
    jumpScale: 0.04,
    meanReversion: 0.04,
    maxDailyMove: 0.08,
    floor: 15,
    ceil: 340,
  },
  {
    id: "tsra",
    ticker: "TSRA",
    name: "Tessera Grid",
    flavor: "growth",
    blurb: "Battery storage buildout. Expensive, and everyone knows it.",
    startPrice: 128.0,
    drift: 0.0008,
    volatility: 0.021,
    beta: 1.3,
    jumpChance: 0.03,
    jumpScale: 0.06,
    meanReversion: 0.03,
    maxDailyMove: 0.12,
    floor: 20,
    ceil: 900,
  },
  {
    id: "nvfx",
    ticker: "NVFX",
    name: "Novaflux Robotics",
    flavor: "growth",
    blurb: "Warehouse arms and picking systems. High beta, high expectations.",
    startPrice: 212.4,
    drift: 0.00095,
    volatility: 0.026,
    beta: 1.55,
    jumpChance: 0.035,
    jumpScale: 0.075,
    meanReversion: 0.025,
    maxDailyMove: 0.15,
    floor: 28,
    ceil: 1600,
  },
  {
    id: "lark",
    ticker: "LARK",
    name: "Larkspur Biotech",
    flavor: "volatile",
    blurb: "One drug in trials. Every readout is a coin flip with a megaphone.",
    startPrice: 57.9,
    drift: 0.0006,
    volatility: 0.032,
    beta: 0.7,
    jumpChance: 0.075,
    jumpScale: 0.14,
    meanReversion: 0.035,
    maxDailyMove: 0.25,
    floor: 6,
    ceil: 700,
  },
  {
    id: "cndr",
    ticker: "CNDR",
    name: "Cindershale Energy",
    flavor: "volatile",
    blurb: "Crude and gas. Rises when everything else is on fire.",
    startPrice: 96.3,
    drift: 0.0003,
    volatility: 0.028,
    beta: -0.55,
    jumpChance: 0.04,
    jumpScale: 0.09,
    meanReversion: 0.055,
    maxDailyMove: 0.18,
    floor: 14,
    ceil: 620,
  },
  {
    id: "bogw",
    ticker: "BOGW",
    name: "Bogwater Labs",
    flavor: "meme",
    blurb: "A skincare company that pivoted to AI. Twice. The forum favourite.",
    startPrice: 19.85,
    drift: 0.0002,
    volatility: 0.055,
    beta: 1.8,
    jumpChance: 0.1,
    jumpScale: 0.2,
    meanReversion: 0.09,
    maxDailyMove: 0.35,
    floor: 1.5,
    ceil: 400,
  },
  {
    id: "grvl",
    ticker: "GRVL",
    name: "Gravel Coin",
    flavor: "meme",
    blurb: "Backed by nothing, up 400% twice a year. Please size accordingly.",
    startPrice: 3.42,
    drift: 0.0004,
    volatility: 0.075,
    beta: 2.1,
    jumpChance: 0.13,
    jumpScale: 0.28,
    meanReversion: 0.11,
    maxDailyMove: 0.45,
    floor: 0.15,
    ceil: 160,
  },
];

export const FLAVOR_LABEL: Record<AssetFlavor, string> = {
  steady: "Steady",
  growth: "Growth",
  volatile: "Volatile",
  meme: "Wildcard",
};
