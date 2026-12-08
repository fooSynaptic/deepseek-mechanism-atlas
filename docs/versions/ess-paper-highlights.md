# Reading the ESS experiments

> [← Atlas contents](../README.md)

You can fit more requests on a GPU by moving part of the cache to the host. But when a request needs one of those records back, does the user have to wait? Read the ESS figures in that order. First check how much fits, then how fast scattered records move, and finally how much of the transfer the GPU can hide behind other work.

## Where memory limits the batch

![1](../figures/ess/paper/fig-1.png)

![2](../figures/ess/paper/fig-2.png)

At 32K context, the reference GPU-resident configuration fits a batch of 52. Disaggregated prefill and decode introduce two transfer directions. The prefill side hands off state and the decoder must fetch any missing payloads in time for core attention.

![3](../figures/ess/paper/fig-3.png)

## Counting misses

A sparse memory ratio of 0.2 means the GPU pool has room for one fifth of the history held in the CPU pool. It’s tempting to predict an 80% miss rate from that number. But if the next query asks for exactly the records the previous one just used, they may all be on the GPU already.

![4](../figures/ess/paper/fig-4.png)

![5](../figures/ess/paper/fig-5.png)

With MTP set to one and a ratio of 0.2, the illustrated layer averages range from about 16.66 to 605 misses. A fixed copy schedule is therefore unlikely to work equally well everywhere.

## Moving 656-byte records

Conventional asynchronous copies perform poorly on this access pattern. FlashTrans uses unified virtual addressing and pinned host memory for GPU-driven access. The reported host-to-device rate rises from 0.79 to 37 GB/s and device-to-host from 0.23 to 43 GB/s. These figures measure the scattered workload.

![6](../figures/ess/paper/fig-6.png)

![7](../figures/ess/paper/fig-7.png)

The paper compares two ways to overlap transfers with computation, DA and DBA. A short stretch of computation may cover all the copies in a layer with few misses. When hundreds of rows are missing, the same schedule can leave the GPU waiting. That’s why the implementation chooses a schedule separately for each layer.

![8](../figures/ess/paper/fig-8.png)

![9](../figures/ess/paper/fig-9.png)

The sensitivity plots use MTP set to two in the relevant sweep. A small pool is especially costly at 32K. The authors suggest keeping capacity for at least 6.4K entries in this setting. At a fixed ratio the absolute pool grows with context, which helps explain why longer contexts can show fewer misses.

## What throughput costs a single stream

![1](../figures/ess/paper/table-1.png)

![2](../figures/ess/paper/table-2.png)

At 32K, which batch size would you serve? Increasing the batch from 52 to 160 with a final pool ratio of 0.21 lifts aggregate throughput from 9,647.71 to 16,347.88, about 69.4%. Over the same comparison, the per-stream rate **falls from 23.19 to 12.77**.

If that’s too slow for your users, look at the points in between. Batches of 64, 96 and 128 deliver aggregate rates of 10,693.31, 13,155.98 and 15,620.14 respectively. The fastest configuration for the server may miss your latency target.

At 128K, the baseline fits only 13 requests. Batch 40 yields 6,925.06, and batch 54 at a 0.1 ratio reaches 8,169.60 against the baseline's 3,669.19, roughly a 123% increase. The experiment uses DeepSeek-V3.2-Exp and FlashMLA. Preserve the batch, context and acceptance settings when reproducing it.

## Sources

- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)
