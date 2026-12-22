# Loop score: how the team runs tests today

Asked at kickoff. The team scores itself 1 (we don't do this) to 5 (we do it well, every test) on each stage of one
test's loop. The weakest stage is where the work starts.

| Stage | The question | Score 1-5 | One line on why |
|---|---|---|---|
| Discover | Do test ideas come from users and data, from more than one source? | | |
| Plan | Is the hypothesis, metric and decision rule written before launch? | | |
| QA | Is every arm checked on real devices before it goes live? | | |
| Monitor | Is the split and event volume checked in the first days, without reading the direction? | | |
| Interpret | Is the result read across the whole funnel, not one metric? | | |
| Share | Is every result, losses too, written down where everyone finds it? | | |

## The last five tests

The team's last five tests go into `05-learnings/experiments.csv` as the first entries (`reference/examples/` shows the
header each readout carries). For each: what, when, result, where the idea came from.
