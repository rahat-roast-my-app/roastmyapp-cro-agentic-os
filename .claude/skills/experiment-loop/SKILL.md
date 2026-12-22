---
name: experiment-loop
description: Run the test program end to end so every test teaches something and wins add up - the loop of one test (plan, QA, launch, monitor, read, share), where ideas come from (inside-out and outside-in), the metrics pyramid, the opportunity tree, hypotheses that rest on an insight, run and change bets, scenarios, the experiment document written before the data, the four outcomes (win, loss, inconclusive, contaminated), reading the whole funnel, the experiment database, the eight costly mistakes, and where an agent helps and a person decides. Use when planning what to test next, writing an experiment document, scoring the team's loop, reviewing the idea board or the roadmap, reading the database for win rates, or finding out why a test failed. Trigger on experiment loop, test program, idea board, opportunity tree, experiment document, four outcomes, inconclusive, contaminated, run and change, snacking, win rate, costly mistakes, learnings.
---

# Experiment loop

From Roastmyapp.

The process layer of the test program. The other skills do the pieces: `mobile-app-monetization-cro-framework-by-roastmyapp`
(the 11 focus areas, RICE, the roadmap), `test-design-calculator` (size), `variant-qa` (QA), `experiment-launch` (live and
monitor), `experiment-data-pull` (numbers), `experiment-readout` (the call). This skill keeps the loop running so a
program learns from every test and never starts from scratch.

## The files this skill keeps

| File | What goes in |
|---|---|
| `01-audit/loop-score.md` | The team's score 1-5 per step of the loop, and the last five tests; the weakest step is where work starts |
| `01-audit/mistakes-check.md` | The eight costly mistakes (below), seen or not seen, with the evidence; rerun each quarter |
| `02-insights/idea-board.md` | One pitch per idea (problem, appetite, solution, rabbit holes, no-gos, source); a reply to each in the weekly sync |
| `03-roadmap/opportunity-tree.md` | Outcome > opportunities (each with its insight) > solutions > test IDs; a parking list |
| `03-roadmap/scenarios.md` | Each top row's effect on the whole funnel, low, expected, high |
| `04-experiments/<ID>-<slug>/` | The loop of one test, from `_template/` |
| `05-learnings/` | `experiments.csv` (built by `scripts/index.py`, never by hand) and `learnings.md` |

A filled example of a whole test: `reference/examples/`.

## The loop of one test

| Step | The question | File |
|---|---|---|
| Discover | Where do ideas worth testing come from? | `02-insights/` |
| Plan | Is it worth building, and what counts as a win before we see data? | `experiment.md` |
| QA | Does the test itself work, so it cannot fail silently? | `prelaunch-checklist.md` |
| Monitor | Is the running test healthy, without reading the direction early? | `monitor-log.md` |
| Read | What did it do to the whole funnel, and which outcome is it? | `readout.md` |
| Share | Is it written down and shared, so it feeds the next ideas? | the Post in `readout.md`, `05-learnings/` |

Run it on a fixed cadence, about two weeks from idea to shared result where traffic allows. With low traffic, ask
whether an A/B test is needed at all; without one, still log and read every change.

## Discover: two lenses

- **Inside-out:** the app's own data (funnel, metrics pyramid, segments), its users (surveys, interviews, tickets,
  reviews), past tests, the team (the idea board).
- **Outside-in:** competitors (direct, indirect, and a data-driven leader from another category), communities and
  forums, public reports, peers.
- Someone owns the whole funnel, ad to renewal; problems hide between teams. Segment (platform, plan length, country)
  before concluding anything.

## Plan: the problem first, the decision written first

- Start from the problem: map ideas onto the opportunity tree. Good ideas that do not serve this period's outcome go to
  the parking list.
- Every hypothesis rests on an insight: "If we change X, metric Y moves, because of evidence Z." Evidence is something
  users said or did, or something in the data. "Because it usually works" is not an insight.
- Protect the design: reviews can drift a test until it no longer answers its hypothesis. Check before launch.
- Rank with RICE and a full-funnel scenario. Watch for snacking: a sprint of small, safe tests that never moves revenue.
  Expect a winner's lift to shrink after rollout.
- Mix run bets (iterations on what works) and change bets (a different approach). Only change bets get past a local
  maximum.
- Write `experiment.md` before any build: metrics with stop lines, sample size and runtime, and the rule for all four
  outcomes. Most tests lose; without the rule, every result becomes a negotiation.

## QA and monitor

- A broken setup that runs two weeks looks like a losing variant. `prelaunch-checklist.md` before launch, the health
  check on launch day.
- An A/A test first when time allows: same experience in both arms, the split and events must come out equal.
- First days: the split is even and event volumes look right. Set alerts on the guardrails. Log anything outside the
  test (a sale, a season, an outage, a change in paid campaigns) and whether it hit the arms equally.
- Never read the direction early. Stop early only when a guardrail crosses its stop line (after reading the drop-offs
  step by step) or a health check fails.

## Read: four outcomes, the whole funnel

| Outcome | What to do |
|---|---|
| **Win** | Ship. Plan the next iteration if there is room. Share it. Do we know why it won, and does that match the hypothesis? |
| **Loss** | Was the hypothesis wrong, or the execution? Write what was learned and share it. |
| **Inconclusive** | Not enough data, or the primary barely moved. Retest, execute differently, or make a product call on the direction; say which. |
| **Contaminated** | Something outside got in. Read it only if every arm was hit equally; never conclude on traffic of a different quality. |

- A win on one metric can be a loss: a paywall that lifts trial starts while purchases fall is a loss. Every change must
  lift the metric above it in the pyramid.
- Pricing, plans and trial changes have effects you see later: read trial starts, conversion to paid, refunds, day
  1/7/30 cancellations and plan mix now; watch renewals two to three billing cycles on.
- Before blaming the hypothesis, look for a hidden variable: something else that changed at the same time. A painted
  door test reads interest, not buying.

## Share: the database closes the loop

- Every result, losses first, goes to the results channel as the Post at the end of `readout.md`.
- One database: `05-learnings/experiments.csv`, built from every readout header by `scripts/index.py`. Fill every header
  field; an agent reading half-filled entries is confidently wrong.
- Each quarter, read it by focus area, funnel stage and idea source: the win rate, the areas tested too often, the big
  bets missing.

## The eight costly mistakes

1. Optimizing in the wrong order, for a problem that does not exist (pricing tests when few users reach the paywall:
   raise exposure first).
2. No decision rule written before launch.
3. Parallel tests on the same users without accounting for the overlap.
4. Victory declared on a top-of-funnel metric without checking revenue downstream.
5. Results not written down in one shared, searchable place.
6. Circular hypotheses and compromised designs waved through to avoid conflict.
7. The wrong research method for the audience.
8. Silent setup failures read as losing variants.

## Where an agent helps, and where a person decides

- **An agent does:** collecting, de-duplicating, tagging and summarizing feedback, reviews, threads, competitor screens,
  public reports and funnel data; release monitoring; patterns across the database; drafts of every file above.
- **A person decides, at four gates:** the plan before building, a test going live (the written yes in
  `experiment.md`), the outcome, the roadmap order. Choosing which problem matters and judging an insight stay human.
- Keep the pauses where someone says no or asks "what if". Agent ideas go on the idea board marked "agent", each with
  its source, and stay there until a person moves them.

## Learned

- (none yet)
