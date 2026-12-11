# The November results archive

I put this bundle up on November 10, 2026 using runs I'd already saved from April to November. These are the numbers I had then. The newer results, including the final Kaggle standing, are in the [latest bundle](../results-v3/README.md).

| File | What's in it |
| :--- | :--- |
| [records.json](records.json) | Results, dates, how I ran each experiment, and where the numbers came from. |
| [kaggle-leaderboard.csv](kaggle-leaderboard.csv) | Nine Kaggle public leaderboard entries for ARC Prize 2026. |
| [public25-per-game.csv](public25-per-game.csv) | Per-game outcomes for five runs on the 25 public games. |
| [manifest.json](manifest.json) | File hashes and what's included. |

## Where I was on November 10

| Record | Outcome |
| :--- | :--- |
| Kaggle public board, best entry | 28.40, rank 1,377 of 5,012 (Zerostar attempt 1, October 31 snapshot) |
| Kaggle public board, other entries | 0.06 to 0.23 before October 30. Zerostar attempts 2 and 3 got 20.27 and 6.15. |
| Best single pass on the 25 public games | Zerostar C got 49.50%, with 106 of 183 levels. |
| ARC-AGI-1 public evaluation | 70 of 400 tasks (69 of 399 after removing a task duplicated in development), +20/−0 against the same-run reference. |
| ARC-AGI-2 public evaluation | 1 of 120 tasks (0 of 113 without the seven overlaps). |
| ARC-AGI-1 milestones | 10 → 34 → 50 → 70 of 400, October 29 to November 7. |

## How I counted

The Kaggle rows here are from the public board, which scores a portion of the hidden competition games. The 25 public games are the ones anyone can play. Zerostar C got 49.50% on those games and 6.15 on Kaggle public. The rank is for the entry that held the team's spot on the board.

The Virgil CX rows count engine calls including resets. For the research run that includes both plays. The Zerostar rows count every recorded action, including resets. Each run has its own rules for when to reset.

## Notes from the runs

- For the Virgil CC floor runs I saved aggregate scores. CX has per-game rows.
- One summary had Zerostar B at 104 levels. The per-game rows add up to 105, which also matches the difference I measured against A. I use 105 here.
- TCCA reached 0.23 on Kaggle public. The [Kaggle results](../../docs/results/kaggle.md) include the date of that submission and its private score.
- The slowest ARC-AGI-1 task across three runs took 3.84 CPU seconds. The average of the three per-run maxima was 3.56 seconds.

## Check the archive

Run `python scripts/verify_results.py` from the repo root to check the hashes and the arithmetic. In `records.json` you can see whether a result comes from game rows you can add up, a saved aggregate, or a leaderboard record. I keep the original logs and solver code private.

[October archive](../results-v1/README.md) · [How I counted](../../docs/evaluation.md) · [All results](../../docs/README.md)
