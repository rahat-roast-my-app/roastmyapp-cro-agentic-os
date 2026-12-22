# Metrics pyramid: Example Campsites

Made up (see `../README.md`).

```text
12-month revenue
├── new payers per month
│   ├── install to paywall view (70%)
│   ├── paywall view to trial (6.0%)
│   └── trial to paid, day 8 (41.2%)
└── revenue per payer
    ├── annual share of revenue (64%)
    └── annual renewal (first one due May 2027)
```

| Metric | Today | Window | Source (page or export) | Segment notes |
|---|---|---|---|---|
| Installs | 60,000 a month | December 2026 | App Store Connect | iOS only; summer is about twice December |
| Install to paywall view | 70% | December 2026 | `data/2026-12-funnel-export.csv` | onboarding completion 74% |
| Paywall view to trial | 6.0% | December 2026 | paywall tool | RV 5.1%, van 6.8%, tent 7.0% (RV 52%, van 18%, tent 30% of views) |
| Trial to paid, day 8 | 41.2% | November 2026 trials | paywall tool | 44% of trials cancelled on day 0 |
| Download to paid, day 35 | 1.7% | November 2026 installs | paywall tool | |
| Annual share of revenue | 64% | last 90 days | paywall tool | |
| Refund rate | 3.1% | last 90 days | App Store Connect | |

Segment before concluding anything: RV owners convert worst (5.1%) and are the largest group (52%).
