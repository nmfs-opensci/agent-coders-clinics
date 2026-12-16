# Example: xpublish-erddap as an agentic workflow

Issue #18. Analysis for the intro-to-workflows pitch and lectures, written
2026-12-16 by an agent at Eli's request. Every number comes from
`scripts/xpublish_erddap_worktime.py` (run it to refresh) or from the GitHub
record it names.

**The project.** xpublish-erddap is an Xpublish plugin that answers ERDDAP
griddap requests, so that code written for ERDDAP servers (erddapy, rerddap)
keeps working against Zarr/Icechunk data with only the URL changed. Eli built
it with coding agents in her own GitHub account and handed it to
xpublish-community, where Alex Kerney transferred it into the org.

## Headline numbers

| | |
|---|---|
| Start | 2026-09-15, first commit "Prototype ERDDAP-compatible griddap router" |
| Ready to hand over | 2026-10-09, last pre-move PR (#121); next activity is in xpublish-community on 2026-10-13 |
| Released | 2026-10-14: v0.1.0 on PyPI, then xpublish-community/xpublish#361 (ecosystem page) |
| Calendar time to release | 28 days, of which **9 had any activity** |
| **Work time to release** | **about 33 hours** (30–36 h depending on the session rule, below) |
| Work time to "ready to hand over" | about 30 hours (28–33 h), 7 days with activity |
| Record by release | 236 commits, 57 issues (51 closed), 68 merged PRs; every issue and PR opened by Eli's account |
| Tests at hand-over | 974, of which 478 replay 239 responses captured from 10 real ERDDAP datasets (#110; from the IOOS research note) |

**Which date is "first submission".** The record has no single submission
event. The repo was ready on 2026-10-09; the transfer itself is not in git or
the GitHub API, only "confirmed 2026-10-13" in the handoff. The first thing
Eli submitted to an xpublish-community repo is the ecosystem PR #361
(2026-10-14 01:08 UTC). Both are given above; for a slide, "about 30 hours of
work, over 9 days" covers either. **Eli to confirm which she means.**

## How work time was estimated

There is no timesheet, so work time is rebuilt from 784 timestamps: commit
author and commit dates, and issue/PR opened, closed and merged times.
Timestamps less than 45 minutes apart belong to one work session; each
session also gets 15 minutes before its first event for reading and
prompting. Work time is the sum of the sessions.

| Session rule (gap) | 30 min | 45 min | 60 min | 90 min |
|---|---|---|---|---|
| To ready (2026-10-09) | 28 h | 30 h | 31 h | 33 h |
| To release (2026-10-14) | 30 h | 33 h | 34 h | 36 h |

The total barely moves with the rule, so the estimate is stable. It counts
time the agent worked while Eli directed it (that is the work). It misses
thinking away from the keyboard and email (the transfer request, for one),
so treat it as a floor. Days are UTC; Eli's evening sessions cross midnight.

Work hours per day (45-minute rule): 09-15 2.0, 09-16 4.1, then nothing for
18 days, 10-05 2.2, 10-06 2.6, 10-07 5.6, 10-08 7.5, 10-09 6.1, 10-13 2.6.

## The phases

Read off the time-ordered list of commits, issues and PRs. Hours use the
45-minute rule; commits include merge commits.

| Phase | Dates (UTC) | Work | Commits | What it looked like |
|---|---|---|---|---|
| 1 · Plan and prototype | 09-15 | 2.6 h | 10 | A working prototype router and CI in one sitting, then the **backlog written the same evening: issues #1–#12 opened in one minute**, from "verify parity against a real ERDDAP" (#1) to "decide whether tabledap is in scope" (#7) and "settle ownership and citation" (#12). Repo aligned with xpublish-community plugin conventions from day one, because the goal was to donate it. |
| 2 · Scaffolding | 09-16 | 3.6 h | 17 | **Notes moved into the repo** (handoff, design notes) on day 2. A written parity plan, then **parity tests against real ERDDAP servers** and the users' own tutorials run against the plugin (#1, PR #15). Copilot review addressed. This test harness is what every later phase leans on. |
| *(pause)* | 09-17 → 10-04 | 0 | 0 | 18 days with no activity. The handoff let the work restart cold. |
| 3 · Build out | 10-05 → 10-07 | 8.7 h | 54 | Features in small issue → PR pairs: a Flux-like **test server on AWS** for collaborators (#17), response limits, search, more datasets. A comparison with the other xpublish plugins (#29) produced a **plan as issues #32–#37** (deps, xpublish ≥ 0.5, refactor, tooling, error bodies), shipped one PR each. Per-dataset ERDDAP roots for hosting (#18). |
| 4 · Audit, then one PR per finding | 10-07 → 10-09 | 13.8 h | 107 | Eli asked the agent to **"Audit the repository and propose work. Do not fix anything"** (#50, with #52 on clients). The audit became **18 issues, #55–#72, opened in one minute**, each with its order, dependencies, "done when" and the model it needs. Then a queue: one branch and one PR each (#74–#97), a handoff PR after each chunk. The largest phase, and where ERDDAP's behaviour was ported from its source and checked on live servers. |
| 5 · Test-suite review | 10-09 | 1.5 h | 30 | Before the move, a **review of the tests themselves** (#110) → #111–#114: tests that could not fail, duplicates already covered by parity tests, slow fixtures. Fixed and pruned in four PRs. |
| 6 · Hand over and release | 10-13 → 10-14 | 2.5 h | 17 | After the transfer: URLs, Codecov, Renovate, "what is stable" in the README, Beta classifier, **v0.1.0 on PyPI** through trusted publishing with Eli approving the upload, then the xpublish ecosystem-page PR. |

**Mapping to plan → tasks (scaffolding, build out, testing):** plan is
phase 1 and recurs. Each later phase starts with a plan written as issues
(the #32–#37 plan, the #55–#72 audit, the #111–#114 test review). Scaffolding
is phase 2. Build out is phases 3 and 4. Testing is not one phase: parity
tests came first (phase 2), every PR ran them, and a dedicated review of the
tests came last (phase 5).

**Patterns a slide could show:** backlogs filed in a minute (#1–#12,
#32–#37, #55–#72, #110–#114); 15 small "Handoff" PRs; an 18-day gap with
no cost to restart; testing against the real thing from day 2.

## Graphic suggestions

Ranked for a 2-minute pitch slide.

1. **"28 days on the calendar, 33 hours of work" (recommended).** Two
   horizontal bars on the same width. Top: the calendar, 28 days, mostly
   empty, with 9 thin marks for the days with activity. Bottom: the same
   work squeezed into 33 hours, one coloured block per phase, labelled
   directly (plan 3 h, scaffolding 4 h, build out 9 h, audit 14 h, tests 1.5
   h, release 2.5 h). Small pins on the bottom bar for the three "backlog in
   a minute" moments and v0.1.0. Shows speed honestly (work hours, not
   calendar), and shows that the work has a shape. Data:
   `data/xpublish-erddap/phases.csv`, `sessions.csv`.
2. **Issues opened and closed over work hours.** Two cumulative step lines
   against work time (not calendar): issues opened jump in vertical steps
   (the backlog, the audit, the test review), and issues closed climb
   steadily behind them. Tells "plan in bursts, then work the queue" in one
   picture; less readable from the back of a room than option 1.
3. **A calendar heat strip.** 28 squares, shaded by work hours per day.
   Simple and honest, but it shows effort, not the workflow.

Option 1 could combine with option 2 as a lecture figure later.

## Caveats

- Work time is an estimate from timestamps (method above), not a
  measurement. The slide should say "about 30 hours of work, estimated from
  timestamps".
- The tests figure (974; 478 against real responses) comes from #110 via
  the IOOS research note; it was not recounted here.
- xpublish-erddap's repo is read only for this analysis; nothing there was
  changed.
