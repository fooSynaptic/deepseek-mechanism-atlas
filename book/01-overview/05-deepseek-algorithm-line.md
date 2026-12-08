# The algorithm path

> [← Atlas](../00-introduction/02-guide.md) · [Release history](01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Start with [V1](../04-model-generations/00-v1.md) to establish the dense baseline. In [V2](../04-model-generations/00-v2.md), trace the low-rank projection that reduces cached state and the gate that activates a fraction of the available experts. These changes address different costs.

In [V3](../02-architecture/01-v3.md), separate the auxiliary predictions used during training from the main next-token objective. Then follow [R1](../03-post-training-and-r1/02-r1.md) to see how a different reward changes the behavior of the same backbone.

[V3.2](../04-model-generations/02-v3-2.md) ranks candidate positions before attention. [V4](../04-model-generations/03-v4.md) also compresses those positions. [V4.1-Flash](../04-model-generations/03b-v4-1-flash.md) lets different layers reuse parts of that computation. For each release, ask which keys were stored, which positions were read and which scores were recomputed.

## Related notes

- [The three stages of a DSA layer](../05-sparse-attention/03-dsa-logic.md)
- [Lightning Indexer](../05-sparse-attention/04-lightning-indexer.md)
- [Cross-references between reading paths](../09-appendix/material/meta/deepseek-version-lines-crossrefs.md)
- [The infrastructure path](06-deepseek-infra-line.md)
- [The expert routing path](07-deepseek-moe-line.md)
- [Reading Raschka on V3 through V3.2](../08-commentary/01-raschka-technical-deepseek-v3-v32-highlights.md)
- [Model and mechanism index](02-versions-guide.md)
- [Compressed sparse attention and heavily compressed attention](../04-model-generations/05-csa-hca-mixed-attention.md)
- [DeepSeek Sparse Attention](../05-sparse-attention/02-dsa-sparse-attention.md)
- [Hyper-connections](../04-model-generations/04b-hyper-connections.md)
- [Manifold-constrained hyper-connections](../04-model-generations/04-mhc-manifold-hyper-connections.md)
- [Multi-head latent attention](../02-architecture/02-mla-latent-attention.md)
- [How sliding-window attention fits beside compressed KV](../04-model-generations/qa/v4-swa-sliding-window.md)
- [DeepSeek-V3.1 and Terminus](../04-model-generations/01-v3-1.md)
- [Disk prefix caching in V4](../06-inference-systems/07-v4-disk-prefix-cache.md)
- [HiSparse and the active KV set](../06-inference-systems/06-v4-hisparse.md)
- [V4 KV layout](../06-inference-systems/05-v4-kv-layout.md)

## Sources

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2512.02556](https://arxiv.org/abs/2512.02556)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [deepseek-ai / DeepSeek-V4.1-Flash · DeepSeek_V41_Tech_Report.pdf](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)
- [arXiv 2512.24880](https://arxiv.org/abs/2512.24880)