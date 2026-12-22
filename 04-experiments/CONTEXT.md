# 04-experiments: the Build and launch step

One folder per test, named by its roadmap ID and a slug: `RMA-FA2-01-paywall-headline-by-goal/`. Copy `_template/`.
Inside each folder, one test runs its own loop: plan, QA, launch, monitor, read, share.

| | |
|---|---|
| **In** | A row in `03-roadmap/roadmap.csv` with Status `Up Next`, its scenario, `prototype/`, `DESIGN.md` |
| **Out** | The test folder: `experiment.md`, `spec.md`, `variants/`, `prelaunch-checklist.md`, `monitor-log.md`, `readout.md` |
| **Check** | `experiment.md` complete before any build; `prelaunch-checklist.md` all ticked before launch; `monitor-log.md` has the launch-day health check; `readout.md` header filled before the test counts as Done; where `reference/benchmarks.md` exists, the readout puts the primary metric next to its benchmark |
| **Skill** | Plan: `test-design-calculator`. QA: `variant-qa`. Launch and monitor: `experiment-launch`. Numbers: `experiment-data-pull`. Read: `experiment-readout`. The loop and its documents: `experiment-loop` |
| **Gate** | **Going live:** <App>'s written yes, with who sees it and how it is deployed, recorded in `experiment.md`. **The outcome** and what ships: called by a person in `readout.md`; the agent drafts. |

The files, in the order they are written:

| File | When | Holds |
|---|---|---|
| `experiment.md` | Before any build; never edited after launch | Problem, hypothesis on an insight, bet, metrics with stop lines, sample size, the decision rule for all four outcomes, the design check, the written yes |
| `spec.md` | Before build | Each arm screen by screen, the events, the audience, the paywall tool setup |
| `variants/` | Build | Screens or exports of each arm, named `control-*`, `b-*` |
| `prelaunch-checklist.md` | Before launch | QA of every arm, an A/A when time allows, the design still answers the hypothesis |
| `monitor-log.md` | Launch day onwards | Split, event volumes, guardrail alerts, contamination, dated |
| `readout.md` | At the planned date | The header the database reads, the full-funnel read, the outcome, the post |

A filled example of every file: `reference/examples/example-screen-time/04-experiments/` (an anonymous screen time app; one win, one loss).

Never read the direction before the planned date. Stop early only when a guardrail crosses its stop line or a health
check fails, and write why in `monitor-log.md`.
