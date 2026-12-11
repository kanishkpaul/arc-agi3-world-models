# What I checked

[All results](README.md) · [Saved evidence](../evidence/results-v3/README.md)

## Try the checks

Run `python scripts/verify_results.py` from the repo root. It checks file hashes, recomputes the scores with public outcome rows, and works through all **12 N-pass numbers**. It also checks the saved score receipts against the recorded totals. For an end-to-end check of a game, [replay the 76 LS20 actions](virgil-result-card.md#run-the-replay).

## Experiments I ran again

- **0SR budget.** The ledger records the proposed change, the comparison runs, the resource cap, and what it took to keep the change. The November 12 runs got the same default result three times, and all three reached **76/400** when I lifted the editor cap.
- **0SR C port.** I compared it answer for answer with the reference across **6,240 paired task runs**. They agreed on every one.
- **Virgil CX.** On September 24 I reran both July evaluations from frozen builds and got the same results.

[How each score was measured](evaluation.md)
