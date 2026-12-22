# Experiment: <name> (RMA-FA?-??)

**App:** <App> · **Focus area:** <N, name> · **Date:** <YYYY-MM-DD>
**Owner:** <name> · **Target sprint:** <sprint> · **Bet:** run | change
**Idea source:** best practice | gut feeling | user research | competitor research | data | past test
**Roadmap row:** RMA-FA?-?? in `03-roadmap/roadmap.csv` · **Opportunity:** <from the opportunity tree>

Written before the test starts. Never edited after launch: a change after launch is a new test.

## Problem
The leak or opportunity: the metric against its benchmark, the signal (SIG-??) or the competitor pattern.

## Hypothesis
If we change <element> from <control> to <variant>, <primary metric> will <move>, because <insight: what users said or
did, or what the data shows, with its source>.

## What we will test
Control and each arm, concretely enough to build from (`spec.md`, `variants/`).

## What we will NOT test, and why
-

## Who qualifies
<new users only or existing too; platforms; countries; app version>

## Metrics
| Kind | Metric | Today | Minimum effect worth shipping / stop line |
|---|---|---|---|
| Primary (one) | | | |
| Secondary | | | |
| Guardrail | | | must not fall more than |

The primary metric sits in `01-audit/metrics-pyramid.md` and must lift the metric above it.

## Sample size and runtime
Traffic per day: · Minimum detectable effect: · Users per arm: · Days: · Planned read date:
(`test-design-calculator`; if longer than a month, say so here.)

## Implementation path
<paywall tool, remote config or app build; effort; events needed and whether they exist>

## Decision rule
- **Win, ship** if:
- **Loss** if:
- **Inconclusive** if: <and what then: retest, execute differently, or a product call on the direction>
- **Contaminated** if: <a sale, a seasonal peak, a traffic shift, an outage that hits the arms unequally>
- **Who calls it:** <name>. An agent drafts the readout; a person decides.

## Design check
After every review, does the design still answer the hypothesis? yes / no (if no, fix before launch)

## Go-live
<App>'s written yes: <who>, <date>, <where: Slack link, e-mail, pull request>.
