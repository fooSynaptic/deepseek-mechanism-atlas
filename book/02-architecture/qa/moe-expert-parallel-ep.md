# Expert parallelism and token dispatch

> [← Atlas contents](../../00-introduction/02-guide.md)

An MoE layer can place different experts on different accelerators. For a token routed to several remote experts, the system sends the hidden vector to their owners, runs the relevant feed-forward networks and combines the returned contributions in the original token order.

## Follow a token through two exchanges

If you’re new to collectives, try the [two-GPU communication example](gpu-communication-primitives.md) first. Then open **Inspect the sharding axis** below the animation and follow rank 2’s row as it becomes the receiver of a column.

Rank 0 starts with token A. Its router picks expert E2 on rank 2 with weight 0.75 and E1 on rank 1 with weight 0.25. The experts need A’s hidden vector to do any work. The first AllToAll sends one copy to each owner. After the two experts apply their feed-forward networks, the second AllToAll brings their outputs back to A’s slot on rank 0. There the layer computes $y_A = 0.75 E_2(x_A) + 0.25 E_1(x_A)$. Each expert’s weights stay on its device throughout the exchange.

<div class="moe-exchange"></div>

Follow B to see a local assignment. One of its experts lives on B’s own rank, so that branch needs no network transfer. In the top-2 example four tokens create eight assignments, six of which cross ranks on dispatch. E2 receives three rows and E3 receives one. AllGather would deliver all four input vectors to every rank, making twelve remote deliveries. These counts describe logical deliveries of one vector each. Network hops, packet sizes and elapsed time depend on the implementation.

## Which axis changes?

For a dense array, $[A,B_X] \rightarrow [A_X,B]$ means the same global values first live in column shards, then in row shards across device axis $X$. Each receiver takes its own rows from every column shard. AllToAll performs that exchange without adding values together.

For expert parallelism, start with activations $[T_X,H]$, where $T$ counts tokens and $H$ is their hidden width. Imagine a grid of send buffers. A row belongs to a **source rank** and a column to a **destination expert rank**. The router puts each selected assignment in one cell. Before dispatch, a source owns a row of sends. After dispatch, an expert owner has a column of arrivals. Cell sizes can differ or be zero. The return exchange uses the saved token positions to undo this grouping. A separate data-parallel AllReduce can sum gradients across replicas during training.

The scaling book estimates roughly one quarter of the time of a comparable AllGather for **one balanced AllToAll on a bandwidth-bound bidirectional ring**. Sparse routing changes the traffic with every batch. To evaluate a real layer, time dispatch and return separately and record how many rows the busiest expert receives.

## From the routing decision to GPU buffers

Start the animation in Top-2 mode. Each of the four ranks owns one token, one expert and a local activation matrix of shape $[1,H]$. Take $H=4096$ for this example. A router on each GPU scores four experts, selects two IDs and saves their mixing weights. Up to this point everything happens on the home GPU.

**Pack by destination.** R0 selects E2 first and E1 second for A. When it packs in destination order, E1 comes first. Its buffer becomes two rows, both containing $x_A$, with weights **0.25 then 0.75** saved beside the original token slot. Getting this order right matters even when both input rows look identical.

| Home rank | To R0 / E0 | To R1 / E1 | To R2 / E2 | To R3 / E3 |
| --- | --- | --- | --- | --- |
| R0 | — | A | A | — |
| R1 | — | B | — | B |
| R2 | C | — | C | — |
| R3 | D | — | D | — |

Read the R2 **row** to get its send splits `[1, 0, 1, 0]`. Read the R2 **column** to get its receive splits `[1, 0, 1, 1]`. The diagonal entry for C stays on R2. Each occupied cell stands for one full hidden vector. A padded layout could represent these cells as $[S_X,D,L,H]$, with $L$ slots per source–destination pair. Dispatch changes it to $[S,D_X,L,H]$. With variable lengths the packed buffers omit empty slots. Either way the hidden width stays 4096.

**Dispatch and compute.** R2’s first AllToAll turns a local sending buffer of shape $[2,4096]$ into a receiving buffer of shape $[3,4096]$. In source order it receives A, C and D. Expert E2 evaluates those three rows together and produces three output vectors of the same width. If several experts share a rank, group the arrivals by local expert ID before the matrix multiplies and undo that permutation before sending the replies.

**Return and combine.** R2 now sends the three outputs in chunks of `[1, 0, 1, 1]` to their home ranks. In the same exchange it receives two outputs, in chunks of `[1, 0, 1, 0]`, for its own token C. R0 receives E1(A) followed by E2(A). Its saved weights put 0.25 on the first result and 0.75 on the second. Every rank ends with one combined vector of shape $[1,4096]$.

Here is the exchange in PyTorch notation. All four ranks execute these calls in the same order with their own split lists. Before dispatch, each rank obtains its incoming counts, for example by exchanging one integer with each peer. The **two** exchanges counted in the animation carry the forward activation and expert-output payloads. A dispatcher can issue additional control communication for counts.

```python
# Per rank, inputs and outputs are contiguous matrices of width H.
expert_in = packed.new_empty((sum(recv_rows), H))
dist.all_to_all_single(expert_in, packed, output_split_sizes=recv_rows,
                       input_split_sizes=send_rows, group=ep_group)

# One expert per rank in this example. Keep the arrival order.
expert_out = local_expert(expert_in).contiguous()
returned = packed.new_empty(packed.shape)
dist.all_to_all_single(returned, expert_out, output_split_sizes=send_rows,
                       input_split_sizes=recv_rows, group=ep_group)

# token_slot and gate_weight follow the original destination-packed order.
y = returned.new_zeros((num_home_tokens, H))
y.index_add_(0, token_slot, returned * gate_weight[:, None])
```

At BF16 precision an activation row takes 8 KiB. Six assignments cross devices on dispatch, for 48 KiB of remote payload across the group, counted once per delivery. The return costs another 48 KiB at the same precision. Local assignments, padding, metadata and extra network hops are excluded. These byte counts come from the example and do not predict elapsed time.

During training the backward pass also routes gradients. The gradient of the home-side combination fans out to the chosen experts with the corresponding gate weights. The expert backward kernels produce input gradients that return home and accumulate at the original token slots. A data-parallel group holding replicas of a given expert can separately reduce its parameter gradients. For a side-by-side example of those operations, see [GPU communication primitives](gpu-communication-primitives.md).

## Four operations to measure

**Dispatch** groups assignments by destination. **Exchange** moves them across ranks, often with an all-to-all operation. **Compute** groups local rows by expert so matrix kernels have useful batch sizes. **Combine** returns and weights the results.

If three of a token’s chosen experts live on the same remote device, the sender can transmit the input once and let that device distribute it locally. Limiting how many devices or nodes a token can visit takes this idea a step further by narrowing the candidate set before dispatch.

A deployment can split experts across devices, split a single operator across devices and run separate samples on replicas of the weights. Those choices correspond to expert, tensor and data parallelism respectively. Include the process groups and expert placement with your performance numbers. Even with a low average load, one busy rank can hold up the entire layer.

## Sources

- [How To Scale Your Model · AllToAll and sharded transposition](https://jax-ml.github.io/scaling-book/sharding/#our-final-communication-primitive-the-alltoall)
- [How To Scale Your Model · Sparsity and Mixture-of-Experts](https://jax-ml.github.io/scaling-book/transformers/#sparsity-and-mixture-of-experts)
- [NVIDIA / Megatron-LM · README.md](https://github.com/NVIDIA/Megatron-LM/blob/main/megatron/core/transformer/moe/README.md)