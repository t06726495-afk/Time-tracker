import { CARET_DOWN, CARET_UP, DARK, POST_SIZE, RADIUS } from "@/design/tokens";
import { formatMoney, formatPct } from "@/lib/money";
import type { DaySnapshot } from "@/market/cycle";

import { fontFaceCss } from "./fonts";

const escapeHtml = (value: string): string =>
  value.replace(
    /[&<>"']/g,
    (char) =>
      ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[char]!,
  );

/** Rank movement, as a glyph plus a number so it reads without colour. */
function rankMove(rank: number, prevRank: number | null): { text: string; tone: string } {
  if (prevRank === null) return { text: "new", tone: "flat" };
  if (prevRank === rank) return { text: "hold", tone: "flat" };
  const delta = prevRank - rank;
  return delta > 0
    ? { text: `${CARET_UP} ${delta}`, tone: "up" }
    : { text: `${CARET_DOWN} ${Math.abs(delta)}`, tone: "down" };
}

export interface LeaderboardTemplateOptions {
  /** How many players to show. Ten fits the frame; more is cramped. */
  top?: number;
  title?: string;
}

export function renderLeaderboardHtml(
  snapshot: DaySnapshot,
  options: LeaderboardTemplateOptions = {},
): string {
  const top = options.top ?? 10;
  const rows = snapshot.leaderboard.slice(0, top);

  // The bar encodes all-time return: a diverging scale about a zero line, so a
  // player who is down reads as down rather than as a short bar.
  const values = rows.map((r) => r.allTimeChangePct);
  const rawMin = Math.min(0, ...values);
  const rawMax = Math.max(0, ...values);
  const pad = Math.max((rawMax - rawMin) * 0.08, 0.5);
  const min = rawMin - (rawMin < 0 ? pad : 0);
  const max = rawMax + pad;
  const span = max - min || 1;
  const zeroPct = ((0 - min) / span) * 100;

  const bestMover = [...snapshot.assets].sort((a, b) => b.changePct - a.changePct)[0];
  const worstMover = [...snapshot.assets].sort((a, b) => a.changePct - b.changePct)[0];

  const rowsHtml = rows
    .map((row) => {
      const move = rankMove(row.rank, row.prevRank);
      const valuePct = ((row.allTimeChangePct - min) / span) * 100;
      const left = Math.min(zeroPct, valuePct);
      const width = Math.max(Math.abs(valuePct - zeroPct), 0.6);
      const positive = row.allTimeChangePct >= 0;
      const dayTone = row.dayChangePct > 0 ? "up" : row.dayChangePct < 0 ? "down" : "flat";
      const dayCaret =
        row.dayChangePct > 0 ? CARET_UP : row.dayChangePct < 0 ? CARET_DOWN : "";

      return `
      <li class="row${row.rank === 1 ? " row-lead" : ""}">
        <div class="rank">${String(row.rank).padStart(2, "0")}</div>
        <div class="who">
          <div class="who-top">
            <span class="name">${escapeHtml(row.username)}</span>
            <span class="move ${move.tone}">${move.text}</span>
          </div>
          <div class="track">
            <span class="zero" style="left:${zeroPct}%"></span>
            <span class="fill ${positive ? "up" : "down"}" style="left:${left}%;width:${width}%"></span>
          </div>
        </div>
        <div class="figures">
          <div class="value">${formatMoney(row.totalCents)}</div>
          <div class="delta ${dayTone}">${dayCaret} ${formatPct(row.dayChangePct)}</div>
        </div>
      </li>`;
    })
    .join("");

  const eventHtml = snapshot.event
    ? `<div class="event">
         <span class="event-kind">${escapeHtml(snapshot.event.label)}</span>
         <span class="event-body">${escapeHtml(
           snapshot.event.note ??
             (snapshot.event.ticker
               ? `${snapshot.event.ticker} broke away from the market`
               : "The whole board moved together"),
         )}</span>
       </div>`
    : "";

  const marketTone =
    snapshot.marketReturnPct > 0 ? "up" : snapshot.marketReturnPct < 0 ? "down" : "flat";
  const marketCaret =
    snapshot.marketReturnPct > 0 ? CARET_UP : snapshot.marketReturnPct < 0 ? CARET_DOWN : "";

  return `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>Day ${snapshot.day} leaderboard</title>
<style>
${fontFaceCss()}

*{margin:0;padding:0;box-sizing:border-box}
html,body{width:${POST_SIZE.width}px;height:${POST_SIZE.height}px;overflow:hidden}
body{
  background:${DARK.bg};
  color:${DARK.text};
  font-family:"Geist",system-ui,sans-serif;
  -webkit-font-smoothing:antialiased;
}
.frame{
  width:100%;height:100%;
  padding:56px 56px 48px;
  display:flex;flex-direction:column;
  /* A faint citron wash from the top-left keeps the flat black from reading
     as an empty canvas, without becoming a decorative gradient. */
  background:radial-gradient(120% 70% at 0% 0%, rgba(214,249,79,0.07), transparent 60%);
}

.brandline{display:flex;align-items:center;justify-content:space-between;margin-bottom:26px}
.brand{
  font-family:"Geist Mono",monospace;font-size:20px;font-weight:600;
  letter-spacing:0.22em;text-transform:uppercase;color:${DARK.accent};
}
.date{
  font-family:"Geist Mono",monospace;font-size:20px;color:${DARK.textMuted};
  letter-spacing:0.06em;
}

.headline{display:flex;align-items:baseline;gap:22px;margin-bottom:14px}
h1{font-size:92px;font-weight:700;letter-spacing:-0.045em;line-height:0.92}
.market{
  font-family:"Geist Mono",monospace;font-size:30px;font-weight:500;
  letter-spacing:-0.01em;
}

.subline{
  font-size:24px;color:${DARK.textMuted};margin-bottom:22px;letter-spacing:-0.01em;
}

.event{
  display:flex;align-items:center;gap:18px;
  padding:20px 24px;margin-bottom:26px;
  background:${DARK.accentDim};
  border-left:4px solid ${DARK.accent};
  border-radius:${RADIUS.bar}px;
}
.event-kind{
  font-family:"Geist Mono",monospace;font-size:19px;font-weight:600;
  text-transform:uppercase;letter-spacing:0.12em;color:${DARK.accent};white-space:nowrap;
}
.event-body{font-size:23px;color:${DARK.text};letter-spacing:-0.01em}

.board{flex:1;display:flex;flex-direction:column;list-style:none;min-height:0}
.row{
  flex:1;display:flex;align-items:center;gap:24px;
  border-top:1px solid ${DARK.line};
  padding:0 8px;min-height:0;
}
.row:last-child{border-bottom:1px solid ${DARK.line}}
.row-lead .name{color:${DARK.accent}}

.rank{
  font-family:"Geist Mono",monospace;font-size:30px;font-weight:500;
  color:${DARK.textFaint};width:52px;flex:none;font-variant-numeric:tabular-nums;
}
.who{flex:1;min-width:0;display:flex;flex-direction:column;gap:10px}
.who-top{display:flex;align-items:baseline;gap:14px}
.name{
  font-size:34px;font-weight:600;letter-spacing:-0.02em;
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:340px;
}
.move{
  font-family:"Geist Mono",monospace;font-size:18px;font-weight:500;
  letter-spacing:0.04em;
}

.track{position:relative;height:10px;background:${DARK.grid};border-radius:${RADIUS.bar}px}
.zero{position:absolute;top:-3px;bottom:-3px;width:1px;background:${DARK.lineStrong}}
.fill{position:absolute;top:0;bottom:0;border-radius:${RADIUS.bar}px}
.fill.up{background:${DARK.up}}
.fill.down{background:${DARK.down}}

.figures{width:270px;flex:none;text-align:right;display:flex;flex-direction:column;gap:8px}
.value{
  font-family:"Geist Mono",monospace;font-size:31px;font-weight:500;
  font-variant-numeric:tabular-nums;letter-spacing:-0.02em;
}
.delta{
  font-family:"Geist Mono",monospace;font-size:22px;font-weight:500;
  font-variant-numeric:tabular-nums;letter-spacing:0.01em;
}

.up{color:${DARK.up}}
.down{color:${DARK.down}}
.flat{color:${DARK.textFaint}}

.footer{
  display:flex;align-items:center;justify-content:space-between;
  padding-top:24px;margin-top:4px;
  font-family:"Geist Mono",monospace;font-size:21px;color:${DARK.textMuted};
  letter-spacing:0.02em;
}
.footer strong{color:${DARK.text};font-weight:500}
</style>
</head>
<body>
  <div class="frame">
    <div class="brandline">
      <span class="brand">Paper Street</span>
      <span class="date">${escapeHtml(snapshot.isoDate)}</span>
    </div>

    <div class="headline">
      <h1>Day ${snapshot.day}</h1>
      <span class="market ${marketTone}">${marketCaret} ${formatPct(snapshot.marketReturnPct)}</span>
    </div>
    <p class="subline">${rows.length} traders ranked by portfolio value. Bars show all-time return.</p>

    ${eventHtml}

    <ol class="board">${rowsHtml}</ol>

    <div class="footer">
      <span>Best today <strong>${escapeHtml(bestMover?.ticker ?? "")} ${formatPct(bestMover?.changePct ?? 0, 1)}</strong></span>
      <span>Worst today <strong>${escapeHtml(worstMover?.ticker ?? "")} ${formatPct(worstMover?.changePct ?? 0, 1)}</strong></span>
    </div>
  </div>
</body>
</html>`;
}
