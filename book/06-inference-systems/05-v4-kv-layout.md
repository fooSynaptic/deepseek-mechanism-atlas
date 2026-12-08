# DeepSeek-V4 KV layout

> [← Atlas contents](../00-introduction/02-guide.md)

Imagine two requests starting with the same file and ending with different questions. Which parts of the key–value (KV) cache can they share? Completed blocks stay the same, but each new token moves the local window forward and extends a partially filled block. Keeping those moving parts separate lets both requests reuse the file.

The two layer types finish blocks at different rates. Over 128 tokens, a Compressed Sparse Attention (CSA) layer writes 32 entries, while a Heavily Compressed Attention (HCA) layer writes just one.

![Compressed and local KV records in DeepSeek-V4](../01-overview/figures/v4/v4-hetero-kv.svg)

## Classical KV cache

The classical pool holds completed CSA and HCA entries. At 128 tokens, both layers have just finished a block. Using that common boundary lets the allocator track ownership and count references to the same span of text in both layers.

The indexer also needs a compact representation for selecting CSA positions. The selection keys and the payload read by core attention have different access patterns. The allocator must account for both when estimating resident memory.

## State cache

Each request gets its own local window and unfinished blocks, or tails. As soon as the two questions diverge, their tails can differ. The window evicts an old position every time it advances, while each tail resets only when its compressor writes a complete record.

## From layout to a serving policy

In DeepSeek-V3 and DeepSeek-V3.1, a single stream of Multi-Head Latent Attention (MLA) vectors was enough. DeepSeek-V3.2 added compact keys that the indexer can scan without reading every full vector. With DeepSeek-V4 you also have to account for two block sizes and state that changes at every step.

Once you know what the cache holds, you can decide where to keep it. HiSparse handles inactive four-token records. Disk prefix caching determines what to save between requests and what to rebuild.

## Sources

- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem)