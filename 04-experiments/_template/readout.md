---
id: RMA-FA?-??
name: <short name>
focus_area: <FA number and name>
funnel_stage: <acquisition | onboarding | paywall | trial | renewal | cancellation>
type: <paywall | onboarding | pricing | content | ASO | lifecycle>
bet: <run | change>
idea_source: <best practice | gut feeling | user research | competitor research | data | past test>
start: <YYYY-MM-DD>
end: <YYYY-MM-DD>
outcome: <win | loss | inconclusive | contaminated>
primary_metric: <metric>
primary_result: <control value -> b value, difference with its range>
decision: <ship | iterate | retest | stop>
called_by: <name, date>
learning: <one plain sentence>
---

# Readout: <name> (RMA-FA?-??)

The header above is what `scripts/index.py` reads into `05-learnings/experiments.csv`. An agent drafts this file; the
outcome is called by the person named in `called_by`.

## What we tested and why
<one paragraph, link to experiment.md>

## What happened
| Metric | Control | B | Difference (range) | Against the decision rule |
|---|---|---|---|---|
| Primary | | | | |
| Secondary | | | | |
| Guardrail | | | | |

## The whole funnel
Install to paywall view, to trial, to paid, to 30-day revenue, per arm. A win on one step that loses revenue
downstream is a loss. For pricing and trial tests: the proxies read now (trial starts, conversion to paid, refunds,
day 1/7/30 cancellations, plan mix) and the renewals to watch two to three billing cycles on.

## The outcome
<win | loss | inconclusive | contaminated>, against the decision rule written in `experiment.md`.
- Win: do we know why it won, and does that match the hypothesis?
- Loss: was the hypothesis wrong, or the execution? Any hidden variable (something else that changed at the same time)?
- Inconclusive: retest, execute differently, or a product call on the direction. Say which.
- Contaminated: what got in, which arms it hit, what can still be read.

## Next
<the next test, or the iteration, with its roadmap ID; rows added, killed or rescored>

## Post
Copied as is to the team's results channel. Losses too.

```text
RMA-FA?-?? <name>: <win | loss | inconclusive | contaminated>
What we tested and why: <one or two sentences>
What happened: <real numbers, the primary and the guardrails>
Next: <one sentence>
Readout: <link to this file>
```
