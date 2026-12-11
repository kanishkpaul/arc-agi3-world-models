# The 25 public games

[All results](../README.md) · [How I counted](../evaluation.md)

This is the set of 25 games I used for public runs. RHAE gives credit for clearing a level and weighs how many actions it took against the human baseline. I kept the level counts and game wins beside it.

## Published runs

| Run | Date | Protocol | Mean score | Levels (of 183) | Full games won (of 25) |
| :--- | :--- | :--- | ---: | ---: | ---: |
| **Zerostar · configuration C** | 2026-11-01 | single pass | **49.50%** | **106** | 7 |
| Zerostar · configuration B | 2026-10-31 | single pass | 46.10% | 105 | 8 |
| Zerostar · configuration A | 2026-10-31 | single pass | 42.75% | 102 | 7 |
| [Virgil CX · research regression](virgil-cx.md#research-regression) | 2026-07-19 (rerun 09-24) | exploration plus fresh replay | 2.23% | 16 | 0 |
| Virgil CC floor v3 | 2026-07-14 | local public-game run | 2.02% | — | — |
| Virgil CC floor v2 | 2026-07-14 | local public-game run | 1.99% | — | — |
| Virgil CC floor v1 | 2026-07-14 | local public-game run | 1.79% | — | — |
| [Virgil N-pass](npass.md) | 2026-09-12 | higher-scoring play for each game | 1.44% | 16 | 0 |
| [Virgil CX · competition-style](virgil-cx.md#competition-style-public-run) | 2026-07-19 (rerun 09-24) | one construction per game, restricted resets | 0.56% | 17 | 0 |
| [TCCA](prototypes.md#tcca) | archived | offline debug sweep | 0.263% | 5 | 0 |

I saved aggregate scores for the CC floor runs. The N-pass level count follows the same plays as the score. If I pick by level count instead, I get 17.

## Reading the table

My best public-game run was Zerostar C at **49.50%**. It got **6.15** on the [Kaggle public board](kaggle.md), which uses hidden games. Across games, the standard deviation was about 39 points within each Zerostar configuration. The paired standard errors were 5.2 to 6.5 points. Each configuration had one run.

These runs used different action budgets, reset rules, and replay rules. The protocol column tells you what each agent was allowed to do.

[Zerostar and CX per-game rows](../../evidence/results-v2/public25-per-game.csv) · [TCCA outcome rows](../../evidence/results-v3/outcomes.json) · [Full N-pass table](npass.md)
