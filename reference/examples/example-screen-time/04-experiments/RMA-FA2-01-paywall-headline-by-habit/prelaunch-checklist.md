# Pre-launch checklist: RMA-FA2-01

Sample data (see `../../README.md`).

## The design
- [x] The design, after every review, still answers the hypothesis (brand change checked, `experiment.md`)
- [x] Every arm built as `spec.md` says, on real devices

## Each arm (`variant-qa`)
- [x] Worst-case content: the social feeds subline at the largest Dynamic Type on the smallest phone, two lines, no cut
- [x] Prices and trial dates correct in the US storefront
- [x] Slow connection: paywall renders, products load trial-eligible and not
- [x] Empty states: no habit picked shows the control line
- [x] VoiceOver reads the headline as one line; tap targets 44 x 44 pt

## The setup
- [x] Only new US iOS users on 3.2+ enter
- [x] `paywall_open` and `trial_start` fire in both arms (sandbox, 2027-01-09)
- [ ] An A/A test ran first: no time this sprint; the split is checked on launch day instead
- [x] Sandbox purchase in every arm
- [x] No other test on the same users

## Launch day
- [x] Health check booked for 2027-01-12

Checked by: agent, 2027-01-09. Approved by: Sam, 2027-01-10.
