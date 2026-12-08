# The expert routing path

> [← Atlas](../00-introduction/02-guide.md) · [Release history](01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Three quantities describe an MoE layer. The total number of experts sets capacity. The number selected per token determines much of the arithmetic. The distribution of tokens across devices determines how long the busiest worker runs.

Start with [shared and routed experts](../02-architecture/05-deepseek-moe.md), then compare [bias-based load control](../02-architecture/03-aux-loss-free-moe-routing.md) with [the sequence-level loss](../02-architecture/04-moe-sequence-wise-balance-loss.md). The bias affects selection. The loss contributes a training gradient. [Expert parallelism](../02-architecture/qa/moe-expert-parallel-ep.md) explains why a balanced count of tokens per expert can still produce uneven network traffic.

The [V4 routing note](../04-model-generations/06-hash-moe-fp4.md) follows early hash assignments and lower-precision expert weights. Keep the route, the arithmetic format and the physical placement of experts separate when comparing throughput.

## Related notes

- [Cross-references between reading paths](../09-appendix/material/meta/deepseek-version-lines-crossrefs.md)
- [The algorithm path](05-deepseek-algorithm-line.md)
- [The infrastructure path](06-deepseek-infra-line.md)
- [From dense V1 to sparse V3](04-deepseek-v1-to-v3-lineage.md)
- [Model and mechanism index](02-versions-guide.md)
- [Manifold-constrained hyper-connections](../04-model-generations/04-mhc-manifold-hyper-connections.md)
- [Fine-grained expert segmentation](../02-architecture/qa/moe-fine-grained-segmentation.md)
- [DeepSeek LLM (V1)](../04-model-generations/00-v1.md)
- [DeepSeek-V2](../04-model-generations/00-v2.md)
- [DeepSeek-V3](../02-architecture/01-v3.md)
- [DeepSeek-V4](../04-model-generations/03-v4.md)

## Sources

- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)
- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)