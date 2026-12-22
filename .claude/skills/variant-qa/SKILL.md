---
name: variant-qa
description: QA any onboarding or paywall variant before it goes live - worst-case content (longest translation, longest prices, a count of 1, no price, Dynamic Type), a device matrix (small and large iPhone, small and large Android, tablet if supported, light and dark), store states (products loading, trial eligible or not, paid intro, already subscribed, purchase cancelled), events that fire once and in order, accessibility (contrast, 44pt tap targets, VoiceOver labels, reduced motion), localization, and a 12-point pre-ship audit - with a screenshot per device as evidence and a QA file per variant of pass or fail per check that experiment-launch requires before go-live. Use when someone on the team says "QA the variant", "check it before launch", "pre-ship check", "device check", "is it ready to go live", "test on small iPhone", "check the translations", "check the events", or after paywall-variant-builder or an onboarding variant build.
---

# Variant QA

Produces **`qa-<variant>.md`**: one row per check, PASS / FAIL / N/A, with evidence (a screenshot path or a log line), for one
variant of one test. It sits after the build (`paywall-variant-builder`, or an onboarding variant from
`onboarding-experiment-generator` and the client's developers) and before `experiment-launch`, which refuses to put a
variant live without a `qa-<variant>.md` that `scripts/qa_gate.py` passes. Design taste is not judged here (that is
`onboarding-variant-rubric` and the design review); this is "will it break or mislead on a real phone".

Where the files go: the test folder,
`04-experiments/<ID>-<slug>/qa-<variant>.md` (one per variant, the
control included when it is new: `qa-control.md`, `qa-annual-first.md`) and
`qa-screens/<variant>/<device>-<state>.png`. A 3-arm test or an app-to-web test has one file per arm, never a shared
`qa.md`.

The full checklist with IDs: [references/checklist.md](references/checklist.md). Copy its table into the variant's file.
Other skills add rows in the same table shape: T1-T8 (`app-to-web-checkout-tests`), M1-M16 (`onboarding-motion-tests`).

## Stages

### 1. Scope

- **In:** the variant (tool id and the exact version built), `brief.md`, `copy.md`, `store-states.md` from the build; the
  app's platforms, languages, supported devices (tablet or not, rotation or not) and presentation (full screen, sheet).
- **Out:** the head of `qa-<variant>.md`: variant, version, date, tester, platforms, locales, devices in scope.
- **Check:** the version in the file is the one that will go live. A change after QA means QA again (only the rows the
  change touches, written down).

### 2. Worst-case content

- **In:** `copy.md`, the store's products per country.
- **Out:** rows W1-W6 filled, screenshots.
- **Check:** renders cleanly with the longest locale (German, Finnish run about 30% longer, as Superwall's guide says),
  the longest formatted price (e.g. `₹1,299.00`, `CHF 129.00`, `1.299,99 €`), a count of 1 ("1 week", never "1 weeks"),
  no price at all, a long typed name, and the largest Dynamic Type the layout claims to support. No ellipsis on a price,
  CTA or legal line.

### 3. Device matrix

- **In:** the built variant.
- **Out:** rows D1-D7, one screenshot per device and scheme.
- **Check:** small iPhone (375×667, no notch), 320 wide, a large island iPhone, a small Android (360 wide) and a large
  one, a tablet if the app supports it; light and dark. On each: close/back clear of the status bar, CTA pinned above the
  home indicator and visible, no horizontal overflow, last row scrolls clear of the CTA. One run on a slow connection
  (a VPN is a quick way): the paywall renders and the products load, no blank screen; if a timer or remote content runs
  out, the empty state is usable (the pre-launch checklist, `experiment-loop`).

### 4. Store states (paywalls, and onboardings that end on a paywall)

- **In:** `store-states.md` from `paywall-variant-builder`; a sandbox or test account with and without a used trial.
- **Out:** rows S1-S7.
- **Check:** products loading or failed, trial eligible, not eligible (no trial words at all), paid intro (intro and
  renewal price both shown), already subscribed (does not see it, or sees a manage state), purchase cancelled / failed /
  pending (stays on the paywall, no dead end), restore. Onboarding variants with no paywall: N/A with the reason.

### 5. Events

- **In:** the tracking plan `implementation/events.md` (made by `stack-build-qa` stage 4; for an onboarding pack its
  source is the pack's Events table in `SPEC.md`), or the brief's metrics when there is no plan yet; a test user.
- **Out:** rows E1-E5 with the logged events in order, pasted as text.
- **Check:** one run of the flow fires each event **once**, in the expected order, with the variant / experiment id on
  it; answers stored as attributes have their stable values (see `onboarding-signal-questions`); a back-and-forth does not
  double-count a step; the purchase event carries the product. A missing or doubled event fails: the readout would be wrong.

### 6. Accessibility

- **In:** the screenshots; the device's accessibility settings.
- **Out:** rows A1-A5.
- **Check:** body text contrast at least 4.5:1, large text at least 3:1, in both schemes
  (`python3 scripts/qa_gate.py --contrast "#777777" "#FFFFFF"`); tap targets at least 44pt (iOS) / 48dp (Android);
  VoiceOver / TalkBack reads every control with a label (icon buttons too) in a sensible order; reduced motion swaps
  movement for fades; nothing important is colour-only.

### 7. Localization

- **In:** `copy.md` per language.
- **Out:** rows L1-L4.
- **Check:** every string translated (no English left in another language), prices and dates formatted by the store and
  locale, store-specific wording ("Cancel anytime in Settings" is iOS wording; on Android name Google Play or stay
  neutral), legal text present in each language.

### 8. Pre-ship audit

- **In:** stages 2-7.
- **Out:** rows P1-P12 (Superwall's 12-point pre-ship audit, adapted; see the checklist).
- **Check:** every row PASS or N/A with a reason; "opened on a real phone once" is never N/A.

### 8a. The test still answers its hypothesis, and A/A

- **In:** the test's `experiment.md` (hypothesis, design check) and the arms as built.
- **Out:** two rows in `qa-<variant>.md` and ticks in the test folder's `prelaunch-checklist.md` (client repo shape,
  round 2): "the design, after every review, still answers the hypothesis" (reviews and stakeholder input drift a design
  until it tests something else), and "an A/A ran first, or there was no time and why".
- **Check:** the design row names the hypothesis line it answers; the A/A row is PASS (the split and every event equal
  between two identical arms) or N/A with the reason. An A/A that fails stops the launch like a FAIL.

### 9. Verdict

- **In:** `qa-<variant>.md`.
- **Out:** the last line of `qa-<variant>.md`: `Verdict: PASS` or `Verdict: FAIL`, and a line in the experiment `README.md`.
- **Check:** `python3 scripts/qa_gate.py qa-<variant>.md` exits 0 (no FAIL, no blank status, every PASS has evidence, every N/A
  has a reason). A FAIL goes back to the build with the row IDs; fix, then re-run only those rows and the verdict.
  `experiment-launch` runs the gate on every variant's file at its stage 2; this skill changes nothing live by itself.

## Tools

How to get screenshots, previews and event logs in Superwall: [adapters/superwall.md](adapters/superwall.md). Other tools:
do the stages on devices by hand and write the adapter after.

## Rules

- Evidence or it did not happen: every PASS points to a file or a pasted log.
- QA the version that goes live; a later edit voids the rows it touches.
- Nothing here changes a client's live setup. QA runs on drafts, previews, sandbox and test users.
- Say which checks could not be run (no Android device, no tablet) as N/A with the reason; never mark them PASS.
- Example (fictional): [examples/fictional-qa-file.md](examples/fictional-qa-file.md).
- For a significant onboarding or revenue change, ask the client's team for an all-hands check too: a 15-minute script
  (how to install the test build, for example through TestFlight, and what to go through) so people run it on their
  own devices, languages and networks. It adds eyes; it never replaces these rows.

## Learned

- (none yet)
