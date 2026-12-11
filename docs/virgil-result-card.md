# Virgil on LS20

On July 19, 2026, Virgil got through the first LS20 level in **76 actions**. It spent 60 actions looking around, then followed a 16-action plan. On the last action the level counter went from 0 to 1.

I wrote the world model by hand from recorded interactions. The run used `arc-agi==0.9.9`, seed `1729`, and source commit `9f132995c21d852c3ba0915aab425eb7a7ffcdfc`.

![Recorded Virgil replay on LS20](../evidence/virgil-ls20-v1/run.gif)

## What's in the record

- [Run manifest](../evidence/virgil-ls20-v1/manifest.json) · game ID, package version, commit, counts, and file hashes.
- [Action trace](../evidence/virgil-ls20-v1/trace.jsonl) · each action, the phase it belongs to, the observed frame hash, and the level counter.
- [Replay script](../evidence/virgil-ls20-v1/replay_trace.py) · runs those actions in the official game and checks each frame hash and the final level change.

The offline tests also check the order, hash chain, and final level in the trace.

## Run the replay

Use Python 3.12 or later. The first run downloads the public game.

```sh
python3.12 -m venv .venv-replay
source .venv-replay/bin/activate
python -m pip install arc-agi==0.9.9 numpy
python evidence/virgil-ls20-v1/replay_trace.py
```

You should see `verified 76 actions on ls20-9607627b: levels 0 -> 1`.
