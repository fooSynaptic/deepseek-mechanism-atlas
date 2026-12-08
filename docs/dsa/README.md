# Sparse attention reading guide

> [← Atlas contents](../README.md)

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

## Sources

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [arXiv 2603.12201](https://arxiv.org/abs/2603.12201)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
