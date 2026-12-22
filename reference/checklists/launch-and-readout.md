# Launch and readout

The same checks as the test template (`04-experiments/_template/`), on one page.

## Before launch

Every box ticked, with who and when, before the go-live yes is asked for. A broken setup that runs two weeks looks
like a losing variant.

## The design
- [ ] The design, after every review, still answers the hypothesis in `experiment.md`
- [ ] Every arm built as `spec.md` says, on real devices

## Each arm (`variant-qa`)
- [ ] Worst-case content: longest language, largest Dynamic Type, smallest screen
- [ ] Prices and trial dates correct in every storefront tested, Asian markets included
- [ ] Slow connection: the paywall still renders; products load trial-eligible and not
- [ ] Empty states: timer runs out, content fails to load
- [ ] VoiceOver reads every control; tap targets 44 x 44 pt

## The setup
- [ ] Only the intended audience enters; holdout first where there is one
- [ ] Every analysed event fires in every arm (except events that exist in one arm only)
- [ ] An A/A test ran first, or there was no time and that is written here: <why>
- [ ] Sandbox purchase in every arm
- [ ] No other test runs on the same users, or the overlap is written in `experiment.md`

## Launch day
- [ ] Health check booked for the first 24 to 48 hours (`monitor-log.md`)

## At the readout

- [ ] Read at the planned date, not before; no early stop without a guardrail or a failed health check
- [ ] The split held (49/51 or closer) and every analysed event fired in every arm
- [ ] The primary metric against the decision rule written in `experiment.md`, with its 95% range
- [ ] The whole funnel per arm: install to paywall view, to trial, to paid, to 30-day revenue
- [ ] Guardrails against their stop lines; refunds and day-0 cancellations for pricing and trial tests
- [ ] The outcome called by a person: win, loss, inconclusive or contaminated
- [ ] Win: do we know why? Loss: hypothesis or execution? Any hidden variable?
- [ ] One line in `05-learnings/learnings.md`; `python3 scripts/index.py` run; the post shared, losses too
