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
| Ready to submit | 2026-10-09: all tests passed (PR #121) |
| Calendar time to ready | 24 days, of which **7 had any activity**, with an 18-day pause |
| **Work time to ready** | **about 30 hours** (28–33 h depending on the session rule, below) |
| After that, not counted | 2026-10-13/14: transfer, v0.1.0 on PyPI, xpublish-community/xpublish#361; about 3 h more |
| Record by release | 236 commits, 57 issues (51 closed), 68 merged PRs; every issue and PR opened by Eli's account |
| Tests at hand-over | 974, of which 478 replay 239 responses captured from 10 real ERDDAP datasets (#110; from the IOOS research note) |

**"Submission" is 2026-10-09** (Eli, 2026-12-16): the point at which she
judged that all the tests had passed and the package was ready to submit to
PyPI and then to xpublish-community. That is the end of the test-suite
review (PR #121). **About 30 hours of work, over 7 days with activity.**
The transfer, v0.1.0 and the ecosystem PR (#361) came after, on 10-13/14,
and are not counted.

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
| 1 · Prototype | 09-15 | 2.6 h | 10 | **Does the idea work at all, in the most minimal way?** A prototype router, and CI that ran the real clients (erddapy, rerddap) against it the same night (with `.ncml` added because erddapy ≥ 3.2 needs it). By the end of the evening real ERDDAP client code was talking to the plugin. Then the **backlog: issues #1–#12 opened in one minute**, from "verify parity against a real ERDDAP" (#1) to "decide whether tabledap is in scope" (#7) and "settle ownership and citation" (#12). Repo aligned with xpublish-community plugin conventions from day one, because the goal was to donate it. |
| 2 · Scaffolding | 09-16 | 3.6 h | 17 | **Notes moved into the repo** (handoff, design notes) on day 2. A written parity plan, then **parity tests against real ERDDAP servers** and the users' own tutorials run against the plugin (#1, PR #15). Copilot review addressed. This test harness is what every later phase leans on. |
| *(pause)* | 09-17 → 10-04 | 0 | 0 | 18 days with no activity. The handoff let the work restart cold. |
| 3 · Make the scaffolding work | 10-05 → 10-07 | 8.7 h | 54 | **Prototyping the scaffolding** (Eli's description): getting the whole thing working end to end before taking on all the issues, so the idea was proven before investing a lot of time. Small issue → PR pairs: a Flux-like **test server on AWS** for collaborators (#17), response limits, search, more datasets. A comparison with the other xpublish plugins (#29) produced a **plan as issues #32–#37** (deps, xpublish ≥ 0.5, refactor, tooling, error bodies), shipped one PR each. Per-dataset ERDDAP roots for hosting (#18). |
| 4 · Audit, then the ordered queue | 10-07 → 10-09 | 13.8 h | 107 | Eli asked the agent to **"Audit the repository and propose work. Do not fix anything"** (#50, with #52 on clients). The audit became **18 issues, #55–#72, opened in one minute**, each with its order, dependencies, "done when" and the model it needs. Then a queue: one branch and one PR each (#74–#97), a handoff PR after each chunk. The largest phase, and where ERDDAP's behaviour was ported from its source and checked on live servers. |
| 5 · Test-suite review | 10-09 | 1.5 h | 30 | Before the move, a **review of the tests themselves** (#110) → #111–#114: tests that could not fail, duplicates already covered by parity tests, slow fixtures. Fixed and pruned in four PRs. |
| 6 · Hand over and release | 10-13 → 10-14 | 2.5 h | 17 | After the transfer: URLs, Codecov, Renovate, "what is stable" in the README, Beta classifier, **v0.1.0 on PyPI** through trusted publishing with Eli approving the upload, then the xpublish ecosystem-page PR. |

**Prove it minimally, then slow down (Eli, 2026-12-16).** The key move in
the workflow: phase 1 made the idea work in the most minimal way possible
(real client code talking to the plugin by the end of one evening). Only then
did the work slow down to build the scaffolding, the harness that makes
solid work possible: notes and handoff in the repo, CI, and tests against
real ERDDAP servers and the users' own tutorials.

### Eli's part, phase by phase (her words, edited)

- **Prototype.** She described the problem and pointed the agent to
  xpublish-opendap as a plugin she thought would be similar. They discussed
  the scope: not an ERDDAP-like UI, but make erddapy work; and not an ERDDAP
  server. She found examples of code that uses ERDDAP servers, which
  xpublish-erddap should be able to run.
- **Scaffolding.** She found the code and tutorials that had to run
  (erddapy, rerddap, Python). She found how Earthmover ran its Flux server
  and gave the agent links, so it could infer how Flux worked (it was
  running a fork of xpublish-opendap). She supplied example Icechunk stores
  that should be served, and they discussed what to do with stores that
  would not pass ERDDAP's standards. She set up AWS so the agent could
  install an xpublish server. She reviewed every action the agent took,
  approved each approach before work started, and approved the PRs.
- *(phases 3–5: to be filled in from Eli's account)*

**The queue was ordered.** The key to phase 4 (Eli): the issues said what
had to be done first, then next. The merge times show it was worked that
way: #55 → #56 → #57 → #58 → #59, then #78 (found on the way) and #64 (which
continued it), then #60 → #61 → #62 → #63, #65–#67, #68 and #71, #70, #69.
The record of Eli's conversations during this phase is thin; the issues and
their order are the trace of her part.

**Mapping to plan → tasks (scaffolding, build out, testing):** plan is
phase 1 and recurs. Each later phase starts with a plan written as issues
(the #32–#37 plan, the #55–#72 audit, the #111–#114 test review). Scaffolding
is phases 2 and 3 (built, then proven end to end). Building out is phase 4. Testing is not one phase: parity
tests came first (phase 2), every PR ran them, and a dedicated review of the
tests came last (phase 5).

**Patterns a slide could show:** backlogs filed in a minute (#1–#12,
#32–#37, #55–#72, #110–#114); 15 small "Handoff" PRs; an 18-day gap after
which work resumed straight from the handoff; testing against the real
thing from day 2.

## The figure

`slides/images/fig_xpublish_timeline.png`, made by
`scripts/fig_xpublish_timeline.py` (Eli chose the phase timeline,
2026-12-16). A staircase, one row per phase on a work-hour axis, with the
18-day pause drawn as a fixed-width hatched row ("Resumed from the
handoff"), and a vertical line at "All tests pass: ready to submit, about
30 h of work". The left column gives each phase and Eli's part in it, which
is how her work appears. White ticks in the audit bar are the PRs that
closed audit issues, at their merge times. A first draft with all phases on
one bar was dropped: three phases are under 4 h wide and their labels
collided.

## Graphic options considered

Eli chose the phase timeline (above). Also offered: a "28 days on the
calendar, 33 hours of work" two-bar comparison (counted to release, before
"submission" was settled), issues opened and closed over work hours, and a
calendar heat strip.

## Caveats

- Work time is an estimate from timestamps (method above), not a
  measurement. The slide should say "about 30 hours of work, estimated from
  timestamps".
- The tests figure (974; 478 against real responses) comes from #110 via
  the IOOS research note; it was not recounted here.
- xpublish-erddap's repo is read only for this analysis; nothing there was
  changed.
