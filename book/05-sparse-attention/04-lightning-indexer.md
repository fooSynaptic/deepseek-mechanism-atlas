# Lightning Indexer

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

At decode step nine, eight previous tokens have already left their keys in memory. Which quantities must the model compute now? Follow the time indices before looking at the head dimension.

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

Hold $t$ fixed and vary $s$. The head index $j$ disappears inside the sum. Sorting the remaining scores therefore selects **positions**, never heads. The general expression is

$$
I_{t,s} = \sum_{j=1}^{H^I} w_{t,j}\,\mathrm{ReLU}\!\left(q_{t,j} \cdot k_s\right)
$$

If $k$ exceeds the available history, the selection covers that history. At 128K tokens and $k=2{,}048$, the output is a sparse list of indices. No value vector has been summed yet. The core attention module uses its own queries and keys to compute the final weights.

## Why two caches?

![ESS dual cache](figures/ess-dual-cache.svg)

In the ESS accounting, compact indexer keys occupy about 16.8% of the combined state. Their smaller footprint matters because every step scans them. The other 83.2% holds the latent records. Only the selected subset is needed for core attention, which makes selective prefetch possible.

## Learning to select

The sparse continuation first trains the indexer against information from dense attention, then trains with sparse selection. A key test is whether the chosen set contains the positions that carry substantial attention mass. Matching every low-scoring position is unnecessary. A high average overlap can still conceal the loss of a single decisive token, so evaluate long-context tasks alongside selection statistics.

## Related notes

- [Sparse attention reading guide](01-dsa-guide.md)
- [The three stages of a DSA layer](03-dsa-logic.md)
- [Counting indexer calls](06-index-share-logic.md)
- [Reading Raschka on V3 through V3.2](../08-commentary/01-raschka-technical-deepseek-v3-v32-highlights.md)
- [A technical reading of V3, R1 and V3.2](../08-commentary/02-raschka-technical-deepseek-v3-v32.md)
- [Compressed sparse attention and heavily compressed attention](../04-model-generations/05-csa-hca-mixed-attention.md)
- [DeepSeek Sparse Attention](02-dsa-sparse-attention.md)
- [ESS and latent-cache offload](../06-inference-systems/01-ess-latent-cache-offload.md)
- [IndexCache and cross-layer reuse](05-index-share.md)
- [Multi-head latent attention](../02-architecture/02-mla-latent-attention.md)
- [What does the V4 indexer cache hold?](qa/v4-indexer-kv.md)
- [DeepSeek-V3.1 and Terminus](../04-model-generations/01-v3-1.md)
- [DeepSeek-V3.2 and sparse attention](../04-model-generations/02-v3-2.md)
- [DeepSeek-V4](../04-model-generations/03-v4.md)

## Sources

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [deepseek-ai / DeepGEMM](https://github.com/deepseek-ai/DeepGEMM)