# Focus area map

Start from the focus area or the funnel leak. Pick the surveys in the row.
Bold marks the first survey to run for the area.

| # | Focus area | Leak or symptom | Surveys | What the survey settles |
|---|---|---|---|---|
| 1 | Visual App Store Optimization | High install, low day-1 activity. Reviews say "not what I expected" | **SRV-18**, SRV-05, SRV-27, SRV-02 | Promise gap between store page and first session. Which channel and competitor frame the visit |
| 2 | Onboarding Funnel | Drop between first launch and paywall view | **SRV-06**, SRV-10, SRV-22, SRV-18 | The job, the level and the push behind the install, so screens match them |
| 3 | Paywall Placements | Few users reach a paywall, or reach it at the wrong moment | **SRV-17**, SRV-11 | Whether the limit moment carries demand ("rather pay") |
| 4 | Pricing & Packaging | Price objections in reviews, flat price tests | **SRV-12** then SRV-13, SRV-14, SRV-15, SRV-16 | Misread versus too high. Range, curve, value driver, term |
| 5 | Paywall Design | Paywall views convert low, dismissal fast | **SRV-11**, SRV-12, SRV-20 | Which objection the design leaves unanswered |
| 6 | Content & Messaging | Copy written in product language, not buyer language | **SRV-20**, SRV-21, SRV-22, SRV-15, SRV-04, SRV-27 | Buyer phrases, top benefit, comparison angle |
| 7 | Promotions & Offers | No second chance after dismissal or cancel | **SRV-11**, SRV-25, SRV-26 | Which objection a discount solves and which it does not |
| 8 | Personalization | One paywall for many jobs | **SRV-06**, SRV-08, SRV-09, SRV-10, SRV-21 | The segments worth a separate path |
| 9 | Post-purchase UX | Day-0 trial cancels, refunds, surprise-charge reviews | **SRV-19**, SRV-20 | Whether trial users reach value and trust the billing |
| 10 | Core feature UX | Low retention, failure reviews, rating drops | **SRV-24**, SRV-04, SRV-03, SRV-21, SRV-23 | Which failure costs users, which feature is missing |
| 11 | Cancellation Flow & Retention | Churn with no recorded reason | **SRV-01**, SRV-02, SRV-23, SRV-26 | The reason split and the offer each reason needs |

## Reverse view. Survey to focus areas

| Survey | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| SRV-01 Cancellation | | | | ○ | | | ○ | | ○ | ○ | ● |
| SRV-02 App deletion | ○ | ○ | | ○ | | | | | | ● | ● |
| SRV-03 Feature requests | | | | | ○ | ○ | | | | ● | |
| SRV-04 Experience rating | ○ | | | | | ○ | | | | ● | |
| SRV-05 HDYHAU | ● | | | | | ● | | ○ | | | |
| SRV-06 Onboarding goal | | ● | | | | ○ | | ● | | | |
| SRV-07 Current solution | ○ | | | ● | | ● | | | | | |
| SRV-08 Age | | | | ○ | | ○ | | ● | | | |
| SRV-09 Gender | | | | | | ○ | | ● | | | |
| SRV-10 Experience level | | ● | | | | | | ● | | | |
| SRV-11 Paywall decline | | | ○ | ● | ● | | ● | | | | |
| SRV-12 Comprehension | | | | ● | ● | | | | | | |
| SRV-13 Van Westendorp | | | | ● | | | | | | | |
| SRV-14 Gabor-Granger | | | | ● | | | | | | | |
| SRV-15 MaxDiff | | | | ● | | ● | | | | | |
| SRV-16 Billing term | | | | ● | | | | | | | |
| SRV-17 Value exchange | | | ● | ● | | | | | | | |
| SRV-18 Expectation gap | ● | ● | | | | | | | | | |
| SRV-19 Trial check-in | | | | | | | | | ● | | |
| SRV-20 Reason to buy | | | | | ○ | ● | | | ● | | |
| SRV-21 PMF | | | | | | ● | | ○ | | ● | |
| SRV-22 JTBD switch | | ● | | | ○ | ● | | ● | | | |
| SRV-23 Relational NPS | | | | | | | | | | ● | ● |
| SRV-24 Feature friction | | | | | | | | | | ● | |
| SRV-25 Upgrade intent | | | | ● | | | ● | | | | |
| SRV-26 Win-back | | | | | | | ● | | | | ● |
| SRV-27 Competitor | ● | | | | | ● | | | | | |

● primary · ○ secondary

## Sequencing rules

- SRV-12 before SRV-13. A price curve from people who misread the offer is noise.
- SRV-13 before SRV-14. Van Westendorp sets the range, Gabor-Granger picks within it.
- SRV-15 before any plan restructure. Know what users pay for before moving it.
- SRV-21 before a large monetization push. Below 25% very disappointed, product
  work comes first.
- SRV-01 and SRV-05 ship with the first sprint on any live app. Neither waits
  for a slot.
