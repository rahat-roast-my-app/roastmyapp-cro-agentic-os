# Practice data

Sample data (see `../README.md`). Small exports in the shape a paywall tool gives, to try a readout before a real test.
The totals match the two readouts exactly.

| File | What | Columns |
|---|---|---|
| `2026-12-funnel-export.csv` | December 2026 funnel by habit, US iOS | installs, onboarding complete, paywall views, trial starts |
| `rma-fa2-01-daily.csv` | RMA-FA2-01, per day and arm, 28 days | paywall views, trial starts |
| `rma-fa4-01-daily.csv` | RMA-FA4-01, per day and arm, 35 days | paywall views, trial starts, annual trials |

Try it: ask your agent "Read out RMA-FA2-01 from `reference/examples/example-screen-time/data/rma-fa2-01-daily.csv` with
the `experiment-readout` skill", then compare its answer with `../04-experiments/RMA-FA2-01-paywall-headline-by-habit/readout.md`.

In a real repo, raw exports go in the root `data/`, in a dated folder, and are never edited.
