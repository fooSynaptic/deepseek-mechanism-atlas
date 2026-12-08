# How large a model can a fixed budget train?

With a fixed compute budget, a more expensive model sees fewer tokens. The experiment trains each allocation from scratch and compares held-out bits per byte (BPB) using a GPT-2 tokenizer. Lower is better.

![Measured held-out loss at three compute budgets with a close-up of the small models](isoflop.svg)

## Reading the two slopes

At **3 × 10¹⁸ FLOPs**, four runs on the same 40B-token corpus snapshot trace the shallow side of the curve. Raising model cost from 0.177 to 0.802 billion FLOPs per token reduces loss from **1.061 to 0.980 BPB**. The last point is close to the 0.835 billion predicted by the [DeepSeek LLM scaling fit](https://arxiv.org/abs/2401.02954).

The steep side appears in a separate sweep on a 4B-token snapshot at the same compute budget. Moving from 2.77 to 3.83 billion FLOPs per token reduces the training allocation from about 1.08 billion to 783 million tokens. Loss jumps from **1.100 to 2.095 BPB**. A larger model can run out of training examples well before it runs out of capacity.

## What the measurements support

The 39 plotted runs span three budgets. At the middle budget the small-model curve on the 40B snapshot is still descending, and the largest budget lacks the small-model sweep. Changes in the corpus also affect comparisons across the dashed joins. Treat the three estimated minima as a rough check on the scaling trend. The fitted exponent of 0.539 relies on just three estimates, two from earlier corpus snapshots.

[Published measurements](published_grid.json) include two excluded runs at the largest budget. One stopped early and the other was truncated. Both have `ok` set to `false`. Regenerate the figure from the repository root with `python3 scripts/svg/isoflop.py`.

[Full experiment report](https://github.com/fooSynaptic/deepseek-mechanism-atlas/blob/15f024349add7b31e41f191e514605daae7695e2/experiments/v1-isoflop/docs/EXPERIMENT_REPORT.md) · [Training code and reproduction instructions](https://github.com/fooSynaptic/deepseek-mechanism-atlas/tree/15f024349add7b31e41f191e514605daae7695e2/experiments/v1-isoflop) · [DeepSeek LLM theory](../../docs/versions/v1.md#reading-an-isoflop-curve)
