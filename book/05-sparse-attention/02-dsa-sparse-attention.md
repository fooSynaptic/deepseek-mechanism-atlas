# DeepSeek Sparse Attention

> [← Atlas contents](../00-introduction/02-guide.md)

When you look up a detail in a long document, you might scan the headings before reading a few paragraphs closely. DeepSeek Sparse Attention (DSA) splits the work in a similar way. A lightweight indexer picks positions to read, then Multi-Head Latent Attention (MLA) decides how much each selected value contributes.

![DSA pipeline](figures/dsa-pipeline.svg)

## Two costs per query

For a query at position $t$, the indexer reads a compact key for every visible position $s$. It ranks them and returns at most 2,048 indices in the DeepSeek-V3.2 configuration. Core attention then gathers the corresponding latent records. The number of selected **positions** is independent of the number of attention heads.

![DSA three stage](figures/dsa-three-stage.svg)

Across a prompt of length $L$, the indexer still has an $O(L^2)$ scoring term with a small constant. The core calculation falls to $O(Lk)$ for fixed selection budget $k$. A decode step instead scans one row of scores and computes core attention on at most $k$ entries.

## Where deployment techniques enter

If the scan takes too long, IndexCache can skip some scans by reusing earlier selections. If the latent records fill up GPU memory, ESS can move rarely used records to the host. Both changes leave the feed-forward layer’s expert count alone.

## Sources

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [deepseek-ai / DeepSeek-V3.2](https://github.com/deepseek-ai/DeepSeek-V3.2)
- [deepseek-ai / DeepGEMM](https://github.com/deepseek-ai/DeepGEMM)
- [deepseek-ai / FlashMLA](https://github.com/deepseek-ai/FlashMLA)
- [THUDM / IndexCache](https://github.com/THUDM/IndexCache)
- [arXiv 2512.10576](https://arxiv.org/abs/2512.10576)