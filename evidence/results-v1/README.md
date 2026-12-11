# The October results archive

I put this bundle up on October 13, 2026 using runs I'd already saved. The TCCA table here is from the earlier four-level sweep. For my best scores and the full N-pass matrix, start with the [latest results](../results-v3/README.md).

| File | What's in it |
| :--- | :--- |
| [records.json](records.json) | Results, dates, how I ran each experiment, and where the numbers came from. |
| [tcca-per-game.csv](tcca-per-game.csv) | 25 game outcomes from the earlier TCCA sweep. |
| [npass-per-game.csv](npass-per-game.csv) | 25 game outcomes from discovery and replay. |
| [manifest.json](manifest.json) | File hashes and what's included. |

## Check the archive

Run `python scripts/verify_results.py` from the repo root to check the table arithmetic and file hashes. The per-game rows give you scores, completions, and how much the agent interacted with each game. I keep the raw traces, model outputs, run settings, and original records private.

[How I counted](../../docs/evaluation.md) · [All results](../../docs/README.md)
