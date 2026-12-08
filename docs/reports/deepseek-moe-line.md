# The expert routing path

> [← Atlas contents](../README.md)

If you know how many experts a model has, can you predict how quickly it will run? The total tells you about capacity, but the work per token depends on how many experts the router picks. Even then, the batch has to wait for whichever device gets the most work.

Start with [shared and routed experts](../versions/deepseek-moe.md), then compare how [bias-based load control](../versions/aux-loss-free-moe-routing.md) changes the next selection with how [the sequence-level loss](../versions/moe-sequence-wise-balance-loss.md) changes the training gradient. [Expert parallelism](../versions/qa/moe-expert-parallel-ep.md) explains why evenly loaded experts can still generate uneven network traffic.

The [DeepSeek-V4 routing note](../versions/hash-moe-fp4.md) follows early hash assignments and lower-precision expert weights. Keep the route, the arithmetic format and the physical placement of experts separate when comparing throughput.

## Sources

- [arXiv 2401.02954](https://arxiv.org/abs/2401.02954)
- [arXiv 2405.04434](https://arxiv.org/abs/2405.04434)
- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [arXiv 2606.19348](https://arxiv.org/abs/2606.19348)
