# From survey results to signals

A survey result becomes a signal when one group of users says one thing loud
enough to move one surface. This file turns read rules into SIG-xx entries for
`visualize-signals` and RICE rows the framework scores.

## The five-step pass

1. **Check the floor.** Count completes per analysed segment against the target
   in the catalog. Below the floor, the result goes in as quotes only. No share,
   no chart, no confidence lift.
2. **Clean.** Drop duplicates by `uid`. Drop pricing respondents with
   inconsistent ladders (the script does this). Split structural non-payers
   (never pays for apps, only free apps) from the price analysis and report them
   as their own share.
3. **Cut by the properties on the URL.** Plan, country tier, tenure, job
   (SRV-06), channel (SRV-05). A finding invisible in the total and loud in one
   segment is usually the real signal.
4. **Apply the read rule.** Each catalog entry has one. A result clearing the
   rule is a signal. A result missing the rule goes on the "not a signal yet"
   page with the number it reached.
5. **Write the signal.** One per finding, in the format below.

## Signal format

| Field | Content |
|---|---|
| ID | SIG-xx, continuing the app's numbering |
| Finding | One sentence with the number. "41% of decliners say they are not sure what they get" |
| Figure | The chart: reason bars, price curve, MaxDiff scores, trend line |
| Evidence | n, segment, window, and 2 or 3 verbatims from the open text |
| Origin surface | Where the survey fired (paywall close, cancel tap, onboarding screen 3) |
| Destination surface | Where the fix lands (paywall headline, plan selector, first session) |
| Focus area | One primary FA from the catalog entry |
| Experiment | One test: the screen, the change, the primary metric, the guardrail |
| Source | SRV-xx, round, dates |

## Confidence in RICE

Survey data counts as primary research. It never raises the input level's
ceiling (L0 50%, L1 65%, L2 80%, L3 90%).

| Survey evidence | Confidence score inside the ceiling |
|---|---|
| Below the floor | Unchanged. Quotes only |
| At or above the floor, one segment | 2 |
| At or above the target, consistent across 2 or more segments or rounds | 3 |

Record the SRV-xx and n in the RICE row's evidence column.

## Common signal patterns

| Survey result | Signal | Experiment seeded |
|---|---|---|
| SRV-11 or SRV-12: comprehension answers above 25% | Paywall misread, not price resistance | FA5: plan row shows total charged and per-period price on one line, billing timeline |
| SRV-13: current price above the point of marginal expensiveness | Price outside the acceptable range | FA4: test the range edge against control |
| SRV-13: revenue-optimal price above current, comprehension clean | Price below willingness to pay | FA4: test revenue-optimal price, renewal as guardrail |
| SRV-14: revenue peak at a non-current price | Demand curve favours a different price | FA4: peak and next price up against control |
| SRV-15: top item missing from paywall | Headline sells the wrong benefit | FA6: headline built on the top item |
| SRV-16: lifetime above 25% | Lifetime demand unserved | FA4: lifetime plan test, yearly cannibalisation as guardrail |
| SRV-01: one reason above 30%, offer take under 10% | Wrong save for the reason | FA11: swap offer type on the branch |
| SRV-06 joined to revenue: job converting at half the average | Paywall talks past the job | FA8: job-matched paywall headline |
| SRV-21: one segment above 40% very disappointed | A loved segment inside a flat total | FA6 and FA8: target the segment's language and path |
| SRV-18: "not what I expected" above 20% | Store page promise gap | FA1: screenshots matching the first session |

## Reporting cadence

- Type 1: quarterly read. Trend lines, reason shares, a refreshed verbatim bank.
- Type 2: one read at close. Signals, then the next survey takes the slot.
- Every read ends with the signal list and the experiments seeded. A read with
  no signal says so and names what the next round changes.
