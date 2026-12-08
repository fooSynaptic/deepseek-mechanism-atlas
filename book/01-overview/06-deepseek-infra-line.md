# The infrastructure path

> [← Atlas](../00-introduction/02-guide.md) · [Release history](01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

To estimate the cost of serving a model, begin with the bytes that must remain resident between decode steps. [MLA](../02-architecture/02-mla-latent-attention.md) changes the size of a history entry. [DSA](../05-sparse-attention/02-dsa-sparse-attention.md) changes the set of entries read. [ESS](../06-inference-systems/01-ess-latent-cache-offload.md) separates the small index from the larger payload.

For [V4](../06-inference-systems/05-v4-kv-layout.md), account separately for the sliding window, compressed history, indexer keys and unfinished compression groups. [HiSparse](../06-inference-systems/06-v4-hisparse.md) manages the active set in device memory. [Disk prefix caching](../06-inference-systems/07-v4-disk-prefix-cache.md) saves work across requests that share an exact prefix.

Finally, measure [speculative decoding](../06-inference-systems/04-dspark-speculative-decoding.md) in accepted tokens per unit of time. A reduction in target calls helps only when it pays for drafting, verification and any extra cache movement.

## Related notes

- [The three stages of a DSA layer](../05-sparse-attention/03-dsa-logic.md)
- [Counting indexer calls](../05-sparse-attention/06-index-share-logic.md)
- [Cross-references between reading paths](../09-appendix/material/meta/deepseek-version-lines-crossrefs.md)
- [The algorithm path](05-deepseek-algorithm-line.md)
- [The expert routing path](07-deepseek-moe-line.md)
- [Model and mechanism index](02-versions-guide.md)
- [Compressed sparse attention and heavily compressed attention](../04-model-generations/05-csa-hca-mixed-attention.md)
- [Reading the ESS experiments](../06-inference-systems/02-ess-paper-highlights.md)
- [IndexCache and cross-layer reuse](../05-sparse-attention/05-index-share.md)
- [DeepSeek-V4](../04-model-generations/03-v4.md)

## Sources

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2512.02556](https://arxiv.org/abs/2512.02556)
- [arXiv 2603.12201](https://arxiv.org/abs/2603.12201)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [deepseek-ai / DeepSpec](https://github.com/deepseek-ai/DeepSpec)