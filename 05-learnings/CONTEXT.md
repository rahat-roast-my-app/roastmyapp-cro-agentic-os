# 05-learnings: the Compound wins step

Every finished test in one place, so the next idea starts from what is known and wins add up.

| | |
|---|---|
| **In** | Every `04-experiments/*/readout.md` with a filled header; the team's last five tests from kickoff |
| **Out** | `experiments.csv` (made by `python3 scripts/index.py`, never edited by hand), `learnings.md` |
| **Check** | `scripts/index.py` runs without a warning; every row in `experiments.csv` has a line in `learnings.md`; losses are there too |
| **Skill** | `experiment-readout` (the read), `experiment-loop` (the database, win rates, the quarterly look back) |
| **Gate** | Learnings and readouts reach `main` by pull request, reviewed by the other side. |

`experiments.csv` opens in Google Sheets or Excel. Each quarter, read it by focus area, funnel stage and idea source:
the win rate, the areas tested too often, the big bets missing. An agent reading it can be confidently wrong when entries
are half-filled; check its first answers.
