# Opportunity tree: winter 2027

Sample data (see `../README.md`).

## The tree

- **Outcome:** new payers per month, 1,030 -> 1,250 by April 2027 (`../01-audit/metrics-pyramid.md`)
  - **Opportunity:** "Too easy to skip": social feed users doubt the block will hold (insight: SIG-01, SIG-03)
    - Solution: name the habit they want to break on the paywall -> RMA-FA2-01
    - Solution: show strict mode holding on the app they named -> RMA-FA2-02
  - **Opportunity:** "One for work, one for bedtime": the feature people pay for hides its paywall (insight: SIG-02)
    - Solution: a paywall on the second schedule tap -> RMA-FA3-01
  - **Opportunity:** annual is a second tap (insight: SIG-05)
    - Solution: annual first, priced per month -> RMA-FA4-01

```mermaid
graph TD
  O["Outcome: new payers per month, 1,030 -> 1,250"]
  O --> P1["Too easy to skip (SIG-01, SIG-03)"]
  P1 --> S1["Name the habit on the paywall"] --> T1["RMA-FA2-01"]
  P1 --> S2["Show strict mode holding"] --> T2["RMA-FA2-02"]
  O --> P2["One for work, one for bedtime (SIG-02)"]
  P2 --> S3["Paywall on the second schedule tap"] --> T3["RMA-FA3-01"]
  O --> P3["Annual is a second tap (SIG-05)"]
  P3 --> S4["Annual first, priced per month"] --> T4["RMA-FA4-01"]
```

## Parking list

- A pause in the cancel flow (RMA-FA11-01): it serves retention, not new payers. Look again in September 2027.
- New App Store screenshots, social feeds first (RMA-FA1-01): look again in March.
