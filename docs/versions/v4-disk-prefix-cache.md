# Disk prefix caching in V4

> [← Atlas](../README.md) · [Release history](../reports/deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Two requests share a million-token prefix and then ask different questions. A prefix hit can reuse completed compression blocks. The difficult part is recovering the exact sliding-window state at the point of divergence.

![V4 hetero KV](../figures/v4/v4-hetero-kv.svg)

## What belongs on disk?

CSA and HCA records are compact and immutable once complete. At 128:1 compression, one million tokens occupy roughly eight thousand HCA entries per applicable layer. An unfinished tail still changes as tokens arrive. Keep its position and reconstruction information with the request.

Exact local state can cost roughly eight times as much as the compressed representation in the configuration discussed here. Saving it at every potential boundary can dominate storage traffic.

## Three policies for the local window

**Full** saves all required SWA state. A hit can resume immediately. This is straightforward to implement but has the largest storage and transfer footprint.

**Periodic checkpointing** stores a snapshot every $K$ tokens. On a hit, load the latest eligible snapshot and replay the gap. Increasing $K$ reduces writes and increases recovery work.

**Zero** persists the compressed history and reconstructs the local window on demand. For a 128-token window and 61 layers, the rough work estimate is $128 \times 61=7{,}808$ token-layer evaluations. That is a unit of work, not a claim that 7,808 distinct input tokens must be read.

For long, often-reused prefixes, compare the time saved reading fewer bytes with the cost of that replay. Include queueing and the probability that a cached prefix is ever used again.

## Related notes

- [Counting indexer calls](../dsa/index-share-logic.md)
- [The infrastructure path](../reports/deepseek-infra-line.md)
- [Compressed sparse attention and heavily compressed attention](csa-hca-mixed-attention.md)
- [DeepSeek Harness](ds-harness.md)
- [DeepSeek Sparse Attention](dsa-sparse-attention.md)
- [ESS and latent-cache offload](ess-latent-cache-offload.md)
- [Why KV blocks align at 128 tokens](qa/v4-kv-dual-pool-alignment.md)
- [How sliding-window attention fits beside compressed KV](qa/v4-swa-sliding-window.md)
- [What is a tail buffer?](qa/v4-tail-buffer.md)
- [DeepSeek-V4.1-Flash](v4-1-flash.md)
- [HiSparse and the active KV set](v4-hisparse.md)
- [V4 KV layout](v4-kv-layout.md)
- [DeepSeek-V4](v4.md)

## Sources

- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem#prefix-caching-becomes-a-storage-policy)
- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem)
