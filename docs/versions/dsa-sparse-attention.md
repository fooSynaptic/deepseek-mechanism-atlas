# DeepSeek Sparse Attention

> [← Atlas](../README.md) · [Release history](../reports/deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

DSA asks two questions about a long prefix. Which positions deserve a full attention calculation? How much should each of those selected values contribute? A lightweight indexer answers the first and core MLA answers the second.

![DSA pipeline](../dsa/diagrams/dsa-pipeline.svg)

## Two costs per query

For a query at position $t$, the indexer reads a compact key for every visible position $s$. It ranks them and returns at most 2,048 indices in the V3.2 configuration. Core attention then gathers the corresponding latent records. The number of selected **positions** is independent of the number of attention heads.

![DSA three stage](../dsa/diagrams/dsa-three-stage.svg)

Across a prompt of length $L$, the indexer still has an $O(L^2)$ scoring term with a small constant. The core calculation falls to $O(Lk)$ for fixed selection budget $k$. A decode step instead scans one row of scores and computes core attention on at most $k$ entries.

## Where deployment techniques enter

The indexer and the latent cache have different access patterns. IndexCache skips some indexer evaluations by reusing indices. ESS reduces GPU residency by moving cold latent records to host memory. Neither changes the number of experts in the feed-forward block.

## Related notes

- [Sparse attention reading guide](../dsa/README.md)
- [The three stages of a DSA layer](../dsa/dsa-logic.md)
- [Counting indexer calls](../dsa/index-share-logic.md)
- [Lightning Indexer](../dsa/lightning-indexer.md)
- [The algorithm path](../reports/deepseek-algorithm-line.md)
- [The infrastructure path](../reports/deepseek-infra-line.md)
- [Reading Raschka on V3 through V3.2](../reports/raschka-technical-deepseek-v3-v32-highlights.md)
- [A technical reading of V3, R1 and V3.2](../reports/raschka-technical-deepseek-v3-v32.md)
- [Compressed sparse attention and heavily compressed attention](csa-hca-mixed-attention.md)
- [DeepSeek Harness](ds-harness.md)
- [ESS and latent-cache offload](ess-latent-cache-offload.md)
- [Reading the ESS experiments](ess-paper-highlights.md)
- [IndexCache and cross-layer reuse](index-share.md)
- [Manifold-constrained hyper-connections](mhc-manifold-hyper-connections.md)
- [Multi-head latent attention](mla-latent-attention.md)
- [What does the V4 indexer cache hold?](qa/v4-indexer-kv.md)
- [DeepSeek-V3.1 and Terminus](v3-1.md)
- [DeepSeek-V3.2 and sparse attention](v3-2.md)
- [DeepSeek-V3](v3.md)
- [Disk prefix caching in V4](v4-disk-prefix-cache.md)
- [HiSparse and the active KV set](v4-hisparse.md)
- [V4 KV layout](v4-kv-layout.md)
- [DeepSeek-V4](v4.md)

## Sources

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [deepseek-ai / DeepSeek-V3.2](https://github.com/deepseek-ai/DeepSeek-V3.2)
- [deepseek-ai / DeepGEMM](https://github.com/deepseek-ai/DeepGEMM)
- [deepseek-ai / FlashMLA](https://github.com/deepseek-ai/FlashMLA)
- [THUDM / IndexCache](https://github.com/THUDM/IndexCache)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
