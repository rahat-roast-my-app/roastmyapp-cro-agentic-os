# Benchmarks: what "good" looks like at each funnel stage

Key numbers from five free industry reports, each with its report and page, so an agent (or you) can put an app's own
numbers next to them. Every number is the publisher's. Nothing here is estimated. Get the full reports from the
publishers; the links are below.

**How agents use this file.** At the audit (`01-audit/benchmarks.md`) and at every readout, compare the app's own
numbers with the median for its category and region, and name the report and page. Never mix two reports in one
formula: each one measures conversion differently (see the table).

| Code | Report | Data | How it counts | Get it |
|---|---|---|---|---|
| **RC** | RevenueCat, *State of Subscription Apps 2026* | 2025; 115,000+ apps, $16B revenue, iOS + Android + web | per install: download-to-trial within 30 days, download-to-paid within 35 days; per-app medians and quartiles; `p` = page | https://www.revenuecat.com/state-of-subscription-apps |
| **AP** | Adapty, *State of Paywalls 2026* | Oct 2025-Sep 2026; 78,000+ paywalls, 30,000+ apps, App Store only | per paywall viewer: view to trial, view to paid within 30 days; per-app medians; numbers = report sections | https://adapty.io/state-of-paywalls/report/ |
| **AS** | Adapty, *State of In-App Subscriptions 2026* | 2025; 16,000+ apps, $3B revenue | only its iOS vs Android chapter is used here | https://adapty.io/state-of-in-app-subscriptions-report/ |
| **FF** | FunnelFox, *State of Web2App 2026* | 2025; web funnels of FunnelFox's clients | per web funnel session; mostly averages; `s` = slide | from FunnelFox's website |
| **AO** | Adapty, *State of Onboarding 2026* | Nov 2025-Oct 2026; onboarding flows built with Adapty, App Store only | per onboarding open or per user followed 30 days; per-app medians; numbers = report sections | https://adapty.io/state-of-onboarding/report/ |

RC regions: North America, Western Europe, APAC = JP/KR/AU/NZ, IN/SEA, LATAM, MEA. AP and AO regions: US, Europe, APAC,
LATAM, MEA.

## 1. Install → trial start (or paywall view → trial start)

| Metric | Median | Better | Source |
|---|---|---|---|
| Download-to-trial, all apps by category | Business 9.1%, Health & Fitness 6.9%, Education 6.5%, Utilities 6.5%, Gaming 4.4%, Travel 4.1%, Media & Ent. 4.0% | Business top quartile > 16.2% | RC p51 |
| Download-to-trial, by region | North America 7.1%, APAC 5.7%, W. Europe 5.0%, others 3.0-3.7% | NA top quartile > 15.0%, APAC > 13.5% | RC p52 |
| Download-to-trial, by price | high-priced 8.9%, mid 5.4%, low 4.4% | top quartile > 16.5% / 11.6% / 10.3% | RC p54 |
| Trials started on Day 0 | Business 89.9%, H&F 82.1%, Gaming 81.5%, Productivity 78% | | RC p56 |
| Paywall view → trial start (apps with a trial) | all 4.72%; US 6.94%, Europe 4.62%, APAC 4.47%, LATAM 4.27%, MEA 3.38% | | AP 1.4 |
| — by category (all regions) | Graphics & Design 6.74%, Utilities 5.63%, Entertainment 5.22%, Photo & Video 4.67%, Productivity 4.55%, Lifestyle 4.51%, H&F 3.45%, Education 3.34% | US H&F 5.73% vs LATAM / MEA 1.46% | AP 1.4 |
| Hard vs soft paywall, same app | view → trial 4.7% hard vs 3.2% soft; view → direct purchase 0.50% hard vs 0.75% soft | hard wins overall in 57% of apps | AP 1.7 |

## 2. Onboarding and the first session

| Metric | Value | Source |
|---|---|---|
| First purchases on Day 0 (within 24 h of install) | 93.1% of first purchases, 89% of first-90-day revenue; weekly 92.4%, annual 87.8%, monthly 80.9% | AP 4 |
| Conversions to paid on Day 0 | 50.6% overall (Productivity 71.9%, Education 28.5%); 19.2% come in week 6+ | RC p70 |
| Day 0 share by region | MEA 63.5% (highest), North America 44.2% (lowest) | RC p71 |
| Onboarding vs later paywall, view → paid | 0.85% vs 0.23% (~4×); $170 vs $40 revenue per 1,000 views | AP 4 |
| Revenue started in the first session | 53% (later paywalls 38%, other paths 10%); Lifestyle and Utilities 48% later | AP 4 |
| Buyers on the first paywall view | 60% (2nd view 15%); H&F 40%, Photo & Video 44% | AP 4 |
| Second-chance paywall after a close | used by 4% of apps; converts at 0.88× the main paywall; typical discount 38% | AP 4 |
| Web funnel steps | session 100% → 2nd screen 47.5% → paywall 13% → purchase 3% | FF s22 |
| Store funnel vs web funnel (FunnelFox's example) | ad click → install 30% → purchase 1.5%, vs web funnel → purchase 3% | FF s23 |

## 2b. The onboarding itself (AO)

| Metric | Median | Source |
|---|---|---|
| Per user, followed 30 days | opened 100%, completed 91.3%, saw a paywall within 1 day 81.5%, trial within 30 days 4.45% (apps with trials), paid within 30 days 1.75% | AO 0.1 |
| Completion per open | all 79.4% (p90 94.1%); US 70.0%, LATAM 85.3%, MEA 82.7%, APAC 82.6%, Europe 80.8% | AO 1.1 |
| — by category | Utilities 89.8%, Photo & Video 84.4%, Productivity 82.6%, Lifestyle 77.2%, Education 67.0%, Entertainment 66.3%, H&F 65.1% | AO 1.1 |
| New paid subscriptions per onboarding open | all 1.40%; US 2.06%, Europe 1.04%, APAC 1.02%, LATAM 1.30%, MEA 0.79% | AO 1.2 |
| Revenue per onboarding open | all $0.37; US $0.56, Europe $0.39; Entertainment $0.98, Utilities $0.24 | AO 0.2 |
| Sessions that end on screen 1 | 10.2% (screen 2 1.8%, screen 3 1.5%) | AO 1.3 |
| Screens in the flow | 5 (p75 9, p90 20); H&F 12, Education 9, Utilities 4 | AO 2.1 |
| Completion by length | 1-5 screens 89.7%, 6-10 74.7%, 11-20 68.0%, 21+ 62.8% | AO 2.2 |
| Revenue per open by length | 1-5 screens $0.36, 6-10 $0.48, 11-20 $0.33, 21+ $1.39 (not causal: long flows are mostly H&F and Education) | AO 2.4 |
| Trial to paid by length | 1-5 screens 19.7%, 6-10 25.3%, 11-20 30.0%, 21+ 30.4% | AO 4.3 |
| Trial to paid, all apps | 22.2%; US 29.1%, Europe 18.5%; 53.2% of trials cancelled within 24 h | AO 4.4 |
| Apps that save onboarding answers | 19.2% (large apps 40.9%) | AO 5.1 |
| Apps with an onboarding A/B test in the year | 23.5% (large apps 68.2%) | AO 5.2 |
| Onboarding tests with a clear winner on paid conversion | 16.2%; the median variation collects 43 paid conversions | AO 5.3 |

## 3. Trial → paid

| Metric | Median | Better | Source |
|---|---|---|---|
| Trial-to-paid, by category | Travel 43.5%, H&F 37.7%, Gaming 25.0%, Photo & Video 22.2% (lowest) | top quartile > 62.4% / 51.4% / 39.8% / 33.1% | RC p57 |
| Trial-to-paid, by region | North America 34.2%, APAC 31.9%, W. Europe 29.7%, IN/SEA 15.2% | NA > 47.9%, APAC > 45.6%, IN/SEA > 25.0% | RC p58 |
| Trial-to-paid, by trial length | ≤4 days 25.5%, 5-9 days 37.4%, 17-32 days 42.5% | > 38.5% / 52.8% / 59.4% | RC p59 |
| Trial-to-paid (within 30 days of trial end) | all 20.4%; US 26.2%, Europe 18.4%, APAC 17.2%, LATAM 17.8%, MEA 15.1% | | AP 1.5 |
| — by category (all regions) | Health & Fitness 28.1%, Education 26.6%, Productivity 21.1%, Utilities 20.2%, Lifestyle 20.0%, Graphics & Design 18.6%, Photo & Video 15.4%, Entertainment 15.1% | US H&F 33.3% | AP 1.5 |
| Trials cancelled on Day 0, by trial length | 3-day 55.4%, 7-day 39.8%, 14-day 35.7%, 30-day 31.1% | | RC p61 |
| Trials cancelled within 1 hour / 24 hours | 32% / 44% (Europe 55%, US 40%, MEA 34% within 24 h); H&F 21% / 31%, Photo & Video 40% / 55% | | AP 1.6 |
| Trial lengths in use | ≤4 days 46.5%, 5-9 days 39.9%, 10+ days ~14-15% | | RC p76 |

## 4. Install → paid (the headline conversion)

| Metric | Median | Better | Source |
|---|---|---|---|
| Day 35 download-to-paid, global | 2.0% | | RC p64 |
| — by region | North America 2.8%, APAC 2.4%, IN/SEA 0.7% | NA > 6.0%, APAC > 5.1% | RC p64 |
| — by category | H&F 2.9%, Business 2.6%, Shopping 1.3%, Gaming 1.0% | H&F > 6.2%, Business > 5.0% | RC p63 |
| — hard paywall vs freemium | hard 10.7%, freemium 2.1% | > 20.0% / > 4.5% | RC p65 |
| — by price | high-priced 2.8%, mid 2.0%, low 1.4% | > 6.1% / 4.4% / 3.7% | RC p67 |
| Conversion rate to payer, by developer HQ | North America 2.6%, W. Europe 2.0%, IN/SEA 1.4% | NA top quartile > 5.6% | RC p10 |
| Paywall view → paid within 30 days | all 1.51%; US 2.75%, Europe 1.38%, APAC 1.03%, LATAM 1.01%, MEA 0.70% | top 10% start at 3.30% (MEA) to 5.71% (Europe) | AP 1.1-1.2 |
| — by category (all regions) | Education 1.85%, Graphics & Design 1.70%, Lifestyle 1.67%, Photo & Video 1.66%, H&F 1.58%, Entertainment 1.43%, Utilities 1.36%, Productivity 1.34% | US Photo & Video 3.53%, Graphics & Design 3.50% | AP 1.1 |
| Install → paid, iOS vs Android (average) | iOS ~3× Android; annual plans 3.6× | | AS ch. 6 (values in its file; mapping inferred) |

## 5. Pricing and plans

| Metric | Value | Source |
|---|---|---|
| Median price (all regions) | $6.99 / week, $9.99 / month, $39.99 / year; Europe $8.06 / $11.55 / $40.88; H&F $5.33 / week, $29.99 / year | AP 2 |
| Price points, year on year | weekly median $5-$5.90; monthly median $7 → $8 (most common $10); yearly median $31.60 → $34.80 (most common $30) | RC p80 |
| Median price by region | weekly $4.61-$7.03, monthly $3.75-$9.99, yearly $18.32-$39.99 (North America highest, IN/SEA lowest) | RC p82 |
| Revenue by plan length | weekly 62%, annual 21%, monthly 12% (Europe weekly 50%, LATAM 76%; H&F 62% annual) | AP 2 |
| Revenue by plan length, other view | "monthly subscriptions dominate overall revenue share"; annual leads in H&F, Education, Travel | RC p24 |
| Plans shown on the paywall | 1 plan 41%, 2 plans 39%, 3+ 20% (apps); 2 plans on 62% of top paywalls | AP 2, AP 3 |
| Pre-selected plan | annual 43%, weekly 37%; 90% of buyers keep a pre-selected weekly vs 46% annual | AP 2 |
| Intro discounts | up to 30% off keeps 90% of 6-month revenue; 31-60% off 70%; 60%+ off 46%; median intro discount -50% | AP 2, RC p102 |
| Share of new payers via an intro offer | median ~30%; > 65% = hobby tier; < 10% = top-performer range | RC p98 |
| Web2app prices (FunnelFox, US average) | $8.14 / week, $15.76 / month, $31.76 / quarter, $45.71 / year | FF s31 |

## 6. Revenue per install and LTV

| Metric | Median | Better | Source |
|---|---|---|---|
| Revenue per install, Day 14 / Day 60 | $0.23 / $0.34 (D60 ≈ 1.5× D14) | D14 ≥ $0.48, D60 ≥ $0.66 | RC p29-30 |
| — by region, Day 60 | North America $0.55, Europe $0.33, IN/SEA $0.11 | NA top quartile > $1.39 | RC p32 |
| — hard paywall, Day 14 / Day 60 | $2.32 / $3.09 | > $4.50 / > $5.50 | RC p35, p37 |
| Realized LTV per payer, year 1 | global $23 | top quartile ≥ $44; < $10 bottom quartile | RC p9 |
| — by category, year 1 | H&F $35.64, Business $35.48, Gaming $11.22 | Business > $69.19 | RC p39 |
| — by region, year 1 | North America $26.07, Europe $26.64, IN/SEA $19.32 | NA > $46 | RC p41 |
| — by price, year 1 | high-priced $62.19, mid $28.75, low $10.69 | high > $109.64 | RC p43 |
| Monthly revenue 1 year after launch | ~$72 / month median | > $429 top quartile, > $2,574 top 10% | RC p44 |
| Web2app LTV per user, 12 months (all plans) | median $60 (box $53-$89) | | FF s48 |
| Web vs store LTV, US 12 months | web: weekly $45, monthly $55, annual $69; store: weekly $35, monthly $38, annual $34 | | FF s45-46 |

## 7. Renewal, retention, refunds, payments

| Metric | Median | Source |
|---|---|---|
| 1st renewal | weekly 35-58%, monthly 53-61%, annual 23-40% (by category) | RC p112-114 |
| 1st renewal by region | weekly NA 55%, W. Europe 42%; monthly NA / W. Europe 55%; yearly NA 26%, W. Europe 28% | RC p118 |
| Retained after 1 year | weekly ~1-2%, monthly 6-14%, yearly 20-40% (yearly 28%, monthly 8%, weekly 1.2% in the 2024 cohort) | RC p106, p108 |
| Retained after 6 months | weekly 5-15%, monthly 14-26% | RC p105 |
| Refund rate | most categories 3-4%; low-priced 2.7%, mid 3.9%, high 4.5% | RC p122, p124 |
| Cancellation reasons | App Store 82.9% unsubscribe / 15.2% billing error; Google Play 66.3% / 32.2% | RC p126 |
| Annual cancellations in month 1 | 23-50% of all annual cancellations | RC p128 |
| Reactivation within 1 year | weekly 7-10%, monthly 18-24%, annual 5-6% (by region) | RC p135 |
| Web payments that fail at checkout | 30-50% of initiated payments | FF s70 |
| Web renewals | 60% succeed first try, 22.5% fail, 17.5% recovered by retries | FF s71 |

## 8. Testing and paywall practice (for the agent's advice)

- Tests that raise LTV: localization 62%, trial 60%, plan duration 59%, number of plans 57%, price 46%, visual / copy only 35% (AP 5).
- Biggest lifts seen in winning tests: annual-first layout +25-40% ARPU, trial explainer screen +12-36%, onboarding
  personalization +13-35%, social proof on the paywall +10-30% (AP 5). These are ranges from winners, not expected results.
- Testing pace: apps with 500K+ paywall views a month, top quarter 21+ tests a year; 50K-500K views, top quarter 9+ (AP 5).
- Only 24% of apps personalize paywalls; 2% of headlines use what the user said in onboarding (AP 5, AP 3).

## Caveats

- AP's "FY26" covers Oct 2025-Sep 2026; RC and FF use calendar 2025. Regions and categories are cut differently.
- FF averages come from FunnelFox's own clients (a vendor sample); several slides contradict themselves. Prefer RC or AP where both cover a metric.
- AS: only chapter 6 (iOS vs Android) is used here; read the report itself for its other chapters.
- AP's region and plan tabs were saved in their default view only (all plans, all regions).
- AO chapter 3 (what top apps put in their onboarding) describes patterns, not performance; it is left out here.
