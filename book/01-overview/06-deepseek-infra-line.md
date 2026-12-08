# The infrastructure path

> [← Atlas contents](../00-introduction/02-guide.md)

When a server runs out of memory on long prompts, start by counting the bytes it keeps between decode steps. [Multi-Head Latent Attention (MLA)](../02-architecture/02-mla-latent-attention.md) shrinks each history entry. To see why some of those entries can live off the GPU, follow how [DeepSeek Sparse Attention (DSA)](../05-sparse-attention/02-dsa-sparse-attention.md) chooses what to read and how [ESS](../06-inference-systems/01-ess-latent-cache-offload.md) keeps the small index separate from the larger records.

For [DeepSeek-V4](../06-inference-systems/05-v4-kv-layout.md), account separately for the sliding window, compressed history, indexer keys and unfinished compression groups. [HiSparse](../06-inference-systems/06-v4-hisparse.md) manages the active set in device memory. [Disk prefix caching](../06-inference-systems/07-v4-disk-prefix-cache.md) saves work across requests that share an exact prefix.

Finally, measure [speculative decoding](../06-inference-systems/04-dspark-speculative-decoding.md) in accepted tokens per unit of time. A reduction in target calls helps only when it pays for drafting, verification and any extra cache movement.

## Sources

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2512.02556](https://arxiv.org/abs/2512.02556)
- [arXiv 2603.12201](https://arxiv.org/abs/2603.12201)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [deepseek-ai / DeepSpec](https://github.com/deepseek-ai/DeepSpec)