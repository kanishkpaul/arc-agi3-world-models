# Virgil N-pass

[All results](../README.md) · [How I counted](../evaluation.md)

I used the first play to discover how the game worked. The second play started fresh and tried to replay what worked before going further. I ran this across **25 games**, with **183 available levels** and **127,314 actions** between the two plays. It won zero full games.

## Full score matrix

| Play | All levels, all games | All levels, scoring games | Completed levels, all games | Completed levels, scoring games |
| :--- | ---: | ---: | ---: | ---: |
| Discovery | 0.57673% | 1.02987% | 14.36331% | 25.64876% |
| Replay | 1.34157% | 2.39566% | 36.51663% | 65.20827% |
| Best score per game | **1.44495%** | 2.58027% | 38.66382% | **69.04253%** |

I counted 25 games in the all-games columns and 14 in the scoring-games columns. In the completed-level columns I use just the levels the agent cleared. In the last row I keep whichever play scored higher for each game.

Discovery cleared **17** levels and replay cleared **15**. Picking the best scoring play in each game gives **16** cleared levels. Picking by level count gives **17**. Replay scored lower than discovery on three games.

The whole run took **2,655.21 seconds**. The per-game times add up to **2,641.08 seconds**.

## Check the results

Run `python scripts/verify_results.py` from the repo root. It computes all 12 scores from the per-level outcomes.

[Matrix CSV](../../evidence/results-v3/npass-matrix.csv) · [Per-game counts](../../evidence/results-v1/npass-per-game.csv) · [Per-level scores](../../evidence/results-v3/outcomes.json)
