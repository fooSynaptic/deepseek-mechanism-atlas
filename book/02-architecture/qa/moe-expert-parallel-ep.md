# Expert parallelism and token dispatch

> [← Atlas contents](../../00-introduction/02-guide.md)

An MoE layer can place different experts on different accelerators. For a token routed to several remote experts, the system sends the hidden vector to their owners, runs the relevant feed-forward networks and combines the returned contributions in the original token order.

## Four operations to measure

**Dispatch** groups assignments by destination. **Exchange** moves them across ranks, often with an all-to-all operation. **Compute** groups local rows by expert so matrix kernels have useful batch sizes. **Combine** returns and weights the results.

If three of a token’s chosen experts live on the same remote device, the sender can transmit the input once and let that device distribute it locally. Limiting how many devices or nodes a token can visit takes this idea a step further by narrowing the candidate set before dispatch.

A deployment can split experts across devices, split a single operator across devices and run separate samples on replicas of the weights. Those choices correspond to expert, tensor and data parallelism respectively. Include the process groups and expert placement with your performance numbers. Even with a low average load, one busy rank can hold up the entire layer.

## Sources

- [NVIDIA / Megatron-LM · README.md](https://github.com/NVIDIA/Megatron-LM/blob/main/megatron/core/transformer/moe/README.md)