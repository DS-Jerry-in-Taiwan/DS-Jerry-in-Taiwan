#!/usr/bin/env python3
"""Fetch GitHub 365-day contribution calendar via GraphQL and render dual-mode Telemetry SVGs.

Zero third-party dependencies (Python 3 standard library only).
Intended to run daily in GitHub Actions (.github/workflows/update-telemetry.yml).
"""

import argparse
import json
import math
import os
import sys
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = ROOT / "assets"

GRAPHQL_QUERY = """
query {
  viewer {
    login
    contributionsCollection {
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            weekday
          }
        }
      }
    }
  }
}
"""

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "surface": "#161b22",
        "border": "#30363d",
        "fg": "#e6edf3",
        "muted": "#8b949e",
        "accent": "#58a6ff",
        "head_bg": "#142033",
        "grid_line": "#21262d",
        "bar_track": "#21262d",
        "line_stroke": "#38bdf8",
        "area_top": "rgba(56,189,248,0.34)",
        "area_bot": "rgba(56,189,248,0.01)",
        "peak_dot": "#34d399",
    },
    "light": {
        "bg": "#ffffff",
        "surface": "#f6f8fa",
        "border": "#d0d7de",
        "fg": "#1f2328",
        "muted": "#57606a",
        "accent": "#0969da",
        "head_bg": "#eef5ff",
        "grid_line": "#eaeef2",
        "bar_track": "#eaeef2",
        "line_stroke": "#0969da",
        "area_top": "rgba(9,105,218,0.22)",
        "area_bot": "rgba(9,105,218,0.01)",
        "peak_dot": "#059669",
    },
}

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', 'Noto Sans TC', 'PingFang TC', 'Microsoft JhengHei', sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace"


def fetch_calendar(token: str) -> dict:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": GRAPHQL_QUERY}).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "DS-Jerry-in-Taiwan-Telemetry",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    if "errors" in payload:
        raise RuntimeError(f"GitHub GraphQL error: {payload['errors']}")
    return payload["data"]["viewer"]["contributionsCollection"]["contributionCalendar"]


def compute_metrics(cal: dict) -> dict:
    weeks = cal["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    total = cal["totalContributions"]

    weekly = [
        {
            "start": w["contributionDays"][0]["date"],
            "total": sum(d["contributionCount"] for d in w["contributionDays"]),
        }
        for w in weeks
    ]

    longest = 0
    cur = 0
    active_days = 0
    weekday_totals = [0] * 7

    for d in days:
        c = d["contributionCount"]
        weekday_totals[d["weekday"]] += c
        if c > 0:
            active_days += 1
            cur += 1
            longest = max(longest, cur)
        else:
            cur = 0

    curr_streak = 0
    rev = list(reversed(days))
    start_idx = 1 if (rev and rev[0]["contributionCount"] == 0) else 0
    for d in rev[start_idx:]:
        if d["contributionCount"] > 0:
            curr_streak += 1
        else:
            break

    peak_week = max(weekly, key=lambda x: x["total"])
    avg_week = round(total / max(len(weekly), 1))
    last_date = days[-1]["date"] if days else ""

    return {
        "total": total,
        "weekly": weekly,
        "longest_streak": longest,
        "current_streak": curr_streak,
        "active_days": active_days,
        "total_days": len(days),
        "peak_week": peak_week,
        "avg_week": avg_week,
        "weekday_totals": weekday_totals,
        "last_date": last_date,
    }


def smooth_path(points: list[tuple[float, float]]) -> str:
    if len(points) < 2:
        return ""
    d = [f"M {points[0][0]:.1f} {points[0][1]:.1f}"]
    for i in range(len(points) - 1):
        x0, y0 = points[i]
        x1, y1 = points[i + 1]
        cx = (x0 + x1) / 2.0
        d.append(f"C {cx:.1f} {y0:.1f}, {cx:.1f} {y1:.1f}, {x1:.1f} {y1:.1f}")
    return " ".join(d)


def render_svg(m: dict, mode: str) -> str:
    t = THEMES[mode]
    weekly = m["weekly"]
    n = len(weekly)
    max_w = max((w["total"] for w in weekly), default=1)
    y_ceil = max(10, int(math.ceil(max_w / 50.0) * 50))

    cx0, cy0, cw, ch = 56.0, 144.0, 554.0, 100.0
    pts = [
        (cx0 + (cw * i / max(n - 1, 1)), cy0 + ch - (ch * (w["total"] / y_ceil)))
        for i, w in enumerate(weekly)
    ]

    line_d = smooth_path(pts)
    area_d = f"{line_d} L {pts[-1][0]:.1f} {cy0 + ch:.1f} L {pts[0][0]:.1f} {cy0 + ch:.1f} Z"

    peak_idx = max(range(n), key=lambda i: weekly[i]["total"])
    px, py = pts[peak_idx]
    peak_anchor = "end" if px > 300 else "start"
    peak_x = px - 10 if peak_anchor == "end" else px + 10

    grid_svg = []
    for frac in (0.0, 0.5, 1.0):
        gy = cy0 + ch - ch * frac
        val = int(y_ceil * frac)
        grid_svg.append(
            f'<line x1="{cx0:.1f}" y1="{gy:.1f}" x2="{cx0+cw:.1f}" y2="{gy:.1f}" stroke="{t["grid_line"]}" stroke-width="1" stroke-dasharray="3,3"/>'
        )
        grid_svg.append(
            f'<text x="{cx0-8:.1f}" y="{gy+3.5:.1f}" text-anchor="end" fill="{t["muted"]}" font-size="9.5" font-family="{FONT_MONO}">{val}</text>'
        )

    month_svg = []
    seen_months = set()
    for i, w in enumerate(weekly):
        dt = datetime.strptime(w["start"], "%Y-%m-%d")
        key = dt.strftime("%Y-%m")
        if key not in seen_months and (i == 0 or i % 7 == 0 or i == n - 1):
            seen_months.add(key)
            mx = cx0 + (cw * i / max(n - 1, 1))
            month_svg.append(
                f'<text x="{mx:.1f}" y="{cy0+ch+16:.1f}" text-anchor="middle" fill="{t["muted"]}" font-size="9.5" font-family="{FONT_MONO}">{dt.strftime("%b")}</text>'
            )

    day_order = [(1, "Mon"), (2, "Tue"), (3, "Wed"), (4, "Thu"), (5, "Fri"), (6, "Sat"), (0, "Sun")]
    max_wd = max(m["weekday_totals"]) or 1
    wd_svg = []
    for idx, (wd_i, lbl) in enumerate(day_order):
        val = m["weekday_totals"][wd_i]
        by = 132 + idx * 18
        bw = max(4.0, 118.0 * (val / max_wd))
        wd_svg.append(f'<text x="648" y="{by+9}" fill="{t["muted"]}" font-size="10" font-family="{FONT_MONO}">{lbl}</text>')
        wd_svg.append(f'<rect x="678" y="{by+1}" width="118" height="8" rx="4" fill="{t["bar_track"]}"/>')
        wd_svg.append(f'<rect x="678" y="{by+1}" width="{bw:.1f}" height="8" rx="4" fill="url(#wdBar)"/>')
        wd_svg.append(f'<text x="838" y="{by+9}" text-anchor="end" fill="{t["fg"]}" font-size="9.5" font-family="{FONT_MONO}">{val:,}</text>')

    active_pct = round(100 * m["active_days"] / max(m["total_days"], 1))

    return f"""<svg width="860" height="284" viewBox="0 0 860 284" fill="none" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="areaGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="{t['area_top']}"/>
      <stop offset="100%" stop-color="{t['area_bot']}"/>
    </linearGradient>
    <linearGradient id="lineGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#818cf8"/>
      <stop offset="55%" stop-color="{t['line_stroke']}"/>
      <stop offset="100%" stop-color="#34d399"/>
    </linearGradient>
    <linearGradient id="wdBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#34d399"/>
    </linearGradient>
  </defs>

  <rect x="1" y="1" width="858" height="282" rx="12" fill="{t['surface']}" stroke="{t['border']}" stroke-width="1.4"/>
  <rect x="1" y="1" width="4" height="282" rx="2" fill="#34d399"/>

  <path d="M5 1.5 H847 A11 11 0 0 1 858.5 12.5 V40 H5 V1.5 Z" fill="{t['head_bg']}"/>
  <line x1="5" y1="40" x2="859" y2="40" stroke="{t['border']}" stroke-width="1"/>
  <circle cx="24" cy="21" r="4.5" fill="#34d399"/>
  <text x="38" y="25.5" fill="{t['fg']}" font-size="13.5" font-weight="800" font-family="{FONT_SANS}">Engineering Telemetry · 52 週開發脈動與節奏監控</text>
  <text x="840" y="25" text-anchor="end" fill="{t['accent']}" font-size="10.5" font-weight="700" font-family="{FONT_MONO}">AUTO-SYNCED · {m['last_date']}</text>

  <g transform="translate(18, 52)">
    <rect x="0" y="0" width="196" height="50" rx="8" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.1"/>
    <text x="12" y="18" fill="{t['muted']}" font-size="10" font-weight="600" font-family="{FONT_MONO}">LAST 365 DAYS</text>
    <text x="12" y="39" fill="{t['fg']}" font-size="18" font-weight="800" font-family="{FONT_MONO}">{m['total']:,}</text>
    <text x="184" y="38" text-anchor="end" fill="#34d399" font-size="10" font-weight="700" font-family="{FONT_MONO}">{active_pct}% active</text>

    <rect x="209" y="0" width="196" height="50" rx="8" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.1"/>
    <text x="221" y="18" fill="{t['muted']}" font-size="10" font-weight="600" font-family="{FONT_MONO}">WEEKLY AVG / PEAK</text>
    <text x="221" y="39" fill="{t['accent']}" font-size="17" font-weight="800" font-family="{FONT_MONO}">{m['avg_week']} / {m['peak_week']['total']}</text>
    <text x="393" y="38" text-anchor="end" fill="{t['muted']}" font-size="9.5" font-family="{FONT_MONO}">per wk</text>

    <rect x="418" y="0" width="196" height="50" rx="8" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.1"/>
    <text x="430" y="18" fill="{t['muted']}" font-size="10" font-weight="600" font-family="{FONT_MONO}">LONGEST STREAK</text>
    <text x="430" y="39" fill="{t['fg']}" font-size="18" font-weight="800" font-family="{FONT_MONO}">{m['longest_streak']}d</text>
    <text x="602" y="38" text-anchor="end" fill="{t['muted']}" font-size="9.5" font-family="{FONT_MONO}">now {m['current_streak']}d</text>

    <rect x="627" y="0" width="197" height="50" rx="8" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.1"/>
    <text x="639" y="18" fill="{t['muted']}" font-size="10" font-weight="600" font-family="{FONT_MONO}">ACTIVE DAYS</text>
    <text x="639" y="39" fill="{t['fg']}" font-size="18" font-weight="800" font-family="{FONT_MONO}">{m['active_days']}/{m['total_days']}</text>
    <text x="812" y="38" text-anchor="end" fill="{t['muted']}" font-size="9.5" font-family="{FONT_MONO}">days</text>
  </g>

  <rect x="18" y="112" width="608" height="156" rx="8" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.1"/>
  <text x="30" y="127" fill="{t['muted']}" font-size="10" font-weight="700" font-family="{FONT_MONO}">WEEKLY CONTRIBUTION VELOCITY (52W)</text>
  {''.join(grid_svg)}
  <path d="{area_d}" fill="url(#areaGrad)"/>
  <path d="{line_d}" fill="none" stroke="url(#lineGrad)" stroke-width="2.4" stroke-linecap="round"/>
  <circle cx="{px:.1f}" cy="{py:.1f}" r="4.5" fill="{t['peak_dot']}" stroke="{t['bg']}" stroke-width="2"/>
  <text x="{peak_x:.1f}" y="{py+3.5:.1f}" text-anchor="{peak_anchor}" fill="{t['peak_dot']}" font-size="10" font-weight="700" font-family="{FONT_MONO}">Peak {m['peak_week']['total']}/wk</text>
  {''.join(month_svg)}

  <rect x="636" y="112" width="206" height="156" rx="8" fill="{t['bg']}" stroke="{t['border']}" stroke-width="1.1"/>
  <text x="648" y="127" fill="{t['muted']}" font-size="10" font-weight="700" font-family="{FONT_MONO}">CADENCE BY DAY</text>
  {''.join(wd_svg)}
</svg>
"""


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", help="Optional local JSON file (for offline testing)")
    args = parser.parse_args()

    if args.input:
        raw = json.loads(Path(args.input).read_text(encoding="utf-8"))
        cal = raw["data"]["viewer"]["contributionsCollection"]["contributionCalendar"]
    else:
        token = os.environ.get("TELEMETRY_TOKEN", "").strip()
        if not token:
            print("TELEMETRY_TOKEN is not set; skipping update to preserve private-inclusive telemetry SVGs.")
            return 0
        cal = fetch_calendar(token)

    metrics = compute_metrics(cal)
    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    for mode in ("dark", "light"):
        (ASSETS_DIR / f"telemetry-{mode}.svg").write_text(render_svg(metrics, mode), encoding="utf-8")
    print(f"Updated telemetry SVGs: total={metrics['total']:,}, streak={metrics['longest_streak']}d, peak={metrics['peak_week']['total']}/wk")
    return 0


if __name__ == "__main__":
    sys.exit(main())
