# Opportunity tree: winter 2027

Made up (see `../README.md`).

## The tree

- **Outcome:** new payers per month, 1,030 -> 1,250 by April 2027 (`../01-audit/metrics-pyramid.md`)
  - **Opportunity:** "Not for big rigs": RV owners doubt the app fits them (insight: SIG-01, SIG-03)
    - Solution: name the way they camp on the paywall -> RMA-FA2-01
    - Solution: show a site that fits their rig on the paywall -> RMA-FA2-02
  - **Opportunity:** "No signal at half the parks": the feature people pay for hides its paywall (insight: SIG-02)
    - Solution: a paywall on the offline maps tap -> RMA-FA3-01
  - **Opportunity:** annual is a second tap (insight: SIG-05)
    - Solution: annual first, priced per month -> RMA-FA4-01

```mermaid
graph TD
  O["Outcome: new payers per month, 1,030 -> 1,250"]
  O --> P1["Not for big rigs (SIG-01, SIG-03)"]
  P1 --> S1["Name how they camp on the paywall"] --> T1["RMA-FA2-01"]
  P1 --> S2["Show a site that fits their rig"] --> T2["RMA-FA2-02"]
  O --> P2["No signal at half the parks (SIG-02)"]
  P2 --> S3["Paywall on the offline maps tap"] --> T3["RMA-FA3-01"]
  O --> P3["Annual is a second tap (SIG-05)"]
  P3 --> S4["Annual first, priced per month"] --> T4["RMA-FA4-01"]
```

## Parking list

- A winter pause in the cancel flow (RMA-FA11-01): it serves retention, not new payers. Look again in September 2027,
  before the season ends.
- New App Store screenshots, RV first (RMA-FA1-01): look again in March, before the spring installs.
