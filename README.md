# Mobile App CRO & Subscription Growth: Roastmyapp Agentic OS

![Claude Code](https://img.shields.io/badge/Claude%20Code-59636e?logo=claude&logoColor=white)
![Cursor](https://img.shields.io/badge/Cursor-59636e?logo=cursor&logoColor=white)
![Codex](https://img.shields.io/badge/Codex-59636e)
[![License: MIT](https://img.shields.io/badge/License-MIT-59636e)](LICENSE)

It's easier than ever to build & ship an onboarding, paywall or product test. But it's also easier than ever to test the wrong things first.

This repo gives your AI agents the folders, skills & benchmarks to find what to test first, and to remember what every
test taught you. A human in the loop makes every final call.

Made by [Roastmyapp](https://www.roastmyapp.co), from the structure we use with client apps. For mobile app teams with a
subscription app who run their own onboarding, paywall & product tests.

[![How it works](.github/readme/how-it-works.svg)](#how-it-works)
[![Why use it](.github/readme/why-use-it.svg)](#why-use-it)
[![Quick start](.github/readme/quick-start.svg)](#quick-start)
[![Connect your tools](.github/readme/connect-your-tools.svg)](#connect-your-tools)
[![The loop](.github/readme/the-loop.svg)](#the-loop)
[![What's inside](.github/readme/whats-inside.svg)](#whats-inside)

## How it works

You feed it your app, your numbers & what your users say. Your agent works through 5 stages & recommends. A human in the
loop reviews its work & makes the final call.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#151b23', 'mainBkg': '#151b23', 'nodeBorder': '#656c76', 'primaryBorderColor': '#656c76', 'primaryTextColor': '#f0f6fc', 'nodeTextColor': '#f0f6fc', 'textColor': '#f0f6fc', 'titleColor': '#f0f6fc', 'lineColor': '#9198a1', 'clusterBkg': '#0d1117', 'clusterBorder': '#656c76', 'edgeLabelBackground': '#151b23', 'tertiaryTextColor': '#f0f6fc'}}}%%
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
    subgraph human["Human in the loop makes the final call"]
        direction LR
        h1["<b>What to test</b><br>reviews the plan<br>& the roadmap"] --> h2["<b>What goes live</b><br>& how it's<br>deployed"] --> h3["<b>Which variant wins</b><br>win, loss or<br>inconclusive"] --> h4["<b>What happens next</b><br>ship it, stop it<br>or test again"]
    end
    subgraph get["You get"]
        direction TB
        findings["Findings ranked<br>by revenue impact"]
        signals["Customer voice<br>& signals"]
        roadmap["A RICE-scored<br>roadmap"]
        plans["Test plans,<br>specs & QA"]
        readouts["Readouts &<br>a test database"]
    end
    feed --> agent
    agent -- "drafts & recommends" --> human
    human -- "approves, changes<br>or rejects" --> get
    classDef human fill:#f0f6fc,stroke:#f0f6fc,color:#0d1117
    class h1,h2,h3,h4 human
```

## Why use it

It covers your onboarding, paywall & product, in [11 focus areas](reference/checklists/11-focus-areas.md) from the App Store
page to the cancellation flow.

- **Know if your numbers are good.** Compare your onboarding completion, trial starts & trial to paid with medians by category, region & price from 5 industry reports. Every benchmark names its report & page.
- **Stop re-running tests that already lost.** Every onboarding, paywall & product test goes into one CSV with a one-line learning, losses too. Your agent reads it before it proposes the next test.
- **Personalize instead of showing everyone the same flow.** Turn what users tell you in onboarding into the paywall they see, then read the result by segment. The winning test in the example app does this.
- **Don't call a winner too early.** A calculator sizes the test before launch, and the rule for a win is written down before anyone sees data.
- **Catch the wins that lose money.** Every readout puts trial to paid & refunds next to trial starts. More trials can still mean less revenue.
- **Write your onboarding & paywall in your users' words.** 2 skills export your App Store reviews from every country & mine reviews, Reddit, tickets & interviews for the phrases people use.
- **Let agents do the work, and keep the final say.** A human in the loop picks what to test, approves what goes live & how, calls the winner & decides what ships.
- **Switch agents or teammates without losing context.** It's Markdown, CSVs & Python. Claude Code, Cursor, Codex or a new hire all start from the same folders.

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
> Want to see it done first? [`example-screen-time`](reference/examples/example-screen-time/) is a made-up screen time control
> app taken through all 5 stages, with a winning test, a losing one & practice data.

## Connect your tools

![Superwall](https://img.shields.io/badge/Superwall-59636e)
![RevenueCat](https://img.shields.io/badge/RevenueCat-59636e?logo=revenuecat&logoColor=white)
![Adapty](https://img.shields.io/badge/Adapty-59636e)
![PostHog](https://img.shields.io/badge/PostHog-59636e?logo=posthog&logoColor=white)
![Mixpanel](https://img.shields.io/badge/Mixpanel-59636e?logo=mixpanel&logoColor=white)
![Amplitude](https://img.shields.io/badge/Amplitude-59636e)

Find your tool, connect its MCP server to your agent, then ask the first question.

| You use | Connect | Your agent can read | Ask it first |
|---|---|---|---|
| **Superwall** | [![Superwall MCP](.github/readme/mcp.svg)](https://superwall.com/docs/agents/mcp) · [setup](reference/setup/superwall.md) | Campaigns, audiences, paywalls & their results | "Which paywall tests have we run, and what did each one show?" |
| **RevenueCat** | [![RevenueCat MCP](.github/readme/mcp.svg)](https://www.revenuecat.com/docs/tools/mcp) · [setup](reference/setup/revenuecat.md) | Products, offerings & subscription data | "What are our trial to paid, plan mix & refunds next to the benchmarks?" |
| **Adapty** | [![Adapty MCP](.github/readme/mcp.svg)](https://adapty.io/docs/adapty-mcp) · [setup](reference/setup/adapty.md) | Paywalls, placements & A/B tests | "Which placements have a paywall, and which were never tested?" |
| **PostHog** | [![PostHog MCP](.github/readme/mcp.svg)](https://posthog.com/docs/model-context-protocol) · [setup](reference/setup/analytics.md) | Your funnel, screen by screen | "Where do users drop off between install & paywall?" |
| **Mixpanel** | [![Mixpanel MCP](.github/readme/mcp.svg)](https://docs.mixpanel.com/docs/mcp) · [setup](reference/setup/analytics.md) | Your funnel, screen by screen | "Which onboarding screen loses the most users?" |
| **Amplitude** | [![Amplitude MCP](.github/readme/mcp.svg)](https://amplitude.com/docs/amplitude-ai/amplitude-mcp) · [setup](reference/setup/analytics.md) | Your funnel, screen by screen | "Do all the events our next test needs fire?" |

> [!IMPORTANT]
> Start read-only, and keep your keys in your agent's own settings, never in this repo.

## The loop

There are 2 loops. The outer one runs once per sprint. The inner one runs once per test, inside stage 4. The white boxes
are where a human in the loop decides.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#151b23', 'mainBkg': '#151b23', 'nodeBorder': '#656c76', 'primaryBorderColor': '#656c76', 'primaryTextColor': '#f0f6fc', 'nodeTextColor': '#f0f6fc', 'textColor': '#f0f6fc', 'titleColor': '#f0f6fc', 'lineColor': '#9198a1', 'clusterBkg': '#0d1117', 'clusterBorder': '#656c76', 'edgeLabelBackground': '#151b23', 'tertiaryTextColor': '#f0f6fc'}}}%%
flowchart TD
    audit["<b>1. Audit</b><br>where you lose money"]
    insights["<b>2. Mine insights</b><br>what users say & do"]
    rank["<b>3. Rank</b><br>the agent scores<br>what to test"]
    pick{{"<b>Human in the loop</b><br>picks what to test"}}
    subgraph build["4. Build & launch, once per test"]
        direction LR
        plan["<b>Plan & QA</b><br>win rule first,<br>every variant checked"] --> live{{"<b>Human in the loop</b><br>approves the launch<br>& how it's deployed"}} --> watch["<b>Monitor & read</b><br>no early reads,<br>whole funnel"] --> winner{{"<b>Human in the loop</b><br>calls the winner<br>& what ships"}}
    end
    wins["<b>5. Compound wins</b><br>every result written down, win or loss"]
    again(["Next sprint, back to 1. Audit"])
    audit --> insights --> rank --> pick --> build --> wins -.-> again
    classDef human fill:#f0f6fc,stroke:#f0f6fc,color:#0d1117
    class pick,live,winner human
```

### One test after another

Every result changes what you test next, the losses too. This is the [example app](reference/examples/example-screen-time/)
in the repo, a screen time control app. The app & its numbers are made up, and trial starts are counted per paywall view.

```mermaid
%%{init: {'theme': 'base', 'themeVariables': {'primaryColor': '#151b23', 'mainBkg': '#151b23', 'nodeBorder': '#656c76', 'primaryBorderColor': '#656c76', 'primaryTextColor': '#f0f6fc', 'nodeTextColor': '#f0f6fc', 'textColor': '#f0f6fc', 'titleColor': '#f0f6fc', 'lineColor': '#9198a1', 'clusterBkg': '#0d1117', 'clusterBorder': '#656c76', 'edgeLabelBackground': '#151b23', 'tertiaryTextColor': '#f0f6fc'}}}%%
flowchart TD
    t1["<b>Test 1</b><br>Paywall names the habit<br>you want to break<br>Trial starts 6.00% → 6.90%<br>Win"]
    t2["<b>Test 2</b><br>Annual plan first<br>Trial starts 6.90% → 6.21%<br>Loss"]
    t3["<b>Test 3</b><br>Paywall on the second<br>blocking schedule<br>Next on the roadmap"]
    t1 -- "The doubt was<br>'will it stop me',<br>not the price.<br><b>Human's call:</b> ship it<br>as the new control." --> t2
    t2 -- "What competitors do<br>is not proof.<br><b>Human's call:</b> keep the<br>monthly plan first." --> t3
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

Each stage folder has a `CONTEXT.md` that tells your agent what goes in, what comes out, how to check it & where the
human in the loop decides. The method in one page is [`reference/method.md`](reference/method.md).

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

Want a second pair of eyes on your onboarding, paywall & product? Roastmyapp audits, runs and reviews this work for subscription
apps: https://www.roastmyapp.co
