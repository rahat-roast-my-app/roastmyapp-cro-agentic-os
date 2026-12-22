# Experiment: Annual plan first (RMA-FA4-01)

**App:** Example Screen Time (anonymous, sample data) · **Focus area:** 4, Pricing & offerings · **Date:** 2027-02-10
**Owner:** Sam (growth PM) · **Target sprint:** February 2027, sprint 2 · **Bet:** run
**Idea source:** competitor research
**Roadmap row:** RMA-FA4-01 in `03-roadmap/roadmap.csv` · **Opportunity:** annual is a second tap

Written before the test starts. Never edited after launch.

## Problem
The paywall pre-selects monthly; annual is a second tap. Annual is still 64% of revenue, and annual leads plan mix in Health &
Fitness [RC p24]. Both competitors checked pre-select annual and show its price per month (SIG-05).

## Hypothesis
If annual is pre-selected and shown as its price per month, the annual share of trials will rise without fewer trials
overall, because the price per month makes a year look
close to the monthly plan (SIG-05).

## What we will test
- Control: the paywall as shipped after RMA-FA2-01 (headline by habit), monthly pre-selected.
- B: the same paywall with annual pre-selected, its price shown per month, monthly second.

## What we will NOT test, and why
- Prices themselves, the trial length: one change at a time.

## Who qualifies
New US iOS users who finish onboarding, app version 3.2 and later.

## Metrics
| Kind | Metric | Today | Minimum effect worth shipping / stop line |
|---|---|---|---|
| Primary (one) | Trial starts per paywall view | 6.9% | B must not be lower (95% range below zero = loss) |
| Secondary | Annual share of trials | 58% | +10 points worth shipping, if the primary holds |
| Guardrail | Trial to paid (day 8) | 40.1% | must not fall more than 3 points |

## Sample size and runtime
Traffic per day: 1,400 paywall views · Minimum detectable effect: 10% relative on the primary · Users per arm: 20,200 ·
Days: 35 (five full weeks; 29 needed) · Planned read date: 2027-03-22. (`test-design-calculator`, 80% power, 5%
two-sided.)

## Implementation path
Paywall tool only: plan order and the pre-selected plan. No app release. Effort 2.

## Decision rule
- **Win, ship** if trial starts per view are not lower (range includes or is above zero) and annual share rises 10
  points or more, no guardrail crossed.
- **Loss** if trial starts per view are lower with the 95% range below zero, or a guardrail crosses its stop line.
- **Inconclusive** if trial starts hold but annual share rises less than 10 points: keep control.
- **Contaminated** if a sale or a price change hits one arm, or the split drifts past 49/51.
- **Who calls it:** Sam. The agent drafts the readout.

## Design check
No change after review.

## Go-live
Written yes: Alex (head of product), 2027-02-14, pull request #21 comment.
