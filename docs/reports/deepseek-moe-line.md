# The expert routing path

> [← Atlas](../README.md) · [Release history](deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Three quantities describe an MoE layer. The total number of experts sets capacity. The number selected per token determines much of the arithmetic. The distribution of tokens across devices determines how long the busiest worker runs.

Start with [shared and routed experts](../versions/deepseek-moe.md), then compare [bias-based load control](../versions/aux-loss-free-moe-routing.md) with [the sequence-level loss](../versions/moe-sequence-wise-balance-loss.md). The bias affects selection. The loss contributes a training gradient. [Expert parallelism](../versions/qa/moe-expert-parallel-ep.md) explains why a balanced count of tokens per expert can still produce uneven network traffic.

The [V4 routing note](../versions/hash-moe-fp4.md) follows early hash assignments and lower-precision expert weights. Keep the route, the arithmetic format and the physical placement of experts separate when comparing throughput.

## Related notes

- [Cross-references between reading paths](../material/meta/deepseek-version-lines-crossrefs.md)
- [The algorithm path](deepseek-algorithm-line.md)
- [The infrastructure path](deepseek-infra-line.md)
- [From dense V1 to sparse V3](deepseek-v1-to-v3-lineage.md)
- [Model and mechanism index](../versions/README.md)
- [Manifold-constrained hyper-connections](../versions/mhc-manifold-hyper-connections.md)
- [Fine-grained expert segmentation](../versions/qa/moe-fine-grained-segmentation.md)
- [DeepSeek LLM (V1)](../versions/v1.md)
- [DeepSeek-V2](../versions/v2.md)
- [DeepSeek-V3](../versions/v3.md)
- [DeepSeek-V4](../versions/v4.md)

## Sources

- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)
- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
