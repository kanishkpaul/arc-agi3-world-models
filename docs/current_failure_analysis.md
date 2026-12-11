# What went wrong with IWM

The toy runs worked. The live run got zero levels. There were three things I could trace it back to.

1. **I was looking at pixel changes.** The HUD and animations changed even when the mechanic I was testing hadn't. The rule learner picked up that noise.
2. **I didn't ground clicks.** A click at `(0, 0)` could go into the model as evidence about clicking in general. The coordinates are part of the action, and what happens can depend on exactly where you click.
3. **One example was enough to make a rule.** The model would trust an effect after seeing it once. Planning on top of that made a bad guess more expensive.

After this I started checking predictions against replay, keeping action parameters explicit, and testing against a baseline that just copies the last frame.

[Run data](results/prototypes.md#iwm)
