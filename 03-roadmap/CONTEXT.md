# 03-roadmap: the Rank step

Which problem to work on this period, and which tests to run first, in an order everyone can see the reasons for.

| | |
|---|---|
| **In** | `01-audit/findings.md`, `01-audit/metrics-pyramid.md`, `02-insights/signals.md`, ideas marked yes on `02-insights/idea-board.md` |
| **Out** | `opportunity-tree.md`, `roadmap.csv` (the source), `scenarios.md` |
| **Check** | Every row's hypothesis cites an insight; every row sits under one opportunity in the tree; IDs run RMA-FA2-01, -02 … with no gaps; the RICE score matches its inputs; each sprint holds at least one `change` bet |
| **Skill** | `mobile-app-monetization-cro-framework-by-roastmyapp` (RICE, the 11 focus areas), `pricing-test` for pricing rows |
| **Gate** | **The roadmap order.** Agents add rows and scores; only the weekly sync moves a row to `Up Next`. |

`roadmap.csv` is the source. The workbook the team opens is made from it
(`build_roadmap_workbook.py` in the framework skill); never edit the workbook by hand.

Columns added for the loop: `Bet` (run or change), `Idea Source`, `Scenario Lift` (from `scenarios.md`), `Test Folder`
(filled when the row gets its folder in `04-experiments/`). Status runs Backlog, Up Next, Running, Done.

Watch for snacking: a sprint of small, safe tests that never moves revenue. Expect a winner's lift to shrink after
rollout.
