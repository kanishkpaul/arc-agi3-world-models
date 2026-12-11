# Eight months building ARC agents

I'd been following ARC-AGI since 2024. In 2025 I was already dabbling in neurosymbolic AI. That’s when I read [SymbCoT](https://aclanthology.org/2024.acl-long.720/).

On April 3, 2026, I had a dream about category theory and came out of it with an idea for a world model. I wrote it down in my notebook, wrote the code just after midnight on April 4, and posted the first results on April 5.

[<img src="assets/april-5-post.png" width="520" alt="Screenshot of my April 5 post about TCCA and the first ARC-AGI-3 run">](https://x.com/kanishkpaul/status/2040693559297478707)

[My April 5 post on X](https://x.com/kanishkpaul/status/2040693559297478707)

The other reason I started was that I couldn't afford to run frontier models. So I had a question. **Does intelligence have to be that expensive?** I picked ARC because it was hard. If a small system could get anywhere on it, I'd have something worth looking into.

## Best results

| System | Best results |
| :--- | :--- |
| [Zerostar](#zerostar) | **49.50%** and **7 wins** on the 25 public games. **28.40** on Kaggle public and **31.70** on the final private board, **1,121st of 4,926**. |
| [0SR](#0sr) | **76/400** on ARC-AGI-1 and **7/120** on ARC-AGI-2. **93 KB** of C source in the November 7 port. |
| [Virgil CX](#virgil-cc-and-cx) | **2.23%** on the public games with exploration and replay · **15 MB**. |

## Why ARC-AGI?

In [On the Measure of Intelligence, §II.2.1](https://arxiv.org/html/1911.01547#S2.SS2.SSS1), François Chollet puts it this way.

> intelligence is the rate at which a learner turns its experience and priors into new skills

A score tells you what a system can do today. Fluid intelligence is about how quickly it can pick up a skill when the task is new. To measure that, you have to account for what it already knows, how much practice it gets, and how far it has to generalize.

In ARC-AGI-3 you get a screen and some controls. You have to find out what the controls do, what the rules are, and what winning even looks like. I wanted to see how much a small agent could learn from a few actions. With 0SR I went back to static ARC and asked what a solver could pick up from a few example grids. [ARC-AGI-3](https://arcprize.org/arc-agi/3)

## TCCA

The one from the dream. I tried using ideas from category theory to build a symbolic world model that could get started without pretraining. I got **0.263%** using Kaggle-style scoring on the 25 public games, with **5 of 183 levels** cleared in that run. My best Kaggle submission scored **0.23** on the public leaderboard (the semi-private split) and **0.14** on the private leaderboard.

![TCCA recorded results across 25 public games](assets/architecture-demos/tcca-results.gif)

[Run data and score](docs/results/prototypes.md#tcca)

## IWM

I wanted the model to learn rules from what changed after an action. In a real game, a HUD update or an animation could look like a rule. Then the planner would act on it. It got **0 levels in 266 actions** across four games. This was the run that made me take the screen-to-state step much more seriously.

![IWM recorded action counts for four games with zero completions](assets/architecture-demos/iwm-run.gif)

[What went wrong](docs/current_failure_analysis.md) · [Run data](docs/results/prototypes.md#iwm)

## Categorical Cat

Here I tried giving the model scenes to work with, so it could predict what an action would change. It got **2/2** on the held-out toy transitions and **206/250 (82.4%)** on the masked LS20 log it was fitted to. A separate run got **3 levels** across 24 saved games.

![Categorical Cat recorded exact-match results and identity baselines](assets/architecture-demos/categorical-cat-results.gif)

[Prediction checks and game runs](docs/results/prototypes.md#categorical-cat)

## Virgil CC and CX

I built Virgil to learn by trying things in the game. In CC, a world model let it search for a plan and check what happened after each action. CC could also explore, save sequences that worked, and replay them in a fresh game.

In CX I gave it a way to test guesses about the rules and what the goal might be, then look for a route through the game using what it had observed. CX got **2.23%** across the 25 public games with exploration and fresh replay.

![Virgil’s recorded LS20 replay](evidence/virgil-ls20-v1/run.gif)

[CC and CX scores](docs/results/virgil-cx.md) · [The 76-action trace](docs/virgil-result-card.md)

## Virgil N-pass

I let it play each game twice. The first play was for finding things out. On the second play it started fresh, replayed what had worked, and tried to get further.

| Play | All levels, all games | All levels, scoring games | Completed levels, all games | Completed levels, scoring games |
| :--- | ---: | ---: | ---: | ---: |
| Discovery | 0.57673% | 1.02987% | 14.36331% | 25.64876% |
| Replay | 1.34157% | 2.39566% | 36.51663% | 65.20827% |
| Best score per game | **1.44495%** | 2.58027% | 38.66382% | **69.04253%** |

**69.04253%** is the score on completed levels across the **14 games that scored**. **1.44495%** uses all 25 games and all 183 levels.

![Virgil N-pass recorded discovery and replay scores across all games and levels](assets/architecture-demos/virgil-npass-results.gif)

[Per-game results and how I counted them](docs/results/npass.md) · [Full matrix CSV](evidence/results-v3/npass-matrix.csv)

## Zerostar

I built my own harness to run and score Zerostar. My best public-game run got **49.50%**, cleared **106 of 183 levels**, and won **7 games**. On Kaggle I got **28.40** on the public board and **31.70** on the final private board.

![Zerostar recorded levels and wins for the 49.50 percent public-game run](assets/architecture-demos/zerostar-results.gif)

[All three public-game runs](docs/results/arc-agi-3-public25.md) · [Kaggle results](docs/results/kaggle.md)

## 0SR

I wanted to see how small I could make an ARC solver. 0SR takes the example grids and searches for a program that fits them. No pretrained weights. The best runs got **76/400 on ARC-AGI-1** and **7/120 on ARC-AGI-2**. The November 7 port was **93 KB of C source** and compiled to an **84 KB binary**.

[![0SR solving a grid task in the recorded demo](assets/0sr/0sr-preview.gif)](assets/0sr/0sr-live.mp4)

[0SR runs and measurements](docs/results/0sr.md) · [Full demo video](assets/0sr/0sr-live.mp4)

## Verify and reproduce

I put the [results and the numbers behind them](evidence/results-v3/README.md) in the repo. You can check all seven with the offline script. If you want to see an actual game run, replay LS20 against the official environment.

**Check the saved results · Python 3.11+**

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
python scripts/verify_results.py
python -m pytest -q
```

**Replay LS20 · Python 3.12+**

```sh
python3.12 -m venv .venv-replay
source .venv-replay/bin/activate
python -m pip install arc-agi==0.9.9 numpy
python evidence/virgil-ls20-v1/replay_trace.py
```

You should see `verified 76 actions on ls20-9607627b: levels 0 -> 1`. The SDK downloads the public game into `environment_files/` on the first run.

[Result cards](docs/README.md) · [How I measured the scores](docs/evaluation.md) · [Reruns and checks](docs/rigour.md) · [Timeline](docs/history.md) · [What's public](docs/public-scope.md)

---

I'm **Kanishk Paul**. I work on world models and symbolic AI. I think intelligence should be free and open source, and it should run efficiently on any device. [Research](https://kanishkpaul.com/research) · [GitHub](https://github.com/kanishkpaul) · [X](https://x.com/kanishkpaul) · [Cite this work](CITATION.cff)
