# ESS and latent-cache offload

> [← Atlas contents](../00-introduction/02-guide.md)

In DeepSeek-V3.2, selecting the next attention positions requires scanning every eligible indexer key. The expensive part of the cache, however, is read only at selected positions. ESS gives the two kinds of state different homes.

![ESS dual cache](../05-sparse-attention/figures/ess-dual-cache.svg)

## Resident keys, movable payloads

In the paper's accounting, the key stream occupies about 16.8% of the state. It stays on the GPU. The latent stream accounts for the remaining 83.2%. A CPU pool keeps the full set while a smaller GPU pool retains recently used entries.

A top-k list triggers a residency check. Gather hits locally and prefetch misses. The next query often shares positions with the previous one, so the number of records that actually cross PCIe can be far smaller than $k$.

## Why a bulk transfer benchmark is misleading

A selected latent occupies 656 bytes in this implementation. Fetching 2,048 scattered entries involves many small transactions. ESS uses a GPU-driven transfer path and overlaps copies with other work. The timing and the proportion of misses vary considerably by layer.

![ESS KV lineage tree](../05-sparse-attention/figures/ess-kv-lineage-tree.svg)

DeepSeek-V3.1's dense attention reads the entire latent stream. DeepSeek-V4's HiSparse moves compressed records. Both have different access patterns from the DeepSeek-V3.2-Exp experiment described here.

## Sources

- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)