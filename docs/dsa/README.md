# Sparse attention reading guide

> [← Atlas contents](../README.md)

Imagine looking for one error in a million-token log. Even a cheap operation adds up if you repeat it at every position. Follow a single query through these four diagrams to see which work you can skip.

## 1. Rank the history

The Lightning Indexer turns a query and a cache of small keys into a list of promising positions. It has its own projections and cache.

![Lightning indexer forward](./diagrams/lightning-indexer-forward.svg)

## 2. Read the selected values

The indexer decides which key–value (KV) entries make the shortlist. Main attention reads those entries and works out how much weight to give each one. The top-ranked candidate can still end up contributing very little.

![DSA pipeline](./diagrams/dsa-pipeline.svg)

## 3. Place the two caches

Because the index keys are small, you can keep them near the GPU and fetch larger latent vectors only when a query selects them. Whether that pays off depends on how often those vectors are already there and how long a miss takes.

![ESS dual cache](./diagrams/ess-dual-cache.svg)

## 4. Reuse a selection

When consecutive layers choose similar positions, a later layer can reuse the indices. The diagram marks fresh selections with F and shared selections with S. Measure both the reduction in indexer calls and the resulting change in quality.

![Index share fffs](./diagrams/index-share-fffs.svg)

## Sources

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [arXiv 2603.12201](https://arxiv.org/abs/2603.12201)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
