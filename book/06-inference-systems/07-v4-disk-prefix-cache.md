# Disk prefix caching in DeepSeek-V4

> [← Atlas contents](../00-introduction/02-guide.md)

Two people ask different questions about the same million-token document. The server can reuse completed blocks from the first request. The harder question is how to recover the exact recent tokens at the point where the two prompts diverge.

DeepSeek-V4 uses two block sizes. Compressed Sparse Attention (CSA) stores one entry per four tokens. Heavily Compressed Attention (HCA) stores one per 128 tokens.

![Compressed and local KV records in DeepSeek-V4](../01-overview/figures/v4/v4-hetero-kv.svg)

## What belongs on disk?

CSA and HCA records are compact and immutable once complete. At 128:1 compression, one million tokens occupy roughly eight thousand HCA entries per applicable layer. An unfinished tail still changes as tokens arrive. Keep its position and reconstruction information with the request.

Exact local state can cost roughly eight times as much as the compressed representation in the configuration discussed here. Saving it at every potential boundary can dominate storage traffic.

## Three policies for the local window

**Full** saves the entire sliding-window state needed to resume immediately. You pay for that convenience in bytes written and read at each boundary.

**Periodic checkpointing** stores a snapshot every $K$ tokens. On a hit, load the latest eligible snapshot and replay the gap. Increasing $K$ reduces writes and increases recovery work.

**Zero** saves only the compressed history and rebuilds the local window when needed. Replaying a 128-token window through 61 layers costs roughly $128 \times 61=7{,}808$ token-layer evaluations. Those 7,808 evaluations come from processing the same 128 tokens at multiple layers.

For long, often-reused prefixes, compare the time saved reading fewer bytes with the cost of that replay. Include queueing and the probability that a cached prefix is ever used again.

## Sources

- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem#prefix-caching-becomes-a-storage-policy)
- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem)