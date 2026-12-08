# DeepSeek Sparse Attention

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

DSA asks two questions about a long prefix. Which positions deserve a full attention calculation? How much should each of those selected values contribute? A lightweight indexer answers the first and core MLA answers the second.

![DSA pipeline](figures/dsa-pipeline.svg)

## Two costs per query

For a query at position $t$, the indexer reads a compact key for every visible position $s$. It ranks them and returns at most 2,048 indices in the V3.2 configuration. Core attention then gathers the corresponding latent records. The number of selected **positions** is independent of the number of attention heads.

![DSA three stage](figures/dsa-three-stage.svg)

Across a prompt of length $L$, the indexer still has an $O(L^2)$ scoring term with a small constant. The core calculation falls to $O(Lk)$ for fixed selection budget $k$. A decode step instead scans one row of scores and computes core attention on at most $k$ entries.

## Where deployment techniques enter

The indexer and the latent cache have different access patterns. IndexCache skips some indexer evaluations by reusing indices. ESS reduces GPU residency by moving cold latent records to host memory. Neither changes the number of experts in the feed-forward block.

## Related notes

- [Sparse attention reading guide](01-dsa-guide.md)
- [The three stages of a DSA layer](03-dsa-logic.md)
- [Counting indexer calls](06-index-share-logic.md)
- [Lightning Indexer](04-lightning-indexer.md)
- [The algorithm path](../01-overview/05-deepseek-algorithm-line.md)
- [The infrastructure path](../01-overview/06-deepseek-infra-line.md)
- [Reading Raschka on V3 through V3.2](../08-commentary/01-raschka-technical-deepseek-v3-v32-highlights.md)
- [A technical reading of V3, R1 and V3.2](../08-commentary/02-raschka-technical-deepseek-v3-v32.md)
- [Compressed sparse attention and heavily compressed attention](../04-model-generations/05-csa-hca-mixed-attention.md)
- [DeepSeek Harness](../10-agent-runtime/01-ds-harness.md)
- [ESS and latent-cache offload](../06-inference-systems/01-ess-latent-cache-offload.md)
- [Reading the ESS experiments](../06-inference-systems/02-ess-paper-highlights.md)
- [IndexCache and cross-layer reuse](05-index-share.md)
- [Manifold-constrained hyper-connections](../04-model-generations/04-mhc-manifold-hyper-connections.md)
- [Multi-head latent attention](../02-architecture/02-mla-latent-attention.md)
- [What does the V4 indexer cache hold?](qa/v4-indexer-kv.md)
- [DeepSeek-V3.1 and Terminus](../04-model-generations/01-v3-1.md)
- [DeepSeek-V3.2 and sparse attention](../04-model-generations/02-v3-2.md)
- [DeepSeek-V3](../02-architecture/01-v3.md)
- [Disk prefix caching in V4](../06-inference-systems/07-v4-disk-prefix-cache.md)
- [HiSparse and the active KV set](../06-inference-systems/06-v4-hisparse.md)
- [V4 KV layout](../06-inference-systems/05-v4-kv-layout.md)
- [DeepSeek-V4](../04-model-generations/03-v4.md)

## Sources

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [deepseek-ai / DeepSeek-V3.2](https://github.com/deepseek-ai/DeepSeek-V3.2)
- [deepseek-ai / DeepGEMM](https://github.com/deepseek-ai/DeepGEMM)
- [deepseek-ai / FlashMLA](https://github.com/deepseek-ai/FlashMLA)
- [THUDM / IndexCache](https://github.com/THUDM/IndexCache)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)