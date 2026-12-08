# PyTorch training conventions

> [← Atlas](../../../00-introduction/02-guide.md) · [Release history](../../../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

Estimate parameter, gradient and optimizer memory separately from activations. Log the microbatch size, number of accumulation steps and data-parallel world size so the effective batch can be reconstructed. Save optimizer, scheduler and random state with each resumable checkpoint. Record precision and sharding choices alongside any throughput measurement.

## Related notes

- [DeepSeekMoE](../../../02-architecture/05-deepseek-moe.md)
- [FP8 scaling and accumulation in V3](../../../02-architecture/06-v3-fp8-dynamic-quantization.md)