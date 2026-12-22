# Example: Example Campsites, one app through all five stages

**Everything here is made up:** the app (Example Campsites, an RV & camping app), its team, the reviews, the dates and
every number of the app. Only the benchmarks are real, each with its report and page (`reference/benchmarks.md` where
the repo has it). It shows the level of detail each file needs, not a result to quote. Copy the shape, never the numbers.

**The app.** Example Campsites helps people find campgrounds and RV parks in the US. Free: the map and the reviews.
Pro (a 7-day trial, then monthly or annual): offline maps, filters for rig length and hookups, and a trip planner.
Onboarding asks "How do you camp?" (RV, van, tent) and ends on the paywall. iOS first; Android later.

**The team.** Jordan (founder), Sam (growth PM), Priya (iOS engineer), and their agents. Alex is head of product.

## Read in this order

| Stage | Files | What it shows |
|---|---|---|
| Start | `engagement.md` | who runs what, which stages are in use |
| `01-audit/` | `findings.md`, `metrics-pyramid.md`, `benchmarks.md`, `loop-score.md`, `mistakes-check.md` | where the app loses money, with sources |
| `02-insights/` | `signals.md`, `voice-of-customer/`, `competitors/`, `studies/`, `idea-board.md` | what users say and do, numbered |
| `03-roadmap/` | `opportunity-tree.md`, `roadmap.csv`, `scenarios.md` | the ranked tests and why |
| `04-experiments/` | `RMA-FA2-01-paywall-headline-by-trip-type/` (a win), `RMA-FA4-01-annual-plan-first/` (a loss) | two tests, every file |
| `05-learnings/` | `learnings.md`, `experiments.csv` | what the tests taught; the CSV is built by `scripts/index.py` |
| `data/` | two made-up exports | practice data: run a readout on them before your first real test |

To rebuild this example's CSV: `python3 scripts/index.py reference/examples/example-campsites`.
