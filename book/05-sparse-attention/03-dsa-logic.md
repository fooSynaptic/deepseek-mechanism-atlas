# The three stages of a DSA layer

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

The V3.2-Exp continuation started from V3.1-Terminus. The sparse attention path changes which historical positions participate in full MLA. The 671B mixture-of-experts backbone remains the reference point. The experimental release arrived in September 2025, followed by V3.2 in December.

![DSA pipeline](figures/dsa-pipeline.svg)

## Score, select, attend

1. Construct a query from the current hidden state and read cached indexer keys. The causal mask excludes future positions.
2. Rank the scores for this query. Keep the indices of the largest $k$ values. Each query in a prefill batch gets its own list.
3. Gather the corresponding joint latents and positional keys. Apply the full attention calculation and normalize over the selected positions.

A large indexer score only wins admission to the third stage. The final attention weight can still be small. A sliding window, in contrast, would select positions by age alone. DSA can retain a distant definition while skipping nearer but unrelated text.

## How to profile it

Time the scan and selection separately from the gather and core calculation. A short prefix may fit entirely inside the selected set. As the prefix grows, the dense scan can dominate even when core attention stays small. Measure selected-set overlap between neighboring layers before enabling reuse.

## Related notes

- [Sparse attention reading guide](01-dsa-guide.md)
- [Counting indexer calls](06-index-share-logic.md)
- [Lightning Indexer](04-lightning-indexer.md)
- [Engram and conditional memory](../07-engram/02-engram-series-overview.md)
- [Reading Raschka on V3 through V3.2](../08-commentary/01-raschka-technical-deepseek-v3-v32-highlights.md)
- [A technical reading of V3, R1 and V3.2](../08-commentary/02-raschka-technical-deepseek-v3-v32.md)
- [Compressed sparse attention and heavily compressed attention](../04-model-generations/05-csa-hca-mixed-attention.md)
- [DeepSeek Sparse Attention](02-dsa-sparse-attention.md)
- [ESS and latent-cache offload](../06-inference-systems/01-ess-latent-cache-offload.md)
- [DeepSeek-V3.1 and Terminus](../04-model-generations/01-v3-1.md)
- [DeepSeek-V3.2 and sparse attention](../04-model-generations/02-v3-2.md)
- [DeepSeek-V4](../04-model-generations/03-v4.md)

## Sources

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [deepseek-ai / DeepSeek-V3.2](https://github.com/deepseek-ai/DeepSeek-V3.2)