# <App> CRO Agentic OS: the map for your AI agent

This repository holds <App>'s monetization and onboarding growth work: the audit, the research, the ranked roadmap,
every test from its hypothesis to its result, and what each test taught. `CLAUDE.md` only imports this file
(`@AGENTS.md`), so every agent reads the same rules.

## Start here, every session

1. Read `engagement.md`: who runs this repo and which stages are in use.
2. Read `05-learnings/learnings.md`: one line per finished test. Never propose a test that repeats a loss without
   saying what is different.
3. Find the stage your task belongs to (table below) and read that folder's `CONTEXT.md`: what goes in, what comes
   out, how to check it, and where a person says yes.
4. **Agree the plan before you build.** List the open choices as short numbered questions, each with 2-4 options,
   your recommendation first and why, and wait for the answers. Never build on your own guesses.

## The stages

Two loops run here. The outer loop is the program, once per sprint: audit, insights, roadmap, experiments, learnings.
The inner loop is one test, inside `04-experiments/`: plan, QA, launch, monitor, read, share. Both are explained in
`reference/method.md`.

| Folder | Stage | Holds |
|---|---|---|
| `01-audit/` | Audit | Findings ranked by revenue impact, the metrics pyramid, benchmarks, the loop score, the mistakes check |
| `02-insights/` | Mine insights | Voice of customer, competitors, studies, the signals, the idea board |
| `03-roadmap/` | Rank | The opportunity tree, `roadmap.csv` (the source of the ranked tests), scenarios |
| `04-experiments/` | Build and launch | One folder per test, `RMA-FA2-01-<slug>/`, copied from `_template/` |
| `05-learnings/` | Compound wins | `experiments.csv` (made by `scripts/index.py`), `learnings.md` |

Outside the stages: `reference/` (method, glossary, benchmarks, checklists, tool setup, a whole made-up app worked
through every stage), `data/` (raw exports and screenshots, dated, never edited), `scripts/`.

## Skills and references

- **Skills** live in `.claude/skills/` (Claude Code loads them; other agents: read the skill's `SKILL.md` when a
  `CONTEXT.md` names it). `.claude/skills/README.md` lists them. A `CONTEXT.md` that names a skill not in that folder:
  follow its In, Out and Check lines by hand.
- **Benchmarks:** at the audit (`01-audit/benchmarks.md`) and at every readout, put <App>'s number next to the median
  for its category and region from `reference/benchmarks.md`, with the report and page. Never mix two reports in one
  formula.
- **Checklists:** `reference/checklists/` (onboarding pillars, paywall mistakes, the 11 focus areas, launch and readout).
- **Before your first real test:** read `reference/examples/example-screen-time/`, the level of detail every file needs.

## Human in the loop: where a person decides

An agent drafts and recommends; a person makes the final call. Four gates, never skipped:

1. **The plan:** before building anything, the plan is agreed (step 4 above).
2. **Going live:** a test starts only after the written yes, recorded in its `experiment.md`, with who sees it and how
   it is deployed.
3. **The outcome:** win, loss, inconclusive or contaminated is called by a person, and so is what happens next: ship, stop
   or test again. The agent drafts `readout.md`.
4. **The roadmap order:** agents add rows and scores to `03-roadmap/roadmap.csv`; only a person changes the order.

## Who writes what

- Everyone works on a branch and opens a pull request into `main`; someone other than the author reviews it.
- Never edit `data/`: add a new dated folder. Never edit a finished test's `experiment.md`: the decision rule was fixed
  before the data.
- An idea goes to `02-insights/idea-board.md` only with its source. Agent ideas carry "agent" as who.
- After a readout, run `python3 scripts/index.py` and commit `05-learnings/experiments.csv` with it.

## Building screens

- Build in <App>'s own codebase with its own components. Show the real app, never stock illustrations.
- One primary button per screen. Every paywall shows what is charged today and the date the trial ends or the plan
  renews. Tap targets at least 44 x 44 pt; Dynamic Type and VoiceOver on every control.
- Copy comes from evidence (`02-insights/voice-of-customer/`). Never invent numbers, ratings or reviews.

## Learned (your agents write here)

At the end of a session, your agent adds one line here when it learned something about this repo or <App>'s codebase
that would have saved time or tokens. Date first, one line each; a person approves each line.
