# ESS and latent-cache offload

> [← Atlas](../README.md) · [Release history](../reports/deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

In V3.2, selecting the next attention positions requires scanning every eligible indexer key. The expensive part of the cache, however, is read only at selected positions. ESS gives the two kinds of state different homes.

![ESS dual cache](../dsa/diagrams/ess-dual-cache.svg)

## Resident keys, movable payloads

In the paper's accounting, the key stream occupies about 16.8% of the state. It stays on the GPU. The latent stream accounts for the remaining 83.2%. A CPU pool keeps the full set while a smaller GPU pool retains recently used entries.

A top-k list triggers a residency check. Gather hits locally and prefetch misses. The next query often shares positions with the previous one, so the number of records that actually cross PCIe can be far smaller than $k$.

## Why a bulk transfer benchmark is misleading

A selected latent occupies 656 bytes in this implementation. Fetching 2,048 scattered entries involves many small transactions. ESS uses a GPU-driven transfer path and overlaps copies with other work. The timing and the proportion of misses vary considerably by layer.

![ESS KV lineage tree](../dsa/diagrams/ess-kv-lineage-tree.svg)

V3.1's dense attention reads the entire latent stream. V4's HiSparse moves compressed records. Both have different access patterns from the V3.2-Exp experiment described here.

## Related notes

- [The three stages of a DSA layer](../dsa/dsa-logic.md)
- [Counting indexer calls](../dsa/index-share-logic.md)
- [Lightning Indexer](../dsa/lightning-indexer.md)
- [The infrastructure path](../reports/deepseek-infra-line.md)
- [Compressed sparse attention and heavily compressed attention](csa-hca-mixed-attention.md)
- [DeepSeek Harness](ds-harness.md)
- [DeepSeek Sparse Attention](dsa-sparse-attention.md)
- [Speculative decoding and DSpark](dspark-speculative-decoding.md)
- [Reading the ESS experiments](ess-paper-highlights.md)
- [IndexCache and cross-layer reuse](index-share.md)
- [Multi-head latent attention](mla-latent-attention.md)
- [Host-to-device and device-to-host transfers](qa/h2d-d2h-pcie-transfer.md)
- [DeepSeek-V3.2 and sparse attention](v3-2.md)
- [DeepSeek-V4.1-Flash](v4-1-flash.md)
- [Disk prefix caching in V4](v4-disk-prefix-cache.md)
- [HiSparse and the active KV set](v4-hisparse.md)
- [V4 KV layout](v4-kv-layout.md)
- [DeepSeek-V4](v4.md)

## Sources

- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
