# IndexCache and cross-layer reuse

> [← Atlas contents](../00-introduction/02-guide.md)

A DSA layer ranks earlier positions even when its neighbors select almost the same set. IndexCache, also called Index Share in these notes, reuses selected indices across layers. It is a serving and training technique for sparse attention. The informal name “V3.3” has no status as a model release.

## What a shared layer borrows

A Full layer runs its own indexer. A Shared layer reads the latest Full layer's list. The shared layer still applies its own attention projections and computes its own weights. Only the selection is reused.

Neighboring layers can show substantial overlap, sometimes 70–100% in the examples discussed here. Overlap varies by depth, input and selection budget. Keep fresh selections where reuse would discard important evidence.

The [IndexCache paper](https://arxiv.org/abs/2603.12201) reports removing 75% of indexer computations on a 30B DSA model, with speedups up to 1.82× in prefill and 1.48× in decoding. Those are measured configurations. The four-layer schedule in the worked example below skips a different fraction.

## Sources

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
- [THUDM / IndexCache](https://github.com/THUDM/IndexCache)