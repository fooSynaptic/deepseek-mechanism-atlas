# Sparse attention reading guide

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A long prompt makes even a small per-position cost expensive. Follow one query through four diagrams to see where the savings come from.

## 1. Rank the history

The Lightning Indexer turns a query and a cache of small keys into a list of promising positions. It has its own projections and cache.

![Lightning indexer forward](figures/lightning-indexer-forward.svg)

## 2. Read the selected values

The main attention operation reads the selected KV entries, computes its own scores and combines the values. The indexer can change the candidate set without prescribing the final attention weights.

![DSA pipeline](figures/dsa-pipeline.svg)

## 3. Place the two caches

A system can keep compact index keys near the GPU while fetching a much smaller set of latent vectors on demand. Transfer time and hit rate determine how much this saves.

![ESS dual cache](figures/ess-dual-cache.svg)

## 4. Reuse a selection

When consecutive layers choose similar positions, a later layer can reuse the indices. The diagram marks fresh selections with F and shared selections with S. Measure both the reduction in indexer calls and the resulting change in quality.

![Index share fffs](figures/index-share-fffs.svg)

## Related notes

- [The three stages of a DSA layer](03-dsa-logic.md)
- [Counting indexer calls](06-index-share-logic.md)
- [Lightning Indexer](04-lightning-indexer.md)
- [Engram and conditional memory](../07-engram/02-engram-series-overview.md)
- [The algorithm path](../01-overview/05-deepseek-algorithm-line.md)
- [The infrastructure path](../01-overview/06-deepseek-infra-line.md)
- [Reading Raschka on V3 through V3.2](../08-commentary/01-raschka-technical-deepseek-v3-v32-highlights.md)
- [Compressed sparse attention and heavily compressed attention](../04-model-generations/05-csa-hca-mixed-attention.md)
- [DeepSeek Sparse Attention](02-dsa-sparse-attention.md)
- [ESS and latent-cache offload](../06-inference-systems/01-ess-latent-cache-offload.md)
- [IndexCache and cross-layer reuse](05-index-share.md)
- [DeepSeek-V3.1 and Terminus](../04-model-generations/01-v3-1.md)
- [DeepSeek-V3.2 and sparse attention](../04-model-generations/02-v3-2.md)
- [DeepSeek-V4](../04-model-generations/03-v4.md)

## Sources

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [arXiv 2603.12201](https://arxiv.org/abs/2603.12201)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)