# The three stages of a DSA layer

> [← Atlas contents](../00-introduction/02-guide.md)

What changed when DeepSeek continued training DeepSeek-V3.1-Terminus to produce DeepSeek-V3.2-Exp? The 671B mixture-of-experts backbone stayed in place. DeepSeek Sparse Attention (DSA) changed which past positions reach full Multi-Head Latent Attention (MLA). The experimental release came out in September 2025, followed by DeepSeek-V3.2 in December.

![DSA pipeline](figures/dsa-pipeline.svg)

## Score, select, attend

1. Construct a query from the current hidden state and read cached indexer keys. The causal mask excludes future positions.
2. For each query in the prefill batch, keep the indices of its $k$ highest scores. Two queries in the same batch can pick different positions.
3. Gather the corresponding joint latents and positional keys. Apply the full attention calculation and normalize over the selected positions.

Think of a variable defined near the top of a long file. It might have fallen out of a sliding window by the time you use it. DSA can still pick out the definition, though a high indexer score only gets it onto the shortlist. Main attention decides how much it matters.

## How to profile it

Time the scan and selection separately from the gather and core calculation. A short prefix may fit entirely inside the selected set. As the prefix grows, the dense scan can dominate even when core attention stays small. Measure selected-set overlap between neighboring layers before enabling reuse.

## Sources

- [arXiv 2512.02556](https://arxiv.org/pdf/2512.02556)
- [deepseek-ai / DeepSeek-V3.2](https://github.com/deepseek-ai/DeepSeek-V3.2)