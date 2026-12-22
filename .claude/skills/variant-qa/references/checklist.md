# Variant QA checklist (copy into qa-<variant>.md)

Sources: our program rules; Superwall's `mobile-design` skill (SKILL.md and `references/responsive.md`) and editor
`design.md`, read 19 Dec 2026, adapted. Where a line is Superwall's rule it says so.

Status: `PASS`, `FAIL` or `N/A`. Evidence: a screenshot path (`qa-screens/<variant>/...`), a pasted log, or for N/A the reason.
Keep the table shape: `scripts/qa_gate.py` reads it.

```markdown
# QA: <test> - <variant name>

Variant: <tool id>
Version: <version QA'd>
Date: <YYYY-MM-DD>
Tester: <who>
Platforms: <iOS / Android / web>
Locales: <en, de, ...>
Devices in scope: <list; tablet yes/no; rotation yes/no>
Presentation: <full screen / sheet / drawer / popup>

| ID | Check | Status | Evidence |
|---|---|---|---|
| W1 | Longest locale: no clipping, buttons wrap to two lines rather than clip | | |
| W2 | Longest formatted price (e.g. ₹1,299.00, CHF 129.00, 1.299,99 €) fits plan cards and CTA | | |
| W3 | A count of 1 reads right ("1 week", not "1 weeks") | | |
| W4 | No price at all (products failed): no "$0.00", CTA visible, fallback line | | |
| W5 | User-typed text (name, email) wraps instead of pushing the row off screen | | |
| W6 | Largest supported Dynamic Type / font scale: CTA keeps its height, legal stays legible | | |
| D1 | Small iPhone 375×667 (no notch): CTA pinned and visible, content scrolls under it | | |
| D2 | 320 wide: no horizontal overflow, display type shrunk | | |
| D3 | Large island iPhone: no void above the CTA, close clear of the island | | |
| D4 | Small Android (360 wide): close and CTA clear of system bars, CTA 12px+ above the bottom | | |
| D5 | Large Android | | |
| D6 | Tablet (if supported): centered column or reflow, not a stretched phone | | |
| D7 | Dark scheme on every device above: contrast holds, no white flash | | |
| S1 | Products loading / failed | | |
| S2 | Trial eligible: trial length from the store | | |
| S3 | Not trial eligible: no trial words anywhere, CTA says subscribe | | |
| S4 | Paid intro offer: intro and renewal price both shown | | |
| S5 | Already subscribed: not shown, or a manage / thank-you state | | |
| S6 | Purchase cancelled / failed / pending: stays on the paywall, no dead end | | |
| S7 | Restore works and closes on success | | |
| E1 | Each expected event fires once per run (pasted log) | | |
| E2 | Events fire in the expected order | | |
| E3 | Events carry the variant / experiment id | | |
| E4 | Answers stored as attributes with their stable values | | |
| E5 | Back and forth does not double-count a step | | |
| A1 | Contrast: body ≥ 4.5:1, large ≥ 3:1, both schemes (qa_gate.py --contrast) | | |
| A2 | Tap targets ≥ 44pt iOS / 48dp Android, whole option row tappable | | |
| A3 | VoiceOver / TalkBack: every control labelled, sensible order | | |
| A4 | Reduced motion: movement replaced by fades | | |
| A5 | Nothing important is colour-only | | |
| L1 | Every string translated, none left in English | | |
| L2 | Prices and dates formatted by store and locale, never typed | | |
| L3 | Store wording fits the platform ("in Settings" iOS, Google Play on Android) | | |
| L4 | Legal text present in each language | | |
| P1 | Close/back below the status bar on home-button phone, island phone, Pixel, iPad | | |
| P2 | Primary CTA pinned, full width, above the home indicator; last row scrolls clear | | |
| P3 | Nothing overflows at 320 wide; nothing clipped at 667 tall in the longest locale | | |
| P4 | Both schemes designed and checked; host knows the background in both | | |
| P5 | Tap targets, haptics on meaningful taps, labels on icon buttons | | |
| P6 | Every tappable element has a pressed state; hover only for real pointers | | |
| P7 | Inputs 16px or larger with the right keyboard; field and action reachable with keyboard open | | |
| P8 | Motion: no ease-in, nothing from scale(0), UI changes under 300ms, entrance starts when shown, not on load | | |
| P9 | Worst-case content (W1-W4) clean | | |
| P10 | Every string from the message catalog, prices interpolated and guarded | | |
| P11 | Fonts subset, images sized for a phone (load time) | | |
| P12 | Opened on a real phone once (never N/A) | | |

Verdict: <PASS or FAIL>
```

## Notes on the rows

- **P1-P12** are Superwall's "pre-ship audit" from its `mobile-design` skill, in our words. P6-P8 and P10-P11 apply to
  web-rendered screens (editor paywalls and code-first surfaces); for a fully native screen mark the web-only parts N/A
  with "native screen".
- **Device sizes** are from Superwall's `responsive.md` device presets: "iPhone SE 375 × 667 ... The shortest phone",
  "320 wide ... Narrowest width in the wild", "Galaxy S25 360 × 780 ... the second-narrowest common width".
- **Contrast** floors (4.5:1 body, 3:1 large) are the WCAG AA levels Superwall's guide also uses.
- **Superwall says** "a CTA that scrolls away with the copy is the single most common reason a web screen underperforms
  a native one" (`mobile-design/SKILL.md`). We treat it as a hard fail (D1, P2).
