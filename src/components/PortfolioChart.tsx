"use client";

import { useId, useMemo, useState } from "react";

import { formatMoney } from "@/lib/money";

interface Point {
  day: number;
  totalCents: number;
}

const WIDTH = 720;
const HEIGHT = 240;
const PAD = { top: 16, right: 16, bottom: 28, left: 56 };

/**
 * One series, so no legend box: the panel heading names it. The starting
 * capital is drawn as a reference line, which is the only comparison that
 * matters here (am I up or down on where I began).
 */
export function PortfolioChart({
  points,
  startingCents,
}: {
  points: Point[];
  startingCents: number;
}) {
  const gradientId = useId();
  const [hover, setHover] = useState<number | null>(null);
  // A single snapshot is a dot, not a trend. Say so rather than drawing a flat
  // line across the panel and implying the value has been measured over time.
  const tooEarly = points.length < 2;

  const geometry = useMemo(() => {
    const series = points.length === 1 ? [points[0], points[0]] : points;
    const values = series.map((p) => p.totalCents);
    const rawMin = Math.min(...values, startingCents);
    const rawMax = Math.max(...values, startingCents);
    const pad = Math.max((rawMax - rawMin) * 0.12, rawMax * 0.01, 100);
    const min = rawMin - pad;
    const max = rawMax + pad;

    const plotWidth = WIDTH - PAD.left - PAD.right;
    const plotHeight = HEIGHT - PAD.top - PAD.bottom;

    const x = (index: number) =>
      PAD.left + (series.length === 1 ? 0 : (index / (series.length - 1)) * plotWidth);
    const y = (value: number) =>
      PAD.top + plotHeight - ((value - min) / (max - min || 1)) * plotHeight;

    const line = series.map((p, i) => `${i === 0 ? "M" : "L"}${x(i)},${y(p.totalCents)}`).join(" ");
    const area =
      `${line} L${x(series.length - 1)},${PAD.top + plotHeight} L${x(0)},${PAD.top + plotHeight} Z`;

    return {
      series,
      x,
      y,
      line,
      area,
      min,
      max,
      baseline: y(startingCents),
      ticks: [max, (max + min) / 2, min],
    };
  }, [points, startingCents]);

  const active = hover === null ? geometry.series.length - 1 : hover;
  const activePoint = geometry.series[active];

  if (tooEarly) {
    return (
      <div className="flex h-[240px] flex-col items-center justify-center rounded-[var(--radius-panel)] border border-dashed border-line px-5 text-center">
        <p className="tnum font-mono text-2xl">{formatMoney(startingCents)}</p>
        <p className="mt-2 max-w-[40ch] text-sm text-muted">
          The line starts drawing once the market advances a day and your first
          snapshot is recorded.
        </p>
      </div>
    );
  }

  return (
    <figure className="w-full">
      <svg
        viewBox={`0 0 ${WIDTH} ${HEIGHT}`}
        className="w-full h-auto touch-none"
        role="img"
        aria-label={`Portfolio value from day ${geometry.series[0].day} to day ${
          geometry.series[geometry.series.length - 1].day
        }, currently ${formatMoney(activePoint.totalCents)}`}
        onMouseLeave={() => setHover(null)}
      >
        <defs>
          <linearGradient id={gradientId} x1="0" y1="0" x2="0" y2="1">
            <stop offset="0%" stopColor="var(--accent)" stopOpacity="0.22" />
            <stop offset="100%" stopColor="var(--accent)" stopOpacity="0" />
          </linearGradient>
        </defs>

        {geometry.ticks.map((value, index) => (
          <g key={index}>
            <line
              x1={PAD.left}
              x2={WIDTH - PAD.right}
              y1={geometry.y(value)}
              y2={geometry.y(value)}
              stroke="var(--grid)"
              strokeWidth="1"
            />
            <text
              x={PAD.left - 10}
              y={geometry.y(value)}
              textAnchor="end"
              dominantBaseline="middle"
              className="tnum"
              fill="var(--ink-faint)"
              fontSize="11"
              fontFamily="var(--font-mono)"
            >
              {formatMoney(value, { compact: true })}
            </text>
          </g>
        ))}

        {/* Starting capital: the line that says whether the game is going well. */}
        <line
          x1={PAD.left}
          x2={WIDTH - PAD.right}
          y1={geometry.baseline}
          y2={geometry.baseline}
          stroke="var(--line-strong)"
          strokeWidth="1"
          strokeDasharray="3 4"
        />

        <path d={geometry.area} fill={`url(#${gradientId})`} />
        <path
          d={geometry.line}
          fill="none"
          stroke="var(--accent)"
          strokeWidth="2"
          strokeLinecap="round"
          strokeLinejoin="round"
        />

        <circle
          cx={geometry.x(active)}
          cy={geometry.y(activePoint.totalCents)}
          r="4.5"
          fill="var(--accent)"
          stroke="var(--canvas)"
          strokeWidth="2"
        />

        {hover !== null && (
          <line
            x1={geometry.x(hover)}
            x2={geometry.x(hover)}
            y1={PAD.top}
            y2={HEIGHT - PAD.bottom}
            stroke="var(--line-strong)"
            strokeWidth="1"
          />
        )}

        {/* Hit targets are wider than the marks, so hovering is forgiving. */}
        {geometry.series.map((point, index) => (
          <rect
            key={`${point.day}-${index}`}
            x={geometry.x(index) - (WIDTH - PAD.left - PAD.right) / (2 * geometry.series.length)}
            y={PAD.top}
            width={(WIDTH - PAD.left - PAD.right) / geometry.series.length}
            height={HEIGHT - PAD.top - PAD.bottom}
            fill="transparent"
            onMouseEnter={() => setHover(index)}
          />
        ))}

        <text
          x={PAD.left}
          y={HEIGHT - 8}
          fill="var(--ink-faint)"
          fontSize="11"
          fontFamily="var(--font-mono)"
        >
          Day {geometry.series[0].day}
        </text>
        <text
          x={WIDTH - PAD.right}
          y={HEIGHT - 8}
          textAnchor="end"
          fill="var(--ink-faint)"
          fontSize="11"
          fontFamily="var(--font-mono)"
        >
          Day {geometry.series[geometry.series.length - 1].day}
        </text>
      </svg>

      <figcaption className="mt-2 font-mono text-xs text-faint tnum">
        Day {activePoint.day}: {formatMoney(activePoint.totalCents)}
        <span className="text-faint"> (dashed line is your starting capital)</span>
      </figcaption>
    </figure>
  );
}
