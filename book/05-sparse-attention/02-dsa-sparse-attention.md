# DeepSeek Sparse Attention

> [← Atlas contents](../00-introduction/02-guide.md)

DSA asks two questions about a long prefix. Which positions deserve a full attention calculation? How much should each of those selected values contribute? A lightweight indexer answers the first and core MLA answers the second.

![DSA pipeline](figures/dsa-pipeline.svg)

## Two costs per query

For a query at position $t$, the indexer reads a compact key for every visible position $s$. It ranks them and returns at most 2,048 indices in the DeepSeek-V3.2 configuration. Core attention then gathers the corresponding latent records. The number of selected **positions** is independent of the number of attention heads.

![DSA three stage](figures/dsa-three-stage.svg)

Across a prompt of length $L$, the indexer still has an $O(L^2)$ scoring term with a small constant. The core calculation falls to $O(Lk)$ for fixed selection budget $k$. A decode step instead scans one row of scores and computes core attention on at most $k$ entries.

## Where deployment techniques enter

The indexer and the latent cache have different access patterns. IndexCache skips some indexer evaluations by reusing indices. ESS reduces GPU residency by moving cold latent records to host memory. Neither changes the number of experts in the feed-forward block.

## Sources

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [deepseek-ai / DeepSeek-V3.2](https://github.com/deepseek-ai/DeepSeek-V3.2)
- [deepseek-ai / DeepGEMM](https://github.com/deepseek-ai/DeepGEMM)
- [deepseek-ai / FlashMLA](https://github.com/deepseek-ai/FlashMLA)
- [THUDM / IndexCache](https://github.com/THUDM/IndexCache)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)