# V4 KV layout

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Follow one request through the allocator. Every new token advances an exact sliding window and one or more incomplete blocks. Only some steps finish a compressed block. Giving those two kinds of state the same lifetime would make prefix sharing unnecessarily expensive.

![V4 hetero KV](../01-overview/figures/v4/v4-hetero-kv.svg)

## Classical KV cache

The classical pool holds completed CSA and HCA entries. A 128-token span corresponds to 32 four-token records and one 128-token record in their respective layers. Aligning the allocation boundary to the least common multiple makes ownership and reference counting consistent across layers.

The indexer also needs a compact representation for selecting CSA positions. The selection keys and the payload read by core attention have different access patterns. The allocator must account for both when estimating resident memory.

## State cache

A per-request allocation holds the exact local window and the incomplete tails. The window evicts old positions as decoding advances. A tail resets when compression emits a new record. Its contents can differ between two requests immediately after they branch from a shared prefix.

## From layout to a serving policy

V3 and V3.1 have a uniform stream of MLA latents. V3.2 separates full scans of compact keys from sparse reads of latent payloads. V4 adds multiple granularities and mutable state. HiSparse decides where inactive four-token records live. Disk prefix caching decides how much state to persist and what to recompute. Neither policy by itself defines the underlying layout.

## Related notes

- [The algorithm path](../01-overview/05-deepseek-algorithm-line.md)
- [The infrastructure path](../01-overview/06-deepseek-infra-line.md)
- [Compressed sparse attention and heavily compressed attention](../04-model-generations/05-csa-hca-mixed-attention.md)
- [DeepSeek Sparse Attention](../05-sparse-attention/02-dsa-sparse-attention.md)
- [ESS and latent-cache offload](01-ess-latent-cache-offload.md)
- [What does the V4 indexer cache hold?](../04-model-generations/qa/v4-indexer-kv.md)
- [Why KV blocks align at 128 tokens](qa/v4-kv-dual-pool-alignment.md)
- [How sliding-window attention fits beside compressed KV](qa/v4-swa-sliding-window.md)
- [What is a tail buffer?](qa/v4-tail-buffer.md)
- [Disk prefix caching in V4](07-v4-disk-prefix-cache.md)
- [HiSparse and the active KV set](06-v4-hisparse.md)
- [DeepSeek-V4](../04-model-generations/03-v4.md)

## Sources

- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem)