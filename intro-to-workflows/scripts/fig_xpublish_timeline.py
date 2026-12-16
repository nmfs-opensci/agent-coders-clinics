"""xpublish-erddap from first commit to "ready to submit": the phases on a
work-time axis, with the 18-day pause shown, and Eli's part in each phase.

Issue #18. Work time and phases come from xpublish_erddap_worktime.py
(sessions split at 45-minute gaps; see notes/example-xpublish-erddap.md).
The x axis is cumulative work hours, not calendar time, except for the pause,
drawn as a fixed-width break because its point is that work resumed from the
handoff. Ticks in the audit phase are the PRs that closed audit issues, at
their merge times, labelled with the issue number, to show the queue was
worked in order. "Ready to submit" is 2026-10-09: all tests passed (Eli).

Run from anywhere: python scripts/fig_xpublish_timeline.py
Writes slides/images/fig_xpublish_timeline.png.
"""

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parent))
from talk_style import FULL, INK, INK_SOFT, MUTED, RULE, SERIES, apply_style  # noqa: E402
import xpublish_erddap_worktime as wt  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "slides" / "images" / "fig_xpublish_timeline.png"
U = timezone.utc
READY = datetime(2026, 10, 10, 0, 0, tzinfo=U)  # end of 2026-10-09 UTC, after PR #121

# (name, start, Eli's part). Starts as in xpublish_erddap_worktime.PHASES.
# Names follow Eli (2026-12-16): scaffolding is the workflow structure and the
# tests; build out is the plugin itself, on a real server with real stores.
PHASES = [
    ("Prototype", wt.PHASES[0][1], "Described it; scoped it: make erddapy work"),
    ("Scaffolding", wt.PHASES[1][1], "Found test cases; defined 'working' and scope"),
    ("Build out the plugin", wt.PHASES[2][1], "Pointed to Flux; set up AWS; gave Icechunk stores"),
    ("Audit, then the ordered queue", wt.PHASES[3][1], "Defined the audit; ordered the fixes; steered"),
    ("Test\nreview", wt.PHASES[4][1], "Held the tests to the community's norms"),
]
GAP_AFTER = 1   # the pause comes after phase index 1 (Scaffolding)
GAP_W = 3.2     # width of the pause, in work-hour units (a drawing choice)

AUDIT = set(range(55, 73)) | {78}  # audit findings, plus #78 found while fixing them


def work_hours_at(sessions, t):
    """Cumulative work hours from the first session to time t."""
    return sum((min(b, t) - a).total_seconds() for a, b, _ in sessions if a < t) / 3600


def main():
    evs = wt.events()
    ss = wt.sessions(evs, 45)
    bounds = [p[1] for p in PHASES[1:]] + [READY]
    x0 = [work_hours_at(ss, p[1]) for p in PHASES]
    x1 = [work_hours_at(ss, b) for b in bounds]
    shift = lambda i: GAP_W if i > GAP_AFTER else 0.0  # noqa: E731
    total = x1[-1]

    apply_style()
    # Staircase: one row per phase (and one for the pause), names and Eli's
    # part in a text column on the left, bars on a work-hour axis on the right.
    # Labels inside an hours axis collide: three phases are under 4 h wide.
    rows = []
    for i, ((name, start, role), a, b) in enumerate(zip(PHASES, x0, x1)):
        rows.append((name.replace("\n", " "), role.replace("\n", " "), a + shift(i), b + shift(i), SERIES[i]))
        if i == GAP_AFTER:
            rows.append(("18 days away", "Resumed from the handoff", b, b + GAP_W, None))
    end = total + GAP_W

    fig, (at, ax) = plt.subplots(1, 2, figsize=(FULL[0], FULL[1] * 1.12), sharey=True,
                                 gridspec_kw={"width_ratios": [1.0, 1.55], "wspace": 0.02})
    for a_ in (at, ax):
        a_.axis("off")
    hgt = 0.62
    for r, (name, role, a, b, color) in enumerate(rows):
        y = -r
        at.text(0, y + 0.13, name, ha="left", va="center", fontsize=10.5, fontweight=600,
                color=MUTED if color is None else INK)
        at.text(0, y - 0.2, role, ha="left", va="center", fontsize=9, color=INK_SOFT)
        if color is None:
            ax.add_patch(Rectangle((a, y - hgt / 2), b - a, hgt, facecolor="white", edgecolor=MUTED,
                                   hatch="////", lw=0.8))
            continue
        ax.add_patch(Rectangle((a, y - hgt / 2), b - a, hgt, color=color, lw=0))
        hours = f"{b - a:.0f} h" if b - a >= 2 else f"{b - a:.1f} h"
        if b - a >= 4:
            ax.text((a + b) / 2, y + 0.06, hours, ha="center", va="center", fontsize=10, fontweight=600,
                    color="white")
        elif r == len(rows) - 1:  # last bar ends on the "ready" line: label it on the left
            ax.text(a - 0.3, y, hours, ha="right", va="center", fontsize=10, fontweight=600, color=INK_SOFT)
        else:
            ax.text(b + 0.3, y, hours, ha="left", va="center", fontsize=10, fontweight=600, color=INK_SOFT)
        ax.plot([0, end], [y, y], color=RULE, lw=0.6, zorder=0)

    # The ordered queue: one tick per PR that closed an audit issue.
    audit_row = 4  # row index of the audit phase (after the pause row)
    for pr in json.loads((wt.DATA / "prs.json").read_text()):
        nums = [int(n) for n in re.findall(r"#(\d+)", pr["title"])]
        if not pr["mergedAt"] or not nums or nums[-1] not in AUDIT:
            continue
        t = wt.ts(pr["mergedAt"])
        if not (PHASES[3][1] <= t < PHASES[4][1]):
            continue
        x = work_hours_at(ss, t) + shift(3)
        ax.plot([x, x], [-audit_row - hgt / 2 + 0.05, -audit_row - hgt / 2 + 0.2], color="white", lw=1.2,
                solid_capstyle="butt")
    # Key for the ticks, in the gap under the bar; ends before the
    # test-review row's "1.5 h" label, which sits to the left of its bar.
    ax.text(x1[3] + shift(3), -audit_row - hgt / 2 - 0.08, "each tick: one finding fixed and merged",
            ha="right", va="top", fontsize=8, color=MUTED)

    at.text(0, 0.85, "Phase, and my part in it", ha="left", va="center", fontsize=9, color=MUTED)

    # Ready to submit.
    n = len(rows)
    ax.plot([end, end], [0.55, -n + 0.5], color=INK, lw=1.4)
    ax.text(end, 0.62, "All tests pass:\nready to submit", ha="right", va="bottom", fontsize=9.5,
            fontweight=600, color=INK, linespacing=1.05)
    ax.text(0, -n + 0.45, "15 Sep", ha="left", va="top", fontsize=9, color=MUTED)
    ax.text(end, -n + 0.45, "9 Oct", ha="right", va="top", fontsize=9, color=MUTED)

    # Totals, start to ready. Days are calendar days, 15 Sep to 9 Oct
    # inclusive, less the pause; hours are the 45-minute-gap estimate.
    first = ss[0][0].date()
    last_before = max(b for a, b, _ in ss if b <= PHASES[2][1]).date()
    pause = (PHASES[2][1].date() - last_before).days - 1
    days = (READY.date() - first).days - pause
    y = -n - 0.15
    at.text(0, y + 0.13, f"{days} days · about {total:.0f} agent hours", ha="left", va="center",
            fontsize=12, fontweight=700, color=INK)
    at.text(0, y - 0.22, f"Start to ready, not counting the {pause} days away", ha="left", va="center",
            fontsize=9, color=INK_SOFT)

    at.set_xlim(0, 1)
    ax.set_xlim(-0.2, end + 0.6)
    ax.set_ylim(-n - 0.55, 1.25)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT)
    print(f"wrote {OUT}; {days} days ({pause}-day pause excluded), {total:.1f} work hours to ready")


if __name__ == "__main__":
    main()
