# ESS and latent-cache offload

> [← Atlas contents](../00-introduction/02-guide.md)

Every time DeepSeek-V3.2 generates a token, the indexer scans all eligible keys. The larger records behind those keys only get read if they make the shortlist. ESS takes advantage of that gap by keeping the two parts of the cache in different places.

![ESS dual cache](../05-sparse-attention/figures/ess-dual-cache.svg)

## Resident keys, movable payloads

In the paper’s memory breakdown, the keys take up about 16.8% of the state and stay on the GPU. The other 83.2% consists of latent records. The CPU holds the full set, and the GPU keeps a smaller pool of recently used records.

Picking $k$ positions rarely means fetching $k$ records across PCIe when adjacent queries use many of the same positions. The GPU checks which records it already has, gathers those locally and prefetches only the missing ones.

## Why a bulk transfer benchmark is misleading

A selected latent occupies 656 bytes in this implementation. Fetching 2,048 scattered entries involves many small transactions. ESS uses a GPU-driven transfer path and overlaps copies with other work. The timing and the proportion of misses vary considerably by layer.

![ESS KV lineage tree](../05-sparse-attention/figures/ess-kv-lineage-tree.svg)

DeepSeek-V3.1's dense attention reads the entire latent stream. DeepSeek-V4's HiSparse moves compressed records. Both have different access patterns from the DeepSeek-V3.2-Exp experiment described here.

## Sources

- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)