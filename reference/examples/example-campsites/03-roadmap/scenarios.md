# Scenarios

Made up (see `../README.md`). For each top row: what the change does to the whole funnel, before the test starts.

## RMA-FA2-01: Paywall headline by trip type

| Step | Today | Low | Expected | High | Source of today's number |
|---|---|---|---|---|---|
| Install to paywall view | 70% | 70% | 70% | 70% | `data/2026-12-funnel-export.csv` |
| Paywall view to trial | 6.0% | 6.2% | 6.7% | 7.2% | paywall tool, December |
| Trial to paid, day 8 | 41.2% | 39.5% | 40.5% | 41.2% | paywall tool, November trials |
| 30-day revenue per install | $0.62 | $0.62 | $0.68 | $0.75 | paywall tool |

Assumptions: the headline changes who starts a trial a little (more doubters convinced, so trial to paid may dip). The
expected line is +12% trials; copied into the row's `Scenario Lift`.

## RMA-FA4-01: Annual plan first

| Step | Today | Low | Expected | High | Source of today's number |
|---|---|---|---|---|---|
| Paywall view to trial | 6.9% | 6.3% | 6.9% | 7.1% | RMA-FA2-01's arm B, now shipped |
| Annual share of trials | 58% | 62% | 67% | 72% | paywall tool |
| Trial to paid, day 8 | 40.1% | 39.0% | 40.0% | 41.0% | paywall tool |

Assumptions: annual-first moves plan mix without costing trials. The low line shows the risk: trials fall more than the
mix gains.
