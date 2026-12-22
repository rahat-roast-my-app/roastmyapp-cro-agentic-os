# How the work runs here

## Two loops

**The outer loop, once per sprint (the five stage folders):**

1. **Audit** (`01-audit/`): where <App> loses money today, and how well the test loop works.
2. **Mine insights** (`02-insights/`): what users say and do, what competitors show, turned into signals and ideas.
3. **Rank** (`03-roadmap/`): the problem worth solving this period, the tests that could solve it, in order.
4. **Build and launch** (`04-experiments/`): one folder per test.
5. **Compound wins** (`05-learnings/`): every result written down, so the next round starts from what is known.

**The inner loop, once per test (inside a test folder):**

| Step | The question | File |
|---|---|---|
| Plan | Is it worth building, and what counts as a win before we see data? | `experiment.md` |
| QA | Does the test itself work, so it cannot fail silently? | `prelaunch-checklist.md` |
| Launch and monitor | Is the running test healthy, without reading the direction early? | `monitor-log.md` |
| Read | What did it do to the whole funnel, and which of the four outcomes is it? | `readout.md` |
| Share | Is it written down and shared, so it feeds the next round of ideas? | the Post in `readout.md`, `05-learnings/` |

A fixed cadence keeps the loop honest: two weeks from idea to shared result where traffic allows.

## The 11 focus areas

Every finding and every test belongs to exactly one:

| # | Focus area |
|---|---|
| FA1 | Visual ASO |
| FA2 | Onboarding funnel |
| FA3 | Paywall placements |
| FA4 | Pricing and offerings |
| FA5 | Paywall design |
| FA6 | Content and messaging |
| FA7 | Promotion offers |
| FA8 | Personalization |
| FA9 | Post-purchase UX |
| FA10 | Core feature UX |
| FA11 | Cancellation flow and retention offer |

Test IDs carry the area: RMA-FA2-01 is the first onboarding test. IDs never change and never get reused.

## The four gates

The human in the loop makes the final call. An agent drafts; a person decides the plan before building, a test going live and
how it is deployed (<App>'s written yes), a test's outcome and what ships, and the roadmap order. Everything else an agent may do and open as a pull request.

## The four outcomes

| Outcome | What to do |
|---|---|
| Win | Ship. Plan the next iteration if there is room. Say why it won. |
| Loss | Hypothesis or execution? Write what was learned and share it. |
| Inconclusive | Retest, execute differently, or a product call on the direction. Say which. |
| Contaminated | Something outside got in. Read it only if every arm was hit equally. |

Most tests lose. A loss written down is worth more than a win nobody can explain.
