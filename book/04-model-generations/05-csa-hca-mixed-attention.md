# Compressed sparse attention and heavily compressed attention

> [← Atlas contents](../00-introduction/02-guide.md)

Multi-Head Latent Attention (MLA) compresses the keys and values at each position. DeepSeek Sparse Attention (DSA) in DeepSeek-V3.2 selects individual token records. DeepSeek-V4 first compresses a region of history into a single entry. That choice affects both the arithmetic cost and the granularity at which the serving engine can move memory.

## Two resolutions of history

**Compressed Sparse Attention (CSA)** summarizes four consecutive tokens per entry. A learned indexer ranks the compressed entries and passes a top-k subset to attention. At one million tokens there are roughly 250,000 candidates before selection.

**Heavily Compressed Attention (HCA)** summarizes 128 tokens at a time. The same prefix yields about 7,813 entries, so this path can read the entire compressed sequence. Dense attention here describes coverage of the compressed sequence.

![How compression and selection change across DeepSeek models](figures/csa-hca-evolution-chain.svg)

Both paths retain an exact local sliding window. A nearby variable definition can matter at token resolution. A distant section can often be represented much more coarsely. A compression ratio describes the number of positions combined into an entry, not a guaranteed end-to-end speedup.

![Compressed and local KV records in DeepSeek-V4](../01-overview/figures/v4/v4-hetero-kv.svg)

## When a block closes

A request can stop in the middle of either block size. Keep its unfinished tail in request state. When enough tokens arrive, produce a completed entry and append it to the shareable cache. This boundary explains why aligning the two compressed streams and managing the local window require different policies.

## Sources

- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [www.together.ai · Serving DeepSeek V4 why million token context is an inference systems problem](https://www.together.ai/blog/serving-deepseek-v4-why-million-token-context-is-an-inference-systems-problem)
- [collections / deepseek-ai](https://huggingface.co/collections/deepseek-ai/deepseek-v4)