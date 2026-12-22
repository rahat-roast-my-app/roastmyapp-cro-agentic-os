# Surveys

27 surveys a subscription app can run live in the `survey-inventory` skill (`.claude/skills/survey-inventory/`): the ones
you ship once and keep (Type 1, such as the cancellation survey) and the ones you run now and then (Type 2), each with
its exact wording, its trigger, the sample it needs and how its answers become signals. It also has four scripts for
pricing research: Van Westendorp, Gabor-Granger, MaxDiff and sample size. Ask your agent: "Which survey should we run
next, and where in the app?"

A survey you run goes in `02-insights/studies/<YYYY-MM-DD>-<topic>/`, answers without personal data.
