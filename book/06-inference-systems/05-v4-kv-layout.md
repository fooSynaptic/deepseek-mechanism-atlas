# DeepSeek-V4 KV layout

> [← Atlas contents](../00-introduction/02-guide.md)

Follow one request through the key–value (KV) cache allocator. Every new token advances an exact sliding window and one or more incomplete blocks. Only some steps finish a compressed block. Giving those two kinds of state the same lifetime would make prefix sharing unnecessarily expensive.

Over a span of 128 tokens, a Compressed Sparse Attention (CSA) layer writes 32 entries. A Heavily Compressed Attention (HCA) layer writes just one.

![Compressed and local KV records in DeepSeek-V4](../01-overview/figures/v4/v4-hetero-kv.svg)

## Classical KV cache

The classical pool holds completed CSA and HCA entries. Aligning the allocation boundary to the least common multiple makes ownership and reference counting consistent across layers.

The indexer also needs a compact representation for selecting CSA positions. The selection keys and the payload read by core attention have different access patterns. The allocator must account for both when estimating resident memory.

## State cache

A per-request allocation holds the exact local window and the incomplete tails. The window evicts old positions as decoding advances. A tail resets when compression emits a new record. Its contents can differ between two requests immediately after they branch from a shared prefix.

## From layout to a serving policy

DeepSeek-V3 and DeepSeek-V3.1 store a single stream of MLA latents. DeepSeek-V3.2 separates full scans of compact keys from sparse reads of latent payloads. DeepSeek-V4 adds multiple granularities and mutable state. HiSparse decides where inactive four-token records live. Disk prefix caching decides how much state to persist and what to recompute. Neither policy by itself defines the underlying layout.

## Sources

- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem)