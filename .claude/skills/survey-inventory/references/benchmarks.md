# Benchmarks

Public numbers, each with its source. Researched October 2026. Re-check any
number older than 18 months before quoting it to a client. RoastMyApp working
rules (RMA) in the catalogs are not public benchmarks and are labelled as such.

## Response rates

| Figure | Value | Source |
|---|---|---|
| Average in-app survey response rate, 1,382 surveys, 6.1M responses | 27.5% | Refiner, In-app Survey Response Rates 2025 report |
| Mobile app in-app surveys | 36.1% | Same report |
| Web app in-app surveys | 26.5% | Same report |
| NPS surveys | 21.7% | Same report |
| CSAT surveys | 26.3% | Same report |
| Strongest question counts | 1 question, and 4 to 5 questions | Same report (chart, no exact figure) |
| Mobile in-app response rate, ~1,000 apps, 2015 to 2016 | 13% average (chart shows 10%) | Alchemer (Apptentive) mobile benchmarks. Old and internally inconsistent. Use as a floor only |
| Generic mobile survey outside the app | 1% to 3% | Same Alchemer article |

Planning default: 15% of prompted users complete a 1 to 3 question in-app sheet.
5% to 8% complete a hosted form opened from an in-app sheet (two taps plus a
browser switch). These are RMA planning numbers. Replace with the app's own rate
after the first week.

## Pricing methods

| Method | Rule | Source |
|---|---|---|
| Van Westendorp | Four questions: too cheap, cheap or bargain, expensive, too expensive. Remove respondents whose answers break too cheap < cheap < expensive < too expensive | `pricesensitivitymeter` R package documentation (psm_analysis) |
| Van Westendorp ranges | Acceptable range runs from the point of marginal cheapness to the point of marginal expensiveness. Optimal price point: too cheap meets too expensive. Indifference point: cheap meets expensive | Same |
| NMS extension | Purchase intent asked at the respondent's cheap and expensive prices. Default calibration on a 5-point scale: 70%, 50%, 30%, 10%, 0%. Too cheap and too expensive set to 0% | Same, citing the Sawtooth Software PSM implementation |
| Gabor-Granger | 5 price points is standard. Fewer hides the curve bend, more than 7 or 8 fatigues | SurveyMonkey, Gabor-Granger method guide |
| Gabor-Granger sample | At least 100 completes per segment reported separately | Same |
| Gabor-Granger revenue | Revenue index = price times cumulative share willing to buy | Same |
| MaxDiff design | Items per question below half the total item count. Show each item 3 times per respondent | Sawtooth Software, MaxDiff design guidelines |
| MaxDiff sample | At least 200 respondents, or 200 per subgroup compared | Same |

## Research methods

| Method | Rule | Source |
|---|---|---|
| Sean Ellis PMF | "How would you feel if you could no longer use [product]?" with Very, Somewhat, Not disappointed and N/A | Koji, Sean Ellis Test guide |
| PMF threshold | 40% or more "very disappointed". Below 25% no fit, 25% to 39% approaching | Same |
| PMF sample | 40 responses minimum, directional below 40, 100+ for confident decisions | Same |
| PMF eligibility | Users who reached activation and used the product 2+ times in 14 days. Power users only inflates the score | Same |

## Churn and trial data

| Figure | Value | Source |
|---|---|---|
| Google Play cancellation survey: insufficient usage | 37.0% | RevenueCat blog, citing State of Subscription Apps 2025 |
| Cost concerns | 34.6% | Same |
| Other reasons | 11.7% | Same |
| Found a better app | 9.5% | Same |
| Technical issues | 7.1% | Same |
| Billing errors' share of cancellations: Google Play vs App Store | 28.2% vs 15.1% | Same |
| 3-day trial cancellations on day 0 | 55.4% | RevenueCat, subscription app trends and benchmarks 2026 |
| 3-day trial cancellations on day 0 or 1 | 84% | Same |
| Share of annual cancellations in the first month | 35% | Same |

## Attribution

| Figure | Value | Source |
|---|---|---|
| Average daily gap, HDYHAU vs Meta-reported installs | 95 installs a day | RevenueCat blog, How did you hear about us surveys |
| Reliability | Best with 1 or 2 social channels and concentrated spend. Misleading with many paid channels and DSPs at once | Same |
| Use | Qualitative context, not evidence. Spend decisions need holdouts | Same |

## Platform policy

| Rule | Source |
|---|---|
| No question before or during the in-app review prompt, including "Do you like the app?" | Android Developers, In-app reviews guide |
| No button triggering the review API | Same |
| Apps must not force a rating or review to access functionality | Apple App Store Review Guidelines 3.2.2(x) |
| Filtered feedback named as review manipulation | Apple App Store Review Guidelines, section 3 introduction |
| Retention Messaging API: message, image, plan switch or promotional offer on Apple's cancel page, pre-release, iOS 15.1+ | RevenueCat engineering blog, Apple Retention Messaging API |

## Source URLs

- https://refiner.io/blog/?p=2545
- https://www.alchemer.com/?p=19198
- https://rdrr.io/cran/pricesensitivitymeter/man/psm_analysis.html
- https://www.surveymonkey.com/learn/gabor-granger/
- https://sawtoothsoftware.com/resources/maxdiff-calculator
- https://www.koji.so/docs/sean-ellis-test-product-market-fit
- https://www.revenuecat.com/blog/growth/subscription-app-churn-reasons-how-to-fix
- https://www.revenuecat.com/blog/growth/subscription-app-trends-benchmarks-2026
- https://www.revenuecat.com/blog/growth/how-did-you-hear-about-us-surveys
- https://www.revenuecat.com/blog/growth/app-cancellation-flow-best-practices
- https://www.revenuecat.com/blog/engineering/apple-retention-messaging-api
- https://developer.android.com/guide/playcore/in-app-review
- https://developer.apple.com/app-store/review/guidelines/
