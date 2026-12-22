# Revenue tests, overlapping tests, and when to stop

## Revenue per install tests

- Predicted day-180 LTV per install decides (`experiment-readout`, `pltv.py`); revenue per install is what we size on,
  its early check at day trial length + 1 (8 for a 7-day trial) and its proof at day 35. The one exception, its section 3: when it cannot reach its sample within 8 weeks, a
  conversion metric agreed in writing before launch decides and revenue per install is a must-not-be-worse guardrail. Most installs
  pay nothing and a few pay a lot, so its variance is far higher than a conversion rate's. Expect it to need several
  times the users of the trial-start rate behind it.
- Get the standard deviation from a past cohort at the same trigger: `experiment-data-pull` writes revenue per install
  as a histogram (value, installs); sd = sqrt(sum(n·(x − mean)²) / (N − 1)). No past cohort: plan on the conversion
  metric and say the revenue read is a guardrail.
- The script's `revenue` command uses a normal approximation. With skewed revenue it is a floor, not a promise. The
  readout's bootstrap (10,000 resamples of installs) gives the range that is quoted.
- Run at least one full weekly cycle, and enrol in whole weeks: weekday and weekend users buy differently.
- Annual plans charge once up front, monthly plans keep renewing: a test that shifts plan mix needs the day-35 proof and
  the month-6 and month-12 rechecks of `experiment-readout` before anyone calls the money final.

## Arms that sell differently

One arm sells up front, the other a free trial: plan on revenue per install, not trial starts. The trial arm's money
lands after the trial; the call date already waits trial length + 3 days. The breakeven trial-to-paid formula is in
`experiment-readout`.

## Overlap policy

| Situation | Policy |
|---|---|
| Two ideas for the same decision (same trigger, same audience) | Never at once. One test with more arms, or one after the other. |
| Different triggers, independent (a settings upgrade paywall and a feature gate) | May overlap. Note both in each plan. |
| One test changes who reaches the other's trigger (onboarding test + first paywall test) | One after the other, or mutually exclusive audiences (for example by a stable attribute bucket). |
| Personalised audiences on the same trigger (answers to a signal question) | Fine: each audience is its own test; first match wins, so the order is part of the plan. |
| Sprint holdout | One stable attribute `rma_holdout`, set by the app in sprint week 1 (true for a random 10% of new installs in the sprint's first 30 days, never changed). The first audience of every sprint decision matches it and shows the pre-sprint experience, so holdout users are in no test. Tests split the rest. No developer to set it: a 10% holdout arm per test, and "program lift not measured". |

## When to stop

- Stop at the planned users per arm or the planned date, whichever comes later. Not before.
- Early looks are for questions and bugs. A range that crosses zero at an early look says nothing.
- Allowed early stops: broken split (sample ratio check p < 0.01, the same line as `experiment-readout`), a bug in a variant, a guardrail clearly worse
  (refunds, auto-renew off in 48 hours, surprise-charge reviews; their range excludes zero in the bad direction).
- A test that reaches its date short of users: extend once, to the size the plan needs, and write the new date in
  `plan.md`. Still short: read it as "not decided" and plan a bigger change.
- Never change a running test's split, arms or rules to "help" it; that is a new test with a new start date
  (`experiment-launch`).
- After a winner is called, an auto-shifting split (bandit) may take over for that decision; it is not a test any more.
