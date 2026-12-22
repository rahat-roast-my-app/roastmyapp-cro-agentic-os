# Product analytics: PostHog, Mixpanel, Amplitude

What to connect: your analytics tool's MCP server. Agents can then read the funnel screen by screen and check that
every event a test needs fires.

- PostHog MCP: https://posthog.com/docs/model-context-protocol
- Mixpanel MCP: https://docs.mixpanel.com/docs/mcp
- Amplitude MCP: https://amplitude.com/docs/amplitude-ai/amplitude-mcp

Used for: the audit (drop-off between screens, `01-audit/metrics-pyramid.md`) and the pre-launch event check
(`prelaunch-checklist.md`). Which events a subscription app needs: `prototype/` (the tracking plan).
