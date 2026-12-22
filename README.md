# Mobile App CRO & Subscription Growth: Roastmyapp Agentic OS

![Claude Code](https://img.shields.io/badge/Claude%20Code-D97757?logo=claude&logoColor=white)
![Cursor](https://img.shields.io/badge/Cursor-000000?logo=cursor&logoColor=white)
![Codex](https://img.shields.io/badge/Codex-555555)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue)](LICENSE)

It's easier than ever to build & ship a paywall test. But it's also easier than ever to test the wrong things first.

This repo gives your AI agents the folders, skills & benchmarks to find what to test first, and to remember what every
test taught you.

Made by [Roastmyapp](https://www.roastmyapp.co), from the structure we use with client apps. For mobile app teams with a
subscription app who run their own onboarding & paywall tests.

[How it works](#how-it-works) · [Why use it](#why-use-it) · [Quick start](#quick-start) ·
[Connect your tools](#connect-your-tools) · [The loop](#the-loop) · [What's inside](#whats-inside)

## How it works

You feed it your app, your numbers & what your users say. Your agent works through 5 stages. You make the calls.

```mermaid
flowchart TD
    subgraph feed["You feed it"]
        direction TB
        app["<b>Your app</b><br>screens, store page,<br>design files"]
        voice["<b>Customer voice</b><br>reviews, tickets,<br>surveys, interviews"]
        revenue["<b>Revenue</b><br>Superwall, RevenueCat,<br>Adapty"]
        behavior["<b>Behavior</b><br>PostHog, Mixpanel,<br>Amplitude"]
        rivals["<b>Competitors</b><br>their onboarding,<br>paywalls, reviews"]
        past["<b>Past tests</b><br>what you ran,<br>what happened"]
        app ~~~ behavior
        voice ~~~ rivals
        revenue ~~~ past
    end
    subgraph agent["Your AI agent runs 5 stages"]
        direction LR
        s1["1. Audit"] --> s2["2. Mine<br>insights"] --> s3["3. Rank"] --> s4["4. Build<br>& launch"] --> s5["5. Compound<br>wins"]
    end
    you{{"<b>You decide</b><br>the plan, going live,<br>the outcome &<br>the roadmap order"}}
    subgraph get["You get"]
        direction TB
        findings["Findings ranked<br>by revenue impact"]
        signals["Customer voice<br>& signals"]
        roadmap["A RICE-scored<br>roadmap"]
        plans["Test plans,<br>specs & QA"]
        readouts["Readouts &<br>a test database"]
    end
    feed --> agent --> you --> get
```

## Why use it

- **Stop re-running old tests.** Your agent reads every past result before it proposes a new one.
- **Know what a win is before you see data.** The decision rule is written first.
- **Switch agents any time.** It's Markdown, a CSV & Python.
- **Nothing goes live without your yes.**

## Quick start

1. Click **Use this template** at the top of this page, then open your copy in your agent.
2. Connect your tools, read-only ([see below](#connect-your-tools)).
3. Paste these 3 prompts, one at a time. Your agent asks before it builds anything.

**Prompt 1: set up the repo for your app**

```text
Read AGENTS.md. Then fill engagement.md for our app: <app name>, what it does, who is on the team, which tools we use.
Replace <App> with our app's name in every file. Ask me what you can't find.
```

**Prompt 2: run the audit**

```text
Run the 01-audit stage. Read 01-audit/CONTEXT.md first. Our onboarding and paywall screenshots are in data/<date>-screens/.
Pull our funnel numbers from our tools, compare each with reference/benchmarks.md (report and page for every number),
and check reference/checklists/. Draft findings.md ranked by revenue impact. Show me the plan before you write.
```

**Prompt 3: plan your first test**

```text
From 01-audit/findings.md, propose the first test. Mine reviews for the problem in our users' words
(customer-voice-mining), size it with test-design-calculator, and draft 04-experiments/<ID>-<slug>/experiment.md from
the template with a decision rule. Don't build anything until I say yes.
```

After the test runs, ask "Read out `<ID>` with experiment-readout", then run `python3 scripts/index.py`.

> [!TIP]
> Want to see it done first? [`example-campsites`](reference/examples/example-campsites/) is a made-up RV & camping app
> taken through all 5 stages, with a winning test, a losing one & practice data.

## Connect your tools

![Superwall](https://img.shields.io/badge/Superwall-555555)
![RevenueCat](https://img.shields.io/badge/RevenueCat-F2545B?logo=revenuecat&logoColor=white)
![Adapty](https://img.shields.io/badge/Adapty-555555)
![PostHog](https://img.shields.io/badge/PostHog-000000?logo=posthog&logoColor=white)
![Mixpanel](https://img.shields.io/badge/Mixpanel-7856FF?logo=mixpanel&logoColor=white)
![Amplitude](https://img.shields.io/badge/Amplitude-555555)

Find your tool, connect its MCP server to your agent, then ask the first question.

| You use | Connect | Your agent can read | Ask it first |
|---|---|---|---|
| **Superwall** | [MCP](https://superwall.com/docs/agents/mcp) · [setup](reference/setup/superwall.md) | Campaigns, audiences, paywalls & their results | "Which paywall tests have we run, and what did each one show?" |
| **RevenueCat** | [MCP](https://www.revenuecat.com/docs/tools/mcp) · [setup](reference/setup/revenuecat.md) | Products, offerings & subscription data | "What are our trial to paid, plan mix & refunds next to the benchmarks?" |
| **Adapty** | [MCP](https://adapty.io/docs/adapty-mcp) · [setup](reference/setup/adapty.md) | Paywalls, placements & A/B tests | "Which placements have a paywall, and which were never tested?" |
| **PostHog** | [MCP](https://posthog.com/docs/model-context-protocol) · [setup](reference/setup/analytics.md) | Your funnel, screen by screen | "Where do users drop off between install & paywall?" |
| **Mixpanel** | [MCP](https://docs.mixpanel.com/docs/mcp) · [setup](reference/setup/analytics.md) | Your funnel, screen by screen | "Which onboarding screen loses the most users?" |
| **Amplitude** | [MCP](https://amplitude.com/docs/amplitude-ai/amplitude-mcp) · [setup](reference/setup/analytics.md) | Your funnel, screen by screen | "Do all the events our next test needs fire?" |

> [!IMPORTANT]
> Start read-only, and keep your keys in your agent's own settings, never in this repo.

## The loop

There are 2 loops. The outer one runs once per sprint. The inner one runs once per test, inside stage 4.

```mermaid
flowchart TD
    audit["<b>1. Audit</b><br>where you lose money"]
    insights["<b>2. Mine insights</b><br>what users say & do"]
    rank["<b>3. Rank</b><br>what to test first"]
    subgraph build["4. Build & launch, once per test"]
        direction LR
        plan["<b>Plan</b><br>win rule first"] --> qa["<b>QA</b><br>every variant"] --> launch{{"<b>Launch</b><br>your yes"}} --> monitor["<b>Monitor</b><br>no early reads"] --> read["<b>Read</b><br>whole funnel"] --> share["<b>Share</b><br>win or loss"]
    end
    wins["<b>5. Compound wins</b><br>every result written down"]
    again(["Next sprint, back to 1. Audit"])
    audit --> insights --> rank --> build --> wins -.-> again
```

### One test after another

Every result changes what you test next, the losses too. This is the [example app](reference/examples/example-campsites/)
in the repo. The app & its numbers are made up, and trial starts are counted per paywall view.

```mermaid
flowchart TD
    t1["<b>Test 1</b><br>Paywall names how you camp<br>Trial starts 6.00% → 6.90%<br>✅ Win"]
    t2["<b>Test 2</b><br>Annual plan first<br>Trial starts 6.90% → 6.21%<br>❌ Loss"]
    t3["<b>Test 3</b><br>Offline maps paywall<br>⏭️ Next on the roadmap"]
    t1 -- "The doubt was fit, not price.<br>Ship it as the new control." --> t2
    t2 -- "What competitors do<br>is not proof.<br>Keep the monthly plan first." --> t3
```

Why we work this way: [how AI agents & humans will work on app growth in 2027](https://www.roastmyapp.co/mobile-app-cro-growth-consulting-services).

## What's inside

```text
├── 01-audit/         Findings ranked by revenue impact, metrics pyramid, benchmarks
├── 02-insights/      Voice of customer, competitors, studies, signals, idea board
├── 03-roadmap/       Opportunity tree, roadmap.csv, scenarios
├── 04-experiments/   One folder per test, copied from _template/
├── 05-learnings/     experiments.csv & learnings.md, read before every new test
├── reference/        Method, glossary, benchmarks, checklists, tool setup, the example app
├── prototype/        Your recommended journey & the analytics tracking plan
├── data/             Your raw exports & screenshots, never edited
└── .claude/skills/   7 skills
```

Each stage folder has a `CONTEXT.md` that tells your agent what goes in, what comes out, how to check it & where a person
says yes. The method in one page is [`reference/method.md`](reference/method.md).

| Skill | What it does |
|---|---|
| [`customer-voice-mining`](.claude/skills/customer-voice-mining/SKILL.md) | Finds what users say in reviews, Reddit, interviews & tickets |
| [`app-store-review-scraper`](.claude/skills/app-store-review-scraper/SKILL.md) | Exports an iOS app's public reviews from every country |
| [`survey-inventory`](.claude/skills/survey-inventory/SKILL.md) | Picks the right survey, with its wording & trigger |
| [`test-design-calculator`](.claude/skills/test-design-calculator/SKILL.md) | Sizes a test before launch & checks its split on launch day |
| [`variant-qa`](.claude/skills/variant-qa/SKILL.md) | Checks a variant before it goes live |
| [`experiment-readout`](.claude/skills/experiment-readout/SKILL.md) | Reads a test & turns it into a learning |
| [`experiment-loop`](.claude/skills/experiment-loop/SKILL.md) | Runs the whole test program |

> [!NOTE]
> Some `CONTEXT.md` files name skills that aren't in this repo, mostly for the audit & the roadmap. They're part of
> Roastmyapp's full skill set. Without them, your agent works from the [checklists](reference/checklists/),
> [benchmarks](reference/benchmarks.md) & the In, Out and Check lines in each `CONTEXT.md`.

## Updates and help

- Questions and ideas: [GitHub Issues](https://github.com/rahat-roast-my-app/roastmyapp-cro-agentic-os/issues). Pull requests for fixes are welcome.
- New versions are tagged [releases](https://github.com/rahat-roast-my-app/roastmyapp-cro-agentic-os/releases). [`CHANGELOG.md`](CHANGELOG.md) says what changed.
- MIT licence: use it, change it, share it.

---

Want a second pair of eyes on your onboarding & paywall? Roastmyapp audits, runs and reviews this work for subscription
apps: https://www.roastmyapp.co · New tests, teardowns and updates to this repo: https://roastmyapp.substack.com
