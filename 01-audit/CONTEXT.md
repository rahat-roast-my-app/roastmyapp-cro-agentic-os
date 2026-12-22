# 01-audit: the Audit step

Where <App> loses money today, from install to renewal, and how well the team's test loop works.

| | |
|---|---|
| **In** | `data/` (screenshots, the team's exports and dashboards), the kickoff answers (loop score, last five tests) |
| **Out** | `findings.md`, `metrics-pyramid.md`, `benchmarks.md`, `loop-score.md`, `mistakes-check.md` |
| **Check** | Every finding names its screen or number and its source; every benchmark names its report and page (`reference/benchmarks.md`, where this repo has it); the pyramid ends in 3 to 5 metrics a team can move |
| **Skill** | `app-funnel-audit`, `calculate-funnel-psych`, then `experiment-loop` for the loop score and the mistakes check |
| **Gate** | None here: the audit is evidence. The first gate is in `03-roadmap/`. |

Write in plain words. One finding per row, ranked by revenue impact, each tagged with its focus area (FA1 to FA11,
`reference/glossary.md`).
