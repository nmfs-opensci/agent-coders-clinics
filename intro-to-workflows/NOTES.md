# Intro to agentic workflows: notes

Working notes for the workshop decks (science-talk skill). Brief, evidence
ledger, figure table, open items. Started 2026-12-16.

## Brief

- **Audience:** NOAA scientists new to agentic coding. Examples are chosen for
  scientists.
- **Workshop:** about 2 hours, lectures then hands-on. Site at
  `nmfs-opensci.github.io/agent-coders-clinics/intro-to-workflows/`.
- **Pitch deck** (`slides/00-pitch.qmd`): 6 slides, 10 minutes, given several
  times to recruit for the workshop.
- **Presenter:** Eli Holmes.
- **One sentence to leave with:** agents let scientists build better, more
  reproducible code than most of us write alone, if we learn to plan, direct
  and check the work instead of typing it.

## Sources read

- `~/2026-ioos-hackathon` @ `55538fa` (read only): `slides/07-how-i-work.qmd`
  (given 2026-11-18), `slides/02-agent-and-skills.qmd`,
  `agent-skills/01-safe-agent-practices.qmd`, `design/talk-how-i-work-plan.md`,
  `design/research-how-eli-works.md`, `design/research-agent-practice-literature.md`.
- `~/hycom` (ocean-icechunks/hycom) @ `7d072c7`: `README.md`, `claude/handoff.md`,
  `claude/notes/production-build-2026-09-18.md`, `claude/notes/plan-issue-1.md`
  (first lines), `git log`.
- `~/claude-config/docs/agent-guards.md` (2026-11-17): the agency's five
  AI-assisted coding practices, quoted, and how Eli meets each.
- `~/agent-coders` content pages: `what-is-agentic-coding.qmd`,
  `how-to-work-with-an-agent.qmd`, `vertex.qmd`.

## Facts Eli supplied (2026-12-16)

- NMFS staff reach agentic coding only through an approved pilot: **GitHub
  Copilot** (suite of LLMs, everything approved), **USAI** (suite of LLMs),
  **Antigravity** (Gemini only).
- Models: easier to say what is not allowed: **DeepSeek, Grok, and a few
  others**. Do not list others on a slide until Eli names them.
- The OpenAI harness-engineering link opens (checked by Eli in a browser).
- IOOS slide 7 (notes in my repos) may keep its IOOS example; Eli will swap
  xpublish-erddap for a more compelling one.

## Evidence ledger

| Claim | Evidence | Source | Status |
|---|---|---|---|
| GOFS 3.1 reanalysis: 63,341 NetCDF files, 306 TB, now one store that opens in ~1 s | README table; "anonymous open 0.9–1.5 s" | hycom `README.md`; `production-build-2026-09-18.md` | settled |
| Audit of all 63,341 files in 74–78 s; store built in about 2 min | header scan at 128 threads; skeleton + 22 yearly writes 23:26:22 → 23:28:16 UTC | hycom `production-build-2026-09-18.md` | settled (machine time) |
| From first commit to published store in one afternoon (~4.5 h) | initial commit 2026-09-18 12:50 PDT; PR #2 (smoke test → production) merged 17:09 PDT | hycom `git log` | settled (elapsed time; not effort) |
| Full header scan of all 63,341 files in ~75 s; build of 22 years in ~2 min | build note "Times" | `production-build-2026-09-18.md` | settled |
| Values checked against an independent reader: raw int16 identical to netCDF4 for 30 files (first, last, all 9 experiment boundaries, longest gap, 8 random) | build note | same | settled |
| Built in stages: written plan → local smoke test → scratch store → published, validated from its public URL | README "How this was built"; commit sequence | hycom `README.md`, `git log` | settled |
| The skill's advice (`chunks={}`) was wrong for this store; measured, corrected, written up | build note, corrected 2026-09-19 after Eli questioned it | same | settled |
| Speed-up vs doing it without an agent | none measured | — | **open**: only as Eli's own estimate, labelled so |
| Time split without/with an agent (pie) | Eli's estimate | `scripts/fig_agent_time.py` | tentative: "my estimate" on the slide |
| Developers felt 20% faster but were 19% slower | METR RCT 2025-07 | literature note §5 (from summary, not read) | tentative: check the original before quoting |
| Agency practices: attribution, intent and SME review, dependency verification, sandboxing, credential and telemetry hygiene | quoted in agent-guards.md | `~/claude-config/docs/agent-guards.md` | settled as wording; **official document name and link open** |

## Figures

| Figure | What the reader should see | Script | Status |
|---|---|---|---|
| `slides/images/fig_agent_time.png` | most time moves from coding to defining and directing | `scripts/fig_agent_time.py` (from 2026-ioos-hackathon) | runs in a clean venv from `requirements.txt` |
| `slides/images/fig_xpublish_timeline.png` | xpublish-erddap: phases on a work-hour axis, the 18-day pause, Eli's part, ~30 h to ready | `scripts/fig_xpublish_timeline.py` (reads `data/xpublish-erddap/`) | runs in the clean venv |
| `slides/images/snowcrab-1.png` | the store answers a science question: Bering Sea cold pool, 15 July 2010 | none here: copied from 2026-ioos-hackathon `slides/images/`, made by its `examples/01-hycom-snow-crab.ipynb` (reads the published store) | **not reproducible from a script in this repo** |

## Open items

- Agency guidance came by email (Eli, 2026-12-16): slides say "our
  guidance", no citation. Wording of the five practices from
  `~/claude-config/docs/agent-guards.md`.
- Hands-on: on the NMFS Openscapes JupyterHub (Claude Code, OpenCode, Codex,
  Antigravity installed). Which tool is TBD until Eli learns what
  participants have access to.
- Pages: one workflow for all workshops, `.github/workflows/pages.yml`
  (with `build-sites.sh`): each top-level folder with a `_quarto.yml` is
  served at `/<folder>/`, with a root index linking them. Needs Settings →
  Pages → Source "GitHub Actions". This retires the old branch-built Pages
  (README and `docs/*.md` rendered by GitHub), Eli's choice 2026-12-17.

## Pitch deck status (complete, 2026-12-17)

Eli called the pitch complete on 2026-12-17 (PR #22: spaced columns and a
boxed "Agentic workflow" column on the harness slide, via the reusable
`.spaced` / `.boxed` classes in `slides.css`; "Workshop plan" renamed
"Workshop topics"). Details as of 2026-12-16 below.

`slides/00-pitch.qmd`, 7 slides: title, model vs harness, xpublish-erddap example (a `.visual`
slide with the phase timeline), HYCOM example (kept after it by Eli,
2026-12-16, with machine times: audit 75 s, build 2 min; no timeline),
workflow is the skill (pie), NOAA, join. No QR code or workshop link
on the closing slide until the workshop material exists (Eli, 2026-12-16). Eli dropped the "without an agent"
estimate from the example slide. Rendered with `quarto render` (no warnings);
not yet checked in a browser. No PDF made: the template's PDF route is
headless Chrome, which is unreliable on this hub.

Preview on the hub, from the repo root:

    cd intro-to-workflows
    quarto preview --no-browser --port 4200

then open `https://<hub>/user/<you>/proxy/4200/slides/00-pitch.html`.

## Examples (candidates for the pitch and lectures)

Eli is collecting several worked examples, each showing the workflow a
little differently, and will choose the pitch example later (2026-12-16).
Keep every one, with its own note, script and figure; none is dropped by
not being chosen.

| Example | Shows | Note | Figure |
|---|---|---|---|
| HYCOM GOFS 3.1 | a skill + staged build (plan, smoke test, scratch, publish) in one afternoon; a science result | (pitch slide 4; numbers in the ledger above) | `snowcrab-1.png` |
| xpublish-erddap | phases over ~30 h of work; resuming after 18 days from the handoff; an ordered issue queue | `notes/example-xpublish-erddap.md` (pitch slide 3 since 2026-12-16) | `fig_xpublish_timeline.png` |

### xpublish-erddap (issue #18)

`notes/example-xpublish-erddap.md`: about 30 h of work time (estimated from
timestamps) over 7 active days to "ready to submit" (2026-10-09), five
phases, and the phase-timeline figure.
Numbers from `scripts/xpublish_erddap_worktime.py` (stdlib only; `--fetch`
refreshes `data/xpublish-erddap/` with gh and git).
