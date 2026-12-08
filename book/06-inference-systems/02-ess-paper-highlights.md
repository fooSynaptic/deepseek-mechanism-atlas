# Reading the ESS experiments

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

The original ESS figures separate three claims that often get bundled together. Offload increases capacity. A specialized copy path improves effective bandwidth for scattered records. Overlap determines how much of that transfer remains visible to decoding.

## Where memory limits the batch

![1](figures/paper/fig-1.png)

![2](figures/paper/fig-2.png)

At 32K context, the reference GPU-resident configuration fits a batch of 52. Disaggregated prefill and decode introduce two transfer directions. The prefill side hands off state and the decoder must fetch any missing payloads in time for core attention.

![3](figures/paper/fig-3.png)

## Counting misses

The CPU Total Memory Pool retains the full history. The GPU Sparse Memory Pool holds a hot subset. The sparse memory ratio expresses the size of that subset relative to full storage. A ratio of 0.2 does not imply an 80% miss rate. Reuse between neighboring decoding steps determines how much traffic reaches the link.

![4](figures/paper/fig-4.png)

![5](figures/paper/fig-5.png)

With MTP set to one and a ratio of 0.2, the illustrated layer averages range from about 16.66 to 605 misses. A fixed copy schedule is therefore unlikely to work equally well everywhere.

## Moving 656-byte records

Conventional asynchronous copies perform poorly on this access pattern. FlashTrans uses unified virtual addressing and pinned host memory for GPU-driven access. The reported host-to-device rate rises from 0.79 to 37 GB/s and device-to-host from 0.23 to 43 GB/s. These figures measure the scattered workload.

![6](figures/paper/fig-6.png)

![7](figures/paper/fig-7.png)

The paper compares DA and DBA overlap schedules. A layer with relatively few misses may hide its copies behind a short compute interval. A miss-heavy layer needs a larger window. The layer-wise strategy chooses accordingly.

![8](figures/paper/fig-8.png)

![9](figures/paper/fig-9.png)

The sensitivity plots use MTP set to two in the relevant sweep. A small pool is especially costly at 32K. The authors suggest keeping capacity for at least 6.4K entries in this setting. At a fixed ratio the absolute pool grows with context, which helps explain why longer contexts can show fewer misses.

## What throughput costs a single stream

![1](figures/paper/table-1.png)

![2](figures/paper/table-2.png)

At 32K, aggregate throughput rises from 9,647.71 at batch 52 to 16,347.88 at batch 160 and a 0.21 ratio, a gain of about 69.4%. The intermediate results at batches 64, 96 and 128 are 10,693.31, 13,155.98 and 15,620.14. The per-stream rate falls from 23.19 to 12.77. A latency target can therefore rule out the maximum-throughput point.

At 128K, the baseline fits only 13 requests. Batch 40 yields 6,925.06, and batch 54 at a 0.1 ratio reaches 8,169.60 against the baseline's 3,669.19, roughly a 123% increase. The experiment uses DeepSeek-V3.2-Exp and FlashMLA. Preserve the batch, context and acceptance settings when reproducing it.

## Related notes

- [ESS paper figures](figures/paper/screenshots/README.md)
- [The infrastructure path](../01-overview/06-deepseek-infra-line.md)
- [DeepSeek Sparse Attention](../05-sparse-attention/02-dsa-sparse-attention.md)
- [Speculative decoding and DSpark](04-dspark-speculative-decoding.md)
- [ESS and latent-cache offload](01-ess-latent-cache-offload.md)
- [IndexCache and cross-layer reuse](../05-sparse-attention/05-index-share.md)
- [Host-to-device and device-to-host transfers](qa/h2d-d2h-pcie-transfer.md)
- [DeepSeek-V3.2 and sparse attention](../04-model-generations/02-v3-2.md)

## Sources

- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)