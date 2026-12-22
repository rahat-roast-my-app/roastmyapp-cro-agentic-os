# Type 1 catalog. Ship once and forget

Permanent surveys. Frozen wording. No window, no sample target. Read quarterly.
Option lists marked "shuffle" randomize on every open with Other anchored last.

Entry fields: type, family, focus areas (primary first), why run, who and when,
route, questions, output, signal rule, pitfalls.

---

## SRV-01 Subscription cancellation flow

**Type 1 · Monetization · FA 11, 7, 4**

**Why run.** Cancellation is the last moment you hear from a paying user. Without
a reason on record, every retention offer is a guess and the anger goes into
public reviews instead of your data. Google Play's own cancellation survey puts
insufficient usage (37%) and cost (35%) as the top two reasons, which means two
different fixes. You need your split, not the industry's.

**Who and when.** Two capture points, because iOS and Google Play own the cancel
button.
- Intent: intercept the Manage Subscription tap inside the app. One question,
  then the reason-matched next step, then the deep link to the store page.
- Post-fact: on the next launch after auto-renew turns off (RevenueCat or
  StoreKit server notification). Same question in past tense. Once, dismissible.

**Route.** Native in-app sheet. Optional: Apple Retention Messaging API shows one
message on Apple's own cancel page (pre-release access, request from Apple). It
shows a message or offer, not a survey.

**Questions.**
- Q1. Why are you cancelling? (shuffle)
  - Too expensive
  - Not worth what I pay
  - I finished what I needed it for
  - I'm not using it enough
  - Something didn't work
  - Something else
- Q2. One open line, title only, shown for non-price reasons: "Tell us more".

**Routing.**
| Reason | Next step |
|---|---|
| Too expensive, Not worth what I pay, Finished | Discounted offer (promotional offer or cheaper plan) |
| Not using enough, Something didn't work, Something else | Open text, then store cancel instructions |

No pause branch. Apple has no native pause for auto-renewable subscriptions.

**Output.** Reason share by plan and tenure, offer take rate per reason, save
rate, verbatims.

**Signal rule.** A reason above 30% of responses with a take rate under 10% on
its offer is a signal: the offer is wrong for the reason. Seeds an FA11 test
swapping the offer type for the branch. Billing and "didn't work" verbatims go
to FA10 and FA9.

**Pitfalls.** Blocking the cancel. Showing a discount to every reason, which
teaches users to cancel for a deal (guardrail: discount abuse rate). Counting
the intent capture as churn, since some tap and stay.

---

## SRV-02 App deletion survey

**Type 1 · Lifecycle · FA 11, 10**

**Why run.** Deleters never return to tell you why. The free-tier deleter is the
largest silent group in any freemium app and the one no cancellation survey
reaches.

**Who and when.**
- iOS: a home screen quick action ("Deleting? Tell us why") appears in the
  long-press menu above Remove App. Opens the app straight to the survey.
- Android: no uninstall hook. Use the lapsed fallback.
- Fallback: on the first launch after 14 inactive days, past tense.

**Route.** Hosted web form or native in-app sheet. One endpoint, `source=delete`.

**Questions.**
- Q1. What made you want to delete the app? (shuffle)
  - It costs too much
  - I didn't get what I expected
  - I finished using it
  - Too many ads or interruptions
  - Something didn't work
  - Something else
- Q2. Open text: "Anything we should fix?" Optional.

**Output.** Reason share for non-payers, which no other survey covers.

**Signal rule.** "Didn't get what I expected" above 25% points at the store page
or onboarding promise (FA1, FA2). "Costs too much" from never-paid users points
at free-tier width (FA4), not price.

**Pitfalls.** The quick action reaches only users who long-press, a biased slice.
Read as direction, never as a share of all deleters.

---

## SRV-03 Feature requests and feedback

**Type 1 · Product · FA 10, 6**

**Why run.** A permanent place to say what's missing. Feeds the roadmap and the
paywall copy bank in the users' own words.

**Who and when.** Permanent row in Settings ("Suggest a feature"), plus the same
form from the Contact screen. Shared endpoint with SRV-02, split by `source`.

**Route.** Hosted web form.

**Questions.**
- Q1. What should the app do next? (open text)
- Q2. How often would you use this? Every day · Every week · Now and then
- Q3. Email, optional, with permission copy: "Only to reply about this."

**Output.** A request log with frequency weight.

**Signal rule.** A request named by 5% or more of active users in a quarter is a
signal for FA10. A locked premium feature requested as if absent is an FA5
comprehension signal: users do not know the feature exists.

**Pitfalls.** Treating volume as priority. Weight by Q2 and by plan.

---

## SRV-04 Experience rating and improvement

**Type 1 · Product · FA 10, 1**

**Why run.** A frozen satisfaction score after a success moment gives a time
series across releases, plus improvement text from users who are not angry
reviewers.

**Who and when.** After a completed core task (first export, third session with a
saved item). Once per user per 90 days. Never in a paywall session.

**Route.** Native in-app sheet.

**Questions.**
- Q1. How would you rate your experience so far? 1 to 5 stars.
- Q2. Branch on score:
  - 4 or 5: "What do you like most?"
  - 1 to 3: "What should we improve first?"

**Store review prompt.** Fires on its own schedule after success moments, never
routed by this score. Google forbids questions before the review prompt. Apple
lists filtered feedback as review manipulation.

**Output.** Score trend by release and plan. Two verbatim banks: what users love
(paywall headline source) and what to fix.

**Signal rule.** A score drop of 0.3 or more between releases is a regression
signal for FA10. "Like most" verbatims feed FA6 headline tests.

**Pitfalls.** Changing the scale or the wording. Both break the time series.

---

## SRV-05 How did you hear about us

**Type 1 · Onboarding profiling · FA 1, 6**

**Why run.** Self-reported attribution catches what MMPs and SKAN miss: word of
mouth, creators, organic social. RevenueCat documents a case where the gap
between survey answers and Meta-reported installs averaged 95 installs a day.

**Who and when.** Onboarding, early, before the paywall. Every new install.

**Route.** Onboarding quiz screen.

**Questions.**
- Q1. How did you hear about us? (shuffle)
  - TikTok
  - Instagram
  - YouTube
  - Facebook
  - App Store search
  - Google search
  - A friend or family member
  - Other (open line)

Tailor the channel list to the channels you spend on plus the top organic ones.
Freeze it after launch. Add new channels only, never rename.

**Output.** Weekly channel share, compared against MMP and ad network numbers.

**Signal rule.** A channel whose survey share runs above its attributed share for
4 weeks is under-attributed. Treat as context for spend tests, not as proof.
Channel-specific paywall copy (FA6) follows when one channel exceeds 30%.

**Pitfalls.** Reading HDYHAU as incrementality. It breaks down with many paid
channels at once. Use holdouts for spend decisions.

---

## SRV-06 Onboarding goal

**Type 1 · Onboarding profiling · FA 2, 8, 6**

**Why run.** The goal answer is the cheapest JTBD signal you get, and the input
for personalized onboarding and paywall copy.

**Who and when.** Onboarding, screen 2 or 3. Every new install.

**Route.** Onboarding quiz screen.

**Questions.**
- Q1. What brings you to [app]? Single select, 4 to 7 jobs taken from VoC
  language, plus Something else.

**Output.** Job share, and conversion by job once joined to revenue data.

**Signal rule.** A job with 15% or more of installs and conversion below half the
app average is a signal for FA8: the paywall talks past the job. Seeds a
job-matched paywall headline test.

**Pitfalls.** Asking without personalizing. The next screen must reflect the
answer.

---

## SRV-07 Current solution

**Type 1 · Onboarding profiling · FA 6, 4, 1**

**Why run.** Your real competitor is often paper, a free tool or doing nothing.
Price reads differently against each.

**Who and when.** Onboarding, after SRV-06.

**Route.** Onboarding quiz screen.

**Questions.**
- Q1. How do you do this today? (shuffle)
  - Another app
  - Pen and paper
  - A free tool or website
  - I don't, this is new for me
  - Something else

**Output.** Alternative share by job.

**Signal rule.** "Another app" above 30% opens a comparison angle for FA6 and
seeds SRV-27. "I don't" above 40% means the paywall sells a new habit, which
points at FA2 activation before price.

---

## SRV-08 Age bracket

**Type 1 · Onboarding profiling · FA 8, 4, 6**

**Why run.** Age splits willingness to pay and who holds the card. Teen-heavy
apps carry a parental payment gate no price fixes.

**Who and when.** Onboarding, optional screen.

**Route.** Onboarding quiz screen.

**Questions.**
- Q1. How old are you? Under 18 · 18 to 24 · 25 to 34 · 35 to 44 · 45 to 54 · 55
  or older · Prefer not to say

Brackets only. Never a birth date.

**Output.** Age mix, conversion by bracket.

**Signal rule.** A bracket with 20% or more of installs and near-zero conversion
is a segment for FA8 (route to an ad or free path) rather than a price problem.

**Pitfalls.** Audience risk. Declare in privacy labels. Minors raise consent and
store category rules. The client decides whether to ask and how to treat under
18 answers. Flag it every time.

---

## SRV-09 Gender

**Type 1 · Onboarding profiling · FA 8, 6**

**Why run.** Useful only where the product or the creative differs by audience
(fitness, health, dating, fashion). Skip it elsewhere.

**Who and when.** Onboarding, optional screen, only when the next screens change
with the answer.

**Route.** Onboarding quiz screen.

**Questions.**
- Q1. How do you describe yourself? Woman · Man · Non-binary · Prefer to
  self-describe (open line) · Prefer not to say

**Output.** Mix and conversion by answer.

**Signal rule.** Only acted on when conversion differs by 25% or more between
groups and a content difference explains the gap (FA6, FA8).

**Pitfalls.** Asking without using it costs trust and completion. Privacy label
declaration required. Client decides.

---

## SRV-10 Experience level

**Type 1 · Onboarding profiling · FA 2, 8**

**Why run.** Beginners and experts need different first sessions and respond to
different paywall proof.

**Who and when.** Onboarding, after SRV-06.

**Route.** Onboarding quiz screen.

**Questions.**
- Q1. How much experience do you have with [task]? New to this · Some
  experience · Expert

**Output.** Activation and conversion by level.

**Signal rule.** A level with activation 20% or more below average seeds an FA2
test of a level-matched first task.
