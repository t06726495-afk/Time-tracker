import { CARET_DOWN, CARET_UP, DARK, RADIUS, REEL_SIZE } from "@/design/tokens";
import type { DaySnapshot } from "@/market/cycle";

import { fontFaceCss } from "./fonts";

const escapeHtml = (value: string): string =>
  value.replace(
    /[&<>"']/g,
    (char) =>
      ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[char]!,
  );

interface RacePlayer {
  username: string;
  /** One return value per day in the window, carried forward across gaps. */
  values: number[];
}

/**
 * Bars encode all-time return, not portfolio value. Every player starts at the
 * same capital, so a value axis would show ten near-identical bars; return
 * starts at zero for everyone and separates as the game runs, which is both
 * the honest zero-baselined encoding and the more watchable one.
 */
function buildSeries(snapshot: DaySnapshot): { days: number[]; players: RacePlayer[] } {
  const allDays = new Set<number>();
  for (const entry of snapshot.series) {
    for (const point of entry.points) allDays.add(point.day);
  }
  const days = [...allDays].sort((a, b) => a - b);

  const startingByUser = new Map<string, number>();
  for (const row of snapshot.leaderboard) {
    // Reconstruct starting capital from the day's value and all-time return.
    const factor = 1 + row.allTimeChangePct / 100;
    startingByUser.set(row.username, factor !== 0 ? row.totalCents / factor : row.totalCents);
  }

  const players: RacePlayer[] = snapshot.series.map((entry) => {
    const byDay = new Map(entry.points.map((p) => [p.day, p.totalCents]));
    const start = startingByUser.get(entry.username) ?? entry.points[0]?.totalCents ?? 1;
    let carried: number | null = null;
    const values = days.map((day) => {
      const value = byDay.get(day);
      if (value !== undefined) carried = value;
      const resolved = carried ?? entry.points[0]?.totalCents ?? start;
      return start > 0 ? ((resolved - start) / start) * 100 : 0;
    });
    return { username: entry.username, values };
  });

  return { days, players };
}

export interface RaceTemplateOptions {
  top?: number;
}

export function renderRaceHtml(
  snapshot: DaySnapshot,
  options: RaceTemplateOptions = {},
): string {
  const top = options.top ?? 10;
  const { days, players } = buildSeries(snapshot);
  const shown = players.slice(0, top);

  const flat = shown.flatMap((p) => p.values);
  const rawMin = Math.min(0, ...flat);
  const rawMax = Math.max(0, ...flat);
  const pad = Math.max((rawMax - rawMin) * 0.1, 1);

  const payload = {
    days,
    players: shown,
    min: rawMin - (rawMin < 0 ? pad : 0),
    max: rawMax + pad,
    firstDay: days[0] ?? 0,
    lastDay: days[days.length - 1] ?? 0,
  };

  const rowsHtml = shown
    .map(
      (player, index) => `
    <div class="row" data-index="${index}">
      <div class="rank"></div>
      <div class="who">${escapeHtml(player.username)}</div>
      <div class="plot"><span class="fill"></span></div>
      <div class="tip"></div>
    </div>`,
    )
    .join("");

  return `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Day ${snapshot.day} race</title>
<style>
${fontFaceCss()}

*{margin:0;padding:0;box-sizing:border-box}
html,body{width:${REEL_SIZE.width}px;height:${REEL_SIZE.height}px;overflow:hidden}
body{
  background:${DARK.bg};
  color:${DARK.text};
  font-family:"Geist",system-ui,sans-serif;
  -webkit-font-smoothing:antialiased;
}
.frame{
  width:100%;height:100%;padding:64px 56px 56px;
  display:flex;flex-direction:column;
  background:radial-gradient(110% 55% at 100% 0%, rgba(214,249,79,0.08), transparent 62%);
}

.brandline{display:flex;align-items:center;justify-content:space-between;margin-bottom:40px}
.brand{
  font-family:"Geist Mono",monospace;font-size:24px;font-weight:600;
  letter-spacing:0.24em;text-transform:uppercase;color:${DARK.accent};
}
.window{font-family:"Geist Mono",monospace;font-size:24px;color:${DARK.textMuted};letter-spacing:0.06em}

h1{font-size:104px;font-weight:700;letter-spacing:-0.045em;line-height:0.92;margin-bottom:12px}
.sub{font-size:30px;color:${DARK.textMuted};letter-spacing:-0.01em;margin-bottom:44px}

.board{flex:1;position:relative;min-height:0}
.row{
  position:absolute;left:0;right:0;height:126px;
  display:flex;align-items:center;gap:22px;
  will-change:transform;
}
.rank{
  font-family:"Geist Mono",monospace;font-size:34px;font-weight:500;
  color:${DARK.textFaint};width:56px;flex:none;font-variant-numeric:tabular-nums;
}
.plot{position:relative;flex:1;height:74px;min-width:0}
.fill{
  position:absolute;top:0;bottom:0;border-radius:${RADIUS.bar}px;
  /* 2px of surface either side keeps adjacent bars from fusing. */
  box-shadow:0 0 0 2px ${DARK.bg};
}
/* The value sits in its own fixed column rather than floating off the bar end,
   so a long bar can never run its label into the name beside it. */
.tip{
  width:168px;flex:none;text-align:right;
  font-family:"Geist Mono",monospace;font-size:28px;font-weight:600;
  font-variant-numeric:tabular-nums;white-space:nowrap;
}
.who{
  width:296px;flex:none;font-size:34px;font-weight:600;letter-spacing:-0.02em;
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis;
}

.axis{
  position:absolute;top:0;bottom:0;width:1px;background:${DARK.lineStrong};
}
.axis-label{
  position:absolute;bottom:-38px;transform:translateX(-50%);
  font-family:"Geist Mono",monospace;font-size:20px;color:${DARK.textFaint};
}

.footer{
  margin-top:52px;display:flex;flex-direction:column;gap:18px;
}
.progress{height:6px;background:${DARK.grid};border-radius:${RADIUS.bar}px;position:relative}
.progress span{
  position:absolute;left:0;top:0;bottom:0;background:${DARK.accent};
  border-radius:${RADIUS.bar}px;
}
.legend{
  display:flex;justify-content:space-between;
  font-family:"Geist Mono",monospace;font-size:21px;color:${DARK.textMuted};letter-spacing:0.02em;
}
</style>
</head>
<body>
  <div class="frame">
    <div class="brandline">
      <span class="brand">Paper Street</span>
      <span class="window">Day ${payload.firstDay} to ${payload.lastDay}</span>
    </div>

    <h1 id="dayLabel">Day ${payload.firstDay}</h1>
    <p class="sub">Top ${shown.length} portfolios, by return since they started.</p>

    <div class="board" id="board">
      <span class="axis" id="axis"><span class="axis-label">0%</span></span>
      ${rowsHtml}
    </div>

    <div class="footer">
      <div class="progress"><span id="progressFill"></span></div>
      <div class="legend">
        <span>Bars show all-time return</span>
        <span id="leaderLabel"></span>
      </div>
    </div>
  </div>

<script>
const DATA = ${JSON.stringify(payload)};
const CARET_UP = ${JSON.stringify(CARET_UP)};
const CARET_DOWN = ${JSON.stringify(CARET_DOWN)};
const UP = ${JSON.stringify(DARK.up)};
const DOWN = ${JSON.stringify(DARK.down)};

const board = document.getElementById("board");
const rows = [...document.querySelectorAll(".row")];
const axis = document.getElementById("axis");
const dayLabel = document.getElementById("dayLabel");
const progressFill = document.getElementById("progressFill");
const leaderLabel = document.getElementById("leaderLabel");

const ROW_HEIGHT = 126;
const span = DATA.max - DATA.min || 1;
const zeroRatio = (0 - DATA.min) / span;

// Smoothstep inside each day-to-day transition, so bars settle rather than
// sliding at constant speed. Rank swaps read much more clearly this way.
const ease = (t) => t * t * (3 - 2 * t);

function formatPct(value) {
  const sign = value > 0 ? "+" : value < 0 ? "-" : "";
  return sign + Math.abs(value).toFixed(1) + "%";
}

/** t runs 0 to 1 across the whole window. */
window.seekTo = function seekTo(t) {
  const clamped = Math.max(0, Math.min(1, t));
  const position = clamped * (DATA.days.length - 1);
  const lower = Math.floor(position);
  const upper = Math.min(DATA.days.length - 1, lower + 1);
  const blend = ease(position - lower);

  // Column widths must match the CSS: rank 56, name 296, tip 168, gaps 22.
  const GAP = 22;
  const plotLeft = 56 + GAP + 296 + GAP;
  const plotWidth = board.clientWidth - plotLeft - GAP - 168;
  axis.style.left = (plotLeft + zeroRatio * plotWidth) + "px";

  const current = DATA.players.map((player, index) => ({
    index,
    username: player.username,
    value: player.values[lower] + (player.values[upper] - player.values[lower]) * blend,
  }));

  const order = [...current].sort((a, b) => b.value - a.value);
  const rankByIndex = new Map(order.map((entry, rank) => [entry.index, rank]));

  for (const entry of current) {
    const row = rows[entry.index];
    const rank = rankByIndex.get(entry.index);
    row.style.transform = "translateY(" + rank * ROW_HEIGHT + "px)";

    row.querySelector(".rank").textContent = String(rank + 1).padStart(2, "0");

    const valueRatio = (entry.value - DATA.min) / span;
    const left = Math.min(zeroRatio, valueRatio) * plotWidth;
    const width = Math.max(Math.abs(valueRatio - zeroRatio) * plotWidth, 3);
    const positive = entry.value >= 0;

    const fill = row.querySelector(".fill");
    fill.style.left = left + "px";
    fill.style.width = width + "px";
    fill.style.background = positive ? UP : DOWN;

    const tip = row.querySelector(".tip");
    tip.textContent = (positive ? CARET_UP : CARET_DOWN) + " " + formatPct(entry.value);
    tip.style.color = positive ? UP : DOWN;
  }

  const day = Math.round(DATA.days[lower] + (DATA.days[upper] - DATA.days[lower]) * blend);
  dayLabel.textContent = "Day " + day;
  progressFill.style.width = (clamped * 100) + "%";
  leaderLabel.textContent = order[0].username + " " + formatPct(order[0].value);
};

window.seekTo(0);
document.body.dataset.ready = "true";
</script>
</body>
</html>`;
}
