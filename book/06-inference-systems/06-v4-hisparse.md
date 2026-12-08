# HiSparse and the active KV set

> [← Atlas contents](../00-introduction/02-guide.md)

Compressed Sparse Attention (CSA) turns a million tokens into 250,000 entries. A query reads only a small subset, so HiSparse can keep inactive entries in host memory. Heavily Compressed Attention (HCA) reads its much shorter sequence in full.

![Compressed and local KV records in DeepSeek-V4](../01-overview/figures/v4/v4-hetero-kv.svg)

## A decode step

1. Score the candidate blocks using the indexer. Keep the information needed for this scan readily available.
2. Look for each selected CSA record in the accelerator’s active pool. Use the ones you find immediately and fetch the missing ones from the host.
3. Gather complete payloads for attention. Keep useful entries for the next step and make room for incoming ones.

Only inactive compressed records are candidates for this path. Sliding-window records and incomplete tails have their own update rules.

## Interpreting the capacity gain

The deployment notes report room for about three times as much key–value (KV) state under the same memory budget. Will users see faster answers? If successive queries rarely reuse a block, the GPU may spend much of its time waiting for transfers. Check the hit rate, bytes transferred, batch occupancy and time per generated token alongside capacity.

ESS uses a similar idea for DeepSeek-V3.2, where the movable unit is one MLA latent. Applying the same policy to DeepSeek-V4 requires the two-pool allocator and a mapping from selected positions to compressed blocks.

## Sources

- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)