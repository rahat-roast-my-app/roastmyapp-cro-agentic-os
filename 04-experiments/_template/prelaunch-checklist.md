# Pre-launch checklist: RMA-FA?-??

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

Checked by: <name or agent>, <date>. Approved by: <name>, <date>.
