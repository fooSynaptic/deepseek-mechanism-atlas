# IndexCache and cross-layer reuse

> [← Atlas contents](../00-introduction/02-guide.md)

If two neighboring DeepSeek Sparse Attention (DSA) layers usually pick the same positions, how much do you gain by ranking them twice? IndexCache, also called Index Share here, lets layers reuse the selection during training and inference. You may see the informal label “V3.3” for this technique. It has no official release status.

## What a shared layer borrows

In the diagram, a **Full** layer runs the indexer and saves its list. The next **Shared** layer takes that list but still applies its own attention projections, so it can give the same positions very different weights.

Neighboring layers can show substantial overlap, sometimes 70–100% in the examples discussed here. Overlap varies by depth, input and selection budget. Keep fresh selections where reuse would discard important evidence.

The [IndexCache paper](https://arxiv.org/abs/2603.12201) reports removing 75% of indexer computations on a 30B DSA model, with speedups up to 1.82× in prefill and 1.48× in decoding. Those are measured configurations. The four-layer schedule in the worked example below skips a different fraction.

## Sources

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
- [THUDM / IndexCache](https://github.com/THUDM/IndexCache)