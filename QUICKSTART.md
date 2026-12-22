# Quick start: your first hour

For a mobile app team with a subscription app. You need your agent (Claude Code, Cursor, Codex or any agent that reads
files) and access to your paywall tool and analytics.

1. **Make your copy.** Click **Use this template** on GitHub, clone it, open it in your agent.
2. **Connect your tools, read-only.** Follow `reference/setup/` for Superwall, RevenueCat, Adapty and your analytics.
3. **See it done once.** Skim `reference/examples/example-screen-time/`: a made-up screen time control app taken through all five stages.

Then paste these three prompts, one at a time. Your agent asks before it builds anything.

## Prompt 1: set up the repo for your app

```text
Read AGENTS.md. Then fill engagement.md for our app: <app name>, what it does, who is on the team, which tools we use.
Replace <App> with our app's name in every file. Ask me what you can't find.
```

## Prompt 2: run the audit

```text
Run the 01-audit stage. Read 01-audit/CONTEXT.md first. Our onboarding and paywall screenshots are in data/<date>-screens/.
Pull our funnel numbers from our tools, compare each with reference/benchmarks.md (report and page for every number),
and check reference/checklists/. Draft findings.md ranked by revenue impact. Show me the plan before you write.
```

## Prompt 3: plan your first test

```text
From 01-audit/findings.md, propose the first test. Mine reviews for the problem in our users' words
(customer-voice-mining), size it with test-design-calculator, and draft 04-experiments/<ID>-<slug>/experiment.md from
the template with a decision rule. Don't build anything until I say yes.
```

After the test runs: "Read out <ID> with experiment-readout", then `python3 scripts/index.py`.
