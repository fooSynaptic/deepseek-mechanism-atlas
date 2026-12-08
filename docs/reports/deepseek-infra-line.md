# The infrastructure path

> [← Atlas](../README.md) · [Release history](deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

To estimate the cost of serving a model, begin with the bytes that must remain resident between decode steps. [MLA](../versions/mla-latent-attention.md) changes the size of a history entry. [DSA](../versions/dsa-sparse-attention.md) changes the set of entries read. [ESS](../versions/ess-latent-cache-offload.md) separates the small index from the larger payload.

For [V4](../versions/v4-kv-layout.md), account separately for the sliding window, compressed history, indexer keys and unfinished compression groups. [HiSparse](../versions/v4-hisparse.md) manages the active set in device memory. [Disk prefix caching](../versions/v4-disk-prefix-cache.md) saves work across requests that share an exact prefix.

Finally, measure [speculative decoding](../versions/dspark-speculative-decoding.md) in accepted tokens per unit of time. A reduction in target calls helps only when it pays for drafting, verification and any extra cache movement.

## Related notes

- [The three stages of a DSA layer](../dsa/dsa-logic.md)
- [Counting indexer calls](../dsa/index-share-logic.md)
- [Cross-references between reading paths](../material/meta/deepseek-version-lines-crossrefs.md)
- [The algorithm path](deepseek-algorithm-line.md)
- [The expert routing path](deepseek-moe-line.md)
- [Model and mechanism index](../versions/README.md)
- [Compressed sparse attention and heavily compressed attention](../versions/csa-hca-mixed-attention.md)
- [Reading the ESS experiments](../versions/ess-paper-highlights.md)
- [IndexCache and cross-layer reuse](../versions/index-share.md)
- [DeepSeek-V4](../versions/v4.md)

## Sources

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2512.02556](https://arxiv.org/abs/2512.02556)
- [arXiv 2603.12201](https://arxiv.org/abs/2603.12201)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [deepseek-ai / DeepSpec](https://github.com/deepseek-ai/DeepSpec)
