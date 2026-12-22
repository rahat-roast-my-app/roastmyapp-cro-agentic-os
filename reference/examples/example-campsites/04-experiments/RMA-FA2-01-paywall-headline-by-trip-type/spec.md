# Spec: RMA-FA2-01

Made up (see `../../README.md`).

## Arms
| Arm | Weight | What the user sees (J-numbers from `prototype/`) |
|---|---|---|
| control | 50% | J08 paywall: "Unlock every campsite" / "Offline maps, rig filters and the trip planner." |
| b | 50% | J08 paywall: headline and subline by trip type (below); everything else as control |

## Audience and placement
- Placement: `onboarding_complete`.
- Audience rule: `platform == iOS and country == US and app_version >= 3.2 and new_user == true`.
- Holdout: none for this test.

## Events
| Event | Fires when | In every arm? | Exists today? |
|---|---|---|---|
| `paywall_open` | J08 shows | yes | yes |
| `trial_start` | the trial is confirmed by the store | yes | yes |
| `camp_type_selected` | J04, carries `camp_type` | yes (before the split) | yes |

## Copy
| Trip type | Headline | Subline | Source |
|---|---|---|---|
| RV | Find sites that fit your rig | Length, hookups and 50 amp, filtered before you call. | language bank rows 3, 12, 52 |
| van | Find a spot for tonight | Offline maps for parks with no signal. | language bank row 44 |
| tent | Find your next campsite | Every campground, even with no signal. | language bank row 44 |
| none picked | Unlock every campsite | Offline maps, rig filters and the trip planner. | control |

## Build notes
Text variables only; tokens from `DESIGN.md`. Longest line (RV subline): two lines at the largest Dynamic Type.
