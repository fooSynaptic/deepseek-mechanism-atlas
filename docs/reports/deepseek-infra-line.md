# The infrastructure path

> [← Atlas contents](../README.md)

To estimate the cost of serving a model, begin with the bytes that must remain resident between decode steps. [MLA](../versions/mla-latent-attention.md) changes the size of a history entry. [DSA](../versions/dsa-sparse-attention.md) changes the set of entries read. [ESS](../versions/ess-latent-cache-offload.md) separates the small index from the larger payload.

For [DeepSeek-V4](../versions/v4-kv-layout.md), account separately for the sliding window, compressed history, indexer keys and unfinished compression groups. [HiSparse](../versions/v4-hisparse.md) manages the active set in device memory. [Disk prefix caching](../versions/v4-disk-prefix-cache.md) saves work across requests that share an exact prefix.

Finally, measure [speculative decoding](../versions/dspark-speculative-decoding.md) in accepted tokens per unit of time. A reduction in target calls helps only when it pays for drafting, verification and any extra cache movement.

## Sources

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2512.02556](https://arxiv.org/abs/2512.02556)
- [arXiv 2603.12201](https://arxiv.org/abs/2603.12201)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [deepseek-ai / DeepSpec](https://github.com/deepseek-ai/DeepSpec)
