# Output modes

Default to the internal brief. Switch to the client spec when the request
names a client in a sending context, asks for something to send or share, or
says client version.

Both modes follow the project writing rules: plain words, short sentences,
active voice, no em dashes.

## Internal brief

For RoastMyApp. Dense, method-first.

```
SURVEY BRIEF · [App] · [SRV-xx, SRV-xx]
Date · Input level · Analyst

1. Why now
   The leak or VoC theme, with the number. Focus area.

2. Surveys selected
   Per survey: ID, type, route, trigger, exclusions, wording (verbatim from
   the catalog, app name filled in), options and shuffle rule.

3. Decision and read rule (Type 2)
   The decision. The rule. Target n per segment. Window. Volume math from
   scripts/sample_size.py.

4. Properties
   URL or session properties passed. Cuts planned.

5. Analysis
   Script commands. Segments to split. Structural non-payer handling.

6. Signals expected
   The SIG patterns this round settles, with the experiment each seeds.

7. Risks
   Sampling bias, policy, privacy, minors, translation.
```

## Client spec

For the founder. Outcome-first. Every method term gets one plain sentence the
first time it appears. Export through `save-as-pdf`.

```
[App] · [Survey name]

What you learn
   One paragraph. The question the survey answers and the decision it unlocks.

What to build
   Route, trigger, where it shows, who sees it, how often. Screens in order,
   exact wording.

How long and how many
   Target answers, window, and why this number.

What happens next
   The read rule in plain words: "If more than 40% say X, we test Y first."

What it costs you
   Build effort. Anything shipped once and reused by future surveys.
```

## Rules for both

- Exact wording from the catalog, never paraphrased. Fill [app] and [price].
- Name the SRV-xx in the internal brief. In the client spec, name the survey in
  words and put the ID in the footer.
- State the type. Type 1 says "permanent". Type 2 states the window and close
  rule.
- Every Type 2 survey carries its read rule. No read rule, no survey.
