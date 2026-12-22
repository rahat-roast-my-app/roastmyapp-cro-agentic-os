# Experiment: Paywall headline by goal (RMA-FA2-01)

**App:** Example Meditation (made up) · **Focus area:** 2, Onboarding funnel · **Date:** 2027-01-04
**Owner:** Sam (growth PM) · **Target sprint:** January 2027, sprint 1 · **Bet:** run
**Idea source:** user research
**Roadmap row:** RMA-FA2-01 in `03-roadmap/roadmap.csv` · **Opportunity:** "I can't tell if this is for my problem"

Written before the test starts. Never edited after launch: a change after launch is a new test.

## Problem
Onboarding asks each new user their goal (sleep, stress, focus), then shows one paywall headline to everyone ("Unlock
your full practice"). Paywall view to trial is 6.0% (iOS, December), below the 8% the app reached a year ago with a
narrower audience. SIG-03: 38 of 300 recent one- and two-star reviews say the app "isn't for" their problem, most of them
sleep.

## Hypothesis
If we change the paywall headline from one line for everyone to a line that names the goal the user just picked, trial
starts per paywall view will rise, because users who named a goal and then see a generic promise doubt the app solves
their problem (SIG-03, and 9 of 12 session recordings scroll the paywall looking for their goal).

## What we will test
- Control: today's paywall, headline "Unlock your full practice".
- B: the same paywall; only the headline and the line under it change by goal (`spec.md`).

## What we will NOT test, and why
- Prices, plans, the trial length: a pricing change would hide what the headline did.
- Different images per goal: a second change; it is RMA-FA2-02 if B wins.

## Who qualifies
New iOS users who finish onboarding, all countries, app version 5.4 and later. Android waits for the result.

## Metrics
| Kind | Metric | Today | Minimum effect worth shipping / stop line |
|---|---|---|---|
| Primary (one) | Trial starts per paywall view | 6.0% | +12% relative (6.72%) |
| Secondary | Day-8 revenue per install | $0.62 | read, not decided on |
| Guardrail | Trial to paid (day 8) | 41.2% | must not fall more than 3 points |
| Guardrail | Refund rate | 2.1% | must not rise more than 1 point |

The primary sits under "new payers per month" in `01-audit/metrics-pyramid.md`.

## Sample size and runtime
Traffic per day: 1,400 paywall views · Minimum detectable effect: +12% relative · Users per arm: 18,100 · Days: 28 (four
full weeks) · Planned read date: 2027-02-08. (`test-design-calculator`, 80% power, 5% two-sided.)

## Implementation path
Paywall tool only: a text variable per goal; the goal is already sent as a user attribute. No app release. Effort 2.

## Decision rule
- **Win, ship** if trial starts per view are higher in B with the 95% range above zero, and no guardrail crosses its
  stop line.
- **Loss** if B is lower with the 95% range below zero, or a guardrail crosses its stop line.
- **Inconclusive** if the range includes zero at the planned date: keep control, and test the stronger version
  (headline and image) as RMA-FA2-02.
- **Contaminated** if a sale, a press mention or a paid campaign change hits one arm more than the other, or the split
  drifts past 49/51.
- **Who calls it:** Sam. The agent drafts the readout.

## Design check
After the brand review changed "Sleep better tonight" to "Fall asleep faster", does the design still answer the
hypothesis? yes: it still names the goal the user picked.

## Go-live
Written yes: Alex (head of product), 2027-01-10, pull request #14 comment.
