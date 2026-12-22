# Experiment: Paywall headline by habit (RMA-FA2-01)

**App:** Example Screen Time (anonymous, sample data) · **Focus area:** 2, Onboarding funnel · **Date:** 2027-01-04
**Owner:** Sam (growth PM) · **Target sprint:** January 2027, sprint 1 · **Bet:** run
**Idea source:** user research
**Roadmap row:** RMA-FA2-01 in `03-roadmap/roadmap.csv` · **Opportunity:** "Too easy to skip"

Written before the test starts. Never edited after launch: a change after launch is a new test.

## Problem
Onboarding asks each new user what pulls them back to their phone (social feeds, short videos, games), then shows one
paywall headline to everyone ("Unlock every feature"). Paywall view to trial is 6.0% (iOS, December), below the US median of 6.94% [AP 1.4], and social feed users, the largest group, convert worst (5.1%). SIG-01: 38 of 300 one- and two-star reviews say the block is too easy to skip.

## Hypothesis
If we change the paywall headline from one line for everyone to a line that names the habit they want to break, trial starts per
paywall view will rise, because users who just told us what they can't stop opening and then see a generic promise doubt the app will stop them (SIG-01;
29% of members say "not sure it will really stop me" almost stopped them, survey question 2).

## What we will test
- Control: today's paywall, headline "Unlock every feature".
- B: the same paywall; only the headline and the line under it change by habit (`spec.md`).

## What we will NOT test, and why
- Prices, plans, the trial length: a pricing change would hide what the headline did (that is RMA-FA4-01).
- A strict mode demo per habit: a second change; it is RMA-FA2-02 if B wins.

## Who qualifies
New iOS users who finish onboarding, US, app version 3.2 and later. Android waits for the result.

## Metrics
| Kind | Metric | Today | Minimum effect worth shipping / stop line |
|---|---|---|---|
| Primary (one) | Trial starts per paywall view | 6.0% | +12% relative (6.72%) |
| Secondary | Day-8 revenue per install | $0.62 | read, not decided on |
| Guardrail | Trial to paid (day 8) | 41.2% | must not fall more than 3 points |
| Guardrail | Refund rate | 3.1% | must not rise more than 1 point |

The primary sits under "new payers per month" in `01-audit/metrics-pyramid.md`.

## Sample size and runtime
Traffic per day: 1,400 paywall views (US iOS) · Minimum detectable effect: +12% relative · Users per arm:
18,100 · Days: 28 (four full weeks) · Planned read date: 2027-02-08. (`test-design-calculator`, 80% power, 5% two-sided.)

## Implementation path
Paywall tool only: a text variable per habit; `habit` is already sent as a user attribute. No app release.
Effort 2.

## Decision rule
- **Win, ship** if trial starts per view are higher in B with the 95% range above zero, and no guardrail crosses its
  stop line.
- **Loss** if B is lower with the 95% range below zero, or a guardrail crosses its stop line.
- **Inconclusive** if the range includes zero at the planned date: keep control, and test the stronger version
  (headline and demo) as RMA-FA2-02.
- **Contaminated** if a sale, a press mention or a paid campaign change hits one arm more than the other, or the split
  drifts past 49/51.
- **Who calls it:** Sam. The agent drafts the readout.

## Design check
After the brand review changed "Block the feeds" to "Block the feeds you can't stop opening", does the design still answer
the hypothesis? yes: it still names the habit.

## Go-live
Written yes: Alex (head of product), 2027-01-10, pull request #14 comment.
