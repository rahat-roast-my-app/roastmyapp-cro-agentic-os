# Delivery routes

Three routes. Pick by question count, by where the answer is needed, and by
whether the wording must change without an app release.

| Route | Best for | Question count | Change without release | Surveys |
|---|---|---|---|---|
| Hosted web form | Pricing studies, research, anything with branching or 4+ questions | 4 to 11 | Yes | SRV-03, SRV-13, SRV-14, SRV-15, SRV-21, SRV-22, SRV-26 (email) |
| Native in-app sheet | Exit moments, micro-surveys, anything tied to an in-app event | 1 to 3 | Yes, if options load from remote config | SRV-01, SRV-02, SRV-04, SRV-11, SRV-12, SRV-16 to SRV-20, SRV-23 to SRV-27 |
| Onboarding quiz screen | Profiling answers needed before the paywall | 1 per screen | Yes, if the quiz renders from remote config | SRV-05 to SRV-10 |

## Hosted web form

An in-app sheet with one line and one button opens the form in the system
browser. Tally, Typeform or a RoastMyApp-built HTML page.

**Page rules.** One question per page. No subheadlines. Numbered question badge,
lettered options, OK button, progress bar. Intro page states the currency
assumption for any pricing study. Thank-you page with nothing to click except
close.

**Properties on the URL.** Never ask what the app knows.

| Parameter | Values |
|---|---|
| `uid` | Anonymous install ID |
| `plan` | active, trial, lapsed, never_paid |
| `product_id`, `price_local` | Current plan and price, for anyone who has seen one |
| `country`, `locale`, `currency` | From the device and StoreKit |
| `app_version`, `days_since_install`, `session_count` | From the app |
| `trigger` | Which rule fired the sheet |
| `source` | Entry point when one form serves several (delete, settings, cancel) |
| App-specific usage | Items saved, ads watched, hours banked, permission states |

**Collection.** POST to one endpoint per app. Store the survey ID (SRV-xx), the
round, timestamps and seconds taken. Remove any debug payload before shipping.

## Native in-app sheet

A bottom sheet over the current screen. Built once by the client, reused by
every survey.

**Build once.**
- One sheet component: title, 2 to 7 options, optional open line, close control.
- Options, wording and presentation share load from remote config.
- Shuffle on open, Other anchored last.
- One tap answers single-select. No Continue button on exit surveys.
- Completion callback fires the next step (offer, open text, store deep link).

**Queue and cooldown, in remote config.**
- One prompt per user per 30 days across all surveys.
- Priority: exit surveys (SRV-01, SRV-02, SRV-11), then the Type 2 rotation
  slot, then Type 1 feedback.
- Exclusions: first session, paywall session (SRV-11 aside), error states,
  permission prompts, the first 10 seconds after launch.

## Onboarding quiz screen

A survey question shown as an onboarding step.

- One question per screen, single tap advances.
- The next screen reflects the answer. Name the job back, adjust the plan, pick
  the example. No reflection, no question.
- Order: goal (SRV-06) before level (SRV-10) before demographics (SRV-08,
  SRV-09). HDYHAU (SRV-05) early, while the memory of the source is fresh.
- Optional screens show "Prefer not to say" or a skip.
- Wording freezes on ship. New channels in SRV-05 get added, never renamed.

## Store and platform constraints

**Cancellation.** iOS and Google Play own the cancel button. Apps cannot cancel
for the user or pause an auto-renewable subscription on iOS. Intercept the
in-app Manage Subscription tap, then deep link to the store page. Apple's
Retention Messaging API (pre-release, request access) shows one message, image,
plan switch or promotional offer on Apple's own cancel page. It does not collect
a reason.

**Deletion.** No uninstall hook on either platform. iOS home screen quick actions
appear in the long-press menu above Remove App and open a survey from there. Android
relies on the lapsed-user fallback.

**Review prompts.**
- Google: no question before or during the in-app review prompt, including
  "Do you like the app?" and "Would you rate 5 stars?". No button triggering the
  API.
- Apple: guideline 3.2.2(x) bars forcing a rating or review to access
  functionality. The guidelines name filtered feedback as review manipulation.
- Rule for this library: SRV-04 and SRV-23 never decide who sees the store
  review prompt. The prompt fires on its own schedule after success moments.

**Privacy.** Declare survey data in the App Store privacy label and the Play data
safety form, including age and gender. Email only with explicit permission copy.
Minors: flag to the client. The client sets the rule.
