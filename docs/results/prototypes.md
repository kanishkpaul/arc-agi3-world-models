# The early ARC-AGI-3 runs

[All results](../README.md) · [Saved outcome rows](../../evidence/results-v3/outcomes.json)

## TCCA

The April agent. My best archived sweep got **0.2634608%** on the 25 public games, with **5/183 levels** in **50,000 actions** and **506.51 seconds**. My best Kaggle submission scored **0.23** on the public leaderboard and **0.14** on the private leaderboard.

The earlier sweep got four levels on a smaller budget. TCCA had an LS20-specific bootstrap. [Earlier sweep](../../evidence/results-v1/tcca-per-game.csv) · [Kaggle scores](kaggle.md)

## IWM

On June 21 I tried it live. It took **266 actions** across **four games**, cleared **zero levels**, and stopped before the scorecard finished. [What went wrong](../current_failure_analysis.md)

## Categorical Cat

| Check | Result |
| :--- | :--- |
| Held-out toy transitions | **2/2 (100%)** exact. Copying the previous state got **0%**. |
| Masked LS20 log | **206/250 (82.4%)** exact. Copying the previous state got **66.8%**. |
| July 12 frontier run | **3 levels** in the 24 games I had saved. |
| July 2 official scorecard | **0.0%** across 11 games, with 1,978 actions. |

I fitted and scored the masked LS20 predictions on the same log. The July 2 and July 12 numbers are separate runs. [Check the counts](../../evidence/results-v3/README.md#reproduction)
