# Type 2 catalog. Ship periodically for instrumentation

Every Type 2 survey ships with four things declared up front: the decision, the
read rule, the target n and the window. Close at the target or the window,
whichever lands first. One Type 2 survey per audience in market at a time.

Targets marked (RMA) are RoastMyApp working rules. Targets marked (cited) come
from `benchmarks.md`.

---

## SRV-11 Paywall decline micro-survey

**Type 2 · Monetization · FA 5, 7, 4**

**Decision.** Which objection the next paywall or offer test attacks, and whether
a dismissal offer is worth building.

**Who and when.** On paywall close, before the screen goes away. First dismissal
per user in the window. Presentation share set remotely (100% while fielding,
10% or off after).

**Route.** Native in-app bottom sheet. Paywall tools with built-in surveys
(Superwall) cover this natively.

**Questions.** One question, four reasons plus Other, shuffled, one tap.
- Q1. Not interested? Why not?

Round 1, the money question:
  - Too expensive
  - I only need it for a short time
  - I'd pay once, not every year
  - I'm not sure what I get
  - Other (open line)

Round 2, the fit question:
  - I need to try it first
  - I didn't know this was paid
  - I don't know if it works for my use
  - I already paid on another device
  - Other (open line)

Starter set when nothing is known (Superwall default plus one): Too expensive ·
I don't pay for apps · I need to try it first · I'm not sure what I get · Other.

**Routing.** Optional one-time offer screen after the answer, copy matched to the
reason.

**Target and window.** 120 completes per round, 4 weeks (RMA).

**Output.** Reason share per round, offer take rate per reason.

**Read rules.**
- "Not sure what I get" or "Didn't know this was paid" above 25%: FA5 clarity
  test before any price test.
- "Too expensive" above 40% with low take on a 50% offer: price is not the
  lever. Look at value (SRV-15).
- "Only need it for a short time" above 20%: test a short-term pass (FA4).
- "Already paid" above 5%: restore bug. Fix before reading anything else.

**Pitfalls.** Firing on every dismissal (nagging). Options nobody acts on, such as
"Not right now".

---

## SRV-12 Offer comprehension check

**Type 2 · Monetization · FA 5, 4**

**Decision.** Whether price objections are price objections or misreadings.

**Who and when.** Right after a gate or upgrade alert is dismissed, or as the
opening of SRV-13.

**Route.** Native in-app sheet or first pages of the hosted form.

**Questions.**
- Q1. What do you think [app] Premium costs? Amount plus period (per week, per
  month, per year, one payment, no idea).
- Q2. Which of these are free right now? Multi-select of real free and paid
  features, plus Not sure. Score against the real gate map.

**Target and window.** 80 completes, 3 weeks (RMA).

**Read rule.** More than 40% naming the wrong period, or a figure more than double
the real price, or mislabelling two or more features: run an FA5 clarity test
before any price change.

**Pitfalls.** Running SRV-13 first. A price curve built on a misread offer
describes a product nobody sells.

---

## SRV-13 Willingness to pay (Van Westendorp + NMS)

**Type 2 · Monetization · FA 4**

**Decision.** The acceptable price range and the two candidate prices for a live
price test.

**Who and when.** Active users after a success moment, lapsed subscribers, and
paywall viewers who did not buy. Analyse segments apart.

**Route.** In-app sheet with one button opening the hosted web form in the
browser. One question per page.

**Questions.** Validated wording. Do not paraphrase.
- Intro: Please assume your country's currency is used for all questions.
- Q1. What is your preferred pricing term for [app]? weekly · monthly · yearly ·
  one payment, forever
- Q2. Generally, how long does it take you to know whether an app is worth the
  money or not? 3 days · 1 week · 2 weeks · 1 month · 3 months
- Q3. At what yearly price would [app] be so expensive that you wouldn't
  consider buying it?
- Q4. At what yearly price would [app] be so low that you would feel the
  quality couldn't be very good?
- Q5. At what yearly price would [app] start to get expensive, so that it is
  not out of the question, but you would have to give some thought to buying
  it?
- Q6. How likely are you to purchase a [app] subscription at this price
  ({Q5})? 1 to 5
- Q7. At what yearly price would [app] be a bargain, a great buy for the money?
- Q8. How likely are you to purchase a [app] subscription at this price
  ({Q7})? 1 to 5
- Optional tail: one value-exchange question (SRV-17), who pays for apps on your
  phone, open text.

Q6 and Q8 are the Newton Miller Smith extension. They anchor purchase intent to
each respondent's own prices and produce a reach and revenue curve.

**Target and window.** 150 completes per analysed segment, floor 100 (RMA). 14
days covers two weekends and both halves of a month.

**Output.** Point of marginal cheapness, point of marginal expensiveness, optimal
price point, indifference price point, NMS reach-optimal and revenue-optimal
prices. Run `scripts/van_westendorp.py`.

**Read rule.** Test the revenue-optimal price and its nearest neighbour against
control. Keep the current price as control. If the current price sits outside
the acceptable range, the range edge becomes a test cell.

**Pitfalls.** Mixing currencies. Including structural non-payers, which drags
every curve down: split them out with plan or payer data. Inconsistent
respondents (too cheap above cheap, and so on) get removed by the script.

---

## SRV-14 Gabor-Granger demand curve

**Type 2 · Monetization · FA 4**

**Decision.** Which of 5 specific prices earns the most revenue per respondent.

**Who and when.** After SRV-13 has set the range. Same audiences.

**Route.** Hosted web form, one price per page.

**Questions.**
- Q1. Would you buy [app] Premium for [price] a year? Yes · No
- Start at the lowest of 5 ascending prices inside the SRV-13 range. Yes moves
  up one price. Stop at the first No or after the top price.

**Target and window.** 100 completes per reported segment (cited), 2 to 3 weeks.

**Output.** Cumulative demand at each price, revenue index (price times demand).
Run `scripts/gabor_granger.py`.

**Read rule.** Take the revenue-index peak and the next price up into a live
test. The peak is rarely the lowest price.

**Pitfalls.** Prices outside the realistic range. More than 7 or 8 points
fatigues respondents (cited).

---

## SRV-15 MaxDiff value ranking

**Type 2 · Monetization · FA 4, 6**

**Decision.** What the paid tier is built around and which benefit leads the
paywall.

**Who and when.** Active users and recent subscribers.

**Route.** Hosted web form.

**Questions.**
- Each screen: "Of these, which matters most to you, and which matters least?"
- 8 to 15 items: features, benefits, plan attributes, written in VoC language.
- Items per screen below half the total item count (cited). Enough screens to
  show each item 3 times per respondent (cited). Generate the design with
  `scripts/maxdiff.py design`.

**Target and window.** 200 completes, or 200 per subgroup compared (cited). 3
weeks.

**Output.** Best minus worst score per item, share of preference. Run
`scripts/maxdiff.py score`.

**Read rules.** Top item absent from the paywall headline: FA6 headline test. Top
item free today: FA4 packaging signal. Bottom items carrying the paid tier: the
tier sells what nobody values.

**Pitfalls.** Mixing features and prices in one item list. Run price separately.

---

## SRV-16 Billing term preference

**Type 2 · Monetization · FA 4**

**Decision.** Which plans to show, which to pre-select, and whether lifetime
returns.

**Who and when.** Paywall viewers and active users. Often folded into SRV-13 Q1.

**Route.** Native in-app sheet.

**Questions.**
- Q1. If you paid for [app], how would you rather pay? Once a week · Once a
  month · Once a year · One payment, forever · I'd stick with the free version
- Q2. Shown on "One payment": What one-time price feels right?

**Target and window.** 150 completes, 3 weeks (RMA).

**Read rule.** A term picked by 30% or more and absent from the paywall is an FA4
plan test. Lifetime above 25% with a stated price above 2.5 times the yearly
price supports a lifetime test.

---

## SRV-17 Free tier value exchange

**Type 2 · Monetization · FA 4, 3**

**Decision.** How wide the free tier or the ad exchange rate should be.

**Who and when.** Freemium and ad-supported apps. After a free-tier reward lands
or a limit is reached.

**Route.** Native in-app sheet.

**Questions.**
- Q1. Right now [free exchange, e.g. 3 ads gets you 12 hours]. What feels fair?
  The current rate · 2 alternatives taken from user reviews · I'd rather pay and
  skip this

**Target and window.** 250 completes from non-payers, 2 weeks (RMA).

**Read rule.** "Rather pay" above 15% is a subscription demand signal for FA3
placement at the limit moment. A clear winner among the alternatives seeds an
exchange-rate test, with ad revenue per user as guardrail.

---

## SRV-18 Install expectation gap

**Type 2 · Onboarding · FA 1, 2**

**Decision.** Whether the store page promises something the app gates or lacks.

**Who and when.** Session 2, never paid, days 1 to 3.

**Route.** Native in-app sheet.

**Questions.**
- Q1. Is [app] what you expected from the App Store page? Yes · Mostly · No
- Q2. Shown on Mostly or No: What did you expect? (open)

**Target and window.** 150 completes, 2 weeks (RMA).

**Read rule.** "No" above 20%: FA1 screenshot test aligned to the real first
session, or FA2 onboarding showing the promised feature early.

---

## SRV-19 Trial check-in

**Type 2 · Lifecycle · FA 9**

**Decision.** Whether trial users reach value before the charge.

**Who and when.** Trial users, day 1, after the trial reminder. RevenueCat 2026
data: 55% of 3-day trial cancellations happen on day 0 and 84% by day 1, so the
check-in lands after most cancel decisions. Pair with day-0 behaviour data.

**Route.** Native in-app sheet.

**Questions.**
- Q1. How is your trial going? Great · OK · Not sure yet · Not for me
- Q2. Shown on Not sure or Not for me: What's missing?

**Target and window.** 100 completes, 3 weeks (RMA).

**Read rule.** "Not sure yet" above 30%: FA9 post-purchase test showing a first
win in the trial's first session.

---

## SRV-20 Post-purchase reason to buy

**Type 2 · Monetization · FA 6, 9**

**Decision.** Which message sells, in buyer language, and what almost stopped
the purchase.

**Who and when.** 24 hours after the first successful charge or trial start.

**Route.** Native in-app sheet.

**Questions.**
- Q1. What made you decide to subscribe? (open)
- Q2. What almost stopped you? Price · Not sure it would work · Trial worries ·
  Nothing · Other

**Target and window.** 60 completes, 4 weeks (RMA).

**Read rule.** Q1 phrases repeated by 3 or more buyers go into the paywall
headline bank (FA6). Q2 "Trial worries" above 20%: FA5 billing timeline test.

---

## SRV-21 Product-market fit (Sean Ellis)

**Type 2 · Research · FA 6, 10**

**Decision.** Whether to optimise monetization now or fix the product first, and
which segment loves the product most.

**Who and when.** Active users who reached the activation event and used the app
2 or more times in the last 14 days (cited). Not power users only, which
inflates the score.

**Route.** Hosted web form.

**Questions.** Validated wording.
- Q1. How would you feel if you could no longer use [app]? Very disappointed ·
  Somewhat disappointed · Not disappointed · N/A, I no longer use it
- Q2. What type of people do you think would most benefit from [app]?
- Q3. What is the main benefit you receive from [app]?
- Q4. How can we improve [app] for you?

**Target and window.** 40 minimum, 100 or more for decisions (cited). 2 weeks.

**Output.** Share of "very disappointed". 40% or above is the fit threshold
(cited). Split by SRV-06 job and plan.

**Read rule.** Below 25% overall: monetization tests come second to FA10. A job
segment above 40% when the total sits below: target the segment in FA6 and FA8.
Q3 answers from the "very disappointed" group become paywall headlines.

---

## SRV-22 Jobs to be done switch survey

**Type 2 · Research · FA 2, 6, 8**

**Decision.** What pushed buyers to switch, and which anxieties the paywall must
answer.

**Who and when.** Subscribers in their first 30 days.

**Route.** Hosted web form.

**Questions.** Forces of progress.
- Q1. What was going on when you started looking for something like [app]?
  (push)
- Q2. What made [app] look like the answer? (pull)
- Q3. What worried you before paying? (anxiety)
- Q4. What were you doing before, and what made it hard to give up? (habit)

**Target and window.** 30 completes, 4 weeks (RMA). Qualitative. Code the answers
with `customer-voice-mining`.

**Read rule.** Each force repeated by 5 or more buyers becomes a signal: push for
onboarding framing (FA2), pull for headlines (FA6), anxiety for trust copy (FA5),
habit for the comparison angle (FA6).

---

## SRV-23 Relational NPS

**Type 2 · Product · FA 10, 11**

**Decision.** Where loyalty sits by segment, and which segment churns.

**Who and when.** Active users, quarterly, one wave per quarter.

**Route.** Native in-app sheet.

**Questions.** Validated wording.
- Q1. How likely are you to recommend [app] to a friend? 0 to 10
- Q2. What is the main reason for your score?

**Target and window.** 200 completes per wave, 2 weeks (RMA).

**Output.** NPS by plan, tenure and job. Promoter verbatims.

**Read rule.** A segment 20 points below the app average with high revenue share
is an FA11 retention signal. Never wire the store review prompt to this score.

---

## SRV-24 Core feature friction

**Type 2 · Product · FA 10**

**Decision.** Which failure in the main task costs the most users.

**Who and when.** After a failure event (import fails, export fails, empty
result), once per user per window.

**Route.** Native in-app sheet.

**Questions.**
- Q1. Did this work the way you wanted? Yes · No
- Q2. Shown on No: What happened? (open)

**Target and window.** 100 completes, 3 weeks (RMA).

**Read rule.** A failure mode named by 10% or more of "No" answers gets an FA10
fix ahead of any paywall test aimed at the same users.

---

## SRV-25 Plan upgrade intent

**Type 2 · Monetization · FA 7, 4**

**Decision.** Whether an upgrade offer (weekly or monthly to yearly, yearly to
lifetime) earns more than it cannibalises.

**Who and when.** Active subscribers on shorter plans, 30 or more days in.

**Route.** Native in-app sheet.

**Questions.**
- Q1. Would you switch to a yearly plan if it saved you [x]%? Yes · Not sure ·
  No
- Q2. Shown on Not sure or No: What would make the switch worth it?

**Target and window.** 100 completes, 4 weeks (RMA).

**Read rule.** "Yes" above 20%: FA7 upgrade offer test with renewal rate as
guardrail.

---

## SRV-26 Lapsed subscriber win-back

**Type 2 · Lifecycle · FA 7, 11**

**Decision.** What brings former payers back, and at what offer.

**Who and when.** Former subscribers, 14 to 60 days after expiry. In-app on next
launch, or email when the app collects addresses.

**Route.** Native in-app sheet or hosted web form from email.

**Questions.**
- Q1. Why did you stop? Same options as SRV-01, past tense.
- Q2. What would bring you back? A lower price · A shorter plan · A feature
  (open) · Nothing

**Target and window.** 80 completes, 6 weeks (RMA).

**Read rule.** "A lower price" above 30%: FA7 win-back offer test. "A feature"
answers go to SRV-03's log.

---

## SRV-27 Competitor comparison

**Type 2 · Research · FA 6, 1**

**Decision.** Which competitor claims to answer on the paywall and store page.

**Who and when.** Anyone who answered "another app" in SRV-01, SRV-07, SRV-11 or
SRV-26.

**Route.** Native in-app sheet.

**Questions.**
- Q1. Which app? (open)
- Q2. What does it do better? (open)

**Target and window.** 40 completes, 6 weeks (RMA).

**Read rule.** A competitor named by 25% of respondents with one repeated claim
seeds an FA6 comparison headline and an FA1 screenshot test.
