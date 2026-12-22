# Skills

Claude Code loads these by themselves. Other agents: read the `SKILL.md` when a `CONTEXT.md` names it.

| Skill | What it does |
|---|---|
| `test-design-calculator` | Plans an A/B test before launch and checks its split on launch day, with a stdlib Python script |
| `variant-qa` | QA any onboarding or paywall variant before it goes live |
| `experiment-readout` | Read out a running or finished A/B test (onboarding, paywall, pricing) the Roastmyapp way, and turn it into a learning the next test starts from |
| `experiment-loop` | Run the test program end to end so every test teaches something and wins add up |
| `customer-voice-mining` | Extract customer voice (VoC) from reviews, Reddit, interviews, surveys, support tickets or ad comments, for the client's app or competitors' |
| `app-store-review-scraper` | Export an iOS app's public App Store reviews, every country merged, to Excel and CSV with Roastmyapp's own script (Apple's public feed, no key, up to the 500 newest reviews per country) |
| `survey-inventory` | RoastMyApp's reference library of every survey a mobile subscription app runs, split into Type 1 (ship once and forget) and Type 2 (ship periodically for instrumentation), each with SRV-xx ID, exact wording, trigger, sample target, focus-area mapping and the rule for turning answers into SIG signals and RICE rows |

A `CONTEXT.md` or a skill that names one not listed here (experiment-launch, experiment-data-pull, the framework and
audit skills) points to Roastmyapp's full skill set. Without it, follow the In, Out and Check lines by hand.
