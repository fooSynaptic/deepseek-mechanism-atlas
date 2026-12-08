# Compressed sparse attention and heavily compressed attention

> [← Atlas](../README.md) · [Release history](../reports/deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

V4 changes the unit of retrieval. V3.2 selects individual token records. V4 first represents a region of history by a compressed entry. That choice affects both the arithmetic cost and the granularity at which the serving engine can move memory.

![CSA HCA evolution chain](./figures/csa-hca-evolution-chain.svg)

## Two resolutions of history

**Compressed sparse attention (CSA)** summarizes four consecutive tokens per entry. A learned indexer ranks the compressed entries and passes a top-k subset to attention. At one million tokens there are roughly 250,000 candidates before selection.

**Heavily compressed attention (HCA)** summarizes 128 tokens at a time. The same prefix yields about 7,813 entries, so this path can read the entire compressed sequence. Dense attention here describes coverage of the compressed sequence.

Both paths retain an exact local sliding window. A nearby variable definition can matter at token resolution. A distant section can often be represented much more coarsely. A compression ratio describes the number of positions combined into an entry, not a guaranteed end-to-end speedup.

![V4 hetero KV](../figures/v4/v4-hetero-kv.svg)

## When a block closes

A request can stop in the middle of either block size. Keep its unfinished tail in request state. When enough tokens arrive, produce a completed entry and append it to the shareable cache. This boundary explains why aligning the two compressed streams and managing the local window require different policies.

## Related notes

- [The three stages of a DSA layer](../dsa/dsa-logic.md)
- [Lightning Indexer](../dsa/lightning-indexer.md)
- [Thinking with Visual Primitives](../papers/thinking-with-visual-primitives-highlights.md)
- [The algorithm path](../reports/deepseek-algorithm-line.md)
- [The infrastructure path](../reports/deepseek-infra-line.md)
- [DeepSeek Sparse Attention](dsa-sparse-attention.md)
- [ESS and latent-cache offload](ess-latent-cache-offload.md)
- [Hash routing and FP4 experts](hash-moe-fp4.md)
- [Hyper-connections](hyper-connections.md)
- [IndexCache and cross-layer reuse](index-share.md)
- [Manifold-constrained hyper-connections](mhc-manifold-hyper-connections.md)
- [Multi-head latent attention](mla-latent-attention.md)
- [Muon and matrix updates](muon-optimizer.md)
- [What does the V4 indexer cache hold?](qa/v4-indexer-kv.md)
- [How sliding-window attention fits beside compressed KV](qa/v4-swa-sliding-window.md)
- [What is a tail buffer?](qa/v4-tail-buffer.md)
- [DeepSeek-V3.2 and sparse attention](v3-2.md)
- [DeepSeek-V4.1-Flash](v4-1-flash.md)
- [Disk prefix caching in V4](v4-disk-prefix-cache.md)
- [HiSparse and the active KV set](v4-hisparse.md)
- [V4 KV layout](v4-kv-layout.md)
- [DeepSeek-V4](v4.md)

## Sources

- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem)
- [collections / deepseek-ai](https://huggingface.co/collections/deepseek-ai/deepseek-v4)
