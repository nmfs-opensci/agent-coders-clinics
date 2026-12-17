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
| 1 · Minimal example | 09-15 | 2.6 h | 10 | **Does the idea work at all, in the most minimal way?** A prototype router, and CI that ran the real clients (erddapy, rerddap) against it the same night (with `.ncml` added because erddapy ≥ 3.2 needs it). By the end of the evening real ERDDAP client code was talking to the plugin. Then the **backlog: issues #1–#12 opened in one minute**, from "verify parity against a real ERDDAP" (#1) to "decide whether tabledap is in scope" (#7) and "settle ownership and citation" (#12). Repo aligned with xpublish-community plugin conventions from day one, because the goal was to donate it. |
| 2 · Plan the work | 09-16 | 3.6 h | 17 | **The workflow structure and the tests.** Notes and handoff moved into the repo on day 2 (Eli's standard agent setup); pre-commit and CI cleaned up. A written parity plan (agreed with Eli), then **parity tests against real ERDDAP servers** and **the users' own tutorials run against the plugin** (#1, PR #15). Running them at once found differences (float32, attribute order, ties, fill values, `.nc` subsets), fixed the same day. Copilot review addressed. This harness is what every later phase leans on, and the notes are what let work resume after the pause. |
| *(pause)* | 09-17 → 10-04 | 0 | 0 | 18 days with no activity. The handoff let the work restart cold. |
| 3 · Build out | 10-05 → 10-07 | 8.7 h | 54 | **The plugin built out on a real deployment.** A Flux-like **test server on AWS** (#17), modelled on how Earthmover runs Flux (a fork of xpublish-opendap), serving the ocean-icechunks stores; per-dataset ERDDAP roots for hosting (#18); response limits, search, more datasets. A comparison with the other xpublish plugins (#29) produced a **plan as issues #32–#37** (deps, xpublish ≥ 0.5, refactor, tooling, error bodies), shipped one PR each. Small issue → PR pairs throughout. |
| 4 · Code audit | 10-07 → 10-09 | 13.8 h | 107 | Eli asked the agent to **"Audit the repository and propose work. Do not fix anything"** (#50, with #52 on clients). The audit became **18 issues, #55–#72, opened in one minute**, each with its order, dependencies, "done when" and the model it needs. Then a queue: one branch and one PR each (#74–#97), a handoff PR after each chunk. The largest phase, and where ERDDAP's behaviour was ported from its source and checked on live servers. |
| 5 · Test and review | 10-09 | 1.5 h | 30 | Before the move, a **review of the tests themselves** (#110) → #111–#114: tests that could not fail, duplicates already covered by parity tests, slow fixtures. Fixed and pruned in four PRs. |
| 6 · Hand over and release | 10-13 → 10-14 | 2.5 h | 17 | After the transfer: URLs, Codecov, Renovate, "what is stable" in the README, Beta classifier, **v0.1.0 on PyPI** through trusted publishing with Eli approving the upload, then the xpublish ecosystem-page PR. |

**Prove it minimally, then slow down (Eli, 2026-12-16).** The key move in
the workflow: phase 1 made the idea work in the most minimal way possible
(real client code talking to the plugin by the end of one evening). Only then
did the work slow down to build the scaffolding, the harness that makes
solid work possible: notes and handoff in the repo, CI, and tests against
real ERDDAP servers and the users' own tutorials. Building out the plugin
came after that.

### Eli's part, phase by phase (her words, edited)

- **Minimal example.** She described the problem and pointed the agent to
  xpublish-opendap as a plugin she thought would be similar. They discussed
  the scope: not an ERDDAP-like UI, but make erddapy work; and not an ERDDAP
  server. She found examples of code that uses ERDDAP servers, which
  xpublish-erddap should be able to run.
- **Plan the work.** She found the test cases: the code and tutorials
  (erddapy, rerddap, Python) that had to run against the plugin. She and the
  agent discussed the test plan, the definition of working, and the scope
  of the project. Moving the notes and handoff into the repo was not a
  decision for this project: it is the standard setup for her agent.
- **Build out.** She found how Earthmover ran its Flux server
  and gave the agent links, so it could infer how Flux worked (it was
  running a fork of xpublish-opendap). She supplied example Icechunk stores
  that should be served, and they discussed what to do with stores that
  would not pass ERDDAP's standards. She set up AWS so the agent could
  install an xpublish server. She reviewed every action the agent took,
  approved each approach before work started, and approved the PRs.
- **Code audit.** The project was working well enough
  that it was time for a thorough audit for gaps: it would be published as
  an official plugin, so it needed good QC. She defined the audit (#50:
  why, what to look at, how to report, "verify by running"), and she
  decided which findings became issues ("EH decides which become issues").
  The issues were ordered, each with a definition of done. Then she had the
  agent work them one by one, or several at once when they were
  independent enough. She watched the work, gave direction as needed, and
  answered questions when a decision, often on scope, had to be made.
- **Test and review.** She was submitting the plugin to an existing community,
  and it needed to follow that community's norms. Hence the question in
  #110 before the move: "are 600+ tests too many?"

**The queue was ordered.** The key to phase 4 (Eli): the issues said what
had to be done first, then next. The merge times show it was worked that
way: #55 → #56 → #57 → #58 → #59, then #78 (found on the way) and #64 (which
continued it), then #60 → #61 → #62 → #63, #65–#67, #68 and #71, #70, #69.
Her conversations during this phase are not in the record; the issues,
their order and the audit request (#50) are the trace of her part.

**Mapping to plan → tasks (scaffolding, build out, testing):** plan is
phase 1 and recurs. Each later phase starts with a plan written as issues
(the #32–#37 plan, the #55–#72 audit, the #111–#114 test review). Eli's names
(2026-12-17): 1 minimal example (will the idea work?); 2 plan the work
(what to build, how the agent will work, the tests; she does not call it
scaffolding); 3 build out a fuller prototype; 4 a thorough code audit and
the fixes it identified, where the agent is critical; 5 test and review
against the norms of the community the plugin was contributed to. Testing is not one phase: parity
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
handoff"), and a vertical line at "All tests pass: ready to submit". Under the
rows, the totals Eli asked for: "7 days · about 30 agent hours", start to
ready, not counting the 18 days away (25 calendar days, 15 Sep to 9 Oct
inclusive, less the pause; equal to the 7 active days). "Agent hours" is
Eli's term for the session-time estimate above: time when the work was
active, with her steering, not the agent's compute time. The left column gives each phase and what it was
for, in Eli's words (2026-12-17). An earlier version put her own part in
each phase there; she preferred the phase descriptions, and her part is
kept in the list above. White ticks in the audit bar are the PRs that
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
