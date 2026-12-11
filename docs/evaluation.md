# How I counted

[All results](README.md)

## What the numbers mean

**Static ARC.** The solver gets up to two guesses per test input. I count a task as solved when it gets every test input exactly right.

**ARC-AGI-3.** Relative Human Action Efficiency (RHAE) gives credit for finishing levels and factors in how many actions the agent used against the human baseline. I also report how many levels it cleared and how many whole games it won. [Official scoring rules](https://docs.arcprize.org/methodology)

## Which run the score comes from

| Label | What I measured |
| :--- | :--- |
| Public-game run | The games anyone can play or study. |
| Research regression | The run under my research rules, including fresh replay where I used it. |
| Competition-style public run | The submission build on public games with competition-style reset rules. |
| N-pass, all games | The average over all 25 games, including the ones that scored zero. |
| N-pass, completed levels | The average based on levels the agent finished. The table tells you which games count. |
| Kaggle public board | The public leaderboard split of the hidden competition games. |
| Kaggle final private board | The separate hidden split that decides final standings. |
| Single-game replay | Whether the same actions give the same observed frames and level change. |

## Where the numbers come from

I saved the outcome rows where I had them. The offline script recalculates those scores, and the LS20 replay checks frame hashes against the official environment. The Kaggle scores and Categorical Cat's stopped July run have official records. The [evidence bundle](../evidence/results-v3/README.md) gives the source for each archived result.

[What I reran](rigour.md)
