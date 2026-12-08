# A technical reading of DeepSeek-V3, DeepSeek-R1 and DeepSeek-V3.2

> [← Atlas contents](../00-introduction/02-guide.md)

## Dedicated reasoning and hybrid models

Extracting a date from a receipt and proving a theorem make very different demands on a model. A dedicated reasoning model spends much of its output on intermediate steps. With a hybrid model, the application can reserve that extra time for the proof.

## From DeepSeek-V3 to DeepSeek-V3.1

MLA makes the KV cache smaller, and MoE routes each token through a subset of the network. DeepSeek-R1 builds on that architecture with verifiable rewards. DeepSeek-V3.1 brings different response modes into the same checkpoint. A comparison of these releases therefore mixes architecture, supervision and inference budget.

## What DeepSeek-V3.2-Exp isolates

A small indexer projects the current query into several heads. Each head compares its query with a cached key, rectifies the dot product and contributes a weighted score.

$$
I_{t,s} = \sum_{j=1}^{H^I} w_{t,j}\,\mathrm{ReLU}\!\left(q_{t,j}\cdot k_{s}\right)
$$

![DSA pipeline](../05-sparse-attention/figures/dsa-pipeline.svg)

Only the selected positions enter the main attention computation. The indexer still scans candidate keys. Its cost matters most when the selection is large relative to the available history or the implementation spends much of its time gathering scattered rows.

## From answers to proofs

If a proof reaches the right number through a false step, a checker that sees only the final answer will still give it full credit. DeepSeekMath-V2 asks a model to find defects in the argument itself, which raises a second question for evaluation. How reliably can the verifier spot a bad step when the final answer looks right?

## DeepSeek-V3.2 and its variants

DeepSeek-V3.2 combines sparse attention with an expanded post-training program. A high-compute reasoning variant can spend more tokens exploring a difficult problem. Report that budget and the permitted tool calls when interpreting scores. A deployment serving mixed requests also has to account for latency and queueing.

## A separate development in residual connections

It helps to picture two directions in the network. Sparse attention looks back along the sequence to find useful positions. Manifold-constrained hyper-connections control how residual streams mix as the signal travels up through the layers.

## Sources

- [magazine.sebastianraschka.com · Technical DeepSeek](https://magazine.sebastianraschka.com/p/technical-deepseek)
- [arXiv 2512.24880](https://arxiv.org/abs/2512.24880)