# PyTorch training conventions

> [← Atlas contents](../../../00-introduction/02-guide.md)

Estimate parameter, gradient and optimizer memory separately from activations. Log the microbatch size, number of accumulation steps and data-parallel world size so the effective batch can be reconstructed. Save optimizer, scheduler and random state with each resumable checkpoint. Record precision and sharding choices alongside any throughput measurement.