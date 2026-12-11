# Check the seven runs

Run `python scripts/verify_results.py` from the repo root with Python 3.11 or later. You can do it offline. The [scores](scores.json) are the numbers I quote. The [outcome rows](outcomes.json) are what I use to check them.

## Scores

| Architecture | Selected results |
| --- | --- |
| TCCA | **0.263%** public-game RHAE, **5/183** levels on the public games. Best Kaggle submission **0.23** public and **0.14** private |
| IWM | **0 completed levels** in **266 actions** across four games; final official score unavailable |
| Categorical Cat | **100% exact** on the held-out toy pair (2/2); **82.4% exact** on the masked LS20 log (206/250, fit and evaluated on the same log); **3 levels** in 24 saved games in the July 12 frontier run |
| Virgil CC / CX | CC **2.01558%** on the public games and **0.21** Kaggle public. CX **2.23268%** in research regression, **0.56164%** in the competition-style public run, and **0.06** Kaggle public. [LS20](../virgil-ls20-v1/manifest.json) reached its first level in **76 actions**. |
| Virgil N-pass | **1.44495%** across all games and levels; **69.04253%** on completed levels in scoring games. Full matrix below. |
| Zerostar | Best public-game run **49.50%** (106/183 levels, seven wins); Kaggle best **28.40** public and **31.70** final private, **1,121 of 4,926** on the private leaderboard |
| 0SR | **76/400** on ARC-AGI-1 and **7/120** on ARC-AGI-2. The recorded November 7 C port was **93 KB source / 84 KB binary**. |

### Virgil N-pass

I average game scores in each cell. The completed-level columns count the levels the agent cleared. The scoring-game columns use 14 games and the all-game columns use 25.

| Play counted | All levels, all games | All levels, scoring games | Completed levels, all games | Completed levels, scoring games |
| --- | ---: | ---: | ---: | ---: |
| Discovery | 0.57673% | 1.02987% | 14.36331% | 25.64876% |
| Replay | 1.34157% | 2.39566% | 36.51663% | 65.20827% |
| Best score per game | **1.44495%** | 2.58027% | 38.66382% | **69.04253%** |

Across **25 games and 183 available levels**, the two plays used **127,314 actions**. Discovery completed 17 levels, replay completed 15, and the highest-scoring play in each game completed 16 in total. Picking the play with the most levels in each game gives 17. You can check these against the [matrix](npass-matrix.csv), [per-game counts](../results-v1/npass-per-game.csv), and [per-level scores](outcomes.json).

## Reproduction

| Architecture | Check a reader can run |
| --- | --- |
| TCCA | Average the 25 archived debug-sweep game scores and sum the completion and action counts. |
| IWM | Recount the per-game probes, actions, and completions. |
| Categorical Cat | Recalculate the held-out and masked-log exact-match rates, the frontier completion count, and the mean of the archived official game scores. |
| Virgil | Recalculate CX scores from [the public-25 export](../results-v2/public25-per-game.csv) and check the LS20 trace integrity offline. The [LS20 replay](../virgil-ls20-v1/replay_trace.py) also runs against the official environment. |
| Virgil N-pass | Recompute all 12 combinations from the per-level scores, and match the per-game results and action counts to the earlier release. |
| Zerostar | Recalculate public-game results and check the recorded official leaderboard scores. |
| 0SR | Recount 76 ARC-AGI-1 solves from the batch totals in three saved runs. Check the November 30 ARC-AGI-2 total. |

To replay LS20, install `arc-agi==0.9.9` and NumPy in a Python 3.12 environment, then run `python evidence/virgil-ls20-v1/replay_trace.py` with internet access.

## Verification and rigor

- The offline script checks file hashes, recomputes scores with published outcome rows, and compares them against the saved totals.
- I ran the [LS20 replay](../../docs/virgil-result-card.md#run-the-replay) against the official game and matched the frame hashes. The offline tests check the saved trace.
- I used the official July scorecard for Categorical Cat's 11-game run. I checked the Kaggle receipts and [final standing](https://www.kaggle.com/competitions/arc-prize-2026-arc-agi-3/leaderboard) on December 11, 2026.
- The CC floor aggregate comes from an archived report. The 0SR count of **76/400** comes from the November 12 budget run. The C-port size comes from November 7. 0SR reached **7/120** on ARC-AGI-2 on November 30.

[Scoring rules](../../docs/evaluation.md) · [Reruns and checks](../../docs/rigour.md)
