# IndexCache and cross-layer reuse

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A DSA layer ranks earlier positions even when its neighbors select almost the same set. IndexCache, also called Index Share in these notes, reuses selected indices across layers. It is a serving and training technique for sparse attention. The informal name “V3.3” has no status as a model release.

## What a shared layer borrows

A Full layer runs its own indexer. A Shared layer reads the latest Full layer's list. The shared layer still applies its own attention projections and computes its own weights. Only the selection is reused.

Neighboring layers can show substantial overlap, sometimes 70–100% in the examples discussed here. Overlap varies by depth, input and selection budget. Keep fresh selections where reuse would discard important evidence.

The [IndexCache paper](https://arxiv.org/abs/2603.12201) reports removing 75% of indexer computations on a 30B DSA model, with speedups up to 1.82× in prefill and 1.48× in decoding. Those are measured configurations. The four-layer schedule in the worked example below skips a different fraction.

## Related notes

- [Counting indexer calls](06-index-share-logic.md)
- [Lightning Indexer](04-lightning-indexer.md)
- [The infrastructure path](../01-overview/06-deepseek-infra-line.md)
- [Model and mechanism index](../01-overview/02-versions-guide.md)
- [Compressed sparse attention and heavily compressed attention](../04-model-generations/05-csa-hca-mixed-attention.md)
- [DeepSeek Harness](../10-agent-runtime/01-ds-harness.md)
- [DeepSeek Sparse Attention](02-dsa-sparse-attention.md)
- [Speculative decoding and DSpark](../06-inference-systems/04-dspark-speculative-decoding.md)
- [ESS and latent-cache offload](../06-inference-systems/01-ess-latent-cache-offload.md)
- [Reading the ESS experiments](../06-inference-systems/02-ess-paper-highlights.md)
- [DeepSeek-V3.2 and sparse attention](../04-model-generations/02-v3-2.md)
- [DeepSeek-V4.1-Flash](../04-model-generations/03b-v4-1-flash.md)
- [DeepSeek-V4](../04-model-generations/03-v4.md)

## Sources

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
- [THUDM / IndexCache](https://github.com/THUDM/IndexCache)