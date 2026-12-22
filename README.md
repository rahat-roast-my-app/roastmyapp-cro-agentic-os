# Mobile App CRO & Subscription Growth: Roastmyapp Agentic OS

A repo template for running a subscription app's monetization and onboarding growth work with AI agents: the audit,
the research, a ranked roadmap, every test from its hypothesis to its result, and what each test taught. Plain
Markdown, one CSV and a Python script, so it works with Claude Code, Cursor, Codex or any agent that reads files.

Made by [Roastmyapp](https://www.roastmyapp.co), from the structure we use with client apps. MIT licence: use it, change
it, share it.

## Start

1. Click **Use this template** on GitHub (or fork it), and open your copy in your agent.
2. Your agent reads `AGENTS.md` first, then `engagement.md`, then the `CONTEXT.md` of the stage it works in.
3. Read the made-up example test in `reference/examples/RMA-FA2-01-paywall-headline-by-goal/` to see every file filled.

## The stages

| Folder | Step | Holds |
|---|---|---|
| `01-audit/` | Audit | Findings ranked by revenue impact, the metrics pyramid, benchmarks, your loop score, the mistakes check |
| `02-insights/` | Mine insights | Voice of customer, competitors, studies, signals, the idea board |
| `03-roadmap/` | Rank | The opportunity tree, `roadmap.csv`, scenarios |
| `04-experiments/` | Build and launch | One folder per test, copied from `_template/` |
| `05-learnings/` | Compound wins | `experiments.csv` (built by `python3 scripts/index.py`), `learnings.md` |

Each `CONTEXT.md` says what goes in, what comes out, how to check it, and where a person says yes. Some name a skill
that does the work; those are Roastmyapp skills our clients get with their repo. Without them, follow the In, Out and
Check lines: they are enough to do the work by hand or with your own agent.

The method in one page: `reference/method.md`. The words: `reference/glossary.md`.

## Want it run with you

Roastmyapp audits, runs and reviews this work for subscription apps: https://www.roastmyapp.co
