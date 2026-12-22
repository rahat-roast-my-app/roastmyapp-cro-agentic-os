---
name: test-design-calculator
description: Plans an A/B test before launch and checks its split on launch day, with a stdlib Python script. Works out the users and days a paywall, onboarding or pricing test needs (two-proportion sample size from a baseline rate and the smallest effect worth finding, a revenue-per-install size from a standard deviation, split and holdout included), prints the readout dates experiment-readout uses, and runs the sample ratio check (chi-square on users per arm against the planned split). Also sets the overlap policy for tests running at the same time and the stopping rule. Use before any test goes to experiment-launch, when a client asks how long a test must run or how many users it needs, and on launch day. Trigger on sample size, how long should the test run, minimum detectable effect, MDE, power, test duration, is the split even, sample ratio mismatch, SRM, chi-square, can we stop the test, two tests at once, overlapping tests, holdout size.
---

# Test design calculator

Turns a designed test into a plan with numbers: users per arm, days to run, readout dates, and the launch-day split
check. It sits between the skills that design a test (`paywall-variant-builder`, `onboarding-experiment-generator`,
`pricing-test`, `onboarding-signal-questions`) and `experiment-launch`, which writes the plan into the tool. On launch
day `experiment-launch` comes back here for the sample ratio check; `experiment-readout` repeats it at every read.

Superwall has no sample size, power or stopping rule in its skills or API (audit of 19 Dec 2026); this skill is ours.

## Stages

### 1. Collect the inputs

- **In:** the test card from the design skill (control, arms, primary metric, decision rule); the trigger's numbers
  from the tool or `experiment-data-pull` (baseline rate of the primary metric, eligible users a day reaching the
  trigger, trial length); for a revenue test, the mean and standard deviation of revenue per install from a past cohort.
- **Out:** the inputs block at the top of `plan.md` in the test folder
  (`04-experiments/<ID>-<slug>/plan.md`).
- **Check:** every number has its source and date; the baseline is from new users at this trigger, not the whole app;
  eligible users a day is the count that reaches the trigger, not installs (unless the trigger is the first screen).

### 2. Choose the smallest effect worth finding

- **In:** the baseline; what the client can act on.
- **Out:** one relative effect (for example 0.15 = 15% up) with the reason in one line.
- **Check:** the effect is one the business would ship for, and it is plausible for the change (a button colour is
  not a 30% change; a new paywall structure can be). If the plan needs more than 8 weeks, the answer is a bigger
  change, a busier trigger or fewer arms, never a smaller effect chosen to make the numbers fit.

### 3. Size the test

- **In:** stages 1-2; the test's split (fixed, for example `50,50`). The sprint holdout is not an arm of the test: it
  is one audience above every sprint decision (`experiment-launch` stage 5), so `--sprint-holdout 10` takes its share
  off the daily users. Only when the app cannot set the holdout attribute: a 10% holdout arm in the test
  (`--split 45,45,10 --holdout-arm`), and the plan says "program lift not measured".
- **Out:** the script's output pasted into `plan.md`: users per arm, eligible users in total, days, readout dates.
- **Check:** run it, don't estimate:

```bash
python3 scripts/test_design.py size --baseline 0.04 --mde 0.15 --split 50,50 \
    --daily 900 --sprint-holdout 10 --start 2027-01-11 --trial-days 7
python3 scripts/test_design.py revenue --mean 0.38 --sd 2.9 --mde 0.15 --split 50,50 --daily 900 --sprint-holdout 10
```

  Defaults: alpha 0.05 two-sided, power 0.8. Three or more test arms: add `--bonferroni`. Enrolment runs whole weeks
  and at least 14 days (the cohort rule of `experiment-readout`). Sample output: [examples/sample-output.md](examples/sample-output.md).

### 4. Size by the number that decides

- **In:** the decision rule.
- **Out:** which size governs the plan, written in `plan.md`.
- **Check:** predicted LTV per install decides by default (`experiment-readout`); revenue per install is its sizing
  stand-in (early check at day trial length + 1, proof at day 35). Size it with `revenue` when a past cohort gives its standard deviation, and the conversion metric behind it
  (trial start or purchase per user) with `size`; the plan follows the larger. Only when `revenue` shows revenue per
  install cannot reach its sample within 8 weeks: test a bigger change, or take the exception of `experiment-readout`
  section 3 (a conversion metric decides, agreed with the client in writing before launch and written into the test's
  notes, revenue per install a must-not-be-worse guardrail). Write it in `plan.md` as "Exception: <the `revenue`
  line that shows it>". Detail: [references/revenue-overlap-stopping.md](references/revenue-overlap-stopping.md).

### 5. Set the overlap policy

- **In:** every other test planned or running in the app (the client's `experiments/` folder, the tool's live
  decisions).
- **Out:** one line per other test in `plan.md`: separate trigger, mutually exclusive audience, or wait.
- **Check:** never two tests on the same decision (the same trigger and audience); tests on different triggers may
  overlap only when neither changes who reaches the other's trigger; an onboarding test and a first-paywall test on
  the same new users run one after the other, unless their audiences exclude each other.

### 6. Fix the stopping rule

- **In:** stage 3's dates.
- **Out:** in `plan.md`: "Stop only at <date> or <users per arm>, whichever comes later. Early looks inform; they do not
  decide."
- **Check:** the call date matches `experiment-readout`'s timing (start + enrolment + trial length + 3 days); the only
  early stops allowed are a broken split, a bug, or a guardrail clearly worse (refunds, surprise-charge reviews).
  Before a guardrail stop, read the drop-offs step by step to see which step causes it. `plan.md` also lists the
  contamination to log while it runs: traffic spikes, a season starting, third-party outages, holidays, a change in the
  acquisition mix. Size the expected effect knowing a winner's lift usually shrinks after rollout (`experiment-loop`).

### 7. Launch-day sample ratio check

- **In:** users per arm from the tool, 24-48 hours after launch, same moment for all arms (adapter).
- **Out:** the script's verdict in the dated launch file of `experiment-launch`.
- **Check:**

```bash
python3 scripts/test_design.py srm --observed 4120,3985 --planned 50,50
```

  One rule everywhere (the same as `experiment-readout`): `OK` (p ≥ 0.01) carry on; `BROKEN` (p < 0.01) the split is
  broken: stop, find the cause, restart as a new test with a new start date. Exit codes 0 / 2 let a script act on it.
  In a client repo of the round-2 shape the verdict is also the first line of the test folder's `monitor-log.md`, and
  the sample size and read date go into its `experiment.md`.

## Tools

The script needs no tool. Where the inputs and the launch-day counts come from in each tool: [adapters/superwall.md](adapters/superwall.md).
Other tools: take the same numbers by hand and write their adapter after.

## Rules

- Every test has a written plan before launch: effect, users per arm, days, readout dates, overlap, stopping rule.
- The script's numbers go into `plan.md` as printed; no rounding down to fit a calendar.
- No peeking decisions. A tool's live chance-to-win, badge or AI verdict is never a reason to stop.
- The sprint holdout is never an arm of a test and never compared with one arm; it is read once, as program lift, at
  day 35 of its 30-day cohort (`experiment-data-pull` stage 8).
- A broken split is a stop, not a footnote.

## Learned

- (none yet)
