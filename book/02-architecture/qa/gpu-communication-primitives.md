# GPU communication primitives

> [← Atlas contents](../../00-introduction/02-guide.md)

Suppose GPU 0 holds two numbers, `[1, 2]`, and GPU 1 holds `[10, 20]`. What should each GPU hold when the exchange finishes? That question determines which communication primitive to use. Here each GPU runs one participant, or **rank**, in the same process group. A collective specifies the result for that group. The communication library chooses how to move the bytes over the available links.

## Four collectives on the same inputs

Read across each row. For the two reductions, use addition and align elements by position. For the two exchanges, keep every element’s value.

| Operation | R0 receives | R1 receives | How to read the output |
| --- | --- | --- | --- |
| AllGather | `[1, 2, 10, 20]` | `[1, 2, 10, 20]` | Concatenate both input shards in rank order. Each rank gets the whole vector. |
| ReduceScatter | `[11]` | `[22]` | Add corresponding positions, then give each rank its slice of the sum. |
| AllReduce | `[11, 22]` | `[11, 22]` | Give each rank the complete elementwise sum. |
| AllToAll | `[1, 10]` | `[2, 20]` | Each sender puts its first element in the chunk for R0 and its second in the chunk for R1. |

Try following the value 10. AllGather copies it to both GPUs. AllToAll delivers it to R0. The two reductions add it to 1. Running AllGather on the **outputs** of ReduceScatter gives both ranks `[11, 22]`, the same result as AllReduce. In data-parallel training, those matching positions can hold different replicas’ gradients for the same parameter.

## What does changing the sharding axis mean?

Write the four values as a global array with two **source rows** and two **destination columns**. R0 initially owns the row `[1, 2]`, R1 the row `[10, 20]`. After AllToAll, R0 owns the first column `[1, 10]` and R1 the second column `[2, 20]`. The value at global coordinate (source 1, destination 0) is still 10. Its owner changed from R1 to R0.

With device axis $X$, the layout change is $[S_X,D] \rightarrow [S,D_X]$. The subscript tells you which dimension is split across GPUs. If each cell contains a vector of width $H$, the same operation moves an intact vector per cell. In the notation $[A,B_X]\rightarrow[A_X,B]$, take $A$ as destination and $B$ as source. The written axis order changes between these two descriptions, but each describes the same transfer of ownership. A local transpose on one GPU can rearrange its own bytes. It takes communication to acquire the rows stored on a peer.

## What does the GPU actually send?

For equal chunks, NCCL’s `ncclAlltoAll` takes a count **per peer**, measured in elements. With four ranks, a count of $H$ sends a buffer of $4H$ elements in four chunks. Chunk $d$ goes to rank $d$. The receiver lays the incoming chunks out in source-rank order. The local chunk already resides on the destination device.

A GPU can also send one contiguous buffer directly to a peer using `ncclSend` and a matching `ncclRecv` on the destination. The pair must agree on the element count and data type. Grouping the peer operations lets independent transfers make progress together. This is one way to implement an all-to-all exchange with different counts for different peers. **Broadcast** copies a root rank’s buffer to everyone. **Reduce** combines matching values at one root. **Gather** collects everyone’s chunks at a root, and **Scatter** distributes distinct chunks from a root.

For a batch of tokens the router determines the chunk lengths. You can pad every peer’s chunk to a common capacity, or pack only the assigned rows and exchange variable lengths. PyTorch exposes the latter through `all_to_all_single` with explicit input and output split sizes along dimension zero. With a buffer shaped $[n,H]$, these sizes count **rows**. A low-level send of three such rows carries $3H$ elements. Sender and receiver need matching counts, which can be communicated as metadata when they depend on the batch.

## Where MoE uses these operations

In a forward pass with sharded experts, each token starts at its home rank. One all-to-all exchange moves hidden vectors to the selected experts. A second sends their outputs home. At home, a weighted sum combines the contributions belonging to the same token. Follow [one four-rank batch from the router through both exchanges](moe-expert-parallel-ep.md) to see the actual send counts and buffer shapes.

## Sources

- [NVIDIA NCCL · collective operations](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/collectives.html)
- [NVIDIA NCCL · point-to-point communication](https://docs.nvidia.com/deeplearning/nccl/user-guide/docs/usage/p2p.html)
- [PyTorch · all_to_all_single](https://docs.pytorch.org/docs/2.9/distributed.html#torch.distributed.all_to_all_single)
- [How To Scale Your Model · sharded transposition](https://jax-ml.github.io/scaling-book/sharding/#our-final-communication-primitive-the-alltoall)