# Example: Example Screen Time, one app through all five stages

**An anonymous screen time app, with sample data throughout.** The team, the reviews, the dates and every number of the app
were written for this example and come from no real company. Only the benchmarks are real, each with its report and page (`reference/benchmarks.md` where
the repo has it). It shows the level of detail each file needs, not a result to quote. Copy the shape, never the numbers.

**The app.** Example Screen Time helps people cut their phone time by blocking the apps they pick. Free: one blocking
schedule and a daily total. Pro (a 7-day trial, then monthly or annual): unlimited schedules, strict mode (a block you
can't skip) and a weekly report. Onboarding asks "What pulls you back to your phone?" (social feeds, short videos, games)
and ends on the paywall. It is listed under Health & Fitness. iOS first; Android later.

**The team.** Jordan (founder), Sam (growth PM), Priya (iOS engineer), and their agents. Alex is head of product.

## Read in this order

| Stage | Files | What it shows |
|---|---|---|
| Start | `engagement.md` | who runs what, which stages are in use |
| `01-audit/` | `findings.md`, `metrics-pyramid.md`, `benchmarks.md`, `loop-score.md`, `mistakes-check.md` | where the app loses money, with sources |
| `02-insights/` | `signals.md`, `voice-of-customer/`, `competitors/`, `studies/`, `idea-board.md` | what users say and do, numbered |
| `03-roadmap/` | `opportunity-tree.md`, `roadmap.csv`, `scenarios.md` | the ranked tests and why |
| `04-experiments/` | `RMA-FA2-01-paywall-headline-by-habit/` (a win), `RMA-FA4-01-annual-plan-first/` (a loss) | two tests, every file |
| `05-learnings/` | `learnings.md`, `experiments.csv` | what the tests taught; the CSV is built by `scripts/index.py` |
| `data/` | two sample exports | practice data: run a readout on them before your first real test |

To rebuild this example's CSV: `python3 scripts/index.py reference/examples/example-screen-time`.
