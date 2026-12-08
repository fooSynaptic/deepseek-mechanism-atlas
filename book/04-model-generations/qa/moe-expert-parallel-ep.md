# Expert parallelism and token dispatch

> [← Atlas](../../00-introduction/02-guide.md) · [Release history](../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

An MoE layer can place different experts on different accelerators. For a token routed to several remote experts, the system sends the hidden vector to their owners, runs the relevant feed-forward networks and combines the returned contributions in the original token order.

## Four operations to measure

**Dispatch** groups assignments by destination. **Exchange** moves them across ranks, often with an all-to-all operation. **Compute** groups local rows by expert so matrix kernels have useful batch sizes. **Combine** returns and weights the results.

A single token may have several assignments on one device. Implementations can exploit that locality to avoid sending the same input repeatedly across a slow link. A device or node limit changes the candidate set before dispatch.

Expert parallelism partitions experts. Tensor parallelism partitions one operator. Data parallelism processes separate samples with replicated weights. A large deployment can use all three. Report the process groups and placement alongside average load. A single hot rank can determine the time of a synchronized layer.

## Related notes

- [Balancing expert load with a routing bias](../../02-architecture/03-aux-loss-free-moe-routing.md)
- [DeepSeekMoE](../../02-architecture/05-deepseek-moe.md)
- [Hash routing and FP4 experts](../06-hash-moe-fp4.md)
- [The sequence-level balance loss](../../02-architecture/04-moe-sequence-wise-balance-loss.md)
- [Mechanism questions](../../01-overview/qa/README.md)
- [Why hash routing is concentrated in early layers](hash-moe-shallow-vs-deep.md)
- [Fine-grained expert segmentation](../../02-architecture/qa/moe-fine-grained-segmentation.md)
- [FP8 scaling and accumulation in V3](../../02-architecture/06-v3-fp8-dynamic-quantization.md)
- [DeepSeek-V3](../../02-architecture/01-v3.md)

## Sources

- [NVIDIA / Megatron-LM · README.md](https://github.com/NVIDIA/Megatron-LM/blob/main/megatron/core/transformer/moe/README.md)
