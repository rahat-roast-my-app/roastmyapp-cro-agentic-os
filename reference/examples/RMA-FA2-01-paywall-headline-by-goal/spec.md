# Spec: RMA-FA2-01

## Arms
| Arm | Weight | What the user sees (J-numbers from `prototype/`) |
|---|---|---|
| control | 50% | J07 paywall: "Unlock your full practice" / "Every session, every program, offline." |
| b | 50% | J07 paywall: headline and subline by goal (below); everything else as control |

## Audience and placement
- Placement: `onboarding_complete`.
- Audience rule: `platform == iOS and app_version >= 5.4 and new_user == true`.
- Holdout: none for this test.

## Events
| Event | Fires when | In every arm? | Exists today? |
|---|---|---|---|
| `paywall_open` | J07 shows | yes | yes |
| `trial_start` | the trial is confirmed by the store | yes | yes |
| `goal_selected` | J04, carries `goal` | yes (before the split) | yes |

## Copy
| Goal | Headline | Subline | Source |
|---|---|---|---|
| sleep | Fall asleep faster | Sleep stories and wind-downs, every night. | review language bank rows 12, 31 |
| stress | Calm down in five minutes | Short sessions for the moments that pile up. | survey answers 4, 9 |
| focus | Focus for longer | Sessions built for deep work. | review language bank row 44 |
| none picked | Unlock your full practice | Every session, every program, offline. | control |

## Build notes
Text variables only; tokens from `DESIGN.md`. Longest line (German, stress): fits two lines at the largest Dynamic Type.
