# Balancing expert load with a routing bias

> [← Atlas contents](../00-introduction/02-guide.md)

If one expert gets most of the tokens, its device may still be working when every other device reaches the next collective. DeepSeek-V3 uses the counts from the last batch to steer traffic away from overloaded experts in the next one.

## Selection and weighting are separate

For token $t$, the router computes an affinity $s_{i,t}$ for each expert. Select the largest $K_r$ values of $s_{i,t}+b_i$. Once the indices are fixed, form the mixture weights from the original affinities of those experts. Changing $b_i$ can therefore change who wins without directly changing a winner's affinity.

![Aux loss free bias update](figures/aux-loss-free-bias-update.svg)

After each batch, the router subtracts $\gamma$ from the bias of an overloaded expert and adds it to the bias of an underused one. The DeepSeek-V3 report gives $\gamma=0.001$ for the first 14.3T pretraining tokens. Why keep the adjustment small? Too large a step can send the same traffic bouncing between experts.

## Why keep a sequence loss?

A batch can look balanced even when a single long sequence sends almost all its tokens to one device. DeepSeek-V3 keeps a small sequence-level loss to discourage that extreme. So why call the method *auxiliary-loss-free*? The name refers to the way it balances the batch. That part updates a bias directly from assignment counts, without adding a loss to the training objective.

## Reading the ablation

In the larger comparison in the DeepSeek-V3 report, Pile test bits per byte fell from 0.656 to 0.652. BBH moved from 66.7 to 67.9, HumanEval from 40.2 to 46.3, GSM8K from 70.7 to 74.5 and MATH from 37.2 to 39.6. The smaller experiments comparing two batch-level strategies found similar validation losses. Balancing across a whole batch gives specialists room to focus on a domain within a particular sequence.

## Sources

- [arXiv 2412.19437](https://arxiv.org/abs/2412.19437)
- [NVIDIA / Megatron-LM · README.md](https://github.com/NVIDIA/Megatron-LM/blob/main/megatron/core/transformer/moe/README.md)