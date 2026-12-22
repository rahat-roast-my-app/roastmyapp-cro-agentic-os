# Sample output (a fictional meditation app)

All inputs are invented for the example: a fictional meditation app, a paywall at the end of onboarding, 4% of new
users start a trial there today, about 900 new users a day reach it, 7-day trial. The sprint holdout (10% of new
installs, one audience above every sprint decision, `experiment-launch`) sits outside the test, so the test splits the
rest 50 / 50.

## Self-test

```text
$ python3 scripts/test_design.py --self-test
PASS two proportions 10% -> 12%: 3841
PASS two proportions 5% -> 6%: 8158
PASS two means sd 1 delta 0.2: 393
PASS chi2 sf df1: 0.05001
PASS chi2 sf df2: 0.05001
PASS chi2 sf large chi: 1.0655090334255846e-08
PASS srm exact: 1.0
PASS srm broken: 6.33e-05
PASS srm broken below 0.01: 0.00511
PASS srm ok above 0.01: 0.0455
PASS call date: 2027-02-04
PASS program lift read: 2027-03-17
self-test passed
```

## Size a trial-start test (15% relative lift worth finding)

```text
$ python3 scripts/test_design.py size --baseline 0.04 --mde 0.15 --split 50,50 --daily 900 --sprint-holdout 10 --start 2027-01-11 --trial-days 7
Conversion test: baseline 0.0400 -> 0.0460 (relative effect 0.15), alpha 0.05 two-sided, power 0.8, split 50,50
  arm 1 vs control: control 17,943 users, arm 1 17,943 users
  eligible users needed in total (all arms): 35,886
  sprint holdout 10% of new installs sits outside the test: 900 a day at the trigger -> 810 a day in the test (a floor: after day 30 none join the holdout)
  at 810 eligible users a day: 45 days; run full weeks, at least 14 days -> enrol for 49 days
  enrolment ends (last install day + 1): 2027-03-01
  early look (first trials end): 2027-01-18
  the call (day 8 revenue per install, matured): 2027-03-11
  proof (day 35 revenue per install, last cohort day + 35): 2027-04-05
```

Reading: 49 days is within the 8-week limit, so the plan stands. The call is 11 March, the proof 5 April.

## Check the revenue number behind it

```text
$ python3 scripts/test_design.py revenue --mean 0.38 --sd 2.9 --mde 0.15 --split 50,50 --daily 900 --sprint-holdout 10
Revenue per install test: mean 0.38, sd 2.9, effect 0.057 (relative 0.15), alpha 0.05, power 0.8, split 50,50
  (normal approximation; revenue is skewed, so treat this as a floor and read with the readout's bootstrap)
  arm 1 vs control: control 40,634 users, arm 1 40,634 users
  eligible users needed in total (all arms): 81,268
  sprint holdout 10% of new installs sits outside the test: 900 a day at the trigger -> 810 a day in the test (a floor: after day 30 none join the holdout)
  at 810 eligible users a day: 101 days; run full weeks, at least 14 days -> enrol for 105 days
  WARNING: more than 8 weeks. Test a bigger change (larger effect), a higher-traffic trigger, or fewer arms; do not plan to stop early.
```

Reading: revenue per install at a 15% effect needs 105 days at this traffic, past the 8-week limit. Two honest options
go to the client before launch: test a bigger change, or take the exception of `experiment-readout` section 3: trial
starts per install decide, agreed with the client in writing before launch and written into the test's notes, with
revenue per install at day 8 as a must-not-be-worse guardrail. `plan.md` then carries the line "Exception: revenue per
install needs 105 days at 810 a day (test-design-calculator, <date>)".

## Launch-day sample ratio check (the test's two arms)

```text
$ python3 scripts/test_design.py srm --observed 4120,3985 --planned 50,50
Sample ratio check: observed [4120, 3985], planned [50.0, 50.0]
  arm 0: observed 4,120, expected 4,052, off by +1.7%
  arm 1: observed 3,985, expected 4,052, off by -1.7%
  chi-square 2.249, df 1, p = 0.134
  OK: the split matches the plan
```

## A broken split

```text
$ python3 scripts/test_design.py srm --observed 4410,3990 --planned 50,50
Sample ratio check: observed [4410, 3990], planned [50.0, 50.0]
  arm 0: observed 4,410, expected 4,200, off by +5.0%
  arm 1: observed 3,990, expected 4,200, off by -5.0%
  chi-square 21.000, df 1, p = 4.59e-06
  BROKEN (p < 0.01): stop, find the cause, do not read any result
```

Reading: stop. One rule everywhere: p < 0.01 is a broken split. Typical causes: a variant that crashes or fails to load
products, an audience rule that only one arm can match, a weight changed after launch, a reset of assignments.
