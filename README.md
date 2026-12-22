# Mobile App CRO & Subscription Growth: Roastmyapp Agentic OS

A repo template for running a subscription app's monetization and onboarding growth work with AI agents: the audit,
the research, a ranked roadmap, every test from its hypothesis to its result, and what each test taught. Plain
Markdown, one CSV and a Python script, so it works with Claude Code, Cursor, Codex or any agent that reads files.

Made by [Roastmyapp](https://www.roastmyapp.co), from the structure we use with client apps. MIT licence: use it, change
it, share it.

## Start

For mobile app teams with a subscription app who run their own onboarding and paywall tests.

1. Click **Use this template** on GitHub (or fork it), and open your copy in your agent.
2. Follow `QUICKSTART.md`: connect your tools, then three prompts take you from an empty repo to your first test plan.
3. See it done once: `reference/examples/example-campsites/` is a made-up RV & camping app taken through all five
   stages, with a winning test, a losing one and practice data.

## What's inside

| | |
|---|---|
| The five stages | one folder each, with a `CONTEXT.md`: what goes in, what comes out, how to check it, where a person says yes |
| 7 skills | `.claude/skills/`: plan a test, QA it, read it out, run the loop; mine reviews, scrape App Store reviews, pick a survey |
| Benchmarks | `reference/benchmarks.md`: key numbers from RevenueCat, Adapty and FunnelFox reports, each with its report and page |
| Checklists | `reference/checklists/`: onboarding pillars, 17 paywall mistakes, the 11 focus areas, launch and readout |
| Guides | `reference/guides/` and `prototype/`: the audit kickoff, experiment readouts, the analytics tracking plan |
| Tool setup | `reference/setup/`: Superwall, RevenueCat, Adapty, PostHog, Mixpanel, Amplitude |

## The stages

| Folder | Step | Holds |
|---|---|---|
| `01-audit/` | Audit | Findings ranked by revenue impact, the metrics pyramid, benchmarks, your loop score, the mistakes check |
| `02-insights/` | Mine insights | Voice of customer, competitors, studies, signals, the idea board |
| `03-roadmap/` | Rank | The opportunity tree, `roadmap.csv`, scenarios |
| `04-experiments/` | Build and launch | One folder per test, copied from `_template/` |
| `05-learnings/` | Compound wins | `experiments.csv` (built by `python3 scripts/index.py`), `learnings.md` |

Each `CONTEXT.md` names the skill that does the work. The 7 in `.claude/skills/` come with this repo; the others are
in Roastmyapp's full skill set. Without a skill, follow the In, Out and Check lines: they are enough to do the work by
hand or with your own agent.

The method in one page: `reference/method.md`. The words: `reference/glossary.md`.

## Updates and help

- Questions and ideas: GitHub Issues and Discussions. Pull requests for fixes are welcome.
- New versions are tagged releases; `CHANGELOG.md` says what changed.

---

Want a second pair of eyes on your onboarding & paywall? Roastmyapp audits, runs and reviews this work for subscription
apps: https://www.roastmyapp.co · New tests, teardowns and updates to this repo: https://roastmyapp.substack.com
