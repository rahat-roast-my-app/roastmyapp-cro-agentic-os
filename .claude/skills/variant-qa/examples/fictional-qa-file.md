# Example (fictional): qa-trial-toggle.md for a paywall variant

Fictional app "Stillwater", a fictional meditation app; fictional ids. Shortened: a real file keeps every row of
`references/checklist.md`.

```markdown
# QA: RMA-FA5-03 trial toggle - trial-toggle

Variant: pw_fictional_204
Version: 3
Date: 2026-12-19
Tester: Claude Code on a team computer
Platforms: iOS
Locales: en, de
Devices in scope: iPhone SE, 320 wide, iPhone 17 Pro Max; no tablet (iPhone only); portrait only
Presentation: full screen

| ID | Check | Status | Evidence |
|---|---|---|---|
| W1 | Longest locale | PASS | qa-screens/trial-toggle/se-de-light.png |
| W2 | Longest formatted price | PASS | qa-screens/trial-toggle/se-ch-chf.png |
| W3 | A count of 1 | N/A | trial is 7 days, no count of 1 in any product |
| W4 | No price at all | PASS | qa-screens/trial-toggle/se-noprice.png (v2 failed with "$0.00"; fixed in v3, re-run) |
| D4 | Small Android | N/A | iOS only app |
| S3 | Not trial eligible | PASS | qa-screens/trial-toggle/promax-ineligible.png |
| E1 | Each event once | PASS | trigger_fire, paywall_open, transaction_start, transaction_complete (one each, sandbox user) |
| A1 | Contrast | PASS | #6B6B6B on #FFFFFF 5.33:1; #A0A0A0 on #111111 7.22:1 |
| P12 | Opened on a real phone once | PASS | qa-screens/trial-toggle/real-iphone-15.png |

Verdict: PASS
```

A FAIL found during QA goes back to the build; once fixed, the row is re-run and written as PASS with the history in
the evidence, as W4 shows.
