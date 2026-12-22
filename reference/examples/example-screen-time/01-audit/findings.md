# Findings: Example Screen Time, December 2026

Sample data (see `../README.md`). Ranked by revenue impact. The fixes are rows in `../03-roadmap/roadmap.csv`.

| # | Finding | Where | Evidence | Focus area | Impact |
|---|---|---|---|---|---|
| 1 | The paywall promises "every feature" to everyone, after asking what pulls them back. Social feed users doubt the block will hold | J04 "What pulls you back to your phone?", J08 paywall | SIG-01: 38 of 300 one- and two-star reviews; paywall view to trial 6.0% | FA2 | high |
| 2 | 44% of trials are cancelled on day 0, though trial to paid is above the Health & Fitness median | trial | day-0 cancels 44% vs 39.8% for 7-day trials [RC p61]; day-8 trial to paid 41.2% vs 37.7% Health & Fitness median [RC p57] | FA9 | high |
| 3 | The paywall pre-selects monthly; annual is a second tap | J08 | 64% of revenue is annual all the same (`metrics-pyramid.md`) | FA4 | medium |
| 4 | A second schedule, the feature reviews love most, shows no paywall when a free user taps it: a dead "Pro" badge | J21 schedules, add button | SIG-02; event `second_schedule_tap` 9,800 a month, no `paywall_open` after it | FA3 | medium |
| 5 | The App Store screenshots show games first; social feed users are 52% of onboarding answers | store listing | `habit` attribute, December (`data/`) | FA1 | low |
| 6 | Members cancel once the habit feels under control; no pause offer | cancellation | SIG-04: 61% of December cancellations say "I'm good now" | FA11 | medium |

## The three experiments we recommend first

1. RMA-FA2-01: name the habit they want to break on the paywall headline (finding 1).
2. RMA-FA4-01: show annual first (finding 3).
3. RMA-FA3-01: a paywall on the second schedule tap (finding 4).

## What works, keep it

- Onboarding completion, 74%, is above the US median of 70.0% [AO 1.1]. Don't shorten the flow for its own sake.
- Refunds, 3.1%, sit inside the usual 3-4% [RC p122].
