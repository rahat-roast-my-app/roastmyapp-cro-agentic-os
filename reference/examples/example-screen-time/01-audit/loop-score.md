# Loop score: how the team runs tests today

Sample data (see `../README.md`). Asked at kickoff, 2026-12-02; the team scored itself.

| Stage | The question | Score 1-5 | One line on why |
|---|---|---|---|
| Discover | Do test ideas come from users and data, from more than one source? | 2 | Ideas came from Jordan and from other apps' paywalls |
| Plan | Is the hypothesis, metric and decision rule written before launch? | 1 | Never written down |
| QA | Is every arm checked on real devices before it goes live? | 3 | Priya checks on two phones; no QA of other languages |
| Monitor | Is the split and event volume checked in the first days, without reading the direction? | 2 | Checked the result daily instead |
| Interpret | Is the result read across the whole funnel, not one metric? | 1 | Trial starts only |
| Share | Is every result, losses too, written down where everyone finds it? | 1 | In Slack threads |

The weakest stages are Plan, Interpret and Share: every test from now on uses `04-experiments/_template/`.

## The last five tests

Only two: both are in `../05-learnings/experiments.csv` as the first rows (no readout folder).
