# HiSparse and the active KV set

> [← Atlas contents](../00-introduction/02-guide.md)

At a 4:1 compression ratio, a million-token context still leaves a quarter of a million CSA entries. Each decode step uses a much smaller selected set. HiSparse exploits the gap between what the model may need eventually and what it needs now.

![Compressed and local KV records in DeepSeek-V4](../01-overview/figures/v4/v4-hetero-kv.svg)

## A decode step

1. Score the candidate blocks using the indexer. Keep the information needed for this scan readily available.
2. Resolve each selected C4 record against the accelerator's active pool. A hit can be used directly. A miss requires a transfer from host storage.
3. Gather complete payloads for attention. Keep useful entries for the next step and make room for incoming ones.

Only inactive compressed records are candidates for this path. HCA already reads a short compressed sequence densely. Sliding-window records and incomplete tails have their own update rules.

## Interpreting the capacity gain

The approximately threefold KV capacity gain described in the deployment notes measures the amount of context that can fit under a memory budget. A workload with poor locality can spend that gain on transfer stalls. Report hit rate, bytes transferred, batch occupancy and time per generated token alongside capacity.

ESS uses a similar idea for DeepSeek-V3.2, where the movable unit is one MLA latent. Applying the same policy to DeepSeek-V4 requires the two-pool allocator and a mapping from selected positions to compressed blocks.

## Sources

- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)