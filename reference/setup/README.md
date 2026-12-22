# Connect your tools

Agents read your numbers best straight from the tools, not from screenshots. Connect what you use, read-only first.
Each page links the tool's own documentation, which is the source of truth: these pages only say what to connect and
why.

| Tool | Page | Used by |
|---|---|---|
| Superwall | `superwall.md` | readouts, the data pull, test launch |
| RevenueCat | `revenuecat.md` | readouts, the data pull |
| Adapty | `adapty.md` | readouts, the data pull, test launch |
| PostHog, Mixpanel, Amplitude | `analytics.md` | the audit's funnel, event checks before launch |

## Rules for every tool

- **Keys never go in this repo.** Put them in your agent's own settings or environment, never in a file here.
- **Read-only first.** Give agents read access for the audit and readouts. Anything that changes a live paywall,
  price or audience needs the go-live yes (`04-experiments/CONTEXT.md`).
- **Write down what is connected** in `engagement.md`, so every agent knows where the numbers come from.
