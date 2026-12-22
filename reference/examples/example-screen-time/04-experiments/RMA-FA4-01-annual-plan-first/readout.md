---
id: RMA-FA4-01
name: Annual plan first
focus_area: FA4 Pricing & offerings
funnel_stage: paywall
type: pricing
bet: run
idea_source: competitor research
start: 2027-02-15
end: 2027-03-21
outcome: loss
primary_metric: trial starts per paywall view
primary_result: 6.90% -> 6.21%, -0.69 points (95% range -1.13 to -0.25)
decision: stop
called_by: Sam, 2027-03-23
learning: Annual first raised the annual share but cost more trials than it moved; what competitors do is not proof it works here.
---

# Readout: Annual plan first (RMA-FA4-01)

Made-up numbers throughout (see `../../README.md`). The daily numbers are in `../../data/rma-fa4-01-daily.csv`.

## What we tested and why
Annual pre-selected and priced per month, as both competitors do, to move plan mix toward annual (`experiment.md`).

## What happened
| Metric | Control | B | Difference (range) | Against the decision rule |
|---|---|---|---|---|
| Primary: trial starts per view | 6.90% (1,690 of 24,490) | 6.21% (1,519 of 24,460) | -0.69 points (-1.13 to -0.25) | below zero: loss |
| Secondary: annual share of trials | 58% (980) | 71% (1,078) | +13 points | read only, the primary lost |
| Guardrail: trial to paid (day 8) | 40.1% | 39.4% | -0.7 points | inside the 3-point stop line |

## The whole funnel
B started 171 fewer trials, and 98 more annual ones. Annual trials earn more each, but the first renewals are a year
away, so the revenue case can't be read now. On trials, the number the rule was written on, B lost.

## The outcome
**Loss**, against the rule written on 2027-02-10. Hypothesis or execution? The execution was clean (A/A first, the split
held, events checked). The hypothesis was wrong for this app: people who start a trial to break a habit may not
yet want to commit to a year. That last part is a guess, not a finding: it goes to the idea board as a question for the next
survey, not as a fact.

## Next
- Keep monthly first. RMA-FA4-01 is closed; it is never rerun as it was.
- Idea board: ask members in the next survey when they decided on annual.
- RMA-FA3-01 (second schedule paywall) is next.

## Post

```text
RMA-FA4-01 Annual plan first: loss
What we tested and why: annual pre-selected and priced per month, as competitors do, to move plan mix to annual.
What happened: trial starts per paywall view 6.90% -> 6.21% (-0.69 points, range -1.13 to -0.25); annual share of trials 58% -> 71%.
Next: keep monthly first; ask members when they decide on annual; the second schedule paywall test is next.
Readout: 04-experiments/RMA-FA4-01-annual-plan-first/readout.md
```
