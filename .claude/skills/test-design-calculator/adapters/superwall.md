# test-design-calculator in Superwall

Read-only throughout. Tool names are the MCP's (prefix `mcp__Superwall__`); the CLI equivalent is in brackets.

## Stage 1: inputs

| Input | Where in Superwall |
|---|---|
| Eligible users a day at the trigger | `campaigns_counts` (`superwall campaigns counts <campaign>`) for an existing decision: distinct paywall viewers per treatment variant. Divide by the days it covers. For a trigger not routed yet: `get` `/v2/organizations/{organization_id}/query/schema/event-volume` (daily counts per event, last 30 days; the placement's event name). |
| Baseline rate (trial start, conversion) | `campaigns_audiences_readout` on the current decision's audience, `environment: PRODUCTION`: `trial_start_rate`, `conversion_rate` (columns as listed in the audit of 19 Dec 2026). Or `experiment-data-pull`'s SQL for new users only. |
| Revenue per install mean and sd | `experiment-data-pull`, its revenue histogram query, on a past cohort. |
| Trial length | `products_list` / `products_get` (`--project <id>`): the product's trial days. |

`query` (ClickHouse SQL) may create a ClickHouse user and role for the organization on its first call (its own
description says so). In a client's account, ask before the first call.

## Stage 7: launch-day counts

- `campaigns_counts` returns distinct paywall viewers per **treatment** variant per audience. Superwall's
  description: "Holdouts and assignments without a recorded view are excluded."
- The test's arms are treatments in the test's audience: pass their counts and planned shares, for example
  `--observed 4120,3985 --planned 50,50`. The sprint holdout is its own audience (first in the campaign), not part of
  this check.
- Fallback (a per-test holdout arm, no `rma_holdout` attribute): when the holdout arm is a treatment pointing at the
  pre-sprint paywall it is counted, so check all three (`--planned 45,45,10`). When it is a Superwall holdout variant
  (`paywall: null`) its count is unconfirmed as of 19 Dec 2026 (candidates: the holdout row of
  `campaigns_audiences_readout`, or `trigger_fire` events): check the treatments only and confirm the holdout's count on
  our own practice app (Superwall audit board B3) before relying on it, then write the answer here.
- Paywall viewers equal assigned users only when every assigned user sees the paywall at the same moment. For an
  onboarding built as a Superwall paywall this holds (opening the onboarding is the paywall open).
