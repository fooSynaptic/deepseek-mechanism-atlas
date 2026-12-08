# Lightning Indexer

> [← Atlas contents](../00-introduction/02-guide.md)

You’re about to decode token nine. The first eight tokens already have keys in memory. To see what you can reuse, follow one of those keys from the step that created it to the query that reads it.

![Lightning indexer forward](figures/lightning-indexer-forward.svg)

## A single decode step

At an earlier step $s$, the model computed a compact indexer key from the hidden state and appended it once.

$$
k_s = W^{IK}\,\mathrm{proj}(h_s) \quad \Longrightarrow \quad \text{append row } s \text{ to the indexer cache}
$$

The current step computes its query heads and mixing weights. For each eligible historical key, the heads take dot products, apply a rectifier and combine the results. With eight earlier positions this produces eight historical scores. The current entry is written alongside this work according to the kernel's causal convention.

$$
I_{9,s} = \sum_{j=1}^{H^I} w_{9,j}\,\mathrm{ReLU}(q_{9,j} \cdot k_s)
$$

![Lightning indexer t s direction](figures/lightning-indexer-t-s-direction.svg)

## Which axis does top-k reduce?

Keep the current step $t$ fixed and move back through earlier positions $s$. Because the sum has already combined the heads indexed by $j$, each remaining score belongs to a **position**. Sorting those scores tells you which earlier tokens to read. In general,

$$
I_{t,s} = \sum_{j=1}^{H^I} w_{t,j}\,\mathrm{ReLU}\!\left(q_{t,j} \cdot k_s\right)
$$

If $k$ exceeds the available history, the selection covers that history. At 128K tokens and $k=2{,}048$, the output is a sparse list of indices. No value vector has been summed yet. The core attention module uses its own queries and keys to compute the final weights.

## Why two caches?

![ESS dual cache](figures/ess-dual-cache.svg)

In the ESS measurements, compact indexer keys account for about 16.8% of the combined state. Every step scans that part. The other 83.2% holds the larger latent records, but the GPU only needs the ones the query selects. That’s what makes selective prefetch worth trying.

## Learning to select

During the switch from dense to sparse attention, the indexer first learns from dense attention scores. Training then continues with sparse selection enabled. To check how well it works, measure how much attention mass the selected positions capture. Even a high average can hide one missed function name that changes the answer, so check long-context task results too.

## Sources

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [deepseek-ai / DeepGEMM](https://github.com/deepseek-ai/DeepGEMM)