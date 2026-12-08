# The algorithm path

> [← Atlas](../README.md) · [Release history](deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Start with [V1](../versions/v1.md) to establish the dense baseline. In [V2](../versions/v2.md), trace the low-rank projection that reduces cached state and the gate that activates a fraction of the available experts. These changes address different costs.

In [V3](../versions/v3.md), separate the auxiliary predictions used during training from the main next-token objective. Then follow [R1](../versions/r1.md) to see how a different reward changes the behavior of the same backbone.

[V3.2](../versions/v3-2.md) ranks candidate positions before attention. [V4](../versions/v4.md) also compresses those positions. [V4.1-Flash](../versions/v4-1-flash.md) lets different layers reuse parts of that computation. For each release, ask which keys were stored, which positions were read and which scores were recomputed.

## Related notes

- [The three stages of a DSA layer](../dsa/dsa-logic.md)
- [Lightning Indexer](../dsa/lightning-indexer.md)
- [Cross-references between reading paths](../material/meta/deepseek-version-lines-crossrefs.md)
- [The infrastructure path](deepseek-infra-line.md)
- [The expert routing path](deepseek-moe-line.md)
- [Reading Raschka on V3 through V3.2](raschka-technical-deepseek-v3-v32-highlights.md)
- [Model and mechanism index](../versions/README.md)
- [Compressed sparse attention and heavily compressed attention](../versions/csa-hca-mixed-attention.md)
- [DeepSeek Sparse Attention](../versions/dsa-sparse-attention.md)
- [Hyper-connections](../versions/hyper-connections.md)
- [Manifold-constrained hyper-connections](../versions/mhc-manifold-hyper-connections.md)
- [Multi-head latent attention](../versions/mla-latent-attention.md)
- [How sliding-window attention fits beside compressed KV](../versions/qa/v4-swa-sliding-window.md)
- [DeepSeek-V3.1 and Terminus](../versions/v3-1.md)
- [Disk prefix caching in V4](../versions/v4-disk-prefix-cache.md)
- [HiSparse and the active KV set](../versions/v4-hisparse.md)
- [V4 KV layout](../versions/v4-kv-layout.md)

## Sources

- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2512.02556](https://arxiv.org/abs/2512.02556)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
- [deepseek-ai / DeepSeek-V4.1-Flash · DeepSeek_V41_Tech_Report.pdf](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash/blob/main/DeepSeek_V41_Tech_Report.pdf)
- [arXiv 2512.24880](https://arxiv.org/abs/2512.24880)
