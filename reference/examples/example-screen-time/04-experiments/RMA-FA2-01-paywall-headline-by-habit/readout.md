---
id: RMA-FA2-01
name: Paywall headline by habit
focus_area: FA2 Onboarding funnel
funnel_stage: paywall
type: paywall
bet: run
idea_source: user research
start: 2027-01-11
end: 2027-02-07
outcome: win
primary_metric: trial starts per paywall view
primary_result: 6.00% -> 6.90%, +0.90 points (95% range +0.41 to +1.39)
decision: ship
called_by: Sam, 2027-02-09
learning: Naming the habit the user wants to break on the paywall lifts trial starts; the doubt was "will it stop me", not price.
---

# Readout: Paywall headline by habit (RMA-FA2-01)

Made-up numbers throughout (see `../../README.md`). The daily numbers are in `../../data/rma-fa2-01-daily.csv`.

## What we tested and why
Users say what pulls them back to their phone in onboarding, then saw one headline for everyone. B named that habit on the
paywall
(`experiment.md`).

## What happened
| Metric | Control | B | Difference (range) | Against the decision rule |
|---|---|---|---|---|
| Primary: trial starts per view | 6.00% (1,176 of 19,600) | 6.90% (1,348 of 19,540) | +0.90 points (+0.41 to +1.39) | above zero: win |
| Secondary: day-8 revenue per install | $0.62 | $0.69 | +11% | read only |
| Guardrail: trial to paid (day 8) | 41.2% | 40.1% | -1.1 points | inside the 3-point stop line |
| Guardrail: refund rate | 3.1% | 3.3% | +0.2 points | inside the 1-point stop line |

## The whole funnel
Paywall views were the same in both arms (placement unchanged). Trials up 15% relative; trial to paid slightly lower,
inside the stop line, so paid users per view rose about 12%. Renewals of the January cohorts to watch in March and
April; the first annual renewals in January 2028.

## The outcome
**Win**, against the rule written on 2027-01-04. We know why: the lift was largest for social feed users (+21%), the group the
reviews named, which matches the hypothesis.

## Next
- Ship B to all iOS users; Android next sprint as RMA-FA2-03.
- RMA-FA2-02 (strict mode holding on the app they named) moves up: rescored Confidence 60 -> 70.
- RMA-FA4-01 starts from B as its control.

## Post

```text
RMA-FA2-01 Paywall headline by habit: win
What we tested and why: the paywall headline named the habit each user wants to break, because reviews said the block is too easy to skip.
What happened: trial starts per paywall view 6.00% -> 6.90% (+0.90 points, range +0.41 to +1.39); trial to paid and refunds inside their stop lines.
Next: ship on iOS, Android next sprint, then test showing strict mode at work.
Readout: 04-experiments/RMA-FA2-01-paywall-headline-by-habit/readout.md
```
