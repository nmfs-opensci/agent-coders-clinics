"""Work time on xpublish-erddap, estimated from GitHub and git timestamps.

Issue #18. Inputs in data/xpublish-erddap/ (refresh with --fetch):
  commits.tsv  git log of ~/xpublish-erddap (hash, author date, commit date, author, subject)
  issues.json  gh issue list -R xpublish-community/xpublish-erddap --state all
  prs.json     gh pr list   -R xpublish-community/xpublish-erddap --state all

Method (why: there is no timesheet; timestamps are the only record).
Every timestamp is an "event": commit author and commit dates, issue and PR
opened/closed/merged. Sorted events are joined into one work session while
the gap between neighbours is at most GAP minutes; each session also gets
LEAD minutes before its first event, for the reading and prompting that
comes before the first commit. Work time is the sum of session lengths. It
counts time the agent worked while Eli directed it, which is the point: that
is how the work is done. It cannot see thinking done away from the keyboard,
and a long gap inside real work (a slow test, a meeting) splits a session.
So the script reports several GAP values, not one number.

Run: python scripts/xpublish_erddap_worktime.py [--fetch]
Writes data/xpublish-erddap/sessions.csv (GAP=45 min) and prints summaries.
"""

import csv
import json
import subprocess
import sys
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data" / "xpublish-erddap"
REPO = "xpublish-community/xpublish-erddap"
CLONE = Path.home() / "xpublish-erddap"

# Milestones (UTC). Sources: ~/xpublish-erddap git log and claude/handoff.md.
START = datetime(2026, 9, 15, 0, 0, tzinfo=timezone.utc)
MILESTONES = {
    # Last pre-move work: PR #121 merged, 2026-10-09 17:59 MDT. Next activity
    # is in xpublish-community on 2026-10-13 (PR #123).
    "ready to hand to xpublish-community (2026-10-09)": datetime(2026, 10, 10, 0, 0, tzinfo=timezone.utc),
    # xpublish-community/xpublish#361 (ecosystem page) opened 2026-10-14 01:08Z,
    # after v0.1.0 on PyPI.
    "v0.1.0 on PyPI + ecosystem PR #361 (2026-10-14)": datetime(2026, 10, 14, 1, 9, tzinfo=timezone.utc),
}
# Phases, read off the time-ordered list of commits, issues and PRs (UTC).
# Each starts at the first event that belongs to it.
U = timezone.utc
PHASES = [
    ("Prototype", datetime(2026, 9, 15, 0, 0, tzinfo=U)),         # prototype, backlog #1-#12
    ("Scaffolding", datetime(2026, 9, 16, 18, 0, tzinfo=U)),               # workflow structure (notes, CI) and parity tests (#1)
    ("Build out the plugin", datetime(2026, 10, 5, 0, 0, tzinfo=U)),                  # test server, features, plan #32-#37
    ("Audit, then one PR per finding", datetime(2026, 10, 7, 21, 36, tzinfo=U)),  # #50 -> #55-#72
    ("Test-suite review", datetime(2026, 10, 9, 20, 29, tzinfo=U)),        # #110 -> #111-#114
    ("Hand over and release", datetime(2026, 10, 13, 0, 0, tzinfo=U)),     # transfer, v0.1.0, xpublish#361
]
PHASE_END = datetime(2026, 10, 14, 1, 9, tzinfo=U)
GAPS = [30, 45, 60, 90]
LEAD = 15


def fetch():
    DATA.mkdir(parents=True, exist_ok=True)
    with open(DATA / "issues.json", "w") as f:
        subprocess.run(["gh", "issue", "list", "-R", REPO, "--state", "all", "--limit", "300", "--json",
                        "number,title,createdAt,closedAt,author,labels,state"], stdout=f, check=True)
    with open(DATA / "prs.json", "w") as f:
        subprocess.run(["gh", "pr", "list", "-R", REPO, "--state", "all", "--limit", "300", "--json",
                        "number,title,createdAt,mergedAt,closedAt,author,additions,deletions,state"],
                       stdout=f, check=True)
    with open(DATA / "commits.tsv", "w") as f:
        subprocess.run(["git", "-C", str(CLONE), "log", "--reverse",
                        "--format=%H%x09%aI%x09%cI%x09%an%x09%s"], stdout=f, check=True)


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc)


def events():
    out = []
    for line in (DATA / "commits.tsv").read_text().splitlines():
        h, ad, cd, _, subj = line.split("\t", 4)
        out += [(ts(ad), "commit", subj), (ts(cd), "commit", subj)]
    for f in ("issues.json", "prs.json"):
        for x in json.loads((DATA / f).read_text()):
            if x["author"]["login"] != "eeholmes":  # bots (renovate, pre-commit) are not Eli's time
                continue
            for k in ("createdAt", "closedAt", "mergedAt"):
                if x.get(k):
                    out.append((ts(x[k]), f[:-6], x["title"]))
    return sorted(out)


def sessions(evs, gap):
    gap, lead = timedelta(minutes=gap), timedelta(minutes=LEAD)
    out = []
    for t, *_ in evs:
        if out and t - out[-1][1] <= gap:
            out[-1][1] = t
            out[-1][2] += 1
        else:
            out.append([t - lead, t, 1])
    return out


def hours(ss, end=None):
    return sum((min(b, end) - a).total_seconds() for a, b, _ in ss if end is None or a < end) / 3600


def main():
    if "--fetch" in sys.argv:
        fetch()
    evs = events()
    print(f"{len(evs)} events, {evs[0][0]:%Y-%m-%d %H:%M} to {evs[-1][0]:%Y-%m-%d %H:%M} UTC")
    for name, end in MILESTONES.items():
        days = len({a.date() for a, *_ in evs if a < end})
        cal = (end - evs[0][0]).days
        line = ", ".join(f"gap {g} min: {hours(sessions(evs, g), end):.0f} h" for g in GAPS)
        print(f"\nTo {name}: {cal} calendar days, {days} days with activity\n  work time: {line}")

    ss = sessions(evs, 45)
    with open(DATA / "sessions.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["start_utc", "end_utc", "hours", "events"])
        for a, b, n in ss:
            w.writerow([f"{a:%Y-%m-%d %H:%M}", f"{b:%Y-%m-%d %H:%M}", f"{(b - a).total_seconds() / 3600:.2f}", n])
    print("\nPhases (gap 45 min):")
    bounds = [p[1] for p in PHASES[1:]] + [PHASE_END]
    rows = []
    for (name, a), b in zip(PHASES, bounds):
        h = sum((min(e, b) - max(s0, a)).total_seconds() for s0, e, _ in ss if s0 < b and e > a) / 3600
        days = sorted({t.date() for t, *_ in evs if a <= t < b})
        commits = sum(1 for line in (DATA / "commits.tsv").read_text().splitlines()
                      if a <= ts(line.split("\t")[1]) < b)
        rows.append([name, f"{a:%Y-%m-%d}", f"{days[-1]:%Y-%m-%d}", len(days), f"{h:.1f}", commits])
        print(f"  {name:32s} {a:%m-%d}..{days[-1]:%m-%d}  {len(days)} d  {h:4.1f} h  {commits:3d} commits")
    with open(DATA / "phases.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["phase", "start_utc", "last_day_utc", "active_days", "work_hours_gap45", "commits"])
        w.writerows(rows)
    per_day = defaultdict(float)
    for a, b, _ in ss:
        per_day[a.date()] += (b - a).total_seconds() / 3600
    print("\nWork hours per UTC day (gap 45 min):")
    for d, h in sorted(per_day.items()):
        print(f"  {d}  {h:4.1f}  {'#' * round(h * 2)}")


if __name__ == "__main__":
    main()
