# The three stages of a DSA layer

> [← Atlas contents](../00-introduction/02-guide.md)

The DeepSeek-V3.2-Exp continuation started from DeepSeek-V3.1-Terminus. The sparse attention path changes which historical positions participate in full MLA. The 671B mixture-of-experts backbone remains the reference point. The experimental release arrived in September 2025, followed by DeepSeek-V3.2 in December.

![DSA pipeline](figures/dsa-pipeline.svg)

## Score, select, attend

1. Construct a query from the current hidden state and read cached indexer keys. The causal mask excludes future positions.
2. Rank the scores for this query. Keep the indices of the largest $k$ values. Each query in a prefill batch gets its own list.
3. Gather the corresponding joint latents and positional keys. Apply the full attention calculation and normalize over the selected positions.

A large indexer score only wins admission to the third stage. The final attention weight can still be small. A sliding window, in contrast, would select positions by age alone. DSA can retain a distant definition while skipping nearer but unrelated text.

## How to profile it

Time the scan and selection separately from the gather and core calculation. A short prefix may fit entirely inside the selected set. As the prefix grows, the dense scan can dominate even when core attention stays small. Measure selected-set overlap between neighboring layers before enabling reuse.

## Sources

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [deepseek-ai / DeepSeek-V3.2](https://github.com/deepseek-ai/DeepSeek-V3.2)