# The expert routing path

> [← Atlas contents](../README.md)

Three quantities describe an MoE layer. The total number of experts sets capacity. The number selected per token determines much of the arithmetic. The distribution of tokens across devices determines how long the busiest worker runs.

Start with [shared and routed experts](../versions/deepseek-moe.md), then compare [bias-based load control](../versions/aux-loss-free-moe-routing.md) with [the sequence-level loss](../versions/moe-sequence-wise-balance-loss.md). The bias affects selection. The loss contributes a training gradient. [Expert parallelism](../versions/qa/moe-expert-parallel-ep.md) explains why a balanced count of tokens per expert can still produce uneven network traffic.

The [DeepSeek-V4 routing note](../versions/hash-moe-fp4.md) follows early hash assignments and lower-precision expert weights. Keep the route, the arithmetic format and the physical placement of experts separate when comparing throughput.

## Sources

- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)
- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
