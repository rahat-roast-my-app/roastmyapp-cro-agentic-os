# Segments, jobs, outcomes and the buying decision

Read this before Step 2. It holds the coding every entry gets and the method behind 5 parts of the worksheet (round 5,
24 Nov 2026): personas (tab 02), jobs and outcomes (tab 01), buy triggers (tab 08), buy barriers (tab 09) and
unprompted asks (rows in tabs 12 and 13). The section letters O to S below are the old names of those parts.
They answer the questions a founder asks first: **who are these people, what did they hire the app for, what made the
ones who pay pay, and what stopped the rest.**

Contents:
1. Code every entry, not only the quotes
2. O. Personas and segment distribution
3. P. Jobs to be done and outcomes per persona
4. Q. Why they buy
5. R. What stops them buying
6. S. Unprompted asks
7. Where these sections land in the worksheet

---

## 1. Code every entry, not only the quotes

The Raw Quotes tab holds the best quotes. Counts need every entry. Give every meaningful entry these fields, in the
Coded entries tab (tab 21):

| Field | Values | Rule |
|---|---|---|
| Themes | the run's theme list (T01, T02 …) | multi-tag; a review can raise 3 themes |
| Persona | the run's persona list, or blank | **only where the writer says who they are or why they use it**; blank is the honest default |
| Job | the run's job list, or blank | what they were trying to get done |
| Journey stage | store page · first run · onboarding paywall · trial · paying · lapsed | where the moment they describe happened |
| Buying role | driver · barrier · neither | does this entry explain a purchase, or a non-purchase? |
| Intensity | 1-5 | as in Step 2 |

- **Under ~1,500 entries:** read and code each one by hand.
- **Above that:** write a keyword rule per theme (title + text, case-insensitive, Unicode fonts folded, every language
  in the corpus), put the rules in the Theme rules tab (tab 22), read at least 20 hits per theme to check the rule, and
  say on Tab 0 that **counts are floors** (rules miss slang and non-Latin scripts). Personas are always read, never
  keyword-assigned: a keyword pass finds candidates ("work", "school", "travel", "blind", "kids"), and most hits are
  false ("doesn't work", "trip planner"). Read each one and keep only the true ones.

---

## 2. O. Personas and segment distribution

Step 1 of `personalize-onboarding`, done from the voice data.

**Find them.** Start from the client's guess (Step 0) and from IDENTITY tags, then search for self-descriptions in
every language: occupation (work, commute, shift, nurse, student, school, uni), life situation (new to the city,
moved, no car, no licence, retired, parent, kids, family), need (blind, VoiceOver, wheelchair, injured, large text),
use moment (travel, holiday, abroad, gym, bedtime), and frequency (every day, twice a year, rarely).

**Table, one row per persona:**

| Persona | Entries | Share of the entries placed | Avg ★ | Since [last 12-24 months] | Avg intensity | Price mentions | Lead quote |
|---|---|---|---|---|---|---|---|

Then say plainly, on Tab 0 and in the report:
- **How many entries name a persona at all** (often 10-20%). Shares describe people who explain themselves, not all users.
- **Which personas are growing** (recent count) and which are a **past cohort** (all entries years old, e.g. users who
  arrived when an older app was shut down). Do not build for a past cohort.
- **Which personas cannot be sized** (1-2 entries): "no data", never a share.
- **Which groups are sensitive:** disability and health, children and families, age. Report them; never turn them
  into an onboarding question. Serve them with a feature or setting (larger text, read alerts aloud) and watch who
  turns it on. Demographic answers may shape copy and proof, never which offer or price a user gets.

**Planning estimate of installs.** Only when the user asks for one, and labelled as judgment: a range per group with
the reason it differs from the review share (review writers lean to strong feelings and long tenure; the routine
majority rarely says who they are). Never present it as data.

**Replace the estimate with 1 question.** Propose the onboarding question that would measure the split within 1-2
weeks (installs a day x 7 = answers a week): one tap, 4-5 answers, each answer sending the user somewhere different.
Rank candidates with `personalize-onboarding/references/question-spread.md` (work 2.64x, who is it for 1.85x …).
Ask about the job or use, not the person, when the job is what divides behaviour. Store the answer as a user
attribute (RevenueCat, PostHog, Mixpanel, Amplitude, OpenPanel) from day one.

**Readiness, 1 line each** (from `personalize-onboarding`): a steady channel? does the base flow work for everyone
(name the weakest funnel number)? enough volume (100+ installs a day for a paywall-only test)? is something else hotter?

---

## 3. P. Jobs to be done and outcomes per persona

**Jobs.** Name each job as the user's verb ("check the next departure at the stop", "plan a trip from A to B",
"make my bio look different from everyone's"). Count entries per job and average rating, then a **persona x job**
matrix. The matrix usually shows that 2 jobs carry the app and that they split the personas: that split is the
personalization axis.

**Job statement per persona**, in this form, assembled from their words and citing the entries it is built from:

> When **[the situation, in their words]**, I want to **[the job]**, so I can **[the outcome they name]**,
> without **[the constraint they name]**.

The *without* clause is where the buying decision hides: "without paying, without giving anyone my card, without
getting scammed by another fake app" (a font keyboard app, where many users were children with no card). Leave it
out only when no entry names a constraint.

**Outcomes, 3 kinds per persona**, each with count and 1-2 quotes:

| Kind | Question | Example of the form |
|---|---|---|
| Functional | What gets done? | "I use it every day for my bus and never miss any bus" |
| Emotional | How does it feel? | "now I'm confident and less scared and anxious" |
| Social | How do others see them? | "My friends are already asking me how I do it" |

Split **desired** outcomes (what they want) from **achieved** ones (what they say happened). An achieved outcome with
a number or timeframe goes on the paywall as proof; a desired one with no achieved twin is a promise the product may
not keep yet.

---

## 4. Q. Why they buy (purchase drivers)

Every entry that says why the writer paid, or that paying was worth it. Group them; typical groups:

| Driver | What the entry says |
|---|---|
| Proof first | the app worked or was right for them before they paid ("Spot on timing, well worth the money") |
| One feature worth paying for | a named feature (live tracking, widgets, a font pack) |
| Removing an annoyance | ads, limits, waiting |
| Value for money | "worth every cent", compared with a cost they know |
| Trust | privacy, a small team, support that answered |
| A trigger moment | a trip, a move, a lost car, an exam, a deadline |
| Others see it | friends ask, family uses it too |

For each group: count, share of all driver entries, persona mix, journey stage, 2-3 quotes, and the **surface it
belongs on** (paywall headline, proof, placement after the moment of proof …). Also list **what fans defend for free**:
users who argue for the free path on the client's behalf (a font keyboard app's fans banked 200 hours of ad-earned
access and defended the trade in reviews). That is a free-tier driver, not a barrier.

---

## 5. R. What stops them buying (purchase barriers)

Every entry that explains a non-purchase, a cancellation or a refund. Group by **why**, then place each group on the
**journey stage** where it fires:

| Barrier | Typical words | Stage | Where the fix lives |
|---|---|---|---|
| Expected it to be free, or the official app | "not a free app", "I thought it was the city's app" | store page | FA1 store subtitle, screenshot 1 |
| Trust | "scam", "fake", "they read my passwords" | first run, permissions | FA2 / FA6 explainer before the prompt |
| Asked before it proved itself | "upsell before I've even used the app" | onboarding paywall | FA3 placement after the aha |
| Did not understand the offer | "charged instead of a trial", "couldn't tell the plans apart" | paywall, App Store sheet | FA5 trial timeline, plan names |
| Doesn't fit my case | "my city/line/language is missing" | any, often after paying | FA5 / FA8 say what their case gets |
| Price level | "$40 a year for a texting app" | paywall | FA4, only after comprehension is ruled out |
| Can't pay | "my dad says it has to be free", no card | paywall | FA7 free or earned path |
| Billing went wrong | restore failed, charged twice, ads after paying | trial, paying | FA9 post-purchase |
| The core doesn't work | crashes, wrong data | any | FA10, not a monetization fix |

For each group: count, 1★ share, persona mix, stage, 2-3 quotes, counter-evidence (an entry that disproves it, from
the Objection Map), and the destination surface. **Check the live paywall and price before calling anything a price
barrier**: most price complaints are expectation or comprehension failures, and they go to the store page or the
paywall screen, not to Pricing. Then a **barrier x stage** table: it shows which stage loses the most people, and it
is usually not the paywall.

The Objection Map (C) stays: it holds response copy per objection. Q and R are the counted, grouped view a founder
reads first.

---

## 6. S. Unprompted asks

Prices, durations, plan forms and features users propose without being asked: "48 hours", "8 ads for 3 days",
"a much cheaper lifetime", "$0.50 per keyboard", "platform numbers on departures". Count each, quote it, and mark
which are **free experiment variants** (a ready-made test arm) and which the client's own experiment history already
answered. Kept apart from the wishlist in the Pain/Desire tabs because they name a deal, not a feature.

---

## 7. Where these sections land in the worksheet

The tab layouts live in SKILL.md, Step 5 (23 numbered tabs, one idea each). From this file:

| Section | Worksheet tab |
|---|---|
| 1. Coding | 21 Coded entries, 22 Theme rules, 20 Theme counts |
| 2. O. Personas | 02 Personas (opened by the "Who your user is" portrait) |
| 3. P. Jobs and outcomes | 01 Job to be done |
| 4. Q. Why they buy | 08 Buy triggers |
| 5. R. What stops them | 09 Buy barriers (verbatim lines against paying also go to 10 Objections) |
| 6. S. Unprompted asks | rows in 13 Monetization signals (prices, durations, plan forms) and 12 Product signals (features, kind Build) |
