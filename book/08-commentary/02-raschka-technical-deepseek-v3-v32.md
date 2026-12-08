# A technical reading of V3, R1 and V3.2

> [← Atlas](../00-introduction/02-guide.md) · [Release history](../01-overview/01-deepseek-version-lineage-20260625.md) · [Repository](https://github.com/fooSynaptic/deepseek-mechanism-atlas)

## Dedicated reasoning and hybrid models

A dedicated reasoning model spends a substantial part of its output on intermediate steps. A hybrid model lets the application choose when to incur that cost. The distinction matters on a workload that mixes short extraction requests with difficult proofs.

## From V3 to V3.1

MLA makes the KV cache smaller, and MoE routes each token through a subset of the network. R1 builds on that architecture with verifiable rewards. V3.1 brings different response modes into the same checkpoint. A comparison of these releases therefore mixes architecture, supervision and inference budget.

## What V3.2-Exp isolates

A small indexer projects the current query into several heads. Each head compares its query with a cached key, rectifies the dot product and contributes a weighted score.

$$
I_{t,s} = \sum_{j=1}^{H^I} w_{t,j}\,\mathrm{ReLU}\!\left(q_{t,j}\cdot k_{s}\right)
$$

![DSA pipeline](../05-sparse-attention/figures/dsa-pipeline.svg)

Only the selected positions enter the main attention computation. The indexer still scans candidate keys. Its cost matters most when the selection is large relative to the available history or the implementation spends much of its time gathering scattered rows.

## From answers to proofs

A numeric verifier can check an answer while overlooking an invalid argument. DeepSeekMath-V2 addresses this gap by asking models to assess proofs and identify defects. Evaluating the verifier then becomes part of evaluating the training signal. Agreement with a final answer alone cannot establish proof quality.

## V3.2 and its variants

V3.2 combines sparse attention with an expanded post-training program. A high-compute reasoning variant can spend more tokens exploring a difficult problem. Report that budget and the permitted tool calls when interpreting scores. A deployment serving mixed requests also has to account for latency and queueing.

## A separate development in residual connections

Manifold-constrained hyper-connections regulate how parallel residual streams mix across depth. Their constraints address signal propagation. Sparse attention addresses access to earlier positions. The two operations act along different dimensions of the model.

## Related notes

- [The three stages of a DSA layer](../05-sparse-attention/03-dsa-logic.md)
- [Lightning Indexer](../05-sparse-attention/04-lightning-indexer.md)
- [Technical reports and reading paths](../01-overview/03-reports-guide.md)
- [Reading Raschka on V3 through V3.2](01-raschka-technical-deepseek-v3-v32-highlights.md)
- [DeepSeek Sparse Attention](../05-sparse-attention/02-dsa-sparse-attention.md)
- [Hyper-connections](../04-model-generations/04b-hyper-connections.md)
- [Manifold-constrained hyper-connections](../04-model-generations/04-mhc-manifold-hyper-connections.md)
- [How sliding-window attention fits beside compressed KV](../04-model-generations/qa/v4-swa-sliding-window.md)
- [Reinforcement learning with verifiable rewards](../03-post-training-and-r1/01-rlvr.md)
- [DeepSeek-V3.1 and Terminus](../04-model-generations/01-v3-1.md)
- [DeepSeek-V3.2 and sparse attention](../04-model-generations/02-v3-2.md)
- [DeepSeek-V3](../02-architecture/01-v3.md)
- [DeepSeek-V4](../04-model-generations/03-v4.md)

## Sources

- [magazine.sebastianraschka.com · Technical DeepSeek](https://magazine.sebastianraschka.com/p/technical-deepseek)
- [arXiv 2512.24880](https://arxiv.org/abs/2512.24880)