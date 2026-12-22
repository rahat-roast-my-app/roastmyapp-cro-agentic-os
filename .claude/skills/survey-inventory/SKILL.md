---
name: survey-inventory
description: "RoastMyApp's reference library of every survey a mobile subscription app runs, split into Type 1 (ship once and forget) and Type 2 (ship periodically for instrumentation), each with SRV-xx ID, exact wording, trigger, sample target, focus-area mapping and the rule for turning answers into SIG signals and RICE rows. Bundles scripts for Van Westendorp, Gabor-Granger, MaxDiff and sample size. Use whenever survey work comes up for a subscription app: picking surveys, writing questions, triggers or sample sizes, pricing studies, onboarding profiling (how did you hear about us, age, gender, goal), cancellation, paywall decline or app deletion surveys, PMF, JTBD, NPS, feature requests, or analysing survey results into experiments. Trigger on survey, micro-survey, exit survey, cancellation reason, willingness to pay, Van Westendorp, Gabor-Granger, MaxDiff, Sean Ellis, NPS, HDYHAU, onboarding quiz questions, survey inventory, SRV-."
---

# Survey Inventory

A reference library. 27 surveys, each with a fixed ID, a type, the focus areas it
feeds, exact wording, a trigger, a sample target, the output to expect and the
rule for turning the output into a signal.

This skill decides what to ask, when, of whom, and what to do with the answers.
It does not build survey pages and it does not design paywalls. Analysis for the
three pricing methods runs through the bundled scripts.

## Files

| File | Read when |
|---|---|
| `references/catalog-type1.md` | You need a Type 1 survey (SRV-01 to SRV-10) in full |
| `references/catalog-type2.md` | You need a Type 2 survey (SRV-11 to SRV-27) in full |
| `references/focus-area-map.md` | You start from a focus area or a funnel leak and need the right survey |
| `references/delivery-routes.md` | You write a trigger, pick a route, pass properties, or check store policy |
| `references/benchmarks.md` | You quote a response rate, sample size or threshold. Every number is cited |
| `references/signals.md` | You turn results into SIG-xx signals, RICE rows and experiments |
| `references/output-modes.md` | You write the deliverable, internal brief or client spec |
| `scripts/` | You analyse Van Westendorp, Gabor-Granger or MaxDiff data, or size a sample |

Read the catalog entry before writing any question. Do not paraphrase validated
instruments (Sean Ellis, Van Westendorp, NPS). Their wording is the method.

## The two types

**Type 1. Ship once and forget.** Attaches to a moment the user never repeats or
to a question whose answer you want as a time series: cancelling, deleting,
first launch, a permanent feedback entry. Wording freezes on ship day. Editing a
permanent question breaks comparison with every answer collected before. Read
quarterly. No sample target and no window: the survey never closes.

**Type 2. Ship periodically for instrumentation.** Attaches to a decision on the
table. Declare the decision, the sample target and the window before fielding.
Close at the target or the window, whichever lands first. Decide. Rotate the next
survey into the slot. One Type 2 survey in market per audience at a time.

| | Type 1 | Type 2 |
|---|---|---|
| Purpose | Catch a moment you never get back | Close a decision on the table |
| Lifespan | Permanent | One window, then closed |
| Wording | Frozen | Rewritten per rotation |
| Length | 1 to 5 questions | 1 to 3 questions. Pricing studies run 6 to 11 |
| Read | Quarterly, qualitative first | At the target, against a pre-declared rule |
| Fails when | Wording drifts | Left running past its window |

## Index

**Type 1. Ship once and forget**

| ID | Survey | Family | Primary FA |
|---|---|---|---|
| SRV-01 | Subscription cancellation flow | Monetization | 11 |
| SRV-02 | App deletion survey | Lifecycle | 11, 10 |
| SRV-03 | Feature requests and feedback | Product | 10 |
| SRV-04 | Experience rating and improvement | Product | 10, 1 |
| SRV-05 | How did you hear about us | Onboarding profiling | 1, 6 |
| SRV-06 | Onboarding goal | Onboarding profiling | 2, 8 |
| SRV-07 | Current solution | Onboarding profiling | 6, 4 |
| SRV-08 | Age bracket | Onboarding profiling | 8, 4 |
| SRV-09 | Gender | Onboarding profiling | 8, 6 |
| SRV-10 | Experience level | Onboarding profiling | 2, 8 |

**Type 2. Ship periodically for instrumentation**

| ID | Survey | Family | Primary FA |
|---|---|---|---|
| SRV-11 | Paywall decline micro-survey | Monetization | 5, 7, 4 |
| SRV-12 | Offer comprehension check | Monetization | 5, 4 |
| SRV-13 | Willingness to pay (Van Westendorp + NMS) | Monetization | 4 |
| SRV-14 | Gabor-Granger demand curve | Monetization | 4 |
| SRV-15 | MaxDiff value ranking | Monetization | 4, 6 |
| SRV-16 | Billing term preference | Monetization | 4 |
| SRV-17 | Free tier value exchange | Monetization | 4, 3 |
| SRV-18 | Install expectation gap | Onboarding | 1, 2 |
| SRV-19 | Trial check-in | Lifecycle | 9 |
| SRV-20 | Post-purchase reason to buy | Monetization | 6, 9 |
| SRV-21 | Product-market fit (Sean Ellis) | Research | 6, 10 |
| SRV-22 | Jobs to be done switch survey | Research | 2, 6, 8 |
| SRV-23 | Relational NPS | Product | 10, 11 |
| SRV-24 | Core feature friction | Product | 10 |
| SRV-25 | Plan upgrade intent | Monetization | 7, 4 |
| SRV-26 | Lapsed subscriber win-back | Lifecycle | 7, 11 |
| SRV-27 | Competitor comparison | Research | 6, 1 |

## How to pick surveys for an app

1. **Start from the leak, not the survey.** Find the biggest drop in the funnel
   or the loudest theme in the VoC worksheet. Open `focus-area-map.md` at the
   matching focus area. Pick the surveys listed for it.
2. **Ship Type 1 first.** Type 1 surveys collect from day one and never close.
   Every week without them is data nobody recovers. SRV-01, SRV-04 and SRV-05
   are the default first three for any live app.
3. **Sequence Type 2 by decision dependency.** Comprehension before price
   (SRV-12 before SRV-13). Value ranking before packaging (SRV-15 before a plan
   restructure). Range before curve (SRV-13 before SRV-14).
4. **Check volume against the target.** Run `scripts/sample_size.py` with daily
   active users and the trigger reach. If the window exceeds 6 weeks, widen the
   trigger or move the study to a higher-volume app in the portfolio.
5. **Name the decision before fielding.** Every Type 2 brief states: the
   decision, the read rule ("if more than 40% pick X, we do Y"), the target and
   the window. A survey with no read rule does not ship.

## Hard rules

- One survey prompt per user per 30 days across all surveys. Priority when two
  qualify: Type 1 exit surveys, then Type 2 in rotation, then Type 1 feedback.
- Never prompt in a first session, in a session with a paywall view (except
  SRV-11, which fires on the dismissal itself), after an error, or during a
  permission prompt.
- Dismissal is free. A close control on every survey. No gate, no second ask.
- No survey blocks a cancel or a delete. The exit path stays one tap away.
- No incentive paid in the currency the survey measures. Free premium days
  corrupt a pricing study and a value-exchange study.
- Pass known facts on the URL or from the session. Never ask the app's own data
  back (plan, country, tenure, usage).
- Onboarding questions give something back. A profiling answer with no visible
  effect on the next screens is a survey dressed as onboarding. Personalize or
  cut it.
- Store policy. Google forbids any question before or during the in-app review
  prompt. Apple names filtered feedback as review manipulation. Never route the
  store review prompt by satisfaction score. See `delivery-routes.md`.
- Below the sample floor a result is a quote source, not a number. Score the
  hypothesis at the input level's ceiling, not higher.
- Age, gender and anything a minor answers: flag the audience risk to the
  client (privacy labels, consent, minors). The client sets the rule.

## Output modes

Two modes. Default to the internal brief. Write the client spec when the
person asks for something to send, mentions the client by name in a sending
context, or says client version. Templates live in `output-modes.md`.

- **Internal brief.** For RoastMyApp. Survey IDs, method detail, read rules,
  sample math, script commands, open risks.
- **Client spec.** For the founder. What to build, where it fires, the exact
  wording, what you learn and the decision it unlocks. No method jargon without
  a one-line plain explanation. House style via `save-as-pdf`.

## Handoffs

- Results with open text → `customer-voice-mining` treats survey free text as a
  quote source.
- Results ready to present → `visualize-signals` with the SIG rules in
  `signals.md`.
- Pricing results → `pricing-test` to place the finding on the pricing pyramid
  before writing an FA4 hypothesis.
- Experiments seeded → `mobile-app-monetization-cro-framework-by-roastmyapp`
  for RICE scoring, `focus-area-handover-doc` for the client write-up.
