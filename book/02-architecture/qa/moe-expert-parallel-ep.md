# Expert parallelism and token dispatch

> [← Atlas contents](../../00-introduction/02-guide.md)

An MoE layer can place different experts on different accelerators. For a token routed to several remote experts, the system sends the hidden vector to their owners, runs the relevant feed-forward networks and combines the returned contributions in the original token order.

## Follow a token through two exchanges

Rank 0 starts with token A. Its router picks expert E2 on rank 2 with weight 0.75 and E1 on rank 1 with weight 0.25. The experts need A’s hidden vector to do any work. The first AllToAll sends one copy to each owner. After the two experts apply their feed-forward networks, the second AllToAll brings their outputs back to A’s slot on rank 0. There the layer computes $y_A = 0.75 E_2(x_A) + 0.25 E_1(x_A)$. Each expert’s weights stay on its device throughout the exchange.

<div class="moe-exchange"></div>

Follow B to see a local assignment. One of its experts lives on B’s own rank, so that branch needs no network transfer. In the top-2 example four tokens create eight assignments, six of which cross ranks on dispatch. E2 receives three rows and E3 receives one. AllGather would deliver all four input vectors to every rank, making twelve remote deliveries. These counts describe logical deliveries of one vector each. Network hops, packet sizes and elapsed time depend on the implementation.

## Which axis changes?

For a dense array, $[A,B_X] \rightarrow [A_X,B]$ means the same global values first live in column shards, then in row shards across device axis $X$. Each receiver takes its own rows from every column shard. AllToAll performs that exchange without adding values together.

For expert parallelism, start with activations $[T_X,H]$, where $T$ counts tokens and $H$ is their hidden width. Imagine a grid of send buffers. A row belongs to a **source rank** and a column to a **destination expert rank**. The router puts each selected assignment in one cell. Before dispatch, a source owns a row of sends. After dispatch, an expert owner has a column of arrivals. Cell sizes can differ or be zero. The return exchange uses the saved token positions to undo this grouping. A separate data-parallel AllReduce can sum gradients across replicas during training.

The scaling book estimates roughly one quarter of the time of a comparable AllGather for **one balanced AllToAll on a bandwidth-bound bidirectional ring**. Sparse routing changes the traffic with every batch. To evaluate a real layer, time dispatch and return separately and record how many rows the busiest expert receives.

## Four operations to measure

**Dispatch** groups assignments by destination. **Exchange** moves them across ranks, often with an all-to-all operation. **Compute** groups local rows by expert so matrix kernels have useful batch sizes. **Combine** returns and weights the results.

If three of a token’s chosen experts live on the same remote device, the sender can transmit the input once and let that device distribute it locally. Limiting how many devices or nodes a token can visit takes this idea a step further by narrowing the candidate set before dispatch.

A deployment can split experts across devices, split a single operator across devices and run separate samples on replicas of the weights. Those choices correspond to expert, tensor and data parallelism respectively. Include the process groups and expert placement with your performance numbers. Even with a low average load, one busy rank can hold up the entire layer.

## Sources

- [How To Scale Your Model · AllToAll and sharded transposition](https://jax-ml.github.io/scaling-book/sharding/#our-final-communication-primitive-the-alltoall)
- [How To Scale Your Model · Sparsity and Mixture-of-Experts](https://jax-ml.github.io/scaling-book/transformers/#sparsity-and-mixture-of-experts)
- [NVIDIA / Megatron-LM · README.md](https://github.com/NVIDIA/Megatron-LM/blob/main/megatron/core/transformer/moe/README.md)