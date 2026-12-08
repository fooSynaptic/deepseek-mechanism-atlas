# HiSparse and the active KV set

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

At a 4:1 compression ratio, a million-token context still leaves a quarter of a million CSA entries. Each decode step uses a much smaller selected set. HiSparse exploits the gap between what the model may need eventually and what it needs now.

![V4 hetero KV](../01-overview/figures/v4/v4-hetero-kv.svg)

## A decode step

1. Score the candidate blocks using the indexer. Keep the information needed for this scan readily available.
2. Resolve each selected C4 record against the accelerator's active pool. A hit can be used directly. A miss requires a transfer from host storage.
3. Gather complete payloads for attention. Keep useful entries for the next step and make room for incoming ones.

Only inactive compressed records are candidates for this path. HCA already reads a short compressed sequence densely. Sliding-window records and incomplete tails have their own update rules.

## Interpreting the capacity gain

The approximately threefold KV capacity gain described in the deployment notes measures the amount of context that can fit under a memory budget. A workload with poor locality can spend that gain on transfer stalls. Report hit rate, bytes transferred, batch occupancy and time per generated token alongside capacity.

ESS uses a similar idea for V3.2, where the movable unit is one MLA latent. Applying the same policy to V4 requires the two-pool allocator and a mapping from selected positions to compressed blocks.

## Related notes

- [Counting indexer calls](../05-sparse-attention/06-index-share-logic.md)
- [The infrastructure path](../01-overview/06-deepseek-infra-line.md)
- [Compressed sparse attention and heavily compressed attention](../04-model-generations/05-csa-hca-mixed-attention.md)
- [DeepSeek Harness](../10-agent-runtime/01-ds-harness.md)
- [DeepSeek Sparse Attention](../05-sparse-attention/02-dsa-sparse-attention.md)
- [Speculative decoding and DSpark](04-dspark-speculative-decoding.md)
- [ESS and latent-cache offload](01-ess-latent-cache-offload.md)
- [Why KV blocks align at 128 tokens](qa/v4-kv-dual-pool-alignment.md)
- [How sliding-window attention fits beside compressed KV](qa/v4-swa-sliding-window.md)
- [DeepSeek-V4.1-Flash](../04-model-generations/03b-v4-1-flash.md)
- [Disk prefix caching in V4](07-v4-disk-prefix-cache.md)
- [V4 KV layout](05-v4-kv-layout.md)
- [DeepSeek-V4](../04-model-generations/03-v4.md)

## Sources

- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)