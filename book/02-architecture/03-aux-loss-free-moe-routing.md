# Balancing expert load with a routing bias

> [← Atlas contents](../00-introduction/02-guide.md)

A busy expert makes its device finish late. Other devices wait at the next collective even if the batch uses little total compute. DeepSeek-V3 controls this imbalance by feeding measured load back into the next routing decision.

## Selection and weighting are separate

For token $t$, the router computes an affinity $s_{i,t}$ for each expert. Select the largest $K_r$ values of $s_{i,t}+b_i$. Once the indices are fixed, form the mixture weights from the original affinities of those experts. Changing $b_i$ can therefore change who wins without directly changing a winner's affinity.

![Aux loss free bias update](figures/aux-loss-free-bias-update.svg)

After a batch, count assignments. Subtract $\gamma$ from the bias of an overloaded expert and add it to an underused expert. The DeepSeek-V3 report specifies $\gamma=0.001$ for the first 14.3T pretraining tokens. A large step responds quickly to imbalance but can send traffic back and forth between experts.

## Why keep a sequence loss?

Batch totals can look healthy while one long sequence sends almost every token to the same device. A small sequence-level term discourages this extreme. The distinction also explains the name *auxiliary-loss-free*. The primary batch controller updates a bias using counts. The training objective can still include a separate local safeguard.

## Reading the ablation

In the larger comparison in the DeepSeek-V3 report, Pile test bits per byte fell from 0.656 to 0.652. BBH moved from 66.7 to 67.9, HumanEval from 40.2 to 46.3, GSM8K from 70.7 to 74.5 and MATH from 37.2 to 39.6. The smaller experiments comparing two batch-level strategies found similar validation losses. Balancing across a whole batch gives specialists room to focus on a domain within a particular sequence.

## Sources

- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [NVIDIA / Megatron-LM · README.md](https://github.com/NVIDIA/Megatron-LM/blob/main/megatron/core/transformer/moe/README.md)