# Spec: RMA-FA2-01

Sample data (see `../../README.md`).

## Arms
| Arm | Weight | What the user sees (J-numbers from `prototype/`) |
|---|---|---|
| control | 50% | J08 paywall: "Unlock every feature" / "Unlimited schedules, strict mode and the weekly report." |
| b | 50% | J08 paywall: headline and subline by habit (below); everything else as control |

## Audience and placement
- Placement: `onboarding_complete`.
- Audience rule: `platform == iOS and country == US and app_version >= 3.2 and new_user == true`.
- Holdout: none for this test.

## Events
| Event | Fires when | In every arm? | Exists today? |
|---|---|---|---|
| `paywall_open` | J08 shows | yes | yes |
| `trial_start` | the trial is confirmed by the store | yes | yes |
| `habit_selected` | J04, carries `habit` | yes (before the split) | yes |

## Copy
| Habit | Headline | Subline | Source |
|---|---|---|---|
| social feeds | Block the feeds you can't stop opening | Strict mode takes the "ignore" button away. | language bank rows 3, 12, 88 |
| short videos | Stop before the next video | One schedule for work, one for bedtime. | language bank row 44 |
| games | Put the game down on time | A schedule for every part of your day. | language bank rows 44, 77 |
| none picked | Unlock every feature | Unlimited schedules, strict mode and the weekly report. | control |

## Build notes
Text variables only; tokens from `DESIGN.md`. Longest line (social feeds headline): two lines at the largest Dynamic Type.
