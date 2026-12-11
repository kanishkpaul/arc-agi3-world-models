# Virgil CC and CX

[All results](../README.md) · [How I counted](../evaluation.md)

CC's best public-game run was **2.01558%** with the floor v3 controller and fresh replay. On Kaggle public, CC reached **0.21**. [Kaggle results](kaggle.md)

I tested CX two ways. I wanted to know what it could do when it got a fresh replay, and what the submission build could do under competition-style resets.

## Research regression

| Measurement | Result |
| :--- | ---: |
| Mean environment score | **2.232680%** |
| Public games | 25 |
| Games with a score | 13 |
| Levels completed | 16 |
| Combined engine calls | 61,098 |

This is the July 19 public-25 confirmation r5, with the reset boundaries normalized. I counted environment calls from exploration and the fresh replay.

## Competition-style public run

| Measurement | Result |
| :--- | ---: |
| Mean environment score | **0.561637954%** |
| Public games | 25 |
| Games with a score | 14 |
| Levels completed | 17 |
| Engine calls | 64,581 |
| Elapsed time | 983.36 seconds |

This is the July 19 competition-mode public25 r1. I ran the submission policy in an isolated process for each game, set up the environment once, restricted level resets after setup, and used the official local scorecard. It missed the score gate I had set.

## Reproduced

On September 24 I reran both evaluations from frozen source and got the same numbers back. The two scores are under different rules. The outcome rows let you check the averages for each run.

[Per-game rows](../../evidence/results-v2/public25-per-game.csv) · [Archived summaries](../../evidence/results-v1/records.json) · [Verification commands](../../evidence/results-v3/README.md#reproduction)
