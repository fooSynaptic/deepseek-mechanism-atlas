# Sparse attention reading guide

> [← Atlas](../README.md) · [Release history](../reports/deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

A long prompt makes even a small per-position cost expensive. Follow one query through four diagrams to see where the savings come from.

## 1. Rank the history

The Lightning Indexer turns a query and a cache of small keys into a list of promising positions. It has its own projections and cache.

![Lightning indexer forward](./diagrams/lightning-indexer-forward.svg)

## 2. Read the selected values

The main attention operation reads the selected KV entries, computes its own scores and combines the values. The indexer can change the candidate set without prescribing the final attention weights.

![DSA pipeline](./diagrams/dsa-pipeline.svg)

## 3. Place the two caches

A system can keep compact index keys near the GPU while fetching a much smaller set of latent vectors on demand. Transfer time and hit rate determine how much this saves.

![ESS dual cache](./diagrams/ess-dual-cache.svg)

## 4. Reuse a selection

When consecutive layers choose similar positions, a later layer can reuse the indices. The diagram marks fresh selections with F and shared selections with S. Measure both the reduction in indexer calls and the resulting change in quality.

![Index share fffs](./diagrams/index-share-fffs.svg)

## Related notes

- [The three stages of a DSA layer](dsa-logic.md)
- [Counting indexer calls](index-share-logic.md)
- [Lightning Indexer](lightning-indexer.md)
- [Engram and conditional memory](../material/papers/engram/engram-series-overview.md)
- [The algorithm path](../reports/deepseek-algorithm-line.md)
- [The infrastructure path](../reports/deepseek-infra-line.md)
- [Reading Raschka on V3 through V3.2](../reports/raschka-technical-deepseek-v3-v32-highlights.md)
- [Compressed sparse attention and heavily compressed attention](../versions/csa-hca-mixed-attention.md)
- [DeepSeek Sparse Attention](../versions/dsa-sparse-attention.md)
- [ESS and latent-cache offload](../versions/ess-latent-cache-offload.md)
- [IndexCache and cross-layer reuse](../versions/index-share.md)
- [DeepSeek-V3.1 and Terminus](../versions/v3-1.md)
- [DeepSeek-V3.2 and sparse attention](../versions/v3-2.md)
- [DeepSeek-V4](../versions/v4.md)

## Sources

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [arXiv 2603.12201](https://arxiv.org/abs/2603.12201)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
