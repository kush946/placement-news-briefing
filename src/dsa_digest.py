#!/usr/bin/env python3
"""
60-Day C++ DSA Deep Mastery — Daily Morning Practice & Spaced-Repetition Engine.

Delivers one structured day of the 60-day C++17 DSA syllabus every morning via Gmail:
  1. Visual 60-Day Roadmap Progress Bar & Cumulative Problem Counter
  2. Daily C++17 Concept, STL Pattern Template & Pitfalls Cheat-Sheet
  3. 5–6 Sequenced LeetCode Problems with Direct Links, Solve Timers & Bank/Tech OA Tags
  4. Ebbinghaus Spaced-Repetition Recall (3-day, 7-day & 14-day intervals)
  5. Upcoming 3-Day Syllabus Preview
  6. Bottom Spoiler-Protected Hints & Optimal Time/Space Complexity Targets
"""

from __future__ import annotations

import argparse
import html
import json
import os
import smtplib
import ssl
from datetime import datetime, timedelta, timezone
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from pathlib import Path

from dsa_curriculum_part1 import DAYS_1_TO_30
from dsa_curriculum_part2 import DAYS_31_TO_60

IST = timezone(timedelta(hours=5, minutes=30), name="IST")
ROOT_DIR = Path(__file__).resolve().parent.parent

ALL_DAYS: list[dict] = DAYS_1_TO_30 + DAYS_31_TO_60
TOTAL_DAYS = 60

DIFF_STYLE = {
    "Easy": ("#dcfce7", "#166534"),
    "Medium": ("#fef3c7", "#92400e"),
    "Hard": ("#fee2e2", "#991b1b"),
}

PRIORITY_COMPANIES = {"JPMC", "Morgan Stanley", "Nomura", "Goldman Sachs", "DE Shaw"}


def validate_curriculum() -> int:
    if len(ALL_DAYS) != TOTAL_DAYS:
        raise ValueError(f"Expected {TOTAL_DAYS} days, found {len(ALL_DAYS)}")

    seen_slugs: dict[str, int] = {}
    total_problems = 0
    for idx, d in enumerate(ALL_DAYS, start=1):
        if d["day"] != idx:
            raise ValueError(f"Day numbering mismatch at index {idx}: got {d['day']}")
        probs = d["problems"]
        if not (5 <= len(probs) <= 6):
            raise ValueError(f"Day {idx} has {len(probs)} problems (expected 5–6)")
        for p in probs:
            slug = p["slug"].strip()
            if not slug or "/" in slug or " " in slug:
                raise ValueError(f"Invalid slug '{slug}' on Day {idx}")
            if slug in seen_slugs:
                raise ValueError(
                    f"Duplicate problem slug '{slug}' on Day {idx} (already used on Day {seen_slugs[slug]})"
                )
            seen_slugs[slug] = idx
            if p["diff"] not in DIFF_STYLE:
                raise ValueError(f"Invalid difficulty '{p['diff']}' on Day {idx}")
            if not p.get("hint") or not p.get("complexity"):
                raise ValueError(f"Missing hint/complexity for '{slug}' on Day {idx}")
            total_problems += 1
    return total_problems


def get_day_plan(day_num: int) -> dict:
    """Return the Day 1..60 plan, or a deterministic Post-60 Mixed Bank OA Maintenance plan."""
    if 1 <= day_num <= TOTAL_DAYS:
        return ALL_DAYS[day_num - 1]

    # Post-Day-60 Maintenance Mode: 5 mixed problems across 5 distinct phases
    session = day_num - TOTAL_DAYS
    phase_offsets = [0, 12, 24, 34, 44]
    chosen = []
    for k, base in enumerate(phase_offsets):
        src_day = ALL_DAYS[(base + session * 3 + k) % TOTAL_DAYS]
        prob = src_day["problems"][(session + k) % len(src_day["problems"])]
        chosen.append(prob)

    return {
        "day": day_num,
        "phase": "Post-60 Maintenance · Daily Mixed Bank & Tech Mock OA",
        "title": f"Mixed Placement OA Maintenance Set #{session}",
        "overview": "You completed the full 60-day syllabus! Keep your C++ OA speed razor-sharp with this daily 5-problem cross-topic sprint drawn across Arrays, Binary Search/Stacks, Trees, Graphs, and DP.",
        "cpp_template": """// Pre-OA 60-Second Mental Checklist:
// 1) Read constraints -> lock target complexity before coding.
// 2) Check int vs long long overflow, empty/n=1 edge cases, and negative modulo.
// 3) Dry-run sample + 1 adversarial edge case before hitting Submit.""",
        "pitfalls": [
            "Treat this as a real 90-minute timed assessment — aim to solve all 5 cleanly without looking at hints.",
        ],
        "problems": chosen,
    }


def get_spaced_repetition(day_num: int) -> list[dict]:
    """Select up to 2 high-yield recall problems from Ebbinghaus intervals (d-3, d-7, d-14)."""
    recalls: list[dict] = []
    intervals = [
        (3, "3-Day Recall"),
        (7, "7-Day Recall"),
        (14, "14-Day Recall"),
    ]
    for gap, label in intervals:
        prev_day_idx = day_num - gap
        if 1 <= prev_day_idx <= TOTAL_DAYS:
            prev_day = ALL_DAYS[prev_day_idx - 1]
            # Pick a high-signal core Medium/Hard problem from that day
            probs = prev_day["problems"]
            pick = probs[(day_num + gap) % len(probs)]
            # Prefer a JPMC / Morgan Stanley / Nomura tagged problem if available
            bank_Matches = [
                p
                for p in probs
                if any(c in {"JPMC", "Morgan Stanley", "Nomura"} for c in p["companies"])
                and p["diff"] in {"Medium", "Hard"}
            ]
            if bank_Matches:
                pick = bank_Matches[(day_num + gap) % len(bank_Matches)]
            recalls.append(
                {
                    "interval_label": label,
                    "from_day": prev_day_idx,
                    "from_topic": prev_day["title"],
                    "problem": pick,
                }
            )
        if len(recalls) == 2:
            break
    return recalls


def cumulative_problems_through(day_num: int) -> tuple[int, int]:
    total = sum(len(d["problems"]) for d in ALL_DAYS)
    done = sum(len(d["problems"]) for d in ALL_DAYS[: min(day_num, TOTAL_DAYS)])
    return done, total


def leetcode_url(slug: str) -> str:
    return f"https://leetcode.com/problems/{slug}/"


def render_dsa_html(day_num: int, now_ist: datetime) -> str:
    plan = get_day_plan(day_num)
    recalls = get_spaced_repetition(day_num)
    cum_done, grand_total = cumulative_problems_through(day_num)
    pct = min(100, round((min(day_num, TOTAL_DAYS) / TOTAL_DAYS) * 100))
    est_mins = sum(p["mins"] for p in plan["problems"])
    date_str = now_ist.strftime("%A, %d %B %Y")

    day_badge = (
        f"DAY {day_num} OF {TOTAL_DAYS}"
        if day_num <= TOTAL_DAYS
        else f"MAINTENANCE DAY {day_num} (60/60 COMPLETE)"
    )

    # Pitfalls list
    pitfalls_li = "".join(
        f'<li style="margin-bottom:5px;font-size:12.5px;line-height:1.45;color:#78350f;">{html.escape(pt)}</li>'
        for pt in plan["pitfalls"]
    )

    # Problems cards
    problem_cards = []
    hint_rows = []
    for idx, p in enumerate(plan["problems"], start=1):
        url = leetcode_url(p["slug"])
        d_bg, d_fg = DIFF_STYLE[p["diff"]]

        comp_pills = []
        for comp in p["companies"]:
            if comp in PRIORITY_COMPANIES:
                comp_pills.append(
                    f'<span style="display:inline-block;background:#dbeafe;color:#1e40af;font-size:10px;font-weight:800;'
                    f'padding:2px 6px;border-radius:4px;margin-right:4px;margin-top:4px;">{html.escape(comp)}</span>'
                )
            else:
                comp_pills.append(
                    f'<span style="display:inline-block;background:#f1f5f9;color:#475569;font-size:10px;font-weight:600;'
                    f'padding:2px 6px;border-radius:4px;margin-right:4px;margin-top:4px;">{html.escape(comp)}</span>'
                )

        border_b = "1px solid #e2e8f0" if idx < len(plan["problems"]) else "none"
        problem_cards.append(
            f"""
            <div style="padding:13px 0;border-bottom:{border_b};">
              <div style="margin-bottom:5px;">
                <span style="display:inline-block;background:#0f172a;color:#ffffff;font-size:10.5px;font-weight:800;padding:2px 7px;border-radius:4px;margin-right:6px;">Q{idx}</span>
                <span style="display:inline-block;background:{d_bg};color:{d_fg};font-size:10.5px;font-weight:800;padding:2px 7px;border-radius:4px;margin-right:6px;">{html.escape(p['diff'].upper())}</span>
                <span style="display:inline-block;background:#f1f5f9;color:#334155;font-size:10.5px;font-weight:700;padding:2px 7px;border-radius:4px;margin-right:6px;">&#9201; {p['mins']} min</span>
                <span style="font-size:11px;font-weight:600;color:#6366f1;">{html.escape(p['pattern'])}</span>
              </div>
              <a href="{html.escape(url)}" target="_blank" rel="noopener noreferrer"
                 style="font-size:15.5px;font-weight:800;color:#0f172a;text-decoration:none;line-height:1.4;">
                {html.escape(p['title'])} &rarr;
              </a>
              <div style="margin-top:4px;">
                {''.join(comp_pills)}
              </div>
            </div>
            """
        )

        hint_rows.append(
            f"""
            <div style="padding:10px 0;border-bottom:{border_b};">
              <div style="font-size:12.5px;font-weight:800;color:#0f172a;">
                Q{idx}. {html.escape(p['title'])}
                <span style="display:inline-block;background:#e0e7ff;color:#3730a3;font-size:10.5px;font-weight:700;padding:1px 6px;border-radius:4px;margin-left:6px;">{html.escape(p['complexity'])}</span>
              </div>
              <div style="font-size:12.5px;line-height:1.5;color:#334155;margin-top:3px;">
                {html.escape(p['hint'])}
              </div>
            </div>
            """
        )

    # Spaced-repetition block
    if recalls:
        recall_items_html = []
        for r in recalls:
            rp = r["problem"]
            r_url = leetcode_url(rp["slug"])
            d_bg, d_fg = DIFF_STYLE[rp["diff"]]
            recall_items_html.append(
                f"""
                <div style="padding:8px 0;">
                  <div style="font-size:11px;font-weight:700;color:#6d28d9;margin-bottom:2px;">
                    {html.escape(r['interval_label'])} &middot; From Day {r['from_day']} ({html.escape(r['from_topic'])})
                  </div>
                  <a href="{html.escape(r_url)}" target="_blank" rel="noopener noreferrer"
                     style="font-size:14px;font-weight:700;color:#1e1b4b;text-decoration:none;">
                    {html.escape(rp['title'])}
                  </a>
                  <span style="display:inline-block;background:{d_bg};color:{d_fg};font-size:10px;font-weight:800;padding:1px 6px;border-radius:4px;margin-left:6px;">{html.escape(rp['diff'].upper())}</span>
                  <div style="font-size:12px;color:#4c1d95;margin-top:2px;">
                    Recall prompt: State the optimal C++ invariant ({html.escape(rp['complexity'])}) in 2 minutes; re-code if hesitant.
                  </div>
                </div>
                """
            )
        recall_section_html = f"""
          <tr>
            <td style="padding:14px 24px 6px 24px;">
              <div style="background:#f5f3ff;border:1px solid #ddd6fe;border-left:4px solid #7c3aed;border-radius:8px;padding:14px 16px;">
                <div style="font-size:12px;font-weight:800;color:#5b21b6;text-transform:uppercase;letter-spacing:0.6px;margin-bottom:4px;">
                  &#128257; Spaced-Repetition Recall (5-Min Memory Lock-In)
                </div>
                {''.join(recall_items_html)}
              </div>
            </td>
          </tr>
        """
    else:
        recall_section_html = """
          <tr>
            <td style="padding:14px 24px 6px 24px;">
              <div style="background:#f5f3ff;border:1px solid #ddd6fe;border-left:4px solid #7c3aed;border-radius:8px;padding:12px 16px;font-size:12.5px;color:#4c1d95;">
                <strong>&#128257; Spaced-Repetition Recall:</strong> Activates automatically on <strong>Day 4</strong> (cycling 3-day, 7-day, and 14-day review problems so earlier topics stay sharp through Day 60).
              </div>
            </td>
          </tr>
        """

    # Upcoming 3-day preview strip
    upcoming_items = []
    for nxt in range(day_num + 1, min(TOTAL_DAYS + 1, day_num + 4)):
        nd = ALL_DAYS[nxt - 1]
        upcoming_items.append(
            f'<li style="margin-bottom:4px;font-size:12px;color:#334155;">'
            f'<strong>Day {nxt}:</strong> {html.escape(nd["title"])} '
            f'<span style="color:#64748b;">({len(nd["problems"])} problems)</span></li>'
        )
    upcoming_html = ""
    if upcoming_items:
        upcoming_html = f"""
          <tr>
            <td style="padding:12px 24px 6px 24px;">
              <div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:12px 16px;">
                <div style="font-size:11.5px;font-weight:800;color:#475569;text-transform:uppercase;letter-spacing:0.6px;margin-bottom:6px;">
                  Up Next on Your 60-Day Roadmap
                </div>
                <ul style="margin:0;padding-left:18px;">
                  {''.join(upcoming_items)}
                </ul>
              </div>
            </td>
          </tr>
        """

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>DSA Mastery · Day {day_num}/{TOTAL_DAYS} — {html.escape(plan['title'])}</title>
</head>
<body style="margin:0;padding:0;background-color:#f1f5f9;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,Helvetica,Arial,sans-serif;">
  <table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#f1f5f9;padding:20px 8px;">
    <tr>
      <td align="center">
        <table width="100%" cellpadding="0" cellspacing="0" border="0" style="max-width:680px;background-color:#ffffff;border-radius:12px;overflow:hidden;border:1px solid #cbd5e1;">

          <!-- Header + Visual 60-Day Progress Bar -->
          <tr>
            <td style="background:linear-gradient(135deg,#0f172a 0%,#312e81 100%);background-color:#1e1b4b;padding:24px 24px 20px 24px;color:#ffffff;">
              <div style="font-size:11px;font-weight:800;letter-spacing:1.1px;text-transform:uppercase;color:#a5b4fc;">
                {html.escape(date_str)} &middot; {html.escape(day_badge)} &middot; C++17 EDITION
              </div>
              <div style="font-size:23px;font-weight:800;margin-top:6px;line-height:1.25;color:#ffffff;">
                {html.escape(plan['title'])}
              </div>
              <div style="font-size:12.5px;color:#c7d2fe;margin-top:4px;font-weight:600;">
                {html.escape(plan['phase'])} &middot; {len(plan['problems'])} Problems (~{est_mins} mins)
              </div>

              <!-- Progress Bar -->
              <div style="margin-top:16px;">
                <table width="100%" cellpadding="0" cellspacing="0" border="0" style="margin-bottom:5px;">
                  <tr>
                    <td style="font-size:11px;font-weight:700;color:#e2e8f0;">
                      Roadmap Progress: {pct}% ({cum_done} / {grand_total} problems unlocked)
                    </td>
                    <td align="right" style="font-size:11px;font-weight:700;color:#6ee7b7;">
                      Day {min(day_num, TOTAL_DAYS)}/{TOTAL_DAYS}
                    </td>
                  </tr>
                </table>
                <table width="100%" cellpadding="0" cellspacing="0" border="0" style="background-color:#1e293b;border-radius:6px;overflow:hidden;height:8px;">
                  <tr>
                    <td width="{max(2, pct)}%" style="background-color:#10b981;height:8px;font-size:1px;line-height:1px;">&nbsp;</td>
                    <td width="{100 - max(2, pct)}%" style="background-color:#1e293b;height:8px;font-size:1px;line-height:1px;">&nbsp;</td>
                  </tr>
                </table>
              </div>
            </td>
          </tr>

          <!-- Section 1: C++17 Concept & STL Pattern Cheat-Sheet -->
          <tr>
            <td style="padding:20px 24px 6px 24px;">
              <div style="border-bottom:2px solid #4338ca;padding-bottom:5px;margin-bottom:10px;">
                <div style="font-size:15.5px;font-weight:800;color:#312e81;">1. Today's C++17 Pattern &amp; STL Cheat-Sheet</div>
              </div>
              <div style="font-size:13.5px;line-height:1.55;color:#1e293b;margin-bottom:12px;">
                {html.escape(plan['overview'])}
              </div>
              <div style="background-color:#0f172a;border-radius:8px;padding:13px 15px;margin-bottom:12px;overflow-x:auto;">
                <pre style="margin:0;font-family:'Consolas','SFMono-Regular',Menlo,Monaco,monospace;font-size:12px;line-height:1.5;color:#e2e8f0;white-space:pre-wrap;word-break:break-word;">{html.escape(plan['cpp_template'])}</pre>
              </div>
              <div style="background-color:#fffbeb;border:1px solid #fde68a;border-left:4px solid #d97706;border-radius:6px;padding:11px 14px;">
                <div style="font-size:11.5px;font-weight:800;color:#92400e;text-transform:uppercase;letter-spacing:0.5px;margin-bottom:5px;">
                  &#9888; C++ Edge-Case &amp; Pitfall Checklist
                </div>
                <ul style="margin:0;padding-left:18px;">
                  {pitfalls_li}
                </ul>
              </div>
            </td>
          </tr>

          <!-- Section 2: Today's Practice Problems -->
          <tr>
            <td style="padding:16px 24px 4px 24px;">
              <div style="border-bottom:2px solid #0f766e;padding-bottom:5px;margin-bottom:4px;">
                <div style="font-size:15.5px;font-weight:800;color:#0f766e;">
                  2. Today's Practice Set ({len(plan['problems'])} Problems &middot; ~{est_mins} Mins)
                </div>
                <div style="font-size:11.5px;color:#64748b;margin-top:2px;">
                  Ordered warm-up &rarr; core interview mediums &rarr; stretch OA differentiator. Solve in C++ without hints first!
                </div>
              </div>
              {''.join(problem_cards)}
            </td>
          </tr>

          <!-- Section 3: Spaced-Repetition Recall -->
          {recall_section_html}

          <!-- Section 4: Upcoming 3-Day Preview -->
          {upcoming_html}

          <!-- Section 5: Spoiler-Protected Hints & Complexity Targets -->
          <tr>
            <td style="padding:18px 24px 16px 24px;">
              <div style="background-color:#fef2f2;border:1px dashed #fca5a5;border-radius:6px;padding:9px 12px;text-align:center;font-size:11.5px;font-weight:800;color:#991b1b;letter-spacing:0.4px;margin-bottom:10px;">
                &#128721; SPOILER GUARD &mdash; SCROLL BELOW ONLY IF STUCK FOR &gt;15 MINS ON A PROBLEM
              </div>
              <div style="border-bottom:2px solid #475569;padding-bottom:5px;margin-bottom:4px;">
                <div style="font-size:14.5px;font-weight:800;color:#334155;">
                  3. Spoiler-Free Hints &amp; Target Complexities
                </div>
              </div>
              {''.join(hint_rows)}
            </td>
          </tr>

          <!-- Footer -->
          <tr>
            <td style="padding:18px 24px;background-color:#f8fafc;border-top:1px solid #e2e8f0;font-size:11px;color:#64748b;line-height:1.6;text-align:center;">
              60-Day C++ DSA Placement Mastery &middot; Tailored for JPMC, Morgan Stanley, Nomura &amp; Bulge-Bracket / Tech OAs.<br>
              Full 60-day syllabus available in <code>DSA_ROADMAP.md</code> in your GitHub repository.
            </td>
          </tr>
        </table>
      </td>
    </tr>
  </table>
</body>
</html>
"""


def render_dsa_text(day_num: int, now_ist: datetime) -> str:
    plan = get_day_plan(day_num)
    recalls = get_spaced_repetition(day_num)
    cum_done, grand_total = cumulative_problems_through(day_num)
    lines = [
        f"DSA MASTERY [DAY {day_num}/{TOTAL_DAYS}] — {plan['title']}",
        f"{plan['phase']} | {now_ist.strftime('%A, %d %B %Y')} | Progress: {cum_done}/{grand_total} problems",
        "=" * 72,
        "",
        "1. TODAY'S C++17 CONCEPT & TEMPLATE:",
        plan["overview"],
        "",
        plan["cpp_template"],
        "",
        "C++ Pitfalls:",
        *[f"  - {pt}" for pt in plan["pitfalls"]],
        "",
        f"2. TODAY'S PRACTICE PROBLEMS ({len(plan['problems'])}):",
    ]
    for idx, p in enumerate(plan["problems"], start=1):
        lines.append(
            f"  Q{idx}. [{p['diff']}] {p['title']} (~{p['mins']}m | {p['pattern']} | {', '.join(p['companies'])})"
        )
        lines.append(f"      {leetcode_url(p['slug'])}")
    lines.append("")

    if recalls:
        lines.append("SPACED-REPETITION RECALL:")
        for r in recalls:
            rp = r["problem"]
            lines.append(
                f"  * {r['interval_label']} (Day {r['from_day']}): {rp['title']} [{rp['diff']}] -> {leetcode_url(rp['slug'])}"
            )
        lines.append("")

    lines.append("--- SPOILER GUARD: HINTS & TARGET COMPLEXITIES ---")
    for idx, p in enumerate(plan["problems"], start=1):
        lines.append(f"  Q{idx} ({p['complexity']}): {p['hint']}")
    return "\n".join(lines)


def export_markdown_roadmap(out_path: Path) -> None:
    total_probs = validate_curriculum()
    lines = [
        "# 60-Day C++17 DSA Deep Mastery Roadmap",
        "",
        f"**{TOTAL_DAYS} Days · 10 Progressive Phases · {total_probs} Unique Curated LeetCode Problems**  ",
        "Engineered specifically for **JPMorgan Chase (JPMC)**, **Morgan Stanley**, **Nomura**, **Goldman Sachs**, **DE Shaw**, and Tier-1 SDE/Quant Online Assessments & Superdays.",
        "",
        "---",
        "",
        "## Phase Overview",
        "",
        "| Days | Phase | Focus Areas |",
        "| :--- | :--- | :--- |",
        "| **Days 1–6** | Phase 1 | Arrays, Hashing, PrefixModulo, Two Pointers, Sliding Window, Monotonic Deque & Intervals |",
        "| **Days 7–11** | Phase 2 | Binary Search, Parametric Search on Answer, Expression Stacks, Monotonic Stack & Greedy |",
        "| **Days 12–16** | Phase 3 | Linked Lists, O(1) System DS Design (LRU/LFU), Financial Tick Streams & Bit Manipulation |",
        "| **Days 17–21** | Phase 4 | Backtracking, Priority Queues, Regret Greedy & Timed Bank OA Milestone #1 |",
        "| **Days 22–28** | Phase 5 | Binary Trees, LCA, Serialization, BST Iterators, Re-Rooting Tree DP & Prefix/Bitwise Tries |",
        "| **Days 29–36** | Phase 6 | Graphs: Multi-Source BFS, Kahn's Topo Sort, DSU, Dijkstra, 0-1 BFS, FX Floyd-Warshall, MST & Bridges |",
        "| **Days 37–46** | Phase 7 | Dynamic Programming: 1D, Kadane, 2D Grid, 0/1 & Unbounded Knapsack, String, LIS, Stock Machines, Interval & Bitmask |",
        "| **Days 47–51** | Phase 8 | KMP & Rolling Hash, Fenwick Trees (BIT), Offline Sweep Line, Number Theory, Game Theory & Sampling |",
        "| **Days 52–56** | Phase 9 | Company Specials: JPMC CodeVue/Superday, Morgan Stanley Low-Latency C++, Nomura Quant & Bulge-Bracket Classics |",
        "| **Days 57–60** | Phase 10 | Full 120-Minute Mixed OA Simulations, Live Superday Communication & Hard Differentiators |",
        "",
        "---",
        "",
        "## Day-by-Day Complete Problem Schedule",
        "",
    ]

    current_phase = ""
    for d in ALL_DAYS:
        if d["phase"] != current_phase:
            current_phase = d["phase"]
            lines.append(f"### {current_phase}")
            lines.append("")
        mins = sum(p["mins"] for p in d["problems"])
        lines.append(f"#### Day {d['day']}: {d['title']} *(~{mins} mins)*")
        for idx, p in enumerate(d["problems"], start=1):
            url = leetcode_url(p["slug"])
            tags = ", ".join(p["companies"][:3])
            lines.append(
                f"{idx}. **[{p['title']}]({url})** — `{p['diff']}` · *{p['pattern']}* · `{p['complexity']}` · ({tags})"
            )
        lines.append("")

    out_path.write_text("\n".join(lines), encoding="utf-8")


def send_dsa_email(subject: str, html_body: str, text_body: str) -> None:
    gmail_address = os.environ.get("GMAIL_ADDRESS", "").strip()
    gmail_app_password = os.environ.get("GMAIL_APP_PASSWORD", "").replace(" ", "").strip()
    recipient_raw = os.environ.get("RECIPIENT_EMAIL", "").strip() or gmail_address

    if not gmail_address or not gmail_app_password:
        raise RuntimeError("Missing GMAIL_ADDRESS or GMAIL_APP_PASSWORD environment variables.")

    recipients = [r.strip() for r in recipient_raw.split(",") if r.strip()]
    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = f"DSA Placement Coach <{gmail_address}>"
    msg["To"] = ", ".join(recipients)
    msg.attach(MIMEText(text_body, "plain", "utf-8"))
    msg.attach(MIMEText(html_body, "html", "utf-8"))

    ctx = ssl.create_default_context()
    last_err: Exception | None = None
    for mode in ("ssl_465", "starttls_587", "ssl_465_retry"):
        try:
            if mode.startswith("ssl_465"):
                with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=ctx, timeout=25) as server:
                    server.ehlo()
                    server.login(gmail_address, gmail_app_password)
                    server.sendmail(gmail_address, recipients, msg.as_string())
            else:
                with smtplib.SMTP("smtp.gmail.com", 587, timeout=25) as server:
                    server.ehlo()
                    server.starttls(context=ctx)
                    server.ehlo()
                    server.login(gmail_address, gmail_app_password)
                    server.sendmail(gmail_address, recipients, msg.as_string())
            last_err = None
            break
        except Exception as exc:
            last_err = exc
    if last_err is not None:
        raise last_err

    print(f"Sent DSA email '{subject}' to {', '.join(recipients)}")


def main() -> int:
    parser = argparse.ArgumentParser(description="60-Day C++ DSA Mastery Morning Automation")
    parser.add_argument("--day", type=int, default=1, help="Day number (1..60, or >60 for maintenance)")
    parser.add_argument("--preview", type=Path, default=ROOT_DIR / "preview_dsa.html", help="Save HTML preview path")
    parser.add_argument("--export-roadmap", type=Path, default=None, help="Export full 60-day Markdown syllabus")
    parser.add_argument("--send", action="store_true", help="Send via Gmail SMTP")
    args = parser.parse_args()

    total_probs = validate_curriculum()
    print(f"Validated 60-Day C++ DSA Curriculum: {TOTAL_DAYS} days, {total_probs} unique LeetCode problems (0 duplicates).")

    if args.export_roadmap:
        export_markdown_roadmap(args.export_roadmap)
        print(f"Exported full 60-day roadmap markdown to {args.export_roadmap}")

    now_ist = datetime.now(IST)
    plan = get_day_plan(args.day)
    html_body = render_dsa_html(args.day, now_ist)
    text_body = render_dsa_text(args.day, now_ist)

    if args.preview:
        args.preview.parent.mkdir(parents=True, exist_ok=True)
        args.preview.write_text(html_body, encoding="utf-8")
        print(f"Saved Day {args.day} HTML preview to {args.preview}")

    if args.send:
        day_tag = f"Day {args.day}/{TOTAL_DAYS}" if args.day <= TOTAL_DAYS else f"Maintenance #{args.day - TOTAL_DAYS}"
        subject = f"DSA Mastery [{day_tag}] · {plan['title']} ({len(plan['problems'])} Problems)"
        send_dsa_email(subject, html_body, text_body)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
