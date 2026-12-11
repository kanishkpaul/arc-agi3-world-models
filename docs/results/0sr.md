# 0SR on static ARC

[All results](../README.md) · [How I counted](../evaluation.md)

| Public eval | Best |
| :--- | ---: |
| ARC-AGI-1 | **76/400** |
| ARC-AGI-2 | **7/120** |

0SR can make up to two guesses per test input. I had looked at the ARC-AGI-1 public set during development. [Where the counts come from](../../evidence/results-v3/README.md#scores)

[![0SR solving an ARC grid in the recorded demo](../../assets/0sr/0sr-preview.gif)](../../assets/0sr/0sr-live.mp4)

[Full video](../../assets/0sr/0sr-live.mp4) · [Original GIF](../../assets/0sr/0sr-live.gif)

## 93 KB

The solver tries programs and checks them against the example grids. It uses no pretrained weights or language model.

On November 7 I got it into **93,269 bytes of C source** and an **84,032-byte binary**. That build got **70/400** on ARC-AGI-1, averaged **0.376 CPU seconds per task**, and peaked at **161 MiB** in the recorded runs. I compared the Python and C answers on 6,240 paired task runs. Every pair agreed.

The November 12 build got **70/400** at the default editor budget. I lifted the cap and it got six more, for **76/400**. [C port measurements](../../evidence/results-v2/records.json) · [November 12 counts](../../evidence/results-v3/outcomes.json)

## Getting to 70

![0SR progression from 10 to 70 solved tasks on ARC-AGI-1 through November 7](../../assets/0sr-progress.svg)

The chart ends at November 7. The November 12 budget run took the total to 76.
